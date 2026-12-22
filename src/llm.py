"""
Several language models behind one function: generate(model, system, user, schema) -> dict

- gemini : Google's API. Strong model, but the text leaves the computer.
- qwen   : Qwen3.5 4B through Ollama. Small, but everything stays on this computer.

All get the same prompt and must answer in the same JSON form (a "schema"). That way we can
check the answers with code instead of guessing where the sources are in a free text.

Which Gemini model is reachable right now?  python src/llm.py
"""
import json
import os
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
LLMS = {
    "gemini": {"provider": "gemini", "name": "gemini-3.8-flash", "pause": 7},  # free tier: few requests per minute
    # Same service, other models: for when Google's servers are too busy for the first one (error 503).
    "gemini-3.6": {"provider": "gemini", "name": "gemini-3.6-flash", "pause": 7},
    "gemini-lite": {"provider": "gemini", "name": "gemini-3.5-flash-lite", "pause": 7},
    "qwen": {"provider": "ollama", "name": "qwen3.5:4b", "pause": 0},
}


# Waiting times in seconds when Google's servers are busy. Evaluation has time, a demo user doesn't.
PATIENT = (20, 40, 60, 80)
QUICK = (2, 5)


class LLMError(RuntimeError):
    """The model can't be reached or refused the request."""


def api_key() -> str:
    """Read the key from the .env file. It is never written in the code: the code is public on GitHub."""
    key = os.environ.get("GEMINI_API_KEY", "")
    env = ROOT / ".env"
    if not key and env.exists():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "GEMINI_API_KEY":
                key = value.strip().strip("\"'")
    if not key:
        raise LLMError("No API key. Put this line in the .env file in the project folder: GEMINI_API_KEY=your_key")
    return key


def call_gemini(name: str, system: str, user: str, schema: dict, waits: tuple = PATIENT) -> tuple[str, dict]:
    # No temperature here: Google marks it as deprecated for Gemini 3.8.
    body = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user}]}],
        "generationConfig": {
            "responseFormat": {"text": {"mimeType": "APPLICATION_JSON", "schema": schema}},
            "thinkingConfig": {"thinkingLevel": "low"},
        },
    }
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{name}:generateContent"
    for wait in (*waits, None):
        try:
            r = requests.post(url, headers={"x-goog-api-key": api_key()}, json=body, timeout=120)
        except requests.RequestException as e:
            raise LLMError(f"Gemini can't be reached: {type(e).__name__}")
        if r.status_code not in (429, 500, 503) or wait is None:
            break
        # too many requests, or the server is busy: wait and try again
        print(f"  Gemini answered {r.status_code}, waiting {wait} s...")
        time.sleep(wait)
    if r.status_code != 200:
        raise LLMError(f"Gemini error {r.status_code}: {r.text[:800]}")
    data = r.json()
    parts = (data.get("candidates") or [{}])[0].get("content", {}).get("parts", [])
    usage = data.get("usageMetadata", {})
    return "".join(p.get("text", "") for p in parts if not p.get("thought")), {
        "tokens_in": usage.get("promptTokenCount"),
        "tokens_out": (usage.get("candidatesTokenCount") or 0) + (usage.get("thoughtsTokenCount") or 0)}


def call_ollama(name: str, system: str, user: str, schema: dict, waits: tuple = ()) -> tuple[str, dict]:
    body = {
        "model": name, "stream": False, "think": False, "format": schema,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        # Temperature 0 + fixed seed: the same question gives the same answer, so we can compare runs.
        # num_predict stops a model that got stuck repeating itself.
        "options": {"temperature": 0, "seed": 42, "num_ctx": 8192, "num_predict": 1500},
    }
    try:
        r = requests.post("http://localhost:11434/api/chat", json=body, timeout=600)
    except requests.ConnectionError:
        raise LLMError("Ollama isn't running. Open Ollama from the Start menu and try again.")
    if r.status_code != 200:
        raise LLMError(f"Ollama error {r.status_code}: {r.text[:500]}\nIs the model there? Run: ollama pull {name}")
    data = r.json()
    return data["message"]["content"], {"tokens_in": data.get("prompt_eval_count"), "tokens_out": data.get("eval_count")}


def generate(model: str, system: str, user: str, schema: dict, waits: tuple = PATIENT) -> tuple[dict | None, dict]:
    """Returns (parsed answer, info). The answer is None if the model didn't produce valid JSON."""
    cfg = LLMS[model]
    start = time.perf_counter()
    call = call_gemini if cfg["provider"] == "gemini" else call_ollama
    text, info = call(cfg["name"], system, user, schema, waits)
    info["seconds"] = round(time.perf_counter() - start, 2)
    try:
        answer = json.loads(text[text.index("{"):text.rindex("}") + 1])
        if not isinstance(answer, dict) or any(k not in answer for k in schema["required"]):
            raise ValueError
        return answer, info
    except ValueError:
        info["raw"] = text[:2000]
        return None, info


def ping() -> None:
    """Send one short request to every Gemini model and show which ones answer."""
    for key, cfg in LLMS.items():
        if cfg["provider"] != "gemini":
            continue
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{cfg['name']}:generateContent"
        start = time.perf_counter()
        try:
            r = requests.post(url, headers={"x-goog-api-key": api_key()}, timeout=60,
                              json={"contents": [{"role": "user", "parts": [{"text": "Merhaba"}]}]})
            result = "OK" if r.status_code == 200 else f"error {r.status_code}: {r.text[:150]!r}"
        except requests.RequestException as e:
            result = type(e).__name__
        print(f"--model {key:<12} {cfg['name']:<24} {time.perf_counter() - start:5.1f} s  {result}")


if __name__ == "__main__":
    ping()
