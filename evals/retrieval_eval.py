"""Scores retrieval on the eval set: the same Retrieval object the app builds, so the numbers describe the app."""
from __future__ import annotations

import time
from collections.abc import Callable, Sequence

from evals.metrics import summarize


def first_rank(ranked: Sequence[str], relevant: Sequence[str]) -> int | None:
    rel = set(relevant)
    return next((i for i, d in enumerate(ranked, 1) if d in rel), None)


def evaluate(rows: list[dict], retrieve: Callable, *, ks: Sequence[int], top_k: int, max_distance: float,
             progress: Callable[[int, int], None] | None = None) -> dict:
    """rows: eval-set questions ({"id", "question", "sources", "type"}).
    retrieve(question) -> a rag_agent.Retrieval (with enough candidates for the largest k).
    Returns metrics for answerable questions, the gate's behaviour on unanswerable ones, and per-question rows."""
    scored, unanswerable, per_question = [], [], []
    for i, row in enumerate(rows, 1):
        t0 = time.perf_counter()
        r = retrieve(row["question"])
        seconds = time.perf_counter() - t0
        context = r.context(top_k, max_distance)
        refused = context is None
        if not row["sources"]:                                   # nothing to find: the gate should refuse
            unanswerable.append(refused)
            per_question.append({"id": row["id"], "type": row["type"], "gate_refused": refused,
                                 "ms": round(1000 * seconds, 1)})
        else:
            ranked = r.ranking()
            in_context = {c["doc_name"] for c in context or []}
            scored.append({"type": row["type"], "ranked": ranked, "relevant": row["sources"],
                           "context_hit": bool(in_context & set(row["sources"])), "gate_refused": refused,
                           "seconds": seconds})
            per_question.append({"id": row["id"], "type": row["type"], "first_rank": first_rank(ranked, row["sources"]),
                                 "context_hit": scored[-1]["context_hit"], "gate_refused": refused,
                                 "ms": round(1000 * seconds, 1)})
        if progress:
            progress(i, len(rows))
    return {"metrics": summarize(scored, ks),
            "unanswerable": {"n": len(unanswerable), "gate_refused": sum(unanswerable)},
            "per_question": per_question}
