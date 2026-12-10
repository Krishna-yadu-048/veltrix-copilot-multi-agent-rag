"""Retrieval metrics on ranked document lists. A question's relevant documents are its `sources` in the eval set.

    hit@k      1 if any relevant document is in the top k
    recall@k   share of the relevant documents in the top k (some questions have 2-5 sources)
    mrr        1 / rank of the first relevant document (0 if none), averaged over questions
    ndcg@k     rank-aware score: relevant documents near the top count more; 1.0 = perfect order
"""
from __future__ import annotations

import math
from collections import defaultdict
from collections.abc import Iterable, Sequence


def hit_at_k(ranked: Sequence[str], relevant: Iterable[str], k: int) -> float:
    rel = set(relevant)
    return float(any(d in rel for d in ranked[:k]))


def recall_at_k(ranked: Sequence[str], relevant: Iterable[str], k: int) -> float:
    rel = set(relevant)
    return len(set(ranked[:k]) & rel) / len(rel) if rel else 0.0


def reciprocal_rank(ranked: Sequence[str], relevant: Iterable[str]) -> float:
    rel = set(relevant)
    return next((1 / i for i, d in enumerate(ranked, 1) if d in rel), 0.0)


def ndcg_at_k(ranked: Sequence[str], relevant: Iterable[str], k: int) -> float:
    rel = set(relevant)
    dcg = sum(1 / math.log2(i + 2) for i, d in enumerate(ranked[:k]) if d in rel)
    ideal = sum(1 / math.log2(i + 2) for i in range(min(len(rel), k)))
    return dcg / ideal if ideal else 0.0


def percentile(values: Sequence[float], p: float) -> float:
    """Linear-interpolated percentile (p in 0-100); 0.0 for no values."""
    if not values:
        return 0.0
    xs = sorted(values)
    pos = (len(xs) - 1) * p / 100
    lo, hi = math.floor(pos), math.ceil(pos)
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


def _group(rows: list[dict], ks: Sequence[int]) -> dict:
    n = len(rows)
    out: dict = {"n": n}
    if not n:
        return out
    for k in ks:
        out[f"hit@{k}"] = sum(hit_at_k(r["ranked"], r["relevant"], k) for r in rows) / n
        out[f"recall@{k}"] = sum(recall_at_k(r["ranked"], r["relevant"], k) for r in rows) / n
        out[f"ndcg@{k}"] = sum(ndcg_at_k(r["ranked"], r["relevant"], k) for r in rows) / n
    out["mrr"] = sum(reciprocal_rank(r["ranked"], r["relevant"]) for r in rows) / n
    out["context_hit"] = sum(bool(r["context_hit"]) for r in rows) / n
    out["gate_refused"] = sum(bool(r["gate_refused"]) for r in rows) / n
    ms = [1000 * r["seconds"] for r in rows]
    out["p50_ms"], out["p95_ms"] = round(percentile(ms, 50), 1), round(percentile(ms, 95), 1)
    return out


def summarize(rows: list[dict], ks: Sequence[int]) -> dict:
    """Per-question results -> metrics for all questions and for each question type.
    A row: {"type", "ranked": [doc, ...], "relevant": [doc, ...], "context_hit": bool, "gate_refused": bool,
    "seconds": float}. Only questions with relevant documents belong here (unanswerable ones are scored apart)."""
    by_type: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_type[r["type"]].append(r)
    return {"all": _group(rows, ks), "by_type": {t: _group(rs, ks) for t, rs in sorted(by_type.items())}}
