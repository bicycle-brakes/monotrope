---
title: "Research — kit-probe-red-cases"
status: accepted
implementation_status: done
date: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-f921
class: bounded
neighbours: []
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-07", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# kit probe red cases — Research

## Topic (bead coding-harness-f921)

> Class: bounded.
>
> Measured 2026-10-27 on origin/main (6342532b) with python3 scripts/kit/probe.py: BLOCK, 2 red cases without a declared reason - tests.test_ci::test_runner_reports_what_it_cannot_run and tests.test_ci::test_the_runner_still_admits_what_it_cannot_do_at_all; 1200 of 1244 cases carry into a foreign repository. Either the two tests are made independent of this repository's inventory, or they get a reason in probe.REIST_NICHT. Found while adding the kit templates of coding-harness-2pj7.

Stage-2 call, 2026-12-07: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1463 files, 6931 commits, 12 rules.

## Runner exploration — 2026-12-07

Research for `kit-probe-red-cases` (bead coding-harness-f921, class `bounded`). Read-only, no commands run. The runner's steps (`prepare-explore`, then `explore --availability-reported`) belong to the main conversation, so I haven't run them. Cut-off for everything below: worktree `fix/kit-probe-red-cases` at 2026-12-07.

**What exists today**

- The two red cases are real tests in `tests/test_ci.py`:
  - `test_runner_reports_what_it_cannot_run` (around line 1301).
  - `test_the_runner_still_admits_what_it_cannot_do_at_all` (around line 3351).
  Both take `gates()` from `scripts/ci_gates.py`, select the gates with `local_runnable` false, and assert that `bash scripts/verify_all.sh --list` (the `RUNNER` constant) exits 0 and names each of those gate ids. Neither test carries a skip marker.
- `scripts/kit/probe.py` runs the workflow in a throwaway repository. `_baue` copies only tracked files whose manifest role is `mechanismus`, creates the `geruest` directories, and commits. `_faelle` runs `pytest tests/` there and reads `junit.xml`. `pruefe` blocks on every red case that has no entry in `REIST_NICHT`.
- `REIST_NICHT` (`scripts/kit/probe.py`, symbol `REIST_NICHT`) holds 52 entries, which is the cap `DECKEL = 52`. The cap may only fall; raising it is a visible change with a reason in the commit (comment block above `DECKEL`). Neither of the two test names is in `REIST_NICHT`.
- The reason vocabulary is the closed tuple `GRUENDE` in the same file: `bestand-dieses-repos`, `braucht-die-vollstaendige-suite`, `braucht-ein-gate-das-hier-lebt`. The mapping rule is in the comment above `REIST_NICHT`: a claim about this repository's inventory maps to `bestand-dieses-repos`; a missing file or unmet precondition maps to `braucht-die-vollstaendige-suite`.
- `scripts/kit/manifest.yaml` gives `tests/test_ci.py` role `mechanismus` (prefix entry for `tests/test_ci.py`, reason: "die Ableitung reist; die Scriptmenge dieses Repos ist Bestand"). It gives `scripts/verify_all.sh`, `scripts/ci_gates.py`, `scripts/verify_run.py`, `scripts/verify_lock.py`, `scripts/venv_guard.py` and `scripts/verify_duration.py` the role `mechanismus`. `decisions/` as a prefix is `mechanismus` (reason: the gate file travels), with `decisions/adoption.yaml` and `decisions/answers/` carved out as `bestand`.
- `decisions/gates.yaml` contains two `action:` gates (`markdownlint-cli2-action` and `lychee-action`). The lychee gate is `placement: hosted`, so it has no local equivalent. That makes the first assertion true inside the throwaway repository too, provided the file travels.
- Earlier records of the same red: `docs/journal/handover/2026-10-23-night-run.md` (section on local `make verify`) reports both tests red under `leerprobe` on a clean checkout of `d99eb92`, with "Cause not read; no bead yet." The archived `plans/changes/archive/2026-10-05-project-lock/research.md` names the two tests as the cases added by that change.
- The probe is also cited as the `leerprobe` floor gate in `docs/research/2026-10-31-architecture-reconciliation.md` (rows T5 and G25).
- Neighbour specs that touch the same mechanism (known, not yet in the `neighbours:` header): `plans/changes/archive/2026-09-30-template-bundle/spec.md` (the `REIST_NICHT` entry rule), `plans/changes/archive/2026-10-08-rb-g7-merge-freshness/spec.md` (`REIST_NICHT` and `DECKEL` unchanged; the `leerprobe` gate).

**What is unclear**

- The cause of the two reds is not read. I have not run the probe, and my tools are read-only. Reading `scripts/verify_all.sh --list` (which execs `$PYTHON scripts/ci_gates.py --list`, with `$PYTHON` chosen from `.venv` or the first `python3` on PATH) and `ci_gates.py` did not show which step fails in a repository without `.venv`. Whether `ci_gates.py` depends on a file the kit does not carry is also not read.
- The measured numbers in the topic (2026-10-27 on origin/main `6342532b`: 2 red, 1200 of 1244 cases carry) are a cut-off that predates the 2026-12-07 cap change. They are not re-measured here.
- The `neighbours:` header is `[]`. The list above is what I know; the runner may add more from its finders.

