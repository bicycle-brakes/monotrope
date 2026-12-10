"""stage2_review_start.py — what every start of a review-loop run checks before its first call.

Two guarantees the legacy ladder gave a fresh run, kept for the declared
review loop on the maintainer's word (review-fewer-rounds, decisions.md#Q-47):

- an endpoint the declaration does not clear refuses the run before any
  foreign program starts, the catalog calls included;
- a declared paid model that is not eligible is skipped, and the skip is
  named (ADR 0021, decision 5).

They live here once. Each path that starts a run without a snapshot calls
`check_start`; no path carries a copy. The module takes the runner as an
argument, like `stage2_availability`, and reads the declaration only through
the runner's own readers, so a seam a test sets on the runner holds here too.
"""

from __future__ import annotations

from pathlib import Path
from types import ModuleType


def check_start(root: Path, runner: ModuleType) -> list[str]:
    """Refuse an uncleared endpoint, then name every skipped paid model; the names are returned.

    Raises the runner's `Refused` with the entry's problem. The skipped models
    are printed on one line, each with its reason, before the run draws a seat:
    a run that then waits for want of an eligible model has still said why.
    """
    problem = runner.entry_problem(root, runner.OPENCODE)
    if problem:
        raise runner.Refused(problem)
    skipped = runner.skipped_models(root)
    if skipped:
        print(f"review-loop: paid models skipped: {'; '.join(skipped)}")
    return skipped
