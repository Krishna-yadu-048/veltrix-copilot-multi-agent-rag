"""Measure document search on the Veltrix question set (488 questions) and save the results.

    uv run scripts/eval_retrieval.py                          # all questions, k = 1,3,5,10
    uv run scripts/eval_retrieval.py --config-name baseline   # name the run (used in RESULTS.md)
    uv run scripts/eval_retrieval.py --limit 50 --no-save     # quick check, nothing written

Per question type it reports Hit@k, Recall@k, nDCG@k, MRR, how often a source document reaches the model
(context hit: code lookups + the RAG_TOP_K nearest passages, after the relevance gate) and retrieval latency.
Results go to evals/results/retrieval_<config>_<date>.json; `uv run scripts/eval_report.py` turns them into
evals/RESULTS.md. Needs Postgres with the documents ingested and Ollama running (for query embeddings)."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evals.retrieval_eval import evaluate  # noqa: E402
from veltrix_copilot.agents import rag_agent  # noqa: E402
from veltrix_copilot.core.config import settings  # noqa: E402

RESULTS = ROOT / "evals" / "results"


def git_commit() -> str:
    """Short commit id, with -dirty if code changed since (results files don't count)."""
    try:
        sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                             check=True).stdout.strip()
        changes = subprocess.run(["git", "status", "--porcelain", "--", ".", ":!evals/results", ":!evals/RESULTS.md"],
                                 cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return sha + ("-dirty" if changes else "")
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def print_table(metrics: dict, ks: list[int], top_k: int) -> None:
    k_mid, k_max = (5 if 5 in ks else ks[len(ks) // 2]), max(ks)
    cols = [("Hit@1", f"hit@{min(ks)}"), (f"Recall@{k_mid}", f"recall@{k_mid}"), (f"Recall@{k_max}", f"recall@{k_max}"),
            ("MRR", "mrr"), (f"nDCG@{k_max}", f"ndcg@{k_max}"), (f"Context@{top_k}", "context_hit")]
    print(f"\n  {'type':<24}{'n':>5}" + "".join(f"{c:>12}" for c, _ in cols) + f"{'p95 ms':>9}")
    groups = [*metrics["by_type"].items(), ("all", metrics["all"])]
    for name, g in groups:
        if name == "all":
            print("  " + "-" * (29 + 12 * len(cols) + 9))
        cells = [f"{g[key]:>12.3f}" if key == "mrr" or key.startswith("ndcg") else f"{100 * g[key]:>11.1f}%"
                 for _, key in cols]
        print(f"  {name:<24}{g['n']:>5}" + "".join(cells) + f"{g['p95_ms']:>9.0f}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--k", default="1,3,5,10", help="cut-offs for Hit/Recall/nDCG, comma-separated")
    ap.add_argument("--candidates", type=int, default=40, help="passages fetched by vector search per question")
    ap.add_argument("--limit", type=int, default=0, help="only the first N questions")
    ap.add_argument("--config-name", default="current", help="a name for this setup, e.g. baseline or hybrid")
    ap.add_argument("--no-save", action="store_true", help="print only, write no results file")
    a = ap.parse_args()
    ks = sorted({int(k) for k in a.k.split(",") if k.strip()})
    config = re.sub(r"[^A-Za-z0-9_-]", "-", a.config_name)[:40] or "current"
    candidates = max(a.candidates, settings.rag_top_k)

    rows = [json.loads(line) for line in (ROOT / "evals" / "veltrix_qa.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()]
    rows = rows[: a.limit] if a.limit else rows
    print(f"Retrieval eval '{config}': {len(rows)} questions, {candidates} candidates each, "
          f"top_k={settings.rag_top_k}, gate={settings.rag_max_distance}")

    def progress(i: int, n: int) -> None:
        if i % 50 == 0 or i == n:
            print(f"  {i}/{n} questions...", flush=True)

    t0 = time.perf_counter()
    result = evaluate(rows, lambda q: rag_agent.retrieval(q, k=candidates), ks=ks, top_k=settings.rag_top_k,
                      max_distance=settings.rag_max_distance, progress=progress)
    seconds = round(time.perf_counter() - t0, 1)

    print_table(result["metrics"], ks, settings.rag_top_k)
    u = result["unanswerable"]
    print(f"\n  Unanswerable questions refused by the relevance gate: {u['gate_refused']}/{u['n']}")
    print(f"  Answerable questions wrongly refused by the gate: {100 * result['metrics']['all']['gate_refused']:.1f}%")
    print(f"  Took {seconds}s")

    if a.no_save:
        return
    now = datetime.now()
    out = {"kind": "retrieval", "config": config, "created": now.isoformat(timespec="seconds"), "commit": git_commit(),
           "settings": {"embed_model": settings.embed_model, "embed_dim": settings.embed_dim,
                        "chunk_size": settings.chunk_size, "chunk_overlap": settings.chunk_overlap,
                        "rag_top_k": settings.rag_top_k, "rag_max_distance": settings.rag_max_distance,
                        "candidates": candidates, "ks": ks, "limit": a.limit or None},
           "questions": len(rows), "seconds": seconds, **result}
    RESULTS.mkdir(parents=True, exist_ok=True)
    path = RESULTS / f"retrieval_{config}_{now:%Y-%m-%d}.json"
    path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"  Saved {path.relative_to(ROOT).as_posix()}. Run `uv run scripts/eval_report.py` to update evals/RESULTS.md")


if __name__ == "__main__":
    main()