**Which files a change would have to touch (by the two options the topic names)**

- Make the tests independent of this repository's inventory: `tests/test_ci.py` (the two test functions, plus their helper `gates()` use). No change to `scripts/kit/probe.py` is needed.
- Give them a reason: `scripts/kit/probe.py` (`REIST_NICHT`, two new entries with a reason from `GRUENDE`, and `DECKEL` raised from 52 to 54 with a dated comment, because the list is at its cap). Whichever reason is chosen must pass the mapping rule above; the closed set has no term for "the runner cannot be listed in an empty repository", which is the kind of gap the comment above `REIST_NICHT` describes.
- Either option also touches the `tests/test_ci.py` line in `scripts/kit/manifest.yaml` only if the test file's role changes; no role change is implied by either option as the topic describes them.

## Measured by the orchestrator — 2026-12-07 (detached job `20261207T183932Z-aed3f7`, branch base `origin/main` `122dfd932`)

The probe was run in three forms on the same tree:

| Form | Command | Result |
|---|---|---|
| A, gate form | `PYTHON=<abs>/.venv/bin/python .venv/bin/python scripts/kit/probe.py --strict` | exit 0, no red case |
| B, bare, PATH's `python3` (3.9.6 on this machine) | `python3 scripts/kit/probe.py --strict`, `PYTHON` unset | exit 1: the probe itself fails at import (line 42) under an interpreter below the floor |
| C, bare, floor interpreter | `python3.12 scripts/kit/probe.py --strict`, `PYTHON` unset | exit 2: `BLOCK` — 2 red cases without a declared reason |

Cause (read in the code, consistent with the three results): the probe starts the throwaway repository's suite with its own interpreter (`sys.executable`, `scripts/kit/probe.py` line 509) but hands down the caller's environment without `PYTHON` (line 505). The two cases run `bash scripts/verify_all.sh --list` inside the throwaway repository, which has no `.venv`; `verify_all.sh` then takes the `python3` on PATH that imports PyYAML, or exits 2 with "no python3 with PyYAML" (lines 53–65) — on this machine PATH's `python3` is 3.9.6. With `PYTHON` exported (form A, `make verify`, CI) the same two cases are green. `verify_all.sh` behaves as its comment says ("Whoever needs another place sets $PYTHON"); the probe is the caller that knows the interpreter and does not pass it on. The failure messages of the two cases themselves were not captured (the probe runs pytest with `--tb=no`).

## Measurement at base and head — 2026-12-07 (orchestrator, detached job `20261207T231122Z-6af66e`)

The probe runs in process (`probe.fahre()` and `probe.pruefe()`, script `measure_case.py` in the session scratchpad), so each named case's presence and outcome is read from the case map. Base is `122dfd932` (the branch base, `origin/main`); head is `7fc7dd737` (the last code commit, the accepted implement attempt). Both checkouts use the same locked `.venv`.

| Commit | Form | Invoked | `sys.executable` after the guard | `test_runner_reports_what_it_cannot_run` | `test_the_runner_still_admits_what_it_cannot_do_at_all` | Cases (red) | Verdict |
|---|---|---|---|---|---|---|---|
| base `122dfd932` | A, gate form | `PYTHON=<checkout>/.venv/bin/python .venv/bin/python` | `<checkout>/.venv/bin/python`, 3.12.15 | present, green | present, green | 1,806 (52) | no BLOCK |
| base `122dfd932` | C, bare, floor interpreter | `env -u PYTHON python3.12` | `<checkout>/.venv/bin/python3`, 3.12.15 (re-executed by the venv guard) | present, **red** | present, **red** | 1,806 (54) | **BLOCK: 2 red cases without a declared reason** |
| head `7fc7dd737` | A, gate form | as above | `<checkout>/.venv/bin/python`, 3.12.15 | present, green | present, green | 1,806 (52) | no BLOCK |
| head `7fc7dd737` | C, bare, floor interpreter | as above | `<checkout>/.venv/bin/python3`, 3.12.15 | present, **green** | present, **green** | 1,806 (52) | no BLOCK |

