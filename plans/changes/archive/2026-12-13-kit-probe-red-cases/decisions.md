---
title: "Decisions — kit-probe-red-cases"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-f921
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — kit-probe-red-cases

## SKIP · interview

status: skipped
reason: bounded bug with a fixed scope in the bead — two named test cases are red in the kit probe's throwaway repository; either they become independent of this repository's inventory or they get a declared reason. The maintainer made it part of the proof's preparation on 2026-12-07 (direction decision, bead notes); no choice is left for an interview.

## Spec review round 1 — settled as details (orchestrator, 2026-12-07)

- **[DETAIL] S-1:** a skip is no third way out. A case that is skipped in the throwaway repository counts as absent from the probe's case map and refutes criterion 1; the two ways are a test that carries, or a declared reason.
- **[DETAIL] S-2:** the probe is measured in both forms on the same commit and both results are recorded: the `leerprobe` gate form (the interpreter exported as an absolute `PYTHON`, as `make verify` and CI run it) and the bare form with `PYTHON` unset. The criterion is judged on the gate form and on the bare form under an interpreter that meets the repository's floor (3.12). A bare run under an interpreter below the floor is recorded with its interpreter and is no refutation.
- **[DETAIL] S-3:** if the declared-reason route is taken, `DECKEL` may be raised in plain view with a dated comment, as the comment above it prescribes.
- **[DETAIL] S-4:** if the measured cause lies in a file that travels with the kit, or fits none of the declared reasons, the change stops there: the cause goes into this change's research and the bead's notes for the maintainer; no exemption hides it and the scope is not widened silently.
- **[DETAIL] S-5:** if a fresh probe shows both cases green in the forms of S-2, the change delivers the recorded measurement and the cause of the earlier red result and no code; the pull request closes the bead with these artefacts.
- **[DETAIL] S-6:** the failure messages and the cause are written into `research.md` (a dated measurement section); a declared reason also names the cause in the comment at its `REIST_NICHT` entry.
- **[DETAIL] S-7:** the probe is measured at the branch base before any change and at the pull request's head after it; both commits are named with their results.
- **[DETAIL] S-8:** criterion 2 is shown on a fixture tree the tests build themselves (the precedent at `tests/test_ci.py`, the runner tests); the existing non-empty guards stay.
- **[DETAIL] S-9:** a probe failure unrelated to the two cases is recorded and gets a bead of its own; this change does not repair it. If it keeps `make verify` red, the change stops and reports it to the maintainer.
- **[DETAIL] S-10 (after the measurement of 2026-12-07 in `research.md`):** the cause lies in the probe, not in a gate or the runner: it does not hand its own interpreter to the suite it starts. The remedy is in `scripts/kit/probe.py` — the child environment carries `PYTHON` set to the probe's own interpreter when the caller set none — with a test that fails without it. No `REIST_NICHT` entry and no cap change. S-4 does not apply: `scripts/verify_all.sh` is unchanged.

## Spec review round 2 — settled as details (orchestrator, 2026-12-07)

- **[DETAIL] S-11:** the probe's output is not changed. Presence and outcome of the two named cases (criterion 1) are shown by the recorded measurement, which reads the case map in process — one call of the probe's own run function that prints the two cases' outcomes; in the ledger criterion 1 is "not a test". Criterion 5's "result" covers each named case's presence and outcome, the exit status and the verdict.
- **[DETAIL] S-12:** an empty `PYTHON` counts as unset, as `scripts/verify_all.sh` treats it: the probe hands its own interpreter down. A relative `PYTHON` is handed down absolute, resolved where the caller stood. "Preserves" in criterion 3 means the same interpreter, not the same string.
- **[DETAIL] S-13:** "the interpreter running the probe" is the one that runs after the venv guard (`sys.executable`). A measurement records both the command that was invoked and `sys.executable`; criterion 1 is judged on `sys.executable`.
- **[DETAIL] S-14:** the head measurement is taken at the last code commit and recorded in a following documentation commit that names it. A later repair that changes code is measured again; one that changes only documents is not.
- **[DETAIL] S-15:** "the original result" is form C at the branch base `122dfd932`. The failure messages are reproduced by hand at the base — `bash scripts/verify_all.sh --list` with `PYTHON` unset in a copy of the kit without `.venv` — and recorded; "unavailable" is accepted only with the command that was tried.
- **[DETAIL] S-16:** S-8 is withdrawn. With the cause in the probe (S-10) the two tests of `tests/test_ci.py` are not changed, so the criterion on a fixture runner list (criterion 4 of the redraft) is dropped. Criteria 2 and 3 are shown by unit tests that double `subprocess.run`, as `tests/test_kit_probe.py` already does.

## Spec review round 3 — settled as details for the final draft (orchestrator, 2026-12-07)

- **[DETAIL] S-17:** a bare name (`PYTHON=python3`) is no relative path: it is handed down unchanged and stays a PATH lookup in the child, as `scripts/verify_all.sh` and `choose_interpreter` treat it. Only a value that contains a slash and is not absolute is made absolute.
- **[DETAIL] S-18:** "made absolute" means joined to the caller's working directory, nothing more. Symbolic links are not resolved: a virtual environment's `bin/python3` keeps its path, so the child still runs inside that environment.
- **[DETAIL] S-19:** the bare measurement that counts is form C at the head — `python3.12 scripts/kit/probe.py --strict` with `PYTHON` unset, the interpreter after the guard at 3.12 or newer — with both named cases present and green; that run is required. A bare run under an interpreter below the floor may be recorded beside it and shows nothing.
- **[DETAIL] S-20:** the reproduction of the failure messages uses form C's environment: the first `python3` on PATH is one without PyYAML (3.9.6 on the measuring machine). The record names that interpreter (`command -v python3` and its version) with the command.
