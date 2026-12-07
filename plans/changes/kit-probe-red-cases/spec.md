---
title: "Spec — kit-probe-red-cases"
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
tags: [spec, kit]
class: bounded
appetite: 2
adr_files: []
neighbours: []
---

# Spec — kit-probe-red-cases

The kit probe accounts for the two named runner-list tests without hiding a loss of coverage (bead coding-harness-f921). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- On 2026-10-27 at `origin/main` commit `6342532b`, the kit probe blocked on two red cases without declared reasons: `tests.test_ci::test_runner_reports_what_it_cannot_run` and `tests.test_ci::test_the_runner_still_admits_what_it_cannot_do_at_all` (`research.md`, Topic).
- The 2026-12-07 exploration did not run the probe or establish the cause; both tests read this repository's gate inventory and check the runner's list (`research.md`, Runner exploration).

## Acceptance criteria

1. When the kit probe measures its throwaway repository, each of the two named cases is collected and either passes or is red with a valid, applicable declared reason.
   *Refuted by:* either case is absent, or is red without an applicable reason.
2. When a runner list omits a gate that the runner cannot run locally, the tests covering that behavior fail.
   *Refuted by:* a list concealing such a gate passes the relevant coverage.
3. If a named case is declared non-travelling, its reason reflects the measured cause and the probe's existing reason rules and cap remain enforced.
   *Refuted by:* an unsupported reason, a passing or absent exempted case, or an unenforced cap is accepted.

## Non-goals

- Repairing unrelated probe failures or changing the kit's file roles.
- Changing the runner's behavior, the reason vocabulary, or the probe's policy for other cases.

## Protected areas

The kit manifest and gate definitions stay unchanged: the scope is the two tests and their accounting, not what the kit carries or which gates exist.

## Definition of Done

- `make verify` green, and a fresh kit probe records both named cases and their outcomes at the measured commit.
- No documents, models or architecture decision records move with the code beyond this change's artifacts.
- The protected areas remain untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-f921` and its last commit carries `Closes-Bead: coding-harness-f921`.

## Open decisions

[DETAIL] Determine the cause before choosing between portable tests and a justified exemption: the bounded task explicitly permits both, and the measured failure determines which is appropriate. A two-hour phase-4 appetite bounds this small investigation and repair.
