---
title: "Spec — kit-probe-red-cases"
status: accepted
implementation_status: done
date: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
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

1. When the strict kit probe runs in the gate form with an absolute `PYTHON` and in the bare form using `python3.12` with `PYTHON` unset, each named case is present and passes in its case map with the interpreter after the venv guard (`sys.executable`) at Python 3.12 or newer.
   *Refuted by:* either case is absent, skipped, or red in either qualifying form. The measurement reads the case map in process without changing probe output.
2. When `PYTHON` is absent or empty, the probe's child suite receives the interpreter running the probe after the venv guard as `PYTHON`.
   *Refuted by:* the child receives no `PYTHON` or a different interpreter.
3. When `PYTHON` is non-empty, the probe's child suite receives the caller's value, except that a non-absolute value containing a slash is joined to the caller's working directory without resolving symbolic links.
   *Refuted by:* a bare name changes, an absolute value changes, a relative path remains relative or resolves symbolic links, or the child receives no value.
4. When the base and last code commit are measured, `research.md` records each form's invoked command, post-guard `sys.executable`, commit, each named case's presence and outcome, exit status, and verdict.
   *Refuted by:* any field is missing for either form or commit, or a later code repair is not measured again. Documentation-only commits do not require a new measurement.
5. When the original failure at base `122dfd932` is investigated, `research.md` records its cause and the messages reproduced by running `bash scripts/verify_all.sh --list` with `PYTHON` unset in a copy of the kit without `.venv`, using form C's environment with a first `python3` on `PATH` that lacks PyYAML, and records that interpreter's `command -v python3` and version.
   *Refuted by:* the cause, messages, command, interpreter path or version is missing, or the reproduction uses an interpreter that has PyYAML.

## Non-goals

- Repairing unrelated probe failures, changing kit file roles or runner behavior.
- Adding non-travelling reasons or changing their vocabulary or cap for these cases.

## Protected areas

The kit manifest and gate definitions stay unchanged: neither what the kit carries nor which gates exist needs to change.

## Definition of Done

- `make verify` is green. If an unrelated probe failure prevents it, record the failure, arrange a separate bead through the tracker owner, stop and report it; do not waive the gate or repair it here.
- Record both forms at the branch base and the last code commit in `research.md`; record a later code repair again in a following documentation commit. The required bare head run uses `python3.12` with `PYTHON` unset and a post-guard interpreter of Python 3.12 or newer; stop and report if it cannot be run. An additional run below the floor does not refute criterion 1. Reproduce the base failure messages as criterion 5 specifies.
- Documents moving with the code: this change's `research.md`, `spec.md`, `plan.md` and `findings.md`; no models or ADRs.
- The protected areas remain untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-f921` and its last commit carries `Closes-Bead: coding-harness-f921`.

## Open decisions

[DETAIL] Treat an empty `PYTHON` as unset and join a slash-containing relative explicit path to the caller's working directory without resolving symlinks, and leave bare names as PATH lookups: this matches the runner (`decisions.md`, S-10–S-13, S-17–S-18). The required bare head measurement uses `python3.12`; the failure reproduction uses form C's PATH (`decisions.md`, S-19–S-20). The two-hour phase-4 appetite bounds implementation and repair. The fixture runner-list criterion was withdrawn because the named tests remain unchanged (S-16).
