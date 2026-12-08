---
title: "Plan — identity-window-from-anchor-date"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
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

1. Change `scripts/adoption.py`: read the date together with the configured commit from the same selected record, validate it as a calendar date, and raise a named `NotRecorded` fault for a missing or invalid date when a commit is named. Preserve absent-commit skip and checkout/main/origin-main selection; never fall back from a configured but invalid record. Carry the date in `AnchorRecord`.
2. Change `tests/test_repo_settings.py`: pass the selected date into the existing one-pass history reader; read each Git author timestamp as an absolute instant and compare it with midnight UTC on the date, while retaining the entire unfiltered `anchor..HEAD` log and count integrity check before filtering by date and decision path. Keep merge exclusion, identity/trailer checks and named skip behavior. Use real temporary Git histories, including an old branch merged after the anchor, boundary instants, offsets and author/committer dates on opposite sides. Adjust existing fixtures and call sites so their dates are deterministic and in scope, and retain their original fault coverage.
3. Change `tests/test_adoption.py`: give the origin-main fixture a valid date and test date validation, absent-anchor behavior, fallback and selection of commit and date from the same record. Exercise missing, malformed and impossible dates, including invalid checkout and fallback records.
4. After the accepted implementation attempt, the orchestrator changes the held `docs/governance/regelwerk.md`: qualify the blocking rule with the recorded anchor and UTC author-date boundary and add a dated history entry explaining the narrowing and the accepted author-date manipulation limit. Preserve earlier history; this is a decision pull request. The implement attempt does not edit this file.

Do not change `decisions/adoption.yaml`, the roster, trailer policy, archived `plans/changes/commit-identity/`, or any other paths. No design or ADR is due for this bounded change.

## Verification

```sh
python3 -m pytest tests/test_adoption.py tests/test_repo_settings.py tests/test_this_repository_adoption.py -q
python3 scripts/jobs.py start -- make verify
```

## Criterion ledger

- 1: not yet written tests/test_repo_settings.py::test_old_branch_commits_before_anchor_date_are_excluded — an old violating branch commit merged after the anchor is reported.
- 2: not yet written tests/test_repo_settings.py::test_anchor_date_boundary_checks_identity_and_trailers — a violation at midnight UTC or later is omitted.
- 3: not yet written tests/test_repo_settings.py::test_window_uses_author_instant_in_utc — the committer time or local calendar date decides inclusion.
- 4: not yet written tests/test_adoption.py::test_configured_anchor_requires_valid_date — missing or invalid dates pass or skip without a named fault.
- 5: not yet written tests/test_adoption.py::test_anchor_fallback_keeps_commit_and_date_together — an absent anchor fails, or the selected main record's commit and date are not both used.
- 6: not yet written tests/test_repo_settings.py::test_date_filter_preserves_history_read_faults — malformed or incomplete unfiltered history is accepted after filtering.
- 7: not a test — phase-6 review reads the rule and its new history entry against the UTC author-date boundary; an unqualified promise fails review.

## Explore route

Explore used Stage 1, route `haiku`, model `claude-haiku-5-5`, on 2026-12-08; the reason Stage 2 was off is not recorded in `research.md`.

## Time used

2026-12-08 20:55:55–20:58:28 UTC, 153 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
