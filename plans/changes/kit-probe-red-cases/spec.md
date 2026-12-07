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

- On 2026-10-27 at `origin/main` commit `6342532b`, the kit probe blocked on two unexplained red cases: `tests.test_ci::test_runner_reports_what_it_cannot_run` and `tests.test_ci::test_the_runner_still_admits_what_it_cannot_do_at_all` (`research.md`, Topic).
- On 2026-12-07 at branch base `122dfd932`, the probe passed with `PYTHON` exported but blocked on those two cases with `PYTHON` unset under Python 3.12. The probe did not pass its interpreter to the suite; the failure messages were not captured (`research.md`, measured forms A and C).

## Acceptance criteria

1. When the strict kit probe runs in both the gate form with an absolute `PYTHON` and the bare form with `PYTHON` unset under Python 3.12 or newer, each named case is present in the probe's case map and passes.
   *Refuted by:* either case is absent, skipped, or red in either form.
2. When the caller leaves `PYTHON` unset, the probe's child suite receives the interpreter running the probe as `PYTHON`.
   *Refuted by:* the child receives no `PYTHON` or a different interpreter.
3. When the caller sets `PYTHON`, the probe preserves that value for the child suite.
   *Refuted by:* the child receives a changed or missing value.
4. When a fixture runner list conceals a gate that cannot run locally, each named runner-list test fails, with its non-empty guard retained.
   *Refuted by:* either test passes the concealed gate or accepts an empty set of such gates.
5. When the base and head measurements are recorded in `research.md`, each identifies its commit, invocation form, interpreter and result, and records the failure messages and cause where available.
   *Refuted by:* a measurement omits its commit, form, interpreter or result, or an available failure message or cause is unrecorded.

## Non-goals

- Repairing unrelated probe failures, changing kit file roles or runner behavior.
- Adding non-travelling reasons or changing their vocabulary or cap for these cases.

## Protected areas

The kit manifest and gate definitions stay unchanged: neither what the kit carries nor which gates exist needs to change.

## Definition of Done

- `make verify` is green. If an unrelated probe failure prevents it, record the failure, arrange a separate bead through the tracker owner, stop and report it; do not waive the gate or repair it here.
- Record both forms at the branch base and the pull request head in `research.md`, naming their commits. A bare run below Python 3.12 is recorded with its interpreter but does not refute criterion 1. Capture the original case messages if reproducible; otherwise explicitly record that they were unavailable.
- Documents moving with the code: this change's `research.md`, `spec.md`, `plan.md` and `findings.md`; no models or ADRs.
- The protected areas remain untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-f921` and its last commit carries `Closes-Bead: coding-harness-f921`.

## Open decisions

[DETAIL] Pass the probe's interpreter only when `PYTHON` is unset: the measured cause supports this bounded repair and preserving an explicit caller choice avoids changing the gate form (`decisions.md`, S-10). The two-hour phase-4 appetite bounds implementation and repair.
