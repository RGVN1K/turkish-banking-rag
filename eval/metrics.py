"""
Retrieval metrics. Input: a ranked list of articles and the gold labels {article: 2 or 1}.

- hit@5    : is at least one article that answers the question in the first 5? (0 or 1)
- recall@5 : what share of the answering articles is in the first 5?
- mrr@10   : 1 / rank of the first answering article (1st place = 1, 2nd = 0.5, none = 0)
- ndcg@10  : uses the 2/1 grades: the best order puts the 2s on top, then the 1s. 1.0 = perfect.
"""
import math


def hit(ranked, labels, k):
    return float(any(labels.get(a) == 2 for a in ranked[:k]))


def recall(ranked, labels, k):
    answers = [a for a, g in labels.items() if g == 2]
    return sum(a in ranked[:k] for a in answers) / len(answers)


def mrr(ranked, labels, k):
    return next((1 / r for r, a in enumerate(ranked[:k], 1) if labels.get(a) == 2), 0.0)


def ndcg(ranked, labels, k):
    def dcg(grades):
        return sum((2 ** g - 1) / math.log2(r + 1) for r, g in enumerate(grades, 1))
    best = dcg(sorted(labels.values(), reverse=True)[:k])
    return dcg([labels.get(a, 0) for a in ranked[:k]]) / best


def score_all(ranked, labels) -> dict:
    return {"hit@5": hit(ranked, labels, 5), "recall@5": recall(ranked, labels, 5),
            "mrr@10": mrr(ranked, labels, 10), "ndcg@10": ndcg(ranked, labels, 10)}
