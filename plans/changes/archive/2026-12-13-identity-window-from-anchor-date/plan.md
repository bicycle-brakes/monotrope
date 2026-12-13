---
title: "Plan — identity-window-from-anchor-date"
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-vxe6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, commit-identity]
---

# Plan — identity-window-from-anchor-date

```text
For you:     Old branch work no longer fails the commit identity check solely because it predates the anchor date.
Done when:   Boundary, timezone, malformed-date and history-fault tests pass, the rule states the boundary, and make verify is green.
Appetite:    4 hours of phase 4, repairs included — stop at the limit.
Not now:     Moving the anchor or detecting deliberately falsified author dates.
Pre-mortem:  suppose it failed: most likely because the check uses the committer date after a rebase.
Starts unless you say stop.
```

## Files and sequence

1. Change `scripts/adoption.py`: read the date together with the configured commit from the same selected record, require an unquoted YAML date, and raise a named `NotRecorded` fault for a missing or malformed date when a commit is named, including the plain-string form. Validate date presence and shape before any history skip. In the live check, apply the existing shallow, unresolvable and outside-HEAD skips before comparing the date with the anchor committer timestamp’s UTC day; the CI anchor check retains its independent resolution requirement and compares when its anchor can be checked. A mismatch is a named fault. Update `anchor_window_size` to count the same non-merge author-dated window before path filtering, retaining its off-branch skip and history-fault behavior. Preserve absent-commit skip and checkout/main/origin-main selection; never fall back from a configured but invalid record. Carry the date in `AnchorRecord`.
2. Change `tests/test_repo_settings.py`: pass the selected date into the existing one-pass history reader; read each Git author timestamp as an absolute instant and compare it with midnight UTC on the date, while retaining the entire unfiltered `anchor..HEAD` log and count integrity check before filtering by date and decision path. Keep merge exclusion, identity/trailer checks and named skip behavior. Use real temporary Git histories, including an old branch merged after the anchor, boundary instants, offsets and author/committer dates on opposite sides. Adjust existing fixtures and call sites so their dates are deterministic and in scope, and retain their original fault coverage.
3. Change `tests/test_this_repository_adoption.py`: pass the selected date to the window count and update fixtures; verify an empty dated window and the existing off-branch skip. Change `tests/test_adoption.py`: give the origin-main fixture a valid date and test date validation, absent-anchor behavior, fallback and selection of commit and date from the same record. Exercise missing, malformed and impossible dates, including invalid checkout and fallback records.
4. After the accepted implementation attempt, the orchestrator changes the held `docs/governance/regelwerk.md`: qualify the blocking rule with the recorded anchor and UTC author-date boundary and raise `version:` to 13.0.0 and append a new MAJOR §7 history entry explaining the narrowing and the accepted author-date manipulation limit; its `lakeswitch-ai:` line tells receivers to add the anchor date before updating and that an already recorded date must equal the anchor commit's committer day in UTC and be corrected with the update if it differs. Preserve entry 11.0.0 and all earlier history; this is a decision pull request. The implement attempt does not edit this file.

Do not change `decisions/adoption.yaml`, the roster, trailer policy, archived `plans/changes/commit-identity/`, or any other paths. No design or ADR is due for this bounded change.

## Verification

```sh
python3 -m pytest tests/test_adoption.py tests/test_repo_settings.py tests/test_this_repository_adoption.py -q
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: tests/test_repo_settings.py::test_old_branch_commits_before_anchor_date_are_excluded — an old violating branch commit merged after the anchor is reported.
- 2: tests/test_repo_settings.py::test_anchor_date_boundary_checks_identity_and_trailers — a violation at midnight UTC or later is omitted.
- 3: tests/test_repo_settings.py::test_window_uses_author_instant_in_utc — the committer time or local calendar date decides inclusion.
- 4: tests/test_adoption.py::test_configured_anchor_requires_valid_date — missing, quoted, malformed or impossible dates pass or skip before the history skips, or a mismatch passes when the anchor can be checked; exercise shallow, unresolvable and off-branch histories and the CI resolution requirement.
- 5: tests/test_adoption.py::test_anchor_fallback_keeps_commit_and_date_together — an absent anchor fails, or the selected main record's commit and date are not both used.
- 6: tests/test_repo_settings.py::test_date_filter_preserves_history_read_faults — malformed or incomplete unfiltered history is accepted after filtering.
- 7: not a test — phase-6 review checks both boundaries in the rule and the new MAJOR 13.0.0 entry and verifies that entry 11.0.0 is unchanged.
- 8: tests/test_adoption.py::test_anchor_window_size_uses_author_date_and_excludes_merges — an old commit or merge is counted or a boundary commit is omitted.
- 9: not a test — phase-6 review checks the new entry’s `lakeswitch-ai:` line instructs receivers to add the date before updating and to ensure an already recorded date equals the anchor commit's committer day in UTC, correcting it with the update if it differs.

## Explore route

Explore used Stage 1, route `haiku`, model `claude-haiku-5-5`, on 2026-12-08; the reason Stage 2 was off is not recorded in `research.md`.

## Runner route — 2026-12-09

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-08 20:55:55–20:58:28 UTC, 153 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 21:14:20–21:16:34 UTC, 133 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 21:37:16–21:40:01 UTC, 165 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 22:23:31–22:32:16 UTC, 524 s — implement · attempt 1 · route sonnet · model claude-sonnet-5-5 · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_archive_closed_changes.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_commit_identity_record.py`, `tests/test_explore_provenance.py`, `tests/test_repo_settings.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_this_repository_adoption.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 00:09:37–00:16:44 UTC, 426 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 00:18:16–02:34:48 UTC, 8191 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_archive_closed_changes.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_commit_identity_record.py`, `tests/test_explore_provenance.py`, `tests/test_repo_settings.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_this_repository_adoption.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 12:20:14–13:31:31 UTC, 4277 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 13:31:59–15:21:02 UTC, 6543 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/kit/manifest.yaml` is an input kind the targeted selector does not cover · measured by the runner
2026-12-09 17:57:01–18:41:24 UTC, 2663 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 18:42:10–18:42:58 UTC, 48 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-09 18:43:36–18:43:59 UTC, 23 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-09 19:17:48–19:58:32 UTC, 2444 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_archive_closed_changes.py`, `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_commit_identity_record.py`, `tests/test_explore_provenance.py`, `tests/test_repo_settings.py`, `tests/test_research_synthesis.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_this_repository_adoption.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 21:55:06–21:58:31 UTC, 205 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_adoption.py`, `tests/test_repo_settings.py`, `tests/test_this_repository_adoption.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `ruleset` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
