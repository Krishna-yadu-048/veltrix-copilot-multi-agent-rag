"""The retrieval eval loop with a fake search (no database or Ollama needed)."""
from __future__ import annotations

from evals.retrieval_eval import evaluate, first_rank
from veltrix_copilot.agents.rag_agent import Retrieval
from veltrix_copilot.knowledge.lookup import Found


def chunk(doc: str, distance: float) -> dict:
    return {"doc_name": doc, "chunk_index": 0, "content": doc, "distance": distance}


SEARCH = {   # question -> what the fake search returns
    "leave days?": Retrieval(found=Found(), candidates=[chunk("policies/leave.md", 0.2), chunk("other.md", 0.3)]),
    "Q1 revenue?": Retrieval(found=Found(chunks=[chunk("finance/fy2025-q1.md", 0.0)]),
                             candidates=[chunk("finance/fy2025-q2.md", 0.4)]),
    "who is the CEO's dog?": Retrieval(found=Found(), candidates=[chunk("company/overview.md", 0.9)]),
    "travel cap?": Retrieval(found=Found(), candidates=[chunk("x.md", 0.3), chunk("y.md", 0.3),
                                                        chunk("z.md", 0.3), chunk("w.md", 0.3),
                                                        chunk("policies/travel.md", 0.35)]),
}
ROWS = [
    {"id": "Q1", "question": "leave days?", "sources": ["policies/leave.md"], "type": "single-hop"},
    {"id": "Q2", "question": "Q1 revenue?", "sources": ["finance/fy2025-q1.md"], "type": "aggregation"},
    {"id": "Q3", "question": "who is the CEO's dog?", "sources": [], "type": "unanswerable"},
    {"id": "Q4", "question": "travel cap?", "sources": ["policies/travel.md"], "type": "single-hop"},
]


def run():
    return evaluate(ROWS, SEARCH.__getitem__, ks=[1, 5], top_k=4, max_distance=0.55)


def test_first_rank():
    assert first_rank(["a", "b", "c"], ["c", "b"]) == 2
    assert first_rank(["a"], ["z"]) is None


def test_scores_answerable_questions_by_type():
    m = run()["metrics"]
    assert m["all"]["n"] == 3
    assert m["by_type"]["single-hop"]["hit@1"] == 0.5          # Q1 at rank 1, Q4 at rank 5
    assert m["by_type"]["single-hop"]["hit@5"] == 1.0
    assert m["by_type"]["aggregation"]["mrr"] == 1.0           # found in code -> rank 1


def test_context_hit_follows_the_app_top_k():
    rows = {r["id"]: r for r in run()["per_question"]}
    assert rows["Q1"]["context_hit"] is True
    assert rows["Q4"]["context_hit"] is False                  # rank 5 is outside the 4 passages the model gets
    assert rows["Q4"]["first_rank"] == 5


def test_unanswerable_questions_check_the_gate():
    assert run()["unanswerable"] == {"n": 1, "gate_refused": 1}
