"""
Step 1b: clean the converted texts and split every document into articles (madde).

Input : data/interim/<doc_id>.txt   (output of convert_to_text.py)
        sources.csv                  (document titles and types)
Output: data/processed/articles.jsonl  (one JSON object per article)

Why split by article?
Legal texts already come in self-contained units: one "madde" usually covers one
topic. Keeping that unit (plus its heading and section) gives us clean metadata
for citations ("Kart Kanunu, Madde 9") and a natural baseline for chunking.

What gets cleaned, and why (every rule below was found by reading the real files):
1. Amendment notes such as "(Değişik:RG-21/12/2008-27087)" or "(Ek: 13/2/2011-6111/149 md.)".
   They are legal history, not content; they add noise to embeddings. We keep them
   in a separate `amendments` field instead of throwing them away.
2. Footnote markers glued to text: "sağlamaktır.1", "bakanı,1" and "(Ek:...)(3)".
   The footnote texts themselves are not in the converted files, only the numbers.
3. Repealed articles: "Madde 72 — (Mülga: 6/12/2012-6362/145 md.)". Once the note is
   removed nothing is left, so we flag the article as repealed. NOTE: we do NOT drop
   lines just because they contain the word "mülga"; texts also say things like
   "mülga 765 sayılı Türk Ceza Kanunu", which is valid content.
4. Everything after the last article: amendment tables, staff lists ("SAYILI CETVEL"),
   fine tables, annex forms, and stray web-page text. They start either with a line of
   underscores or with an ALL-CAPS title line, which is what we cut at.
5. Section headings ("İKİNCİ BÖLÜM" + its subtitle) sit between articles. We remove them
   from article text but remember them as the `section` of the following articles.
6. Footnote markers glued to article numbers: "Geçici Madde 3271" is Geçici Madde 32 +
   footnote 71. Fixed by checking that article numbers increase one by one.

Sanity checks printed at the end: per-document counts, suspicious cuts (a sentence-like
line dropped between articles), numbering fixes and numbering gaps.
"""

import csv
import json
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INTERIM_DIR = PROJECT_ROOT / "data" / "interim"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
SOURCES_CSV = PROJECT_ROOT / "sources.csv"
OUTPUT_FILE = PROCESSED_DIR / "articles.jsonl"

# --- Patterns ---------------------------------------------------------------

# Article header: optional "Geçici"/"Ek", then "Madde"/"MADDE", a number (optionally
# "/A", "/Ç"...), then a dash. Requiring the dash matters: the amendment tables at the
# end of the files contain bare lines like "Geçici Madde 32" that are NOT articles.
ARTICLE_HEADER = re.compile(
    r"^\s*(?:(?P<kind>GEÇİCİ|Geçici|EK|Ek)\s+)?(?:MADDE|Madde)\s+"
    r"(?P<num>\d+(?:/[A-ZÇĞİÖŞÜ])?)\s*[–—-]\s*"
)

# Amendment notes always look like "(Keyword ...: details)". A footnote number is often
# glued right after them: "(Ek:RG-...)(3)". Both are removed in ONE pattern: if we removed
# the note first, the "(3)" would lose the ")" it is glued to and survive the cleanup.
# A paragraph number like "(1)" is preceded by a space, so it is never matched.
# A few words may come before the keyword: "(Başlığı ile Birlikte Değişik:...)".
AMENDMENT_NOTE = re.compile(
    r"\((?:[A-Za-zÇĞİÖŞÜçğıöşü ]{1,40} )?(?:Değişik|Ek|Mülga|İptal|Yeniden)[^():]*:[^()]*\)"
    r"(?:\(\d{1,2}\))?"
)

# "(…)" marks text removed from the official version; it carries no content.
REMOVED_TEXT_MARK = re.compile(r"\((?:…|\.\.\.)\)")

# A footnote number glued after punctuation that follows a letter: "sağlamaktır.1".
# Real numbers ("5411 sayılı", "1.000 TL") don't have this shape.
# Up to 6 digits, because several markers can sit side by side: "yapılır.1516" = 15 and 16.
GLUED_FOOTNOTE = re.compile(r"(?<=[a-zçğıöşüâîû][.,;:])\d{1,6}(?=\s|$)")

# The same marker separated by a space, alone at the end of a line: "dikkate alınmaz. 22".
TRAILING_FOOTNOTE = re.compile(r"(?<=[a-zçğıöşüâîû]\.)[ \t]+\d{1,4}[ \t]*$", re.M)

# Word writes this message into the text when a cross-reference inside the file is broken.
# Removed-text marks and a footnote may stand before it: "vergisinden, (…)62 (…)Hata: ...".
WORD_ERROR = re.compile(r"(?:\(…\)\d{1,3})?[ \t]*(?:\(…\))?[ \t]*Hata: Başvuru kaynağı bulunamadı")

# Headings have no end punctuation, so there the marker touches the last word directly:
# "Yaptırım hükümleri252627" = footnotes 25, 26 and 27.
HEADING_FOOTNOTE = re.compile(r"(?<=[a-zçğıöşüâîû])\d{1,6}$")

