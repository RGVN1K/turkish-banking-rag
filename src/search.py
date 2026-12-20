"""
Step 2c: search an index - a quick check that retrieval works, NOT an evaluation.

Usage (from the project folder):
    python src/search.py                                   # run the 5 smoke-test questions
    python src/search.py "Kredi kartı aidatı alınabilir mi?"
    python src/search.py --index fixed-noheader__bge-m3 --k 3 "..."

How search works:
1. The question is turned into a vector with the same model that built the index
   (vectors from different models live in different spaces and can't be compared).
2. Its similarity to every chunk vector is one dot product (all vectors are normalised).
3. The k highest scores are the results.

Why the smoke test is not an evaluation:
Five hand-picked questions show that nothing is broken (wrong model, broken file, a
mismatch between vectors and chunk ids). They say nothing about how good the system is.
That needs the gold question set of stage 3 and the metrics of stage 4.
"""

import argparse
import json
from pathlib import Path

import numpy as np

from models import MODELS, load_model

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHUNKS_DIR = PROJECT_ROOT / "data" / "processed"
INDEX_DIR = PROJECT_ROOT / "data" / "indexes"

# (question, expected doc_id, expected article)
SMOKE_TESTS = [
    ("Bankalar yıllık üyelik ücreti olmayan bir kredi kartı sunmak zorunda mı?", "ucret_teblig", "Madde 11"),
    ("Kredi kartı limiti belirlenirken nelere bakılır?", "kart_kanunu", "Madde 9"),
    ("Kişisel veriler hangi durumlarda açık rıza olmadan işlenebilir?", "kvkk", "Madde 5"),
    ("Banka çalışanları müşteri sırlarını açıklayabilir mi?", "bankacilik_kanunu", "Madde 73"),
    ("Kredimi vadesinden önce kapatırsam faiz indirimi yapılır mı?", "tuketici_kanunu", "Madde 37"),
]


class Index:
    def __init__(self, name: str, model=None):
        meta = json.loads((INDEX_DIR / f"{name}.meta.json").read_text(encoding="utf-8"))
        self.vectors = np.load(INDEX_DIR / f"{name}.npy")
        ids = json.loads((INDEX_DIR / f"{name}.ids.json").read_text(encoding="utf-8"))
        with open(CHUNKS_DIR / f"chunks_{meta['chunks']}.jsonl", encoding="utf-8") as f:
            by_id = {c["chunk_id"]: c for c in map(json.loads, f)}
        # If the chunks were rebuilt after the index, the rows no longer match: stop loudly.
        missing = [i for i in ids if i not in by_id]
        if missing or len(ids) != len(self.vectors):
            raise SystemExit(f"Index {name} doesn't match the current chunks file. Rebuild it with embed_chunks.py.")
        self.chunks = [by_id[i] for i in ids]
        self.model_name = meta["model"]
        self.model = model or load_model(self.model_name)

    def search(self, query: str, k: int = 5) -> list[tuple[float, dict]]:
        q = self.model.encode(MODELS[self.model_name]["query_prefix"] + query,
                              normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)
        scores = self.vectors @ q
        top = np.argsort(-scores)[:k]
        return [(float(scores[i]), self.chunks[i]) for i in top]


def show(results: list[tuple[float, dict]]) -> None:
    for rank, (score, c) in enumerate(results, start=1):
        label = c["header"] or f"{c['doc_id']}, {', '.join(c['articles'])}"
        snippet = c["text"][:110].replace("\n", " ")
        print(f"  {rank}. {score:.3f}  {label} [{c['part']}]\n        {snippet}...")


def main() -> None:
    parser = argparse.ArgumentParser(description="Search an index.")
    parser.add_argument("query", nargs="?", help="a question; leave out to run the smoke tests")
    parser.add_argument("--index", default="article-header__bge-m3")
    parser.add_argument("--k", type=int, default=5)
    args = parser.parse_args()

    index = Index(args.index)
    if args.query:
        show(index.search(args.query, args.k))
        return

    found = 0
    for question, doc_id, article in SMOKE_TESTS:
        results = index.search(question, args.k)
        ranks = [r for r, (_, c) in enumerate(results, start=1)
                 if c["doc_id"] == doc_id and article in c["articles"]]
        found += bool(ranks)
        status = f"found at rank {ranks[0]}" if ranks else f"NOT in top {args.k}"
        print(f"\nQ: {question}\n   expected {doc_id} {article}: {status}")
        show(results)
    print(f"\n{found}/{len(SMOKE_TESTS)} expected articles in the top {args.k} ({args.index})")


if __name__ == "__main__":
    main()
