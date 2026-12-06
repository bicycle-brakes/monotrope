---
title: "Plan — stale-claims"
status: draft
implementation_status: none
date: 2026-12-06
last_reviewed: 2026-12-06
updated: 2026-12-06
supersedes: null
superseded_by: null
bead: coding-harness-3npe
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-06"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, beads, night-run]
---

# Plan — stale-claims

```text
For you:     Stale claimed work and parked lanes become visible when sessions start, at night and in handovers.
Done when:   Stale, parking, lane-limit and handover regressions pass and make verify is green.
Appetite:    Three hours of phase 4 including repairs; stop at the limit.
Not now:     Automatic cleanup, a new scheduler or changes to tracker ownership.
Pre-mortem:  suppose it failed: most likely because incomplete branch data was mistaken for a clean result.
Starts unless you say stop.
```

## Build sequence and files

This plan is provisional: resolve the open decision in `spec.md` before phase 4; do not infer how parked work counts or how it is identified. The night heartbeat is an orchestrator routine, not an independent daemon. The existing tracker single-writer rules still govern all writes.

1. In `scripts/stale_claims.py` create one read-only stale-claim check shared by session start and the night wake. Use tracker records and branch association consistent with the registry; compare the latest associated branch commit with the current time, distinguish no branch from failed reads, and report titles and identities. Inspect the existing registry branch matching before reusing it; do not infer a branch from an unrelated name. If association or tracker data cannot be established reliably, report the uncertainty, not a clean result.
2. In `scripts/new_change.py` integrate the configured lane limit, the single-use explicit exception with its recorded reason and visible oldest-lane parking, and the coupled branch, folder and claim creation; handle failures without a stranded claim. In `scripts/stale_claims.py` provide the shared authorised parking operation that records the branch and sets the bead open; do not bypass `tools/bd` or tracker writer ownership. Finalise the counting and parked-lane identification only after the open decision.
3. Add `tests/test_stale_claims.py` and `tests/test_new_change_claims.py` for the criterion ledger, using isolated tracker and Git fixtures, including failed reads and partial writes. Add coverage in `tests/test_hook_behaviour.py` for the session-start and handover interfaces.
4. After the accepted attempt, the orchestrator edits held `tools/claude-code/hooks/beads-start.sh` to invoke the shared read-only check within the existing bounded hook and surface failures; held `tools/claude-code/hooks/handover.sh` and `tools/claude-code/skills/handover/SKILL.md` to list all in-progress beads; and `docs/WORKFLOW.md` to use the same check at each night wake, the parking operation and the single lane-start entry point. The orchestrator updates `tools/claude-code/README.md` if the maintained display instructions require it and reinstalls through `tools/claude-code/install.sh` where applicable. These held paths are never assigned to the implementation attempt.

No existing file is deleted. Do not edit tracker records as test fixtures in the real tracker, clean up old branches, create a scheduler, or change tracker ownership. This bounded change has no design or ADR.

## Verification

```sh
.venv/bin/python3 -m pytest -q tests/test_stale_claims.py tests/test_new_change_claims.py tests/test_hook_behaviour.py
make verify
```

Run the full verification through `python3 scripts/jobs.py start -- make verify` as required by the repository. The test command is targeted; the full run is the phase-5 gate.

## Criterion ledger

- 1: not yet written tests/test_stale_claims.py::test_start_reports_stale_and_branchless_claims — a stale or branchless claim is missed, or a fresh branch is flagged.
- 2: not yet written tests/test_stale_claims.py::test_wake_uses_same_stale_check — wake and start differ on identical data.
- 3: not yet written tests/test_stale_claims.py::test_incomplete_reads_are_visible — a failed tracker or Git read looks empty and clean.
- 4: not yet written tests/test_stale_claims.py::test_parking_opens_bead_and_records_branch — status or branch note is missing.
- 5: not yet written tests/test_hook_behaviour.py::test_handover_lists_all_in_progress_beads — a bead outside active lanes is missing.
- 6: not yet written tests/test_new_change_claims.py::test_lane_creation_couples_claim_branch_and_folder — a failed creation leaves an orphan claim.
- 6: not a test — phase-6 review checks the documented lane-start entry point.
- 7: not yet written tests/test_new_change_claims.py::test_limit_refuses_and_names_parked_lanes — a lane starts at the limit or parked lanes are absent from the refusal.
- 8: not yet written tests/test_new_change_claims.py::test_explicit_exception_records_reason_and_parks_oldest_once — an unapproved or reusable exception succeeds, the reason is lost, or the oldest lane is not visibly parked.

## Explore route

Stage-1 route: explore · model claude-haiku-5-5 · reason: not recorded in `research.md`.

## Time used

2026-12-06 22:34:06–22:36:46 UTC, 160 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
