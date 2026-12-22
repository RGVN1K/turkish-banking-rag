"""
Stage 6b: let a language model answer every question from the saved articles.

Run from the project folder:
    python eval/run_answers.py --model gemini
    python eval/run_answers.py --model qwen

Finished answers are saved one by one. If the run stops (quota, power, Ctrl+C), start the same
command again: it continues where it stopped. If the prompt, the model or the articles of a
question change, that question is asked again.

Output: eval/results/<split>_answers_<model>.jsonl
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from answer import SYSTEM, answer, build_schema, build_user_prompt
from llm import LLMS, LLMError


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=list(LLMS), required=True)
    parser.add_argument("--split", choices=["dev", "test"], default="dev")
    args = parser.parse_args()
    folder = ROOT / "eval" / "results"
    contexts_file = folder / f"{args.split}_contexts.jsonl"
    if not contexts_file.exists():
        raise SystemExit("Run this first: python eval/build_contexts.py")
    contexts = [json.loads(line) for line in contexts_file.read_text(encoding="utf-8").splitlines()]
    out = folder / f"{args.split}_answers_{args.model}.jsonl"
    done = {}
    if out.exists():
        done = {r["gid"]: r for r in map(json.loads, out.read_text(encoding="utf-8").splitlines())}

    name, pause = LLMS[args.model]["name"], LLMS[args.model]["pause"]
    print(f"{len(contexts)} questions, model {name}")
    for n, c in enumerate(contexts, start=1):
        prompt = build_user_prompt(c["question"], c["passages"])
        key = hashlib.sha256((name + SYSTEM + json.dumps(build_schema(c["passages"])) + prompt).encode()).hexdigest()[:12]
        if done.get(c["gid"], {}).get("key") == key and done[c["gid"]]["answer"]:
            continue
        try:
            result, info = answer(args.model, c["question"], c["passages"])
        except LLMError as e:
            raise SystemExit(str(e))  # finished answers are saved; start the same command again
        done[c["gid"]] = {"gid": c["gid"], "key": key, "model": name, "answer": result, **info}
        # Write the whole file after every answer, in question order.
        rows = [done[x["gid"]] for x in contexts if x["gid"] in done]
        out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        status = result["durum"] if result else "INVALID JSON"
        print(f"{n:>3}/{len(contexts)}  {c['gid']}  {info['seconds']:>5.1f} s  {status:<6} {c['question'][:70]}")
        time.sleep(pause)
    print(f"Done -> {out}")


if __name__ == "__main__":
    main()