Form B (bare, PATH's `python3`, 3.9.6, `env -u PYTHON python3 scripts/kit/probe.py --strict`) stops at import at both commits: `ModuleNotFoundError: No module named 'yaml'`, and the venv guard cannot re-execute under 3.9 (`venv-guard: the dependency 'yaml' is missing ... run make venv`). It is recorded and shows nothing, as decided (S-19).

**Reproduction of the failure (criterion 5), at base `122dfd932`:** a kit copy built by `probe._baue()` into an empty directory (no `.venv`); the first `python3` on PATH is `/usr/bin/python3`, Python 3.9.6, which does not import PyYAML. Command: `env -u PYTHON bash scripts/verify_all.sh --list`. Output: `no python3 with PyYAML — build the locked environment with make venv, or set $PYTHON` (`scripts/verify_all.sh` exits 2 at that line; the recorded `exit 0` in the job log is the pipe's `tail`). This is the message both named cases meet in the throwaway repository when the probe hands no `PYTHON` down; with the fix the probe hands its own interpreter down and both cases are green in form C.

## Measurement with complete commands and exit statuses — 2026-12-08 (orchestrator, detached job `20261208T004405Z-01625f`; phase-6 row F-1)

Each command ran from the checkout root; `<checkout>` is the worktree of the commit named. Head is `fc256d8e86ede89bcad8fac9d962f385f1384737` (code as `7fc7dd737`, tests as `fbf309ed2`); base is `122dfd9320e91711d4e68e0284ca444d3deb7a08`.

| Commit | Command | Exit | Probe verdict |
|---|---|---|---|
| head | `PYTHON="<checkout>/.venv/bin/python" .venv/bin/python scripts/kit/probe.py --strict` | 0 | 1,754 of 1,806 cases carry (97 %), no BLOCK |
| head | `env -u PYTHON python3.12 scripts/kit/probe.py --strict` | 0 | 1,754 of 1,806 cases carry (97 %), no BLOCK |
| head | `env -u PYTHON python3 scripts/kit/probe.py --strict` (3.9.6) | 1 | stops at import: venv-guard, PyYAML missing |
| base | `PYTHON="<checkout>/.venv/bin/python" .venv/bin/python scripts/kit/probe.py --strict` | 0 | 1,754 of 1,806 cases carry (97 %), no BLOCK |
| base | `env -u PYTHON python3.12 scripts/kit/probe.py --strict` | 2 | BLOCK: 2 red cases without a declared reason; 1,752 of 1,806 carry |
| base | `env -u PYTHON python3 scripts/kit/probe.py --strict` (3.9.6) | 1 | stops at import: venv-guard, PyYAML missing |

Reproduction at base, in a kit copy built by `probe._baue()` without `.venv`, first `python3` on PATH `/usr/bin/python3` (3.9.6): `env -u PYTHON bash scripts/verify_all.sh --list` exits **2** with `no python3 with PyYAML — build the locked environment with make venv, or set $PYTHON`.

The per-case table of the section above came from an in-process reading with this script, run as `<interpreter> measure_case.py` from the checkout root (the interpreters of forms A and C as above; each run exited 0 after printing):

```python
"""Run the kit probe in process and print what criterion 4 asks for (run from a checkout root)."""
import os, sys, json
sys.path.insert(0, os.getcwd()); sys.path.insert(0, os.path.join(os.getcwd(), "scripts")); sys.path.insert(0, os.path.join(os.getcwd(), "scripts", "kit"))
import probe  # the venv guard may re-exec this process into the checkout's .venv
named = ["tests.test_ci::test_runner_reports_what_it_cannot_run", "tests.test_ci::test_the_runner_still_admits_what_it_cannot_do_at_all"]
faelle = probe.fahre()
verdict = probe.pruefe(faelle)
text = verdict.render()
print(json.dumps({
    "sys.executable": sys.executable, "version": sys.version.split()[0],
    "PYTHON (caller)": os.environ.get("PYTHON"),
    "cases": {n: ("absent" if n not in faelle else ("green" if faelle[n] else "red")) for n in named},
    "case_count": len(faelle), "red_total": sum(1 for v in faelle.values() if not v),
    "verdict_blocks": [l for l in text.splitlines() if l.startswith("BLOCK") or "red case" in l][:4],
}, indent=1))
```

## Complete record at the head — 2026-12-08 (orchestrator, detached job `20261208T014454Z-376ff4`; phase-6 row F-2)

One run records command, exit status, post-guard interpreter and each named case. HEAD `6449c255e4ba5c035ccc7a79fd500a1ce511c5a6`; the last commit touching `scripts/` or `tests/` is `fbf309ed2abb5aeb3815e64df2c33eb0db871bdd`, so the code measured is the code of the last code commit. The script `measure_case.py` is the one quoted above.

| Command (from the checkout root) | Exit | `sys.executable` after the guard | `test_runner_reports_what_it_cannot_run` | `test_the_runner_still_admits_what_it_cannot_do_at_all` | Cases (red) |
|---|---|---|---|---|---|
| `PYTHON="<checkout>/.venv/bin/python" .venv/bin/python measure_case.py` | 0 | `<checkout>/.venv/bin/python`, 3.12.15 | present, green | present, green | 1,806 (52) |
| `env -u PYTHON python3.12 measure_case.py` | 0 | `<checkout>/.venv/bin/python3`, 3.12.15 | present, green | present, green | 1,806 (52) |
