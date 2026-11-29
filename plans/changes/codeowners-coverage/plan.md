---
title: "Plan — codeowners-coverage"
status: draft
implementation_status: none
date: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-11-29
supersedes: null
superseded_by: null
bead: coding-harness-5ane.25
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, gates]
---

# Plan — codeowners-coverage

```text
For you:     Each decision path has a named owner and missing coverage is detected.
Done when:   Coverage and planted-fault checks pass, the valve is closed, and make verify is green.
Appetite:    Three hours of phase 4 including repairs; stop at the limit.
Not now:     Required code-owner approvals, provenance reclassification, or a separate valve test.
Pre-mortem:  suppose it failed: most likely because the kit copy cannot satisfy the source repository's owner entries.
Starts unless you say stop.
```

## Build sequence

Do not start implementation until the open enforcement-level decision in `spec.md` is answered. A bounded change has no design phase or ADR.

1. In `tests/test_repo_settings.py`, add `test_codeowners_covers_every_human_decided_path`, derive reserved prefixes from `provenance.yaml`, and check exact entries with owners in `.github/CODEOWNERS`; add isolated planted-fault tests for absent entries, catch-all-only coverage, new reserved prefixes and a missing file. Do not rely on GitHub API access.
2. The orchestrator creates held path `.github/CODEOWNERS` after the accepted attempt, with one exact entry per reserved path and the current roster handle `@MPAdesso`. The orchestrator updates held `templates/repo-settings.md` with instance-specific ownership setup if needed by the kit. The implement attempt must not edit either held path.
3. In `scripts/kit/manifest.yaml` and `scripts/kit/probe.py`, arrange for the empty-instance probe to receive suitable instance-specific coverage inputs without importing the source repository's owner identity; update `tests/test_kit.py` to check the probe outcome. Inspect existing kit conventions before choosing the precise placement.
4. In `scripts/ramp_valves.py`, remove the `codeowners-here` valve and record its closure. The orchestrator updates the held human-decided path `docs/governance/regelwerk.md` in the same accepted change: replace the valve with the enforcer, use the maintainer's answered level, and follow its version and history rules. Re-run the targeted tests after the bootstrap edits.
5. Update this plan's ledger when new tests exist. The runner records evidence in `plans/changes/codeowners-coverage/findings.md`; the orchestrator regenerates `plans/INDEX.md` if required. No file is deleted. Do not edit `provenance.yaml` or `decisions/gates.yaml`, nor alter GitHub approval requirements.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_repo_settings.py tests/test_ramp_valves.py tests/test_regelwerk.py tests/test_kit.py
python3 scripts/jobs.py start -- make verify
```

Check the detached job's exit with `python3 scripts/jobs.py list` before phase 6.

## Criterion ledger

- 1: not yet written tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path — an uncovered reserved prefix or ownerless entry passes.
- 2: not yet written tests/test_repo_settings.py::test_codeowners_missing_entry_goes_red — a catch-all hides an omitted exact entry.
- 3: not yet written tests/test_repo_settings.py::test_codeowners_new_decision_path_goes_red — an uncovered added reserved prefix passes.
- 4: not yet written tests/test_repo_settings.py::test_codeowners_missing_file_goes_red — a missing file passes.
- 5: not a test — the existing ramp-valves and rule-set gates reject the due or orphaned valve and invalid enforcer reference.
- 6: not yet written tests/test_kit.py::test_codeowners_coverage_in_empty_instance — the empty-instance probe lacks instance-specific coverage inputs.

## Time used

2026-11-29 22:24:19–22:26:17 UTC, 118 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
