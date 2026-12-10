"""Rebuild evals/RESULTS.md from the saved results in evals/results/.

    uv run scripts/eval_report.py"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from evals.report import load, render  # noqa: E402

if __name__ == "__main__":
    results = load(ROOT / "evals" / "results")
    out = ROOT / "evals" / "RESULTS.md"
    out.write_text(render(results), encoding="utf-8")
    print(f"Wrote {out.relative_to(ROOT).as_posix()} from {len(results)} result file(s).")
