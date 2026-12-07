---
title: "Plan — kit-probe-red-cases"
status: draft
implementation_status: none
date: 2026-12-07
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-f921
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, kit]
---

# Plan — kit-probe-red-cases

```text
For you:     The kit probe carries its interpreter to the tests it runs, so both runner-list cases can pass without an exemption.
Done when:   Both cases pass in both probe forms, interpreter handling and concealed-gate coverage are tested, and the measurements are recorded.
Appetite:    2 hours for phase 4, including repairs; stop at the limit.
Not now:     Other probe failures, kit file roles and changes to runner behavior.
Pre-mortem:  suppose it failed: most likely because the child suite still selects a different interpreter.
Starts unless you say stop.
```

## Steps and files

1. `scripts/kit/probe.py`: in `_faelle`, set `PYTHON` to `sys.executable` in the child environment only when the caller did not set it; retain all other environment handling and the existing reason list and cap.
2. `tests/test_kit_probe.py`: capture the subprocess environment and test unset and explicitly set `PYTHON`; assert the existing tracker isolation remains intact.
3. `tests/test_ci.py`: add a controlled fixture and exercise each named test against a runner list missing a non-local gate and against an empty non-local set; preserve the existing named tests and their non-empty guards.
4. `plans/changes/kit-probe-red-cases/research.md`: record both strict probe forms at the base and final head, with commit, interpreter, results and failure messages if reproducible; mark unavailable messages explicitly. Base `122dfd932` was measured on 2026-12-07; do not claim its messages were captured.
5. `plans/changes/kit-probe-red-cases/plan.md`: record phase-4 time and replace ledger placeholders with actual test names. `plans/changes/kit-probe-red-cases/findings.md` and `spec.md`: retain settled review rows and the resulting yardstick. If a header edit requires `plans/INDEX.md`, the orchestrator regenerates it.

Run the strict probe at the same commit in both forms: `PYTHON="$(pwd)/.venv/bin/python" .venv/bin/python scripts/kit/probe.py --strict` and `env -u PYTHON .venv/bin/python scripts/kit/probe.py --strict`. Record the interpreter version and the two case outcomes, including absent or skipped cases. Run both at the final head after commit as well; record the head evidence in the pull request if recording it would change that head. If an unrelated probe failure prevents verification, record it, ask the tracker owner for a separate bead, stop and report it.

Targeted verification: `.venv/bin/python -m pytest tests/test_kit_probe.py tests/test_ci.py -q`

Full verification: `python3 scripts/jobs.py start -- make verify`

The manifest, gate definitions, runner behavior and unrelated failures are outside this change. This bounded change has no design phase. Exploration ran on 2026-12-07 on the Haiku route, model `claude-haiku-5-5`; its fallback reason was not recorded in `research.md`.

## Criterion ledger

- 1: not a test — run both strict probe forms at the final head and inspect the case map; a missing, skipped or red named case fails the criterion.
- 2: not yet written tests/test_kit_probe.py::test_probe_passes_its_interpreter_when_python_is_unset — the child receives a missing or different interpreter.
- 3: not yet written tests/test_kit_probe.py::test_probe_preserves_explicit_python — the child receives a different value.
- 4: not yet written tests/test_ci.py::test_runner_list_cases_reject_concealed_and_empty_gates — either named case accepts a concealed gate or empty non-local set.
- 5: not a test — review the base and head evidence in research and the pull request against the recorded commands and available failure output; a missing field refutes it.

## Time used

2026-12-07 17:39:58–17:41:58 UTC, 121 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 19:10:24–19:12:30 UTC, 126 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
