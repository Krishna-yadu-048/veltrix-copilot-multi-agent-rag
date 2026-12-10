"""evals/RESULTS.md is built from the saved result files."""
from __future__ import annotations

import json

from evals.report import latest_per_config, load, render


def result(config: str, created: str, hit1: float) -> dict:
    group = {"n": 486, "hit@1": hit1, "recall@5": 0.8, "recall@10": 0.9, "ndcg@10": 0.7, "mrr": 0.6,
             "context_hit": 0.75, "gate_refused": 0.01, "p50_ms": 40.0, "p95_ms": 120.0}
    return {"kind": "retrieval", "config": config, "created": created, "commit": "abc1234",
            "settings": {"embed_model": "nomic-embed-text", "chunk_size": 900, "chunk_overlap": 120, "rag_top_k": 4,
                         "rag_max_distance": 0.55, "candidates": 40},
            "metrics": {"all": group, "by_type": {"single-hop": {**group, "n": 451}}},
            "unanswerable": {"n": 2, "gate_refused": 2}}


def test_latest_run_per_config_wins():
    runs = latest_per_config([result("baseline", "2026-12-01T10:00:00", 0.5),
                              result("baseline", "2026-12-02T10:00:00", 0.6),
                              result("hybrid", "2026-12-03T10:00:00", 0.7)], "retrieval")
    assert [(r["config"], r["metrics"]["all"]["hit@1"]) for r in runs] == [("baseline", 0.6), ("hybrid", 0.7)]


def test_render_has_a_row_per_config_and_a_type_table():
    md = render([result("baseline", "2026-12-02T10:00:00", 0.6)])
    assert "| baseline | 2026-12-02 | `abc1234` | 486 | 60.0% | 80.0% | 90.0% | 0.600 | 0.700 | 75.0% | 1.0% | 2/2 | 120 ms |" in md
    assert "### baseline: by question type" in md and "| single-hop | 451 |" in md


def test_render_without_results_says_how_to_make_them():
    assert "No results yet" in render([])


def test_load_skips_files_that_are_not_results(tmp_path):
    (tmp_path / "retrieval_baseline_2026-12-02.json").write_text(json.dumps(result("baseline", "2026-12-02", 0.6)))
    (tmp_path / "broken.json").write_text("{not json")
    (tmp_path / "other.json").write_text("[]")
    assert [r["config"] for r in load(tmp_path)] == ["baseline"]
