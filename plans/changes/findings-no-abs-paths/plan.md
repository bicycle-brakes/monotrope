---
title: "Plan — findings no absolute paths"
status: draft
implementation_status: none
date: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-vu2h
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, stage-2]
---

# Plan — findings no absolute paths

```text
For you:     Newly written runner findings use neutral local paths and keep answer evidence retrievable.
Done when:   The path, evidence and existing protection tests pass, as does make verify.
Appetite:    3 hours for implementation and repair rounds; stop when spent.
Not now:     Historical findings, terminal-only messages and verbatim reviewer text.
Pre-mortem:  suppose it failed: most likely because a nested path is replaced with the wrong root.
Starts unless you say stop.
```

## Files

- `scripts/stage2.py` — format answer and loop locators as specified; neutralize resolved roots longest first with separator boundaries at the diagnostics protection choke point, preserving original-text secret checks and boundary mapping; keep evidence storage and safeguards intact.
- `tests/test_stage2.py` — resolve the neutral answer locator through the worktree git directory in existing readback tests; add findings-level path tests, nested and boundary cases, loop locator coverage and protection regressions.
- `plans/changes/findings-no-abs-paths/plan.md` — replace pending ledger entries when tests exist and record phase-4 time.

## Verification command

```sh
make verify
```

## Criterion ledger

- 1: not yet written tests/test_stage2.py::test_repair_findings_use_neutral_answer_locator — an absolute locator or wrong evidence file appears.
- 2: not yet written tests/test_stage2.py::test_repair_findings_use_neutral_loop_locator — the locator contains the absolute state root or wrong key.
- 3: not yet written tests/test_stage2.py::test_findings_neutralize_diagnostic_path_roots — a planted root survives, nested roots use the wrong marker, or an unrelated prefix changes.
- 4: not yet written tests/test_stage2.py::test_path_neutralization_preserves_diagnostics_protection — a secret survives or a blocking rule is bypassed.
- 5: tests/test_stage2.py::test_repair_retains_each_attempt_answer — evidence is missing or differs from the saved answer.
- 5: not yet written tests/test_stage2.py::test_neutral_locator_preserves_evidence_safeguards — evidence is unprotected, overwritten or accepted through an alias.

## Not touched

Historical files, terminal-only messages, verbatim reviewer rows and unrelated temporary paths remain outside scope. No held path needs an orchestrator bootstrap edit.

## Time used

2026-12-01 21:14:12–21:15:57 UTC, 105 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
