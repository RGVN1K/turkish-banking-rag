"""
Stage 6a: run the search once for every question and save the articles it found.

Run from the project folder:  python eval/build_contexts.py            (dev questions)

Why a separate step?
- Both language models then get exactly the same articles, so a difference between their
  answers comes from the model and not from the search.
- The search models leave the graphics card before the local language model needs it: together
  they would not fit into 6 GB.

Output: eval/results/<split>_contexts.jsonl
"""
import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from retriever import Retriever


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", choices=["dev", "test"], default="dev")
    args = parser.parse_args()
    # All questions this time, also those our documents can't answer: does the model admit it?
    with open(ROOT / "eval" / "gold_set.csv", encoding="utf-8") as f:
        questions = [r for r in csv.DictReader(f) if r["split"] == args.split]

    retriever = Retriever()
    out = ROOT / "eval" / "results" / f"{args.split}_contexts.jsonl"
    found = full = 0
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for q in questions:
            passages = retriever.search(q["question"])
            labels = dict(x.rsplit("=", 1) for x in q["labels"].split(";") if x)
            has_answer = any(labels.get(p["article"]) == "2" for p in passages)
            if q["answerable"] == "full":
                full += 1
                found += has_answer
            f.write(json.dumps({"gid": q["gid"], "question": q["question"], "source": q["source"],
                                "answerable": q["answerable"], "labels": labels,
                                "answer_in_context": has_answer, "passages": passages}, ensure_ascii=False) + "\n")
    print(f"{len(questions)} {args.split} questions -> {out}")
    print(f"an answering article is among the passages for {found}/{full} fully answerable questions")


if __name__ == "__main__":
    main()
