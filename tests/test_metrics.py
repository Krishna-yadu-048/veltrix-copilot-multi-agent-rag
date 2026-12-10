"""Retrieval metrics, checked against values worked out by hand."""
from __future__ import annotations

import pytest

from evals.metrics import hit_at_k, ndcg_at_k, percentile, recall_at_k, reciprocal_rank, summarize

# Relevant documents a and b sit at ranks 2 and 5.
RANKED = ["x.md", "a.md", "y.md", "z.md", "b.md"]
RELEVANT = ["a.md", "b.md"]


def test_hit_at_k():
    assert hit_at_k(RANKED, RELEVANT, 1) == 0.0
    assert hit_at_k(RANKED, RELEVANT, 2) == 1.0


def test_recall_at_k_counts_every_source():
    assert recall_at_k(RANKED, RELEVANT, 3) == 0.5
    assert recall_at_k(RANKED, RELEVANT, 5) == 1.0
    assert recall_at_k(RANKED, [], 5) == 0.0


def test_reciprocal_rank_uses_the_first_relevant_document():
    assert reciprocal_rank(RANKED, RELEVANT) == 0.5
    assert reciprocal_rank(RANKED, ["missing.md"]) == 0.0


def test_ndcg():
    # DCG = 1/log2(3) + 1/log2(6) = 1.01778; ideal = 1/log2(2) + 1/log2(3) = 1.63093
    assert ndcg_at_k(RANKED, RELEVANT, 5) == pytest.approx(0.62405, abs=1e-5)
    assert ndcg_at_k(["a.md", "b.md"], RELEVANT, 5) == pytest.approx(1.0)
    assert ndcg_at_k(RANKED, RELEVANT, 1) == 0.0


def test_percentile_interpolates():
    assert percentile([40, 10, 30, 20], 50) == 25
    assert percentile([10, 20, 30, 40], 95) == pytest.approx(38.5)
    assert percentile([], 95) == 0.0


def test_summarize_overall_and_by_type():
    rows = [
        {"type": "single-hop", "ranked": ["a.md", "x.md"], "relevant": ["a.md"], "context_hit": True,
         "gate_refused": False, "seconds": 0.10},
        {"type": "multi-hop", "ranked": ["x.md", "y.md"], "relevant": ["b.md"], "context_hit": False,
         "gate_refused": True, "seconds": 0.30},
    ]
    s = summarize(rows, ks=[1, 5])
    assert s["all"]["n"] == 2 and s["all"]["hit@1"] == 0.5 and s["all"]["mrr"] == 0.5
    assert s["all"]["context_hit"] == 0.5 and s["all"]["gate_refused"] == 0.5
    assert s["all"]["p50_ms"] == 200.0
    assert s["by_type"]["single-hop"]["recall@5"] == 1.0
    assert s["by_type"]["multi-hop"]["recall@5"] == 0.0
