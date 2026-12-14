---
title: "Research — queue-test-red-in-probe"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-wy5q
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# queue test red in probe — Research

## Topic (bead coding-harness-wy5q)

> CI run 49286212672 (pull request 582, created 2026-12-14T12:28Z, step 'The kit probe holds over the tracked tree') went red at 13:19 UTC on one case only: tests.test_jobs::test_detached_verify_waits_for_slots_and_memory. The probe prints the case name, not the assertion, so which of the waits or assertions failed is unknown. Pull request 582 changes .gitignore, tests/test_leakcheck.py, tests/test_stage2.py and its own documents, neither tests/test_jobs.py nor scripts/jobs.py or scripts/verify_lock.py; that it is unrelated is likely, not proven. The test starts two real admission holders and a detached job and waits on real time (one fixed sleep of 1 s, wait_for limits). Not reproduced. First steps: run the case repeatedly under load in the probe copy; let the probe print the failing assertion of an undeclared red case.

Stage-2 call, 2026-12-14: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1699 files, 8145 commits, 12 rules.

## Runner exploration — 2026-12-14

I did not edit anything: my tools are read-only, and the runner writes `research.md`. Below is the research for the runner to append. I did not read the CI log of run 49286212672 or the diff of PR 582; the repository has no copy of either.

## Research — what exists today

**The failing case.** `tests/test_jobs.py::test_detached_verify_waits_for_slots_and_memory` runs in two parts.

- Part one sets `HARNESS_VERIFY_MEMORY_FLOOR=0` and `HARNESS_VERIFY_DISK_FLOOR=0`, then starts two real holders, `python -m scripts.verify_lock -- python -c <sleep 120>`. Each holder is waited for with `wait_for(marker.exists)`. The first holder writes its admission environment (`HARNESS_VERIFY_LOCK_HELD`, `HARNESS_VERIFY_LOCK_TOKEN`) into `held.json`, and the test copies those values into its own environment.
- The test then calls `start_job`, which calls `jobs.main(["start", ...])` for a job that touches an `admitted` file. It asserts `code == 0`, sleeps a fixed `time.sleep(1)`, and asserts the file does not exist yet.
- It removes the caller's environment, terminates holder 0 and waits up to 10 s. It then waits up to 30 s for the file, and up to 30 s for `wait_finished`.
- Part two sets the memory floor to 50 and monkeypatches `read_available_memory` to return 0 inside a script run through `start_job`. It asserts that the job did not run and that `record["exit"] != "0"`.
- Several assertions carry no message. `start_job` returns `(code, out)`, and the test discards `out` when it asserts, so the start's failure text is not shown on failure.

**Fixtures.** `state` (same file) sets `XDG_STATE_HOME` to a temporary directory and removes the names in `jobs.EXCLUDED_ENV` and `RECORD_ENV` from the environment. `detached` replaces `jobs.launch_window` with a plain `Popen` in a new session, patches `jobs.tmux_path`, and kills the processes in teardown. The test does not set or clear `HARNESS_VERIFY_SLOTS`, so it assumes the default of two slots.

**The launcher.** `scripts/jobs.py::start` has `START_WAIT = 10.0`. It waits at most that long for both process ids. On timeout or a failed record it returns 1 and prints `job … failed to start: …`.

**The admission.** `scripts/verify_lock.py::_queue_wait` admits only the first live record, and only after `_try_reserve_locked` reserves a slot. It polls every `QUEUE_POLL_SECONDS` (0.25 s). `_memory_gate` and `_disk_gate` poll every `MEMORY_POLL_SECONDS` (30 s) and refuse after `MEMORY_DEADLINE_SECONDS` (3600 s). `read_available_memory` on darwin runs `memory_pressure` with a 5 s timeout (`PROBE_SECONDS`), and on linux reads `/proc/meminfo`. A reading of `None` is logged and the run proceeds. With the floor at 0 the memory gate passes on any reading.

**The probe.** `scripts/kit/probe.py::_faelle` runs `python -m pytest tests/ -q --tb=no -p no:cacheprovider --junit-xml=…` serially in a throwaway tree. Its environment is a copy of the caller's environment minus `BEAD_RENDER`, plus `HARNESS_KIT_PROBE=1` and `PYTHON`. It keeps only pass or fail per `classname::name`, and drops skipped cases. `fahre` removes the throwaway tree afterwards, and with it the junit file. `pruefe` prints only the names of red cases, and `--messen` prints only the names too. So the probe output carries the case name and nothing of the assertion; the failure text is discarded in `_faelle`.

