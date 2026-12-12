---
title: "Plan — codeowners-coverage"
status: accepted
implementation_status: done
date: 2026-11-29
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-5ane.25
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, gates]
---

# Plan — codeowners-coverage

```text
For you:     Each decision path has an effective named owner and missing coverage blocks verification.
Done when:   Coverage and planted-fault checks pass, the kit probe runs the check, the valve is closed, and make verify is green.
Appetite:    Three hours of phase 4 including repairs; stop at the limit.
Not now:     Required code-owner approvals, provenance reclassification, or a separate valve test.
Pre-mortem:  suppose it failed: most likely because the kit probe cannot satisfy instance-specific ownership.
Starts unless you say stop.
```

## Build sequence

A bounded change has no design phase or ADR.

1. In `tests/test_repo_settings.py`, add the named module-level coverage enforcer and isolated planted-fault tests. Read strict human-decided prefixes and non-null role handles from local `provenance.yaml`; choose the first CODEOWNERS file in GitHub's order, accept equivalent root-anchored own patterns, multiple owners and trailing comments, and check last-match overrides against the owner named by the own entry; allow later entries retaining that owner. Fail on empty or malformed decision-path sets. Exercise directory descendants as well as file paths and do not call the GitHub API.
2. In `scripts/kit/probe.py`, replace the copied `provenance.yaml` role handles in the temporary probe with a different handle and write its owners file; require the enforcer to have actually passed, including rejecting a skip or exemption. In `tests/test_kit.py`, test these inputs and the skip and exemption faults. Keep `.github/CODEOWNERS` as repository-specific content; `scripts/kit/manifest.yaml` needs no owners-file exception.
3. In `scripts/ramp_valves.py`, close the `codeowners-here` valve with a dated comment. After the accepted implementation attempt, the orchestrator creates held `.github/CODEOWNERS` with an own entry for each reserved prefix and the local roster handle, and updates held `templates/repo-settings.md` with guidance to set the instance roles first and then create its owners file from that roster. The attempt must not edit held paths.
4. The orchestrator commits the held `docs/governance/regelwerk.md` edit on this branch after the implement attempt is accepted (maintainer, 2026-12-04, decisions.md Q-1): raise RB-M7 to level 4, name the enforcer, retain its applicability, and update version and all four history lines, including the travelling template and lakeswitch's existing boundary. Land it with the valve closure. The orchestrator prepares the decision pull request and tests the combined patch; the maintainer decides its merge.
5. Update the ledger as tests are written. The runner records evidence in `plans/changes/codeowners-coverage/findings.md`; regenerate `plans/INDEX.md` if required. No file is deleted. Do not edit `provenance.yaml` or `decisions/gates.yaml`, change approval requirements, or add a separate due-valve test.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_repo_settings.py tests/test_ramp_valves.py tests/test_regelwerk.py tests/test_kit.py
python3 scripts/jobs.py start -- make verify
```

Check the detached job's exit with `python3 scripts/jobs.py list` before phase 6. Plant an uncovered decision path and run the same `make verify` entry point to confirm it exits nonzero; restore the fixture before the final green run.

## Criterion ledger

- 1: tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path — missing own entry or roster owner passes.
- 1: tests/test_repo_settings.py::test_codeowners_equivalent_patterns_and_roster — equivalent patterns, multiple owners or trailing comments are rejected, or an unknown owner passes.
- 1: tests/test_repo_settings.py::test_codeowners_empty_roster_goes_red — an empty roster passes or a populated roster fails.
- 2: tests/test_repo_settings.py::test_codeowners_later_override_goes_red — a later pattern takes the owner away and passes, or retaining the same owner fails.
- 3: tests/test_repo_settings.py::test_codeowners_missing_entry_goes_red — a catch-all hides an omitted own entry.
- 4: tests/test_repo_settings.py::test_codeowners_new_decision_path_goes_red — an uncovered added prefix passes.
- 5: tests/test_repo_settings.py::test_codeowners_missing_file_goes_red — a missing file passes.
- 6: tests/test_repo_settings.py::test_codeowners_file_precedence — a lower-priority file determines the result.
- 7: not a test — run `make verify` with an uncovered decision path and check for a nonzero exit; a zero exit refutes it.
- 8: not a test — rule-set and ramp-valves gates plus review of the rule row and closure reject a wrong level, enforcer or remaining valve.
- 9: tests/test_kit.py::test_codeowners_coverage_in_empty_instance — the probe uses the source owner, skips or exempts the enforcer, or does not pass it.
- 10: not a test — phase-6 review reads the travelling repository-settings guidance for instance-specific setup.

- 11: tests/test_repo_settings.py::test_codeowners_empty_or_malformed_decision_paths_go_red — empty or malformed paths pass.

## Runner route — 2026-12-07

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-11-29 22:24:19–22:26:17 UTC, 118 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 02:48:50–02:51:15 UTC, 145 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 03:58:45–04:00:28 UTC, 103 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-07 04:03:38–04:06:06 UTC, 148 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-07 04:06:21–04:06:47 UTC, 26 s — implement · attempt 2 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 08:13:35–08:20:02 UTC, 387 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 08:20:23–08:30:22 UTC, 599 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 08:30:39–08:43:19 UTC, 760 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_check_adr_answers.py`, `tests/test_check_criterion_ledger.py`, `tests/test_commit_hook_stamp.py`, `tests/test_kit.py`, `tests/test_kit_probe.py`, `tests/test_lock.py`, `tests/test_repo_settings.py`, `tests/test_research_currency.py`, `tests/test_touch_map.py`, `tests/test_venv_guard.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `leerprobe` (block), `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-07 09:17:33–09:18:35 UTC, 62 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-07 09:18:52–09:20:02 UTC, 70 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_repo_settings.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
