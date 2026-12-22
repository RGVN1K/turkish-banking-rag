"""
Stage 4: the retrieval methods we compare. All of them rank the same chunks.

- BM25   : word search. Scores a chunk by the question's words it contains. Rare words count
           more, repeated words count less and less, long chunks are held back a little.
- dense  : meaning search with embedding vectors (stage 2).
- hybrid : combines the two rankings with Reciprocal Rank Fusion (RRF).

Why write BM25 ourselves instead of using a library?
It is about 20 lines, and the hard part for Turkish is not the formula but cutting words into
comparable pieces (tokenize below), which no library decides for us.
"""
import math
import re
from collections import Counter, defaultdict

import numpy as np


def tokenize(text: str, prefix: int | None = 5) -> list[str]:
    """
    Lowercase the Turkish way and keep the first `prefix` letters of each word.
    Turkish adds suffixes: kart, kartım, kartının are different words to a computer, so a plain
    word search misses them. Cutting to 5 letters is a crude but well-tested fix
    (Can et al. 2008, "Information retrieval on Turkish texts"). None = keep whole words.
    Python's lower() turns I into i, which is wrong in Turkish (I -> ı, İ -> i).
    """
    text = text.replace("İ", "i").replace("I", "ı").lower()
    words = re.findall(r"\w+", text)
    return [w[:prefix] for w in words] if prefix else words


class BM25:
    """Okapi BM25 with the usual default settings (k1=1.5, b=0.75); we do not tune them."""

    def __init__(self, texts: list[str], prefix: int | None = 5, k1: float = 1.5, b: float = 0.75):
        self.prefix, self.n = prefix, len(texts)
        docs = [tokenize(t, prefix) for t in texts]
        avg_len = sum(map(len, docs)) / self.n
        self.postings = defaultdict(list)  # word -> [(chunk number, score this word adds)]
        for i, doc in enumerate(docs):
            norm = k1 * (1 - b + b * len(doc) / avg_len)  # long chunks get a bigger divisor
            for word, tf in Counter(doc).items():
                self.postings[word].append((i, tf * (k1 + 1) / (tf + norm)))
        # A word found in few chunks says a lot, a word found everywhere says almost nothing.
        self.idf = {w: math.log(1 + (self.n - len(p) + 0.5) / (len(p) + 0.5))
                    for w, p in self.postings.items()}

    def rank(self, query: str) -> list[int]:
        """Chunk numbers, best first. Chunks that share no word with the question are left out."""
        scores = np.zeros(self.n)
        for word in tokenize(query, self.prefix):
            for i, s in self.postings.get(word, ()):
                scores[i] += self.idf[word] * s
        order = np.argsort(-scores, kind="stable")
        return [int(i) for i in order if scores[i] > 0]


def dense_rank(vectors: np.ndarray, query_vector: np.ndarray) -> list[int]:
    """Exact search: one dot product per chunk (all vectors have length 1)."""
    return [int(i) for i in np.argsort(-(vectors @ query_vector), kind="stable")]


def rrf(rankings: list[list[int]], k: int = 60, depth: int = 100) -> list[int]:
    """
    Reciprocal Rank Fusion: every list gives a chunk 1 / (k + rank) points; add them up.
    Why ranks and not scores? BM25 scores have no upper limit (3 or 30), cosine similarities sit
    in a narrow band. Adding them would let one method drown the other. Ranks are comparable.
    k=60 is the value from the original paper (Cormack et al., SIGIR 2009).
    """
    points = defaultdict(float)
    for ranking in rankings:
        for r, i in enumerate(ranking[:depth], start=1):
            points[i] += 1 / (k + r)
    return sorted(points, key=lambda i: (-points[i], i))


def interleave(first: list[int], second: list[int], n: int) -> list[int]:
    """
    Candidate list for a reranker: take turns from two rankings, skip repeats, stop at n.
    The order doesn't matter here, the reranker decides it. We only want both methods' best in.
    """
    out = []
    for r in range(max(len(first), len(second))):
        for ranking in (first, second):
            if r < len(ranking) and ranking[r] not in out:
                out.append(ranking[r])
                if len(out) == n:
                    return out
    return out
