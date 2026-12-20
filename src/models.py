"""
Embedding models used in the project, in one place so every script uses the same settings.

Why these two (sources in the stage 2 report):
- bge-m3: best score on the Turkish legal retrieval benchmark in the Mecellem paper
  (2026, Table 22: legal nDCG@10 51.16). Reads up to 8,192 tokens, needs no prefixes.
- multilingual-e5-large: best open multilingual model on retrieval in TR-MTEB
  (EMNLP Findings 2025, Table 2: 60.62). Reads at most 512 tokens and REQUIRES the
  "query: " / "passage: " prefixes; without them its results get noticeably worse.

Stage 2 builds the index with bge-m3. The comparison happens in stage 4.
"""

MODELS = {
    "bge-m3": {
        "hf_name": "BAAI/bge-m3",
        "query_prefix": "",
        "passage_prefix": "",
    },
    "e5-large": {
        "hf_name": "intfloat/multilingual-e5-large",
        "query_prefix": "query: ",
        "passage_prefix": "passage: ",
    },
}

# All chunks are built to fit in 512 tokens (see chunk_articles.py), the smallest limit
# among our models. Setting it explicitly means nothing is ever cut silently.
MAX_SEQ_LENGTH = 512


def load_model(name: str):
    """Load a SentenceTransformer on the GPU in half precision if one is available."""
    import torch
    from sentence_transformers import SentenceTransformer

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = SentenceTransformer(MODELS[name]["hf_name"], device=device)
    model.max_seq_length = MAX_SEQ_LENGTH
    if device == "cuda":
        # float16 halves memory use and speeds things up; the effect on similarity scores is negligible.
        model.half()
        print(f"Device: GPU ({torch.cuda.get_device_name(0)}), float16")
    else:
        print("Device: CPU (no CUDA GPU found) - this works, just slower")
    return model
