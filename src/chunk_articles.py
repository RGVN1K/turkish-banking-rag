"""
Step 2a: split the cleaned articles into chunks (the units we search over).

Input : data/processed/articles.jsonl   (output of parse_articles.py)
Output: data/processed/chunks_article.jsonl  - strategy A, structure-aware
        data/processed/chunks_fixed.jsonl    - strategy B, fixed-size windows (baseline)

Why two strategies?
We don't guess which chunking works better; stage 4 measures it. So we build both:

A) "article": one chunk per article. Articles longer than MAX_TOKENS are split at
   paragraph (fıkra) boundaries, never in the middle of a sentence when avoidable.
   Each chunk also gets a short header ("Kişisel Verilerin Korunması Kanunu, Madde 5 -
   Kişisel verilerin işlenme şartları") stored separately, so stage 4 can measure the
   effect of the header on its own (one change at a time).

B) "fixed": the naive baseline most tutorials use. Each document's text is cut into
   windows of WINDOW_TOKENS with OVERLAP_TOKENS overlap, ignoring article boundaries.
   No header. A window may contain the end of one article and the start of the next.

Why count tokens and not words?
Embedding models read tokens (sub-word pieces), and their length limit is in tokens.
Turkish words often become several tokens ("kartlarından" -> kart + lar + ından), so a
word count underestimates the real length. We count with the tokenizer of our first
model (BAAI/bge-m3). multilingual-e5 uses the same tokenizer family (XLM-RoBERTa), so
the counts also hold for the model we will compare against in stage 4.

Why MAX_TOKENS = 400?
- A chunk should be about one topic. One vector for a 2,000-word article averages many
  topics together and matches none of them well.
- multilingual-e5-large, a model we will compare against, reads at most 512 tokens.
  400 + header + special tokens stays under 512, so every model sees the same chunks
  and the comparison is fair.

Every chunk keeps the list of articles it covers. The gold question set (stage 3) will
name the correct article for each question; this list lets us check whether a retrieved
chunk contains it, for both strategies.
"""

import json
import re
import statistics
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ARTICLES_FILE = PROJECT_ROOT / "data" / "processed" / "articles.jsonl"
OUT_DIR = PROJECT_ROOT / "data" / "processed"

TOKENIZER_NAME = "BAAI/bge-m3"
MAX_TOKENS = 400        # strategy A: max tokens of article text per chunk (header not included)
WINDOW_TOKENS = 400     # strategy B: window size
OVERLAP_TOKENS = 80     # strategy B: 20% overlap so a sentence cut at one edge appears whole in the neighbour

# A new paragraph (fıkra) that starts on the same line as the previous one:
# "... işlenemez. (2) Aşağıdaki ..." -> split before "(2)".
FIKRA_START = re.compile(r"(?<=[.:;])\s+(?=\(\d{1,2}\)\s)")
# Sentence end: ". " followed by an uppercase letter, a digit or "(".
SENTENCE_END = re.compile(r"(?<=[.;:])\s+(?=[A-ZÇĞİÖŞÜ0-9(])")


class TokenCounter:
    def __init__(self, tokenizer):
        self.tok = tokenizer

    def count(self, text: str) -> int:
        return len(self.tok(text, add_special_tokens=False)["input_ids"])

    def offsets(self, text: str) -> list[tuple[int, int]]:
        return self.tok(text, add_special_tokens=False, return_offsets_mapping=True)["offset_mapping"]


def make_header(a: dict) -> str:
    header = f"{a['doc_title']}, {a['article']}"
    return f"{header} - {a['heading']}" if a["heading"] else header


# --- Strategy A ---------------------------------------------------------------

def hard_split(text: str, tc: TokenCounter, limit: int) -> list[str]:
    """Last resort for a single sentence longer than the limit: cut by tokens at word edges."""
    offs = tc.offsets(text)
    pieces, start_tok = [], 0
    while start_tok < len(offs):
        end_tok = min(start_tok + limit, len(offs))
        start_ch, end_ch = offs[start_tok][0], offs[end_tok - 1][1]
        if end_tok < len(offs):  # don't end in the middle of a word
            space = text.rfind(" ", start_ch, end_ch)
            if space > start_ch:
                end_ch = space
        pieces.append(text[start_ch:end_ch].strip())
        # continue from the first token that starts at or after end_ch
        start_tok = next((i for i in range(start_tok + 1, len(offs)) if offs[i][0] >= end_ch), len(offs))
    return [p for p in pieces if p]


def split_into_units(text: str, tc: TokenCounter, limit: int) -> list[str]:
    """Break an article into the largest natural pieces that each fit the limit:
    paragraphs first, then sentences, then (rarely) a hard cut."""
    units = []
    for line in text.split("\n"):
        for para in FIKRA_START.split(line):
            if tc.count(para) <= limit:
                units.append(para)
                continue
            for sentence in SENTENCE_END.split(para):
                if tc.count(sentence) <= limit:
                    units.append(sentence)
                else:
                    units.extend(hard_split(sentence, tc, limit))
    return [u for u in units if u.strip()]