# Used only for checking the result: digits still glued to a word or its punctuation.
LEFTOVER_DIGITS = re.compile(r"[a-zçğıöşüâîû]{2}[.,;:]?\d+(?=\s|$)")

UNDERSCORE_LINE = re.compile(r"^\s*[_\-]{3,}\s*$")


def is_caps_title(line: str) -> bool:
    """True for ALL-CAPS title lines such as 'İKİNCİ BÖLÜM' or '(I) SAYILI CETVEL'."""
    letters = [c for c in line if c.isalpha()]
    if len(letters) < 6:
        return False
    upper_ratio = sum(c.isupper() for c in letters) / len(letters)
    return upper_ratio > 0.9


def is_heading_candidate(line: str) -> bool:
    """
    Article headings ('Amaç', 'Ücretlerin iadesi') have no end punctuation and are rarely
    long. The limit is 200 because some real headings run past 100 characters.
    """
    s = line.strip()
    if ARTICLE_HEADER.match(s):  # a repealed one-line article ("Geçici Madde 23 — (Mülga...)")
        return False
    return 0 < len(s) <= 200 and s[-1] not in ".,;:" and not is_caps_title(s)


# Explicit mapping instead of str.capitalize(): Python lowercases the Turkish "İ" to
# "i" + an invisible combining dot, so "GEÇİCİ".capitalize() != "Geçici".
KIND_LABELS = {"GEÇİCİ": "Geçici", "Geçici": "Geçici", "EK": "Ek", "Ek": "Ek"}


def article_label(match: re.Match, number: str | None = None) -> str:
    kind = KIND_LABELS.get(match.group("kind") or "", "")
    label = f"Madde {number or match.group('num')}"
    return f"{kind} {label}" if kind else label


def fix_glued_footnote_numbers(articles: list[dict]) -> list[str]:
    """
    A footnote marker can be glued to the article number itself: "Geçici Madde 3271" is
    really "Geçici Madde 32" + footnote 71. Text rules can't tell these apart, but the
    numbering can: within one kind of article (normal/geçici/ek) the numbers should
    increase by one. If a number jumps and starts with the expected number, we trust
    the sequence. Every fix is reported so it can be checked by hand.
    """
    fixes = []
    last = {}
    for a in articles:
        kind, _, rest = a["article"].rpartition("Madde ")
        num, slash, suffix = rest.partition("/")
        prev = last.get(kind, 0)
        expected = str(prev + 1)
        if int(num) > prev + 1 and num.startswith(expected) and not slash:
            a["article"] = f"{kind}Madde {expected}"
            fixes.append(f"{kind}Madde {num} -> {a['article']}")
            num = expected
        last[kind] = int(num)
    return fixes


def check_numbering(articles: list[dict]) -> list[str]:
    """Report gaps or backwards steps in article numbering (ignores /A, /B variants)."""
    problems = []
    last = {}
    for a in articles:
        kind, _, rest = a["article"].rpartition("Madde ")
        num = int(rest.split("/")[0])
        prev = last.get(kind)
        if prev is not None and num not in (prev, prev + 1):
            problems.append(f"{a['article']} comes after {kind}Madde {prev}")
        last[kind] = num
    return problems


def clean_text(text: str) -> tuple[str, list[str], int]:
    """Remove amendment notes and footnote markers. Returns (text, notes, n_footnotes)."""
    notes = [re.sub(r"\(\d{1,2}\)$", "", m.group(0)) for m in AMENDMENT_NOTE.finditer(text)]
    n_footnotes = sum(bool(re.search(r"\)\(\d{1,2}\)$", m.group(0)))
                      for m in AMENDMENT_NOTE.finditer(text))
    text = AMENDMENT_NOTE.sub("", text)
    n_footnotes += len(GLUED_FOOTNOTE.findall(text))
    text = GLUED_FOOTNOTE.sub("", text)
    n_footnotes += len(TRAILING_FOOTNOTE.findall(text))
    text = TRAILING_FOOTNOTE.sub("", text)
    text = WORD_ERROR.sub("", text)
    text = REMOVED_TEXT_MARK.sub("", text)

    lines = []
    for line in text.split("\n"):
        line = re.sub(r"[ \t]+", " ", line).strip()
        if line:  # a fully repealed paragraph becomes an empty line: drop it
            lines.append(line)
    return "\n".join(lines), notes, n_footnotes


