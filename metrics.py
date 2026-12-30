"""Evaluate ordered document IDs against graded relevance judgments."""
import math
from collections.abc import Mapping, Sequence
from statistics import mean

METRICS = ("precision", "recall", "f1", "rr", "ap", "ndcg")


def evaluate_query(ranking: Sequence[str], judgments: Mapping[str, int], k: int):
    if k < 1:
        raise ValueError("k must be positive")
    if any(grade not in range(5) for grade in judgments.values()):
        raise ValueError("Judgments must use integer grades 0 through 4")
    if len(set(ranking)) != len(ranking):
        raise ValueError("A run cannot repeat a document for the same query")
    grades = [judgments.get(doc, 0) for doc in ranking[:k]]
    hit_ranks = [rank for rank, grade in enumerate(grades, 1) if grade > 0]
    relevant_count = sum(grade > 0 for grade in judgments.values())
    precision = len(hit_ranks) / k
    recall = len(hit_ranks) / relevant_count if relevant_count else 0.0
    f1 = 2 * precision * recall / (precision + recall) if hit_ranks else 0.0
    rr = 1 / hit_ranks[0] if hit_ranks else 0.0
    ap = (
        sum(hits / rank for hits, rank in enumerate(hit_ranks, 1)) / relevant_count
        if relevant_count else 0.0
    )

    def dcg(labels):
        return sum((2 ** grade - 1) / math.log2(rank + 1)
                   for rank, grade in enumerate(labels, 1))

    ideal = dcg(sorted(judgments.values(), reverse=True)[:k])
    return dict(zip(METRICS, (precision, recall, f1, rr, ap, dcg(grades) / ideal if ideal else 0.0)))


def compare_run(rankings, judgments, k):
    if not judgments:
        raise ValueError("At least one query needs judgments")
    per_query = {
        query: evaluate_query(rankings.get(query, []), grades, k)
        for query, grades in sorted(judgments.items())
    }
    return {"macro": {name: mean(row[name] for row in per_query.values()) for name in METRICS},
            "per_query": per_query}
