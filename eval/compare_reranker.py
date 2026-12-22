"""
Stage 5: does a reranker put the right article higher?

Run from the project folder:
    python eval/compare_reranker.py                 # dev questions
    python eval/compare_reranker.py --split test    # ONLY at the very end, once

Two steps instead of one:
1. Collect candidates fast: the best chunks of bge-m3 and of BM25.
2. A reranker (cross-encoder) reads the question and a candidate TOGETHER and scores the pair.
   The search model turns each text into a vector without seeing the other one, so it can miss
   details. A cross-encoder can compare word by word, but needs one model run per pair: fine for
   20 candidates, far too slow for a whole collection.

The reranker only reorders. An answer that is not among the candidates is lost, so we also
report how often an answer is in the candidate list: that is the ceiling for hit@5.

Output in eval/results/: <split>_reranker_summary.csv, <split>_reranker_per_question.csv
"""
import argparse
import csv
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from compare_retrieval import METRICS, articles_of, evaluate, interval, load_chunks, load_questions, load_vectors
from embed_chunks import chunk_to_text
from models import MODELS, load_model
from retrieval import BM25, dense_rank, interleave

RERANKER = "BAAI/bge-reranker-v2-m3"


def load_reranker():
    import torch
    from sentence_transformers import CrossEncoder
    cuda = torch.cuda.is_available()
    model = CrossEncoder(RERANKER, device="cuda" if cuda else "cpu", max_length=1024)
    if cuda:
        model.model.half()
    return model


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", choices=["dev", "test"], default="dev")
    args = parser.parse_args()
    questions = load_questions(args.split)

    # The setup chosen in stage 4: article chunks with header.
    chunks = load_chunks("article")
    texts = [chunk_to_text(c, True, "") for c in chunks]
    vectors = load_vectors(chunks, "article-header__bge-m3")
    if vectors is None:
        raise SystemExit("No index. Run: python src/embed_chunks.py --all")
    bm25 = BM25(texts)
    embedder = load_model("bge-m3")
    queries = [embedder.encode(MODELS["bge-m3"]["query_prefix"] + q["question"], normalize_embeddings=True,
                               convert_to_numpy=True).astype(np.float32) for q in questions]
    dense = [dense_rank(vectors, q) for q in queries]
    words = [bm25.rank(q["question"]) for q in questions]

    # Candidate lists for each setup, before reranking.
    setups = {
        "bge-m3 top 20": [d[:20] for d in dense],
        "bge-m3 top 50": [d[:50] for d in dense],
        "bge-m3 + bm25, 20": [interleave(d, w, 20) for d, w in zip(dense, words)],
        "bge-m3 + bm25, 50": [interleave(d, w, 50) for d, w in zip(dense, words)],
    }

    # Score every needed question-chunk pair once; all setups reuse the scores.
    reranker = load_reranker()
    reranker.predict([("ısınma", "ısınma")])  # the first call is slow, keep it out of the timing
    scores, seconds, n_pairs = [], 0.0, 0
    for n, q in enumerate(questions):
        ids = sorted({i for lists in setups.values() for i in lists[n]})
        start = time.perf_counter()
        s = reranker.predict([(q["question"], texts[i]) for i in ids], batch_size=16, show_progress_bar=False)
        seconds += time.perf_counter() - start
        n_pairs += len(ids)
        scores.append(dict(zip(ids, map(float, s))))
    per_pair = seconds / n_pairs * 1000
    print(f"reranker: {per_pair:.1f} ms per pair, about {per_pair * 20:.0f} ms for 20 candidates")

    methods = {"no reranker": (dense, None)}
    for name, lists in setups.items():
        methods[f"rerank {name}"] = (
            [sorted(ids, key=lambda i: -scores[n][i]) for n, ids in enumerate(lists)], lists)

    summary, details, ndcgs = [], [], {}
    for method, (rankings, candidates) in methods.items():
        per_q = []
        for n, (q, ranking) in enumerate(zip(questions, rankings)):
            s, ranked = evaluate(ranking, chunks, True, q["labels"])
            pool = {a for i in (candidates[n] if candidates else ranking) for a in articles_of(chunks[i])}
            s["in_candidates"] = float(any(q["labels"].get(a) == 2 for a in pool))
            per_q.append(s)
            top = scores[n].get(ranking[0])
            details.append({"gid": q["gid"], "source": q["source"], "question": q["question"], "method": method,
                            "first_answer_rank": next((r for r, a in enumerate(ranked, 1) if q["labels"].get(a) == 2), ""),
                            **{m: round(s[m], 3) for m in METRICS},
                            "top_score": round(top, 4), "top5": "; ".join(ranked[:5])})
        ndcgs[method] = np.array([s["ndcg@10"] for s in per_q])
        gain = ndcgs[method] - ndcgs["no reranker"]
        low, high = interval(gain)
        everyday = [s["hit@5"] for s, q in zip(per_q, questions) if not q["source"].startswith("faq")]
        summary.append({"method": method, **{m: round(float(np.mean([s[m] for s in per_q])), 3) for m in METRICS},
                        "in_candidates": round(float(np.mean([s["in_candidates"] for s in per_q])), 3),
                        "everyday_hits": f"{int(sum(everyday))}/{len(everyday)}",
                        "ndcg_gain": round(float(gain.mean()), 3),
                        "gain_low": round(float(low), 3), "gain_high": round(float(high), 3)})

    out = ROOT / "eval" / "results"
    out.mkdir(exist_ok=True)
    for name, rows in [("summary", summary), ("per_question", details)]:
        with open(out / f"{args.split}_reranker_{name}.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)

    print(f"\n{len(questions)} {args.split} questions\n")
    print(f"{'method':<26}" + "".join(f"{m:>12}" for m in METRICS) + f"{'in cand.':>10}{'everyday':>10}   ndcg gain [95%]")
    for r in summary:
        print(f"{r['method']:<26}" + "".join(f"{r[m]:>12.3f}" for m in METRICS)
              + f"{r['in_candidates']:>10.3f}{r['everyday_hits']:>10}"
              + f"   {r['ndcg_gain']:+.3f} [{r['gain_low']:+.3f}, {r['gain_high']:+.3f}]")
    print(f"\nDetails -> {out}")


if __name__ == "__main__":
    main()
