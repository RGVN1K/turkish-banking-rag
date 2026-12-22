"""
The search pipeline chosen in stages 4 and 5, in one place:

question -> bge-m3 + BM25 (20 candidates) -> reranker -> the best 5 articles

The evaluation and the demo both use this class, so what we measure is what the user gets.
"""
import json
from pathlib import Path

import numpy as np

from embed_chunks import chunk_to_text
from models import MODELS, load_model, load_reranker
from retrieval import BM25, dense_rank, interleave

ROOT = Path(__file__).resolve().parent.parent
INDEX = "article-header__bge-m3"
N_CANDIDATES = 20
N_ARTICLES = 5
MAX_TOKENS = 3000  # upper limit for all passages together, so a small local model can hold them


def pick_passages(ranked_chunks: list[dict]) -> list[dict]:
    """
    Walk down the ranking and collect chunks until we have 5 different articles.
    Chunks of the same article become one passage, in their original order, because a source
    should be one article, not "part 2 of article 9".
    """
    groups, used = {}, 0
    for c in ranked_chunks:
        key = f"{c['doc_id']}|{c['articles'][0]}"
        if key not in groups and len(groups) == N_ARTICLES or used + c["n_tokens"] > MAX_TOKENS:
            break
        groups.setdefault(key, []).append(c)
        used += c["n_tokens"]
    passages = []
    for n, (key, chunks) in enumerate(groups.items(), start=1):
        chunks.sort(key=lambda c: int(c["part"].split("/")[0]))
        passages.append({"n": n, "article": key, "title": chunks[0]["header"],
                         "text": "\n".join(c["text"] for c in chunks)})
    return passages


class Retriever:
    def __init__(self):
        with open(ROOT / "data" / "processed" / "chunks_article.jsonl", encoding="utf-8") as f:
            self.chunks = [json.loads(line) for line in f]
        folder = ROOT / "data" / "indexes"
        ids = json.loads((folder / f"{INDEX}.ids.json").read_text(encoding="utf-8"))
        if ids != [c["chunk_id"] for c in self.chunks]:
            raise SystemExit("The index doesn't match the chunks. Run: python src/embed_chunks.py --all")
        self.vectors = np.load(folder / f"{INDEX}.npy")
        self.texts = [chunk_to_text(c, True, "") for c in self.chunks]
        self.bm25 = BM25(self.texts)
        self.embedder = load_model("bge-m3")
        self.reranker = load_reranker()

    def search(self, question: str) -> list[dict]:
        q = self.embedder.encode(MODELS["bge-m3"]["query_prefix"] + question,
                                 normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)
        ids = interleave(dense_rank(self.vectors, q), self.bm25.rank(question), N_CANDIDATES)
        scores = self.reranker.predict([(question, self.texts[i]) for i in ids], batch_size=16,
                                       show_progress_bar=False)
        order = sorted(range(len(ids)), key=lambda j: -scores[j])
        return pick_passages([self.chunks[ids[j]] for j in order])
