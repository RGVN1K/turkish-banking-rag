"""
Step 2b: turn every chunk into a vector (embedding) and save the result as an index.

Usage (from the project folder):
    python src/embed_chunks.py                                  # article chunks + header, bge-m3
    python src/embed_chunks.py --chunks article --no-header     # same chunks without header
    python src/embed_chunks.py --chunks fixed                   # fixed windows (have no header)
    python src/embed_chunks.py --model e5-large                 # another model (stage 4)

Output, in data/indexes/ (ignored by git, rebuilt from code):
    <index>.npy        one row per chunk, float32, length-normalised
    <index>.ids.json   chunk_id of each row, in the same order
    <index>.meta.json  how the index was built (model, settings, time, date)

Why normalise?
After normalising every vector to length 1, the cosine similarity of two vectors is
simply their dot product. Search then becomes one matrix multiplication.

Why no vector database (Chroma, FAISS...)?
We have about 600 vectors of 1,024 numbers (~2.5 MB). Comparing a query with all of them
takes well under a millisecond. Vector databases pay off at millions of vectors, and the
fast ones search approximately, which would add error here for no speed gain. Exact
search with numpy is simpler, fully visible and exactly right at this size.
"""

import argparse
import json
import time
from datetime import datetime
from pathlib import Path

import numpy as np

from models import MAX_SEQ_LENGTH, MODELS, load_model

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CHUNKS_DIR = PROJECT_ROOT / "data" / "processed"
INDEX_DIR = PROJECT_ROOT / "data" / "indexes"


def index_name(chunks: str, header: bool, model: str) -> str:
    return f"{chunks}-{'header' if header else 'noheader'}__{model}"


def chunk_to_text(chunk: dict, header: bool, prefix: str) -> str:
    body = f"{chunk['header']}\n{chunk['text']}" if header and chunk["header"] else chunk["text"]
    return prefix + body


def build_index(chunks_name: str, header: bool, model_name: str, model=None) -> str:
    with open(CHUNKS_DIR / f"chunks_{chunks_name}.jsonl", encoding="utf-8") as f:
        chunks = [json.loads(line) for line in f]
    if chunks_name == "fixed":
        header = False  # fixed windows have no header by design

    model = model or load_model(model_name)
    prefix = MODELS[model_name]["passage_prefix"]
    texts = [chunk_to_text(c, header, prefix) for c in chunks]

    # Safety check: a text longer than the model's limit would be cut off silently.
    too_long = [c["chunk_id"] for c, t in zip(chunks, texts)
                if len(model.tokenizer(t)["input_ids"]) > MAX_SEQ_LENGTH]
    if too_long:
        print(f"WARNING: {len(too_long)} chunks exceed {MAX_SEQ_LENGTH} tokens and will be truncated: {too_long[:3]}")

    start = time.perf_counter()
    vectors = model.encode(texts, batch_size=16, normalize_embeddings=True,
                           show_progress_bar=True, convert_to_numpy=True)
    seconds = time.perf_counter() - start
    vectors = vectors.astype(np.float32)  # float16 from the GPU -> float32 for exact math later

    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    name = index_name(chunks_name, header, model_name)
    np.save(INDEX_DIR / f"{name}.npy", vectors)
    with open(INDEX_DIR / f"{name}.ids.json", "w", encoding="utf-8") as f:
        json.dump([c["chunk_id"] for c in chunks], f, ensure_ascii=False)
    meta = {
        "index": name, "chunks": chunks_name, "header": header, "model": model_name,
        "hf_name": MODELS[model_name]["hf_name"], "n_chunks": len(chunks), "dims": int(vectors.shape[1]),
        "seconds": round(seconds, 1), "built_at": datetime.now().isoformat(timespec="seconds"),
    }
    with open(INDEX_DIR / f"{name}.meta.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    norms = np.linalg.norm(vectors, axis=1)
    print(f"{name}: {vectors.shape[0]} vectors x {vectors.shape[1]} dims in {seconds:.1f}s "
          f"(vector lengths {norms.min():.3f}-{norms.max():.3f}, should be 1.000)")
    return name


def main() -> None:
    parser = argparse.ArgumentParser(description="Embed chunks and save an index.")
    parser.add_argument("--chunks", choices=["article", "fixed"], default="article")
    parser.add_argument("--no-header", action="store_true", help="embed article chunks without their header")
    parser.add_argument("--model", choices=list(MODELS), default="bge-m3")
    parser.add_argument("--all", action="store_true",
                        help="build all three chunk variants with one model load")
    args = parser.parse_args()

    if args.all:
        model = load_model(args.model)
        for chunks_name, header in [("article", True), ("article", False), ("fixed", False)]:
            build_index(chunks_name, header, args.model, model)
    else:
        build_index(args.chunks, not args.no_header, args.model)


if __name__ == "__main__":
    main()
