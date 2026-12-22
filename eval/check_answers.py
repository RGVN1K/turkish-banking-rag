"""
Stage 6c: check the answers with code. No second language model involved.

Run from the project folder:  python eval/check_answers.py

What is checked, per model:
- valid        : did the model return the JSON form we asked for?
- answered     : answer is in the given articles -> did the model answer (tam or kismi)?
- admits       : our documents have no answer -> did it say "yok"?
- quotes       : share of the copied sentences that really are in the cited article
- sources      : every [K..] in the answer points to one of the given articles
- right source : it cites at least one article we labeled as the answer
- numbers      : answers whose every number appears in the given articles (or in the question)

The checks themselves are in src/verify.py, because the demo uses them too.

What this can NOT see: a sentence with a true quote and a wrong conclusion. For that a person
has to read the answers, so everything is also written to a readable file:
eval/results/<split>_answers.md
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from llm import LLMS
from verify import check


def share(values: list) -> str:
    return f"{sum(values)}/{len(values)}" if values else "-"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", choices=["dev", "test"], default="dev")
    args = parser.parse_args()
    folder = ROOT / "eval" / "results"

    def read(path):
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]

    contexts = read(folder / f"{args.split}_contexts.jsonl")
    answers = {m: {r["gid"]: r for r in read(p)} for m in LLMS
               if (p := folder / f"{args.split}_answers_{m}.jsonl").exists()}
    if not answers:
        raise SystemExit("No answers yet. Run: python eval/run_answers.py --model gemini")

    table, checks = {}, {}
    for m, rows in answers.items():
        got = [(c, rows[c["gid"]]) for c in contexts if c["gid"] in rows]
        ok = [(c, r["answer"], check(c, r["answer"])) for c, r in got if r["answer"]]
        checks[m] = {c["gid"]: k for c, _, k in ok}
        findable = [(c, a, k) for c, a, k in ok if c["answerable"] == "full" and c["answer_in_context"]]
        replied = [(c, a, k) for c, a, k in ok if a["durum"] != "yok"]
        n_quotes = sum(k["n_quotes"] for _, _, k in ok)
        seconds = sorted(r["seconds"] for _, r in got)
        table[m] = {
            "questions": len(got),
            "valid": share([bool(r["answer"]) for _, r in got]),
            "answered": share([a["durum"] != "yok" for _, a, _ in findable]),
            "admits": share([a["durum"] == "yok" for c, a, _ in ok if c["answerable"] == "none"]),
            "quotes": f"{n_quotes - sum(len(k['bad_quotes']) for _, _, k in ok)}/{n_quotes}",
            "sources": share([bool(k["cited"]) and not k["bad_sources"] for _, _, k in replied]),
            "right source": share([k["right_source"] for _, a, k in findable if a["durum"] != "yok"]),
            "numbers": share([not k["unknown_numbers"] for _, _, k in replied]),
            "median seconds": seconds[len(seconds) // 2],
        }
    print(f"{'':<16}" + "".join(f"{m:>12}" for m in table))
    for row in next(iter(table.values())):
        print(f"{row:<16}" + "".join(f"{str(table[m][row]):>12}" for m in table))

    lines = [f"# Answers on {args.split} questions", ""]
    for c in contexts:
        lines += [f"## {c['gid']} - {c['question']}", "",
                  f"Expected: **{c['answerable']}**, answer among the passages: {c['answer_in_context']}", ""]
        lines += [f"K{p['n']}. {p['title']}" for p in c["passages"]] + [""]
        for m, rows in answers.items():
            if c["gid"] not in rows:
                continue
            a = rows[c["gid"]]["answer"]
            if not a:
                lines += [f"**{m}**: invalid JSON", ""]
                continue
            k = checks[m][c["gid"]]
            lines += [f"**{m}** ({a['durum']}): {a['cevap']}", ""]
            lines += [f"- [{q['kaynak']}] \"{q['alinti']}\"" for q in a["kanitlar"]]
            warnings = [f"quote not in the article: \"{q}\"" for q in k["bad_quotes"]]
            warnings += [f"number not in the articles: {x}" for x in k["unknown_numbers"]]
            warnings += [f"source doesn't exist: [K{x}]" for x in k["bad_sources"]]
            lines += [f"- WARNING, {w}" for w in warnings] + [""]
    out = folder / f"{args.split}_answers.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nRead the answers here: {out}")


if __name__ == "__main__":
    main()
