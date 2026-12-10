"""The Retrieval object the app and the evals share: ranking, the relevance gate and the model's context."""
from __future__ import annotations

from veltrix_copilot.agents.rag_agent import Retrieval
from veltrix_copilot.knowledge.lookup import Found


def chunk(doc: str, i: int = 0, distance: float = 0.2) -> dict:
    return {"doc_name": doc, "chunk_index": i, "content": f"{doc} #{i}", "distance": distance}


FOUND = Found(chunks=[chunk("finance/quarterly-reports/fy2025-q1.md", distance=0.0)])
NEAR = [chunk("a.md", 0, 0.20), chunk("a.md", 1, 0.25), chunk("finance/quarterly-reports/fy2025-q1.md", 3, 0.30),
        chunk("b.md", 0, 0.60), chunk("c.md", 0, 0.70)]


def test_ranking_puts_found_documents_first_without_repeats():
    r = Retrieval(found=FOUND, candidates=NEAR)
    assert r.ranking() == ["finance/quarterly-reports/fy2025-q1.md", "a.md", "b.md", "c.md"]


def test_search_hits_leave_out_found_documents():
    r = Retrieval(found=FOUND, candidates=NEAR)
    assert [c["doc_name"] for c in r.search_hits(4)] == ["a.md", "a.md", "b.md"]


def test_gate_refuses_when_nothing_is_found_or_close():
    far = [chunk("x.md", distance=0.9)]
    assert Retrieval(found=Found(), candidates=far).context(4, 0.55) is None
    assert Retrieval(found=Found(), candidates=[]).context(4, 0.55) is None


def test_without_found_documents_all_top_k_hits_are_kept():
    ctx = Retrieval(found=Found(), candidates=NEAR).context(4, 0.55)
    assert [c["doc_name"] for c in ctx] == ["a.md", "a.md", "finance/quarterly-reports/fy2025-q1.md", "b.md"]


def test_next_to_found_documents_only_close_hits_are_kept():
    ctx = Retrieval(found=FOUND, candidates=NEAR).context(4, 0.55)
    assert [c["doc_name"] for c in ctx] == ["finance/quarterly-reports/fy2025-q1.md", "a.md", "a.md"]
