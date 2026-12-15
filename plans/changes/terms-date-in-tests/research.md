---
title: "Research — terms-date-in-tests"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-r5nb
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-15", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# terms date in tests — Research

## Topic (bead coding-harness-r5nb)

> Measured 2026-12-14 23:02 UTC: three tests in tests/test_stage2_swarm.py took longcat-2.0 from the real model-endpoints.yaml with the real date; its data terms ended that day, so they fail on main from 2026-12-15 on (3 red with stage2.terms_today set to 2026-12-15, 4 green with 2026-12-14). Pull request 586 swaps the example model to glm-5.3-flash (valid until 2027-01-05), which only moves the date. Fix at the root: these tests pin the terms date or use the synthetic records of tests/terms_fixtures.py. Not searched completely: which other tests depend on a real valid_until; next known dates 2026-12-31 (deepseek-v4.1-flash) and 2027-01-05. P2 is the night session's default, not the maintainer's word. Class: bounded.

Stage-2 call, 2026-12-15: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1715 files, 8223 commits, 12 rules.

## Runner exploration — 2026-12-15

Exploration for `terms-date-in-tests` (bead coding-harness-r5nb) is done. This is the explorer's report for `research.md`; I did not edit any file, and the runner writes that file. I also could not run the test suite (my tools are read-only), so the failure claim below comes from reading the code, not from a test run.

## What exists today

**The change folder** (`plans/changes/terms-date-in-tests/`) holds only `research.md`, a skeleton with the bead's topic text. It was dated 2026-12-15 and marked `provenance: human-written`. The topic text cites a measurement from 2026-12-14 23:02 UTC: three tests in `tests/test_stage2_swarm.py` fail on the real date (3 red with `stage2.terms_today` set to 2026-12-15, 4 green with 2026-12-14). I did not reproduce that measurement.

**The expiring data** is in `model-endpoints.yaml`, entry `opencode-go`, model `longcat-2.0`: `valid_until: "2026-12-14"` (lines 233–236). Its purposes are `[research]` only. The other dated Go models read in the same file are `glm-5.3-flash` (`2027-01-05`, line 246) and `mimo-v2.6-pro` (`2027-01-09`, line 226). The topic's note about `2026-12-31` for `deepseek-v4.1-flash` is not checked here.

**The terms clock** is `terms_today()` in `scripts/stage2.py` (line 2421). It is a UTC seam that tests pin via `monkeypatch.setattr(stage2, "terms_today", ...)`. Admission runs through `model_admission.terms_problem` and is called from `scripts/stage2.py`, `scripts/stage2_availability.py` and `scripts/stage2_research_run.py`. `docs/adr/0022-paid-model-terms-expire.md` records the expiry rule.

**The shared synthetic record** is `admissible_terms()` in `tests/terms_fixtures.py`. Its default `valid_until` is `"2099-01-01"`, and its docstring says that "no field is read from the repository's real `model-endpoints.yaml`". The check that it admits a record is `tests/test_terms_fixtures.py`.

**The swarm test fixture** is in `tests/test_stage2_swarm.py`, lines 584–608. It copies the real `model-endpoints.yaml` into a temporary root. It then replaces the terms of every model in the module constants `REPOSITORY_SEATS` (lines 84–88) and `ONLINE_SEATS` (lines 89–93) with `admissible_terms(...)`, keeping only a live `anfragen_5h`. The Z.ai entry `glm-coding-plan` gets a synthetic far-future record too. Its comment says the seats "inherit no live expiry".

## Where the failure comes from (by reading)

- `REPOSITORY_SEATS` and `ONLINE_SEATS` do **not** include `longcat-2.0`. The fixture therefore never replaces its real record, which expires 2026-12-14.
- Three tests set `longcat-2.0` after the fixture has run:
  - `test_finders_use_the_repository_seat_selection`, line 879 (repository seat 2)
  - `test_online_topics_use_the_three_online_seat_selections`, line 2602 (online seat 3)
  - `test_selection_is_frozen_for_the_run_and_recorded`, lines 2616–2621 (online seat 3, marked as substitute)
- This matches the bead's count of three. Once the real `valid_until` is past, the swarm run should refuse `longcat-2.0` through the same admission path. That path has not been run here, so the refusal is inferred.
- Other tests can reach the real record in the same way, so the set of affected tests is not closed. `tests/test_stage2_swarm.py` line 3465 (`_selection(substitute=True)`) names `longcat-2.0` but reads the real declaration only to check identities. It is unclear whether it reaches admission.

## What is unclear

1. Whether the three failures reproduce today. I could not run `make verify` or the tests.
2. Which other tests depend on a real `valid_until`. The grep of `tests/` found 24 files that read `model-endpoints.yaml`. I did not open them one by one.
3. Whether `terms_today` is pinned in `tests/test_stage2_swarm.py`. It is not, from a grep for `terms_today` in the file. The 2026-12-15 failure therefore depends on the real date, as the bead says.
4. Whether `longcat-2.0` has any other users outside the test files. `model-endpoints.yaml` line 448 records that longcat left the Flash swarm on 2026-11-13. I did not check whether it stayed in any declared seat.

## Files a change on this topic would touch (fact, not design)

- `tests/test_stage2_swarm.py`: the fixture (lines 584–608), the module constants (84–93) and the three tests (879, 2602, 2616).
- `tests/terms_fixtures.py`: the shared builder that the fixture calls.
- `model-endpoints.yaml`: the `longcat-2.0` record. Changing it is a data decision, not a test change.
- Other test files that read the real declaration, if the closure check finds more.

## Notes on the phase

- The explorer's tools are read-only, so the `prepare-explore` and `explore` runner commands and the leak check were not run from here. The orchestrator runs those.
- The `neighbours:` header required by the swarm and the research-handoff gate is not in the skeleton. For a `bounded` change the swarm does not run, so this is noted, not a blocker.
- Nothing here is a recommendation. The fix choice (pin the date, use the synthetic record, or change the example model) is for the interview and spec.
