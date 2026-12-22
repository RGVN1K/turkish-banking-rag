"""
Stage 4: compare word search, meaning search and their combination on the gold questions.

Run from the project folder:
    python eval/compare_retrieval.py                 # dev questions: use this while choosing
    python eval/compare_retrieval.py --split test    # ONLY at the very end, once

Only questions with a full answer in our documents are scored: for the others there is no
"right article" to find. They come back in stage 6 (does the system admit it doesn't know?).

How chunks become articles: labels point to articles, search returns chunks. We walk down the
chunk ranking and list each article the first time it appears.

A fairness problem and its fix: a fixed window is about twice as long as a typical article chunk
and often covers several articles. "Top 5" therefore hands the fixed method more text and more
articles. hit@2000tok removes that advantage: every method may fill 2,000 tokens of text
(roughly what we will give the language model) and we ask whether an answering article is in it.

Output in eval/results/: <split>_summary.csv, <split>_per_question.csv
"""
import argparse
import csv
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from embed_chunks import chunk_to_text
from metrics import score_all
from models import MODELS, load_model
from retrieval import BM25, dense_rank, rrf

VARIANTS = [("article", True), ("article", False), ("fixed", False)]  # (chunks, with header?)
METRICS = ["hit@5", "recall@5", "mrr@10", "ndcg@10", "hit@2000tok"]
BUDGET = 2000
SEED = 42


def load_questions(split: str) -> list[dict]:
    with open(ROOT / "eval" / "gold_set.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["split"] == split and r["answerable"] == "full"]
    for r in rows:
        r["labels"] = {k: int(g) for k, g in (x.rsplit("=", 1) for x in r["labels"].split(";"))}
    return rows


def load_chunks(name: str) -> list[dict]:
    with open(ROOT / "data" / "processed" / f"chunks_{name}.jsonl", encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def load_vectors(chunks: list[dict], index: str) -> np.ndarray | None:
    folder = ROOT / "data" / "indexes"
    if not (folder / f"{index}.npy").exists():
        return None
    ids = json.loads((folder / f"{index}.ids.json").read_text(encoding="utf-8"))
    if ids != [c["chunk_id"] for c in chunks]:
        raise SystemExit(f"{index} doesn't match the chunks file. Run embed_chunks.py --all again.")
    return np.load(folder / f"{index}.npy")


def articles_of(chunk: dict) -> list[str]:
    return [f"{chunk['doc_id']}|{a}" for a in chunk["articles"]]


def evaluate(ranking: list[int], chunks: list[dict], header: bool, labels: dict) -> tuple[dict, list[str]]:
    ranked = list(dict.fromkeys(a for i in ranking for a in articles_of(chunks[i])))
    scores = score_all(ranked, labels)
    used, in_budget = 0, set()
    for i in ranking:
        used += chunks[i]["n_tokens"]
        if used > BUDGET:
            break
        in_budget.update(articles_of(chunks[i]))
    scores["hit@2000tok"] = float(any(labels.get(a) == 2 for a in in_budget))
    return scores, ranked


def interval(values: list[float]) -> tuple[float, float]:
    """95% bootstrap interval: how much would the average move with other questions like these?"""
    v = np.array(values)
    rng = np.random.default_rng(SEED)
    means = v[rng.integers(0, len(v), (10_000, len(v)))].mean(axis=1)
    return tuple(np.percentile(means, [2.5, 97.5]))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", choices=["dev", "test"], default="dev")
    args = parser.parse_args()
    questions = load_questions(args.split)
    texts = [q["question"] for q in questions]

    # results[(method, chunks)] = one ranking of chunk numbers per question
    data, results = {}, {}
    for name, header in VARIANTS:
        chunks = load_chunks(name)
        data[f"{name}{'+header' if header else ''}"] = (
            chunks, header, [chunk_to_text(c, header, "") for c in chunks])

    bm25 = {}
    for variant, (_, _, chunk_texts) in data.items():
        for label, prefix in [("bm25 words", None), ("bm25 5-letter", 5)]:
            engine = BM25(chunk_texts, prefix)
            start = time.perf_counter()
            results[label, variant] = [engine.rank(t) for t in texts]
            ms = (time.perf_counter() - start) / len(texts) * 1000
        bm25[variant] = results["bm25 5-letter", variant]
    print(f"bm25: about {ms:.1f} ms per question")

    for model_name in MODELS:
        vectors = {v: load_vectors(chunks, f"{v.split('+')[0]}-{'header' if h else 'noheader'}__{model_name}")
                   for v, (chunks, h, _) in data.items()}
        vectors = {v: x for v, x in vectors.items() if x is not None}
        if not vectors:
            print(f"{model_name}: no index, skipped. Build it: python src/embed_chunks.py --model {model_name} --all")
            continue
        model = load_model(model_name)
        prefix = MODELS[model_name]["query_prefix"]
        model.encode(prefix + "ısınma", normalize_embeddings=True)  # the first call is slow, keep it out of the timing
        start = time.perf_counter()
        queries = [model.encode(prefix + t, normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)
                   for t in texts]
        ms = (time.perf_counter() - start) / len(texts) * 1000
        print(f"{model_name}: about {ms:.1f} ms per question")
        for v, x in vectors.items():
            dense = [dense_rank(x, q) for q in queries]
            results[f"dense {model_name}", v] = dense
            results[f"hybrid {model_name}", v] = [rrf([b, d]) for b, d in zip(bm25[v], dense)]
        del model

    summary, details = [], []
    for (method, variant), rankings in results.items():
        chunks, header, _ = data[variant]
        per_q = []
        for q, ranking in zip(questions, rankings):
            s, ranked = evaluate(ranking, chunks, header, q["labels"])
            per_q.append(s)
            first = next((r for r, a in enumerate(ranked, 1) if q["labels"].get(a) == 2), "")
            details.append({"gid": q["gid"], "source": q["source"], "question": q["question"], "method": method,
                            "chunks": variant, "first_answer_rank": first,
                            **{m: round(s[m], 3) for m in METRICS}, "top5": "; ".join(ranked[:5])})
        low, high = interval([s["ndcg@10"] for s in per_q])
        summary.append({"method": method, "chunks": variant,
                        **{m: round(float(np.mean([s[m] for s in per_q])), 3) for m in METRICS},
                        "ndcg_low": round(float(low), 3), "ndcg_high": round(float(high), 3)})
    summary.sort(key=lambda r: -r["ndcg@10"])

    out = ROOT / "eval" / "results"
    out.mkdir(exist_ok=True)
    for name, rows in [("summary", summary), ("per_question", details)]:
        with open(out / f"{args.split}_{name}.csv", "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)

    print(f"\n{len(questions)} {args.split} questions, sorted by ndcg@10 [95% interval]\n")
    print(f"{'method':<17}{'chunks':<16}" + "".join(f"{m:>12}" for m in METRICS) + "   ndcg interval")
    for r in summary:
        print(f"{r['method']:<17}{r['chunks']:<16}" + "".join(f"{r[m]:>12.3f}" for m in METRICS)
              + f"   {r['ndcg_low']:.2f}-{r['ndcg_high']:.2f}")
    print(f"\nDetails -> {out}")


if __name__ == "__main__":
    main()
