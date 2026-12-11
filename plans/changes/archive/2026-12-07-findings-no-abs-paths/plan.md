---
title: "Plan — findings no absolute paths"
status: accepted
implementation_status: done
date: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-08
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
Not now:     Historical findings, retry prompts, terminal messages, saved evidence bodies, verbatim reviewer text, and release-loop output.
Pre-mortem:  suppose it failed: most likely because a nested path is replaced with the wrong root.
Starts unless you say stop.
```

## Files

- `scripts/stage2.py` — format answer and loop locators as specified; use one path-neutralization helper only at the findings-writing boundary (including `attempt_block`, findings-bound locator formatting, `hand_step_listing` and draft call-failure `quote_block`); register configured and realpath root spellings, deduplicate, apply the start and end boundaries, longest prefix and equal-root precedence from the spec; neutralize diagnostic text and every `whole=` exemption before `quote_block` cuts lines; preserve reviewer-authored blocks and all `release-loop` output verbatim, and omit unavailable roots; keep `protect_diagnostics`, its return values and all other destinations unchanged.
- `tests/test_stage2.py` — resolve the neutral answer locator through the worktree git directory in existing readback tests; add findings-level tests for both root spellings, nesting, boundaries, equal roots and unavailable roots; test unchanged retry prompts, terminal messages and evidence bodies, loop locators and protection safeguards.
- `plans/changes/findings-no-abs-paths/plan.md` — replace pending ledger entries when tests exist and record phase-4 time.

## Verification command

```sh
make verify
```

## Criterion ledger

- 1: tests/test_stage2.py::test_repair_findings_use_neutral_answer_locator — an absolute locator or wrong evidence file appears.
- 2: tests/test_stage2.py::test_repair_findings_use_neutral_loop_locator — the locator contains the absolute state root or wrong key.
- 3: tests/test_stage2.py::test_findings_neutralize_configured_and_realpath_roots — a configured or symlink-resolved root survives.
- 3: tests/test_stage2.py::test_draft_failed_call_findings_neutralize_paths — a failed draft call writes an absolute home path into findings.
- 4: tests/test_stage2.py::test_findings_neutralize_longest_path_at_boundaries — a nested root gets the wrong marker, punctuation or a newline prevents a match, or a longer name or unrelated prefix changes.
- 4: tests/test_stage2.py::test_findings_neutralize_path_start_boundaries — assignment, path-list or file URI paths remain absolute, or a root embedded inside another path changes.
- 5: tests/test_stage2.py::test_findings_neutralize_equal_roots_by_precedence — a lower-precedence marker wins.
- 6: tests/test_stage2.py::test_findings_neutralize_available_roots_when_one_is_missing — failure to determine one root stops writing or leaves another unchanged.
- 7: tests/test_stage2.py::test_path_neutralization_preserves_diagnostics_protection — a secret survives or a blocking rule is bypassed.
- 8: tests/test_stage2.py::test_saved_answer_preserves_local_paths — a path in the secret-redacted answer is rewritten.
- 9: tests/test_stage2.py::test_repair_retains_each_attempt_answer — evidence is missing or differs from the saved answer.
- 9: tests/test_stage2.py::test_neutral_locator_preserves_evidence_safeguards — evidence is unprotected, overwritten or accepted through an alias.
- 10: tests/test_stage2.py::test_retry_and_terminal_paths_remain_unchanged — a path or evidence locator is neutralized outside findings.
- 11: tests/test_stage2.py::test_reviewer_authored_findings_remain_verbatim — spec-review or phase-6 review rewrites a reviewer path.
- 12: tests/test_stage2.py::test_release_loop_preserves_carried_text — a runner failure path or other carried record text changes.
- 13: tests/test_stage2.py::test_findings_neutralize_before_quote_cut — a root crossing the cut leaves a username fragment.
- 14: tests/test_stage2.py::test_neutralized_whole_lines_survive_quote_cut — a long exempt scope line or fixed-lines claim is cut.

## Not touched

Historical files, retry prompts, terminal messages, saved evidence bodies, verbatim reviewer text from spec-review and phase-6 review, all release-loop output, and unrelated temporary paths remain outside scope. No held path needs an orchestrator bootstrap edit.

## Runner route — 2026-12-02

Stage-1 route: implement · model claude-sonnet-5-5 · reason: two Flash post-run checks failed.

## Time used

2026-12-01 21:14:12–21:15:57 UTC, 105 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 21:50:15–21:51:53 UTC, 97 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 22:00:07–22:01:41 UTC, 95 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 22:11:17–22:13:14 UTC, 117 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-01 22:15:27–22:58:58 UTC, 2611 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-01 22:59:11–23:16:04 UTC, 1013 s — implement · attempt 2 · route flash-repair · model glm-5.3-flash · rejected · measured by the runner
2026-12-01 23:16:17–23:39:53 UTC, 1415 s — implement · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-02 15:22:55–15:48:20 UTC, 1525 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-02 16:28:42–16:52:01 UTC, 1398 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
2026-12-02 18:29:58–18:54:50 UTC, 1493 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure · measured by the runner