**Concurrency in CI.** The pytest step runs `python3 -m pytest tests/ -q -n auto` (`.github/workflows/ci.yml`). The probe step runs `python3 scripts/kit/probe.py --strict` in the same ubuntu-latest job, after the pytest step, and serially. So the same case runs under different concurrency in the two steps.

**Kit membership.** `scripts/kit/manifest.yaml` marks `tests/test_jobs.py`, `scripts/jobs.py`, `scripts/job_containment.py`, `scripts/verify_lock.py` and `tests/test_verify_lock.py` as `mechanismus`, so all of them travel into the probe.

## Where it lives

- `tests/test_jobs.py`: the case, its fixtures, `wait_for` (default 30 s, step 0.05 s), `wait_finished`, `start_job`.
- `scripts/jobs.py`: `start`, `START_WAIT`, `EXCLUDED_ENV`.
- `scripts/verify_lock.py`: `_queue_wait`, `_try_reserve_locked`, `_memory_gate`, `_disk_gate`, `read_available_memory`, the wait constants.
- `scripts/kit/probe.py`: `_faelle`, `fahre`, `pruefe`, `main`.
- `scripts/kit/manifest.yaml`: the role entries for the files above.
- `.github/workflows/ci.yml`: the pytest step and the step `leerprobe`.

## Earlier red results in the probe

- `plans/changes/archive/2026-12-13-kit-probe-red-cases/decisions.md`, S-10 and S-12: the earlier probe reds had an environment cause, the interpreter not handed down. The fix is in `scripts/kit/probe.py`.
- `docs/journal/handover/2026-10-21-merge-day.md`: a leerprobe red on two `tests.test_ci` cases, no PyYAML interpreter in the throwaway copy, green in CI.
- `docs/journal/handover/2026-10-25-cloud-runner-fixes.md`: a local leerprobe red, cause a relative `PYTHON` (coding-harness-4x2c).
- `plans/changes/verify-disk-floor/findings.md`: the case is recorded as guard evidence for the fault "the detached job inherits its caller's admission".

Not found: a record of an earlier flaky or red run of this case in `plans/` or `docs/`. Searches were for the case name and for "flak" near jobs or detached.

## What is unclear

- Which assertion failed in run 49286212672 is not in the repository. Each of these is a wall-clock wait that can expire: the holder marker (30 s), `start` (10 s), the fixed `time.sleep(1)` (which can only fail if a slot is free, not on time alone), the release wait (10 s), `wait_for(result.exists)` (30 s), `wait_finished` (30 s).
- Whether the case is load-dependent is not measured. The topic records it as not reproduced, and nothing here was run.
- Whether PR 582 touches the path is not verified. The topic says it does not touch `tests/test_jobs.py`, `scripts/jobs.py` or `scripts/verify_lock.py`; I did not read its diff.
- The probe's copy of `EXCLUDED_ENV` is only partly read: its first four names are confirmed, the rest is not read.
- Not read: `_effective_capacity_locked`, `_prune_stale_holders_locked`, `_Admission.enter`, `scripts/job_containment.py`, `jobs._wrap`, `tests/conftest.py` in full, and the `leerprobe` section of `docs/WORKFLOW.md`.
- That pytest's junit writer stores a failure message on each failure element is general pytest behaviour. The repository does not read it, and I did not verify it in the installed pytest.

## Files the topic's first steps reach

- `tests/test_jobs.py`: the case and its helpers.
- `scripts/kit/probe.py`: `_faelle` (keeps only the boolean), `fahre` (removes the junit file), `pruefe` and `main` (print names only).
- `scripts/jobs.py`: `start` and `START_WAIT`.
- `scripts/verify_lock.py`: the queue, memory and disk gates and their constants.

## Notes for the runner

The `research.md` header has no `class:` and no `neighbours:` line, and the runner reads both. Neighbours already known from the repository: `plans/changes/archive/2026-12-13-kit-probe-red-cases/spec.md`, `plans/changes/archive/2026-12-13-jobs-marker-race/spec.md`, `plans/changes/archive/2026-11-26-verify-two-slots/spec.md`, `plans/changes/verify-disk-floor/spec.md`, `plans/changes/verify-lock-marker-race/spec.md`.