def pack(units: list[str], tc: TokenCounter, limit: int) -> list[str]:
    """Greedily join consecutive units into chunks of at most `limit` tokens."""
    chunks, current = [], []
    for unit in units:
        candidate = "\n".join(current + [unit])
        if current and tc.count(candidate) > limit:
            chunks.append("\n".join(current))
            current = [unit]
        else:
            current.append(unit)
    if current:
        chunks.append("\n".join(current))
    return chunks


def article_chunks(articles: list[dict], tc: TokenCounter) -> list[dict]:
    chunks = []
    for a in articles:
        if tc.count(a["text"]) <= MAX_TOKENS:
            parts = [a["text"]]
        else:
            parts = pack(split_into_units(a["text"], tc, MAX_TOKENS), tc, MAX_TOKENS)
        for i, part in enumerate(parts, start=1):
            chunks.append({
                "chunk_id": f"{a['doc_id']}|{a['article']}|{i}",
                "doc_id": a["doc_id"],
                "articles": [a["article"]],
                "part": f"{i}/{len(parts)}",
                "header": make_header(a),
                "text": part,
                "n_tokens": tc.count(part),
            })
    return chunks


# --- Strategy B ---------------------------------------------------------------

def fixed_chunks(articles: list[dict], tc: TokenCounter) -> list[dict]:
    chunks = []
    by_doc = {}
    for a in articles:
        by_doc.setdefault(a["doc_id"], []).append(a)

    for doc_id, doc_articles in by_doc.items():
        # Glue the document back together, remembering where each article sits.
        text, spans = "", []
        for a in doc_articles:
            start = len(text)
            text += a["text"] + "\n\n"
            spans.append((start, len(text), a["article"]))

        offs = tc.offsets(text)
        step = WINDOW_TOKENS - OVERLAP_TOKENS
        n = 0
        for start_tok in range(0, len(offs), step):
            end_tok = min(start_tok + WINDOW_TOKENS, len(offs))
            start_ch, end_ch = offs[start_tok][0], offs[end_tok - 1][1]
            # Snap to whole words so no chunk starts or ends with half a word.
            if start_ch > 0 and not text[start_ch - 1].isspace():
                nxt = re.search(r"\s", text[start_ch:end_ch])
                start_ch += nxt.end() if nxt else 0
            if end_ch < len(text) and not text[end_ch].isspace():
                space = max(text.rfind(" ", start_ch, end_ch), text.rfind("\n", start_ch, end_ch))
                if space > start_ch:
                    end_ch = space
            chunk_text = text[start_ch:end_ch].strip()
            if not chunk_text:
                continue
            covered = [art for (s, e, art) in spans if s < end_ch and e > start_ch]
            n += 1
            chunks.append({
                "chunk_id": f"{doc_id}|window|{n}",
                "doc_id": doc_id,
                "articles": covered,
                "part": f"{n}",
                "header": "",
                "text": chunk_text,
                "n_tokens": tc.count(chunk_text),
            })
            if end_tok == len(offs):
                break
    return chunks


# --- Run ------------------------------------------------------------------------

def describe(name: str, chunks: list[dict], tc: TokenCounter) -> None:
    toks = sorted(c["n_tokens"] for c in chunks)
    with_header = [tc.count(c["header"] + "\n" + c["text"]) if c["header"] else c["n_tokens"] for c in chunks]
    multi = sum(len(c["articles"]) > 1 for c in chunks)
    print(f"{name:<8} {len(chunks):>5} chunks | tokens min {toks[0]}, median {statistics.median(toks):.0f}, "
          f"max {toks[-1]} | max incl. header {max(with_header)} | chunks spanning >1 article: {multi}")


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main(tokenizer=None) -> None:
    if tokenizer is None:
        from transformers import AutoTokenizer  # imported here so the module loads without it
        print(f"Loading tokenizer {TOKENIZER_NAME} (first run downloads a few MB)...")
        tokenizer = AutoTokenizer.from_pretrained(TOKENIZER_NAME)
    tc = TokenCounter(tokenizer)

    with open(ARTICLES_FILE, encoding="utf-8") as f:
        articles = [json.loads(line) for line in f]
    articles = [a for a in articles if not a["is_repealed"]]  # repealed = empty, nothing to search

    total_words = sum(a["n_words"] for a in articles)
    total_tokens = sum(tc.count(a["text"]) for a in articles)
    print(f"{len(articles)} articles in force: {total_words} words -> {total_tokens} tokens "
          f"({total_tokens / total_words:.2f} tokens per word)\n")

    a_chunks = article_chunks(articles, tc)
    b_chunks = fixed_chunks(articles, tc)
    split = sum(c["part"].startswith("1/") and c["part"] != "1/1" for c in a_chunks)

    describe("article", a_chunks, tc)
    describe("fixed", b_chunks, tc)
    print(f"\nStrategy A split {split} long articles into several chunks.")

    write_jsonl(OUT_DIR / "chunks_article.jsonl", a_chunks)
    write_jsonl(OUT_DIR / "chunks_fixed.jsonl", b_chunks)
    print(f"Wrote {OUT_DIR / 'chunks_article.jsonl'} and {OUT_DIR / 'chunks_fixed.jsonl'}")


if __name__ == "__main__":
    main()
