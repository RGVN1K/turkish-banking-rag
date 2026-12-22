"""
List articles that may be missing from the gold set's labels.

Run from the project folder:  python eval/pool_candidates.py

Why: whoever labels a question can only label articles they thought of. If a method later
finds a correct article that nobody labeled, it is punished for being right. The usual remedy
is "pooling": collect the top results of several different search methods, then a person reads
every article in the pool that has no label yet and decides.

Methods pooled here: the three bge-m3 indexes and a plain word-matching search (TF-IDF). The
word search matters: with only bge-m3 in the pool, we would only ever find what bge-m3 finds,
and the labels would favour it.

Output: eval/pool.csv, one row per question and unlabeled article, with the rank each method
gave it. This file proposes; it never changes a label.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from sklearn.feature_extraction.text import TfidfVectorizer

from models import load_model
from search import Index

INDEXES = ["article-header__bge-m3", "article-noheader__bge-m3", "fixed-noheader__bge-m3"]
TOP = 10  # articles taken per method


def stem(text: str) -> str:
    """Crude Turkish stemming: lowercase and keep the first 6 letters of each word."""
    text = text.replace("İ", "i").replace("I", "ı").lower()
    return " ".join(w[:6] for w in re.findall(r"\w+", text))


def main() -> None:
    with open(ROOT / "data" / "processed" / "articles.jsonl", encoding="utf-8") as f:
        articles = [a for a in map(json.loads, f) if not a["is_repealed"]]
    keys = [f"{a['doc_id']}|{a['article']}" for a in articles]
    headings = {k: a["heading"] for k, a in zip(keys, articles)}
    with open(ROOT / "eval" / "gold_set.csv", encoding="utf-8") as f:
        gold = list(csv.DictReader(f))

    vectorizer = TfidfVectorizer(sublinear_tf=True)
    matrix = vectorizer.fit_transform([stem(a["heading"] + " " + a["text"]) for a in articles])
    model = load_model("bge-m3")
    indexes = {name: Index(name, model) for name in INDEXES}

    rows, full, missed = [], 0, []
    for g in gold:
        labels = dict(l.split("=") for l in g["labels"].split(";") if l)
        ranks = {}  # article -> {method: best rank}
        for name, index in indexes.items():
            seen = []
            for _, chunk in index.search(g["question"], k=60):
                seen += [k for a in chunk["articles"] if (k := f"{chunk['doc_id']}|{a}") not in seen]
                if len(seen) >= TOP:
                    break
            for r, k in enumerate(seen[:TOP], 1):
                ranks.setdefault(k, {})[name.split("__")[0]] = r
        scores = (matrix @ vectorizer.transform([stem(g["question"])]).T).toarray().ravel()
        for r, i in enumerate(scores.argsort()[::-1][:TOP], 1):
            if scores[i] > 0:
                ranks.setdefault(keys[i], {})["words"] = r

        if g["answerable"] == "full":
            full += 1
            if not any(labels.get(k) == "2" for k in ranks):
                missed.append(g["gid"])
        for k, by in sorted(ranks.items(), key=lambda x: (-len(x[1]), min(x[1].values()))):
            if k not in labels:
                rows.append({"gid": g["gid"], "question": g["question"], "article": k, "heading": headings[k],
                             "found_by": len(by), "best_rank": min(by.values()),
                             "ranks": " ".join(f"{m}:{r}" for m, r in by.items())})

    out = ROOT / "eval" / "pool.csv"
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(gold)} questions, {len(rows)} unlabeled question-article pairs -> {out}")
    print(f"questions whose labeled answer no method found: {len(missed)}/{full} {missed}")


if __name__ == "__main__":
    main()