def parse_document(doc_id: str, meta: dict) -> tuple[list[dict], dict]:
    raw = (INTERIM_DIR / f"{doc_id}.txt").read_text(encoding="utf-8")
    lines = raw.replace("\xa0", " ").split("\n")

    header_idx = [i for i, line in enumerate(lines) if ARTICLE_HEADER.match(line)]

    # Track the current section: an ALL-CAPS "... BÖLÜM"/"... KISIM" line + its subtitle.
    section_at_line = {}
    section = ""
    for i, line in enumerate(lines):
        s = line.strip()
        if is_caps_title(s) and ("BÖLÜM" in s or "KISIM" in s):
            subtitle = next((l.strip() for l in lines[i + 1:i + 3] if l.strip()), "")
            section = f"{s} - {subtitle}" if subtitle else s
        section_at_line[i] = section

    articles = []
    stats = {"articles": 0, "repealed": 0, "no_heading": 0, "footnotes_removed": 0,
             "notes_removed": 0, "suspicious_cuts": []}

    for n, start in enumerate(header_idx):
        end = header_idx[n + 1] if n + 1 < len(header_idx) else len(lines)
        block = lines[start:end]

        # 1) Cut at the first caps title or underscore line (section heading or footer).
        cut = len(block)
        for j, line in enumerate(block[1:], start=1):
            if UNDERSCORE_LINE.match(line) or is_caps_title(line.strip()):
                cut = j
                break
        # 2) If no cut happened and another article follows, its heading is the last
        #    non-empty line of this block: leave it out of this article's body.
        if cut == len(block) and n + 1 < len(header_idx):
            nonempty = [j for j, l in enumerate(block) if l.strip()]
            if len(nonempty) > 1 and is_heading_candidate(block[nonempty[-1]]):
                cut = nonempty[-1]

        # Between articles we expect to drop only titles and headings. A dropped line that
        # ends like a sentence means real article text may have been cut: report it.
        dropped = [l.strip() for l in block[cut:] if l.strip()]
        if n + 1 < len(header_idx):
            sentence_like = [l for l in dropped if l[-1] in ".;:"]
            if sentence_like:
                stats["suspicious_cuts"].append(
                    f"{article_label(ARTICLE_HEADER.match(block[0]))}: dropped {sentence_like[0][:60]!r}")

        # Heading = previous non-empty line, if it looks like a heading.
        prev = next((lines[i] for i in range(start - 1, -1, -1) if lines[i].strip()), "")
        heading = clean_text(prev)[0] if is_heading_candidate(prev) else ""
        heading, n_heading_fn = HEADING_FOOTNOTE.subn("", heading)

        m = ARTICLE_HEADER.match(block[0])
        label = article_label(m)
        body = "\n".join([block[0][m.end():]] + block[1:cut])
        text, notes, n_fn = clean_text(body)
        repealed = text == "" and any("Mülga" in x or "İptal" in x for x in notes)

        articles.append({
            "doc_id": doc_id,
            "doc_title": meta["title"],
            "doc_type": meta["doc_type"],
            "article": label,
            "heading": heading,
            "section": section_at_line[start],
            "text": text,
            "n_words": len(text.split()),
            "amendments": notes,
            "is_repealed": repealed,
        })
        stats["articles"] += 1
        stats["repealed"] += repealed
        stats["no_heading"] += heading == ""
        stats["footnotes_removed"] += n_fn + n_heading_fn
        stats["notes_removed"] += len(notes)

    stats["number_fixes"] = fix_glued_footnote_numbers(articles)
    stats["numbering_problems"] = check_numbering(articles)
    stats["leftover_digits"] = [f"{a['article']}: {m.group(0)!r}" for a in articles
                                for m in LEFTOVER_DIGITS.finditer(a["heading"] + "\n" + a["text"])]
    return articles, stats


def main() -> None:
    with open(SOURCES_CSV, encoding="utf-8-sig") as f:
        sources = {row["doc_id"]: row for row in csv.DictReader(f)}

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    all_articles = []
    print(f"{'doc_id':<18} {'articles':>8} {'repealed':>8} {'no_head':>7} "
          f"{'notes':>6} {'footnt':>6} {'words':>7}")
    for doc_id, meta in sources.items():
        articles, st = parse_document(doc_id, meta)
        words = sum(a["n_words"] for a in articles)
        print(f"{doc_id:<18} {st['articles']:>8} {st['repealed']:>8} {st['no_heading']:>7} "
              f"{st['notes_removed']:>6} {st['footnotes_removed']:>6} {words:>7}")
        for warning in st["suspicious_cuts"]:
            print(f"   check: {warning}")
        for fix in st["number_fixes"]:
            print(f"   fixed number: {fix}")
        for problem in st["numbering_problems"]:
            print(f"   numbering: {problem}")
        for leftover in st["leftover_digits"]:
            print(f"   leftover digits: {leftover}")
        all_articles.extend(articles)

    # Duplicate labels inside one document would break citations later.
    keys = [(a["doc_id"], a["article"]) for a in all_articles]
    dupes = {k for k in keys if keys.count(k) > 1}
    if dupes:
        print(f"\nWARNING duplicate article labels: {sorted(dupes)}")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for a in all_articles:
            f.write(json.dumps(a, ensure_ascii=False) + "\n")
    active = sum(not a["is_repealed"] for a in all_articles)
    print(f"\n{len(all_articles)} articles ({active} in force) -> {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
