---
title: "Research — job-record-in-tests"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1cza
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# job record in tests — Research

## Topic (bead coding-harness-1cza)

> Full make verify of 2026-12-12 about 23:30 UTC in the no-system-python lane (job 500c5c, three runner jobs on the machine): tests/test_stage2.py::test_a_timeout_kills_the_whole_process_group and ::test_a_timeout_does_not_wait_for_an_escaped_descendant failed ('communicate() got multiple values for argument timeout' from the test's fake popen, then 'never wrote its grandchild's complete pid'). Same run: test_a_signal_during_process_creation_leaves_no_child[True-SIGTERM] (known, bead coding-harness-oag7). Alone all pass (6 passed in 5.66 s). The change under test does not touch scripts/stage2.py. The double's communicate(timeout=None) refuses the positional input that subprocess.run passes; why that call reaches the double only sometimes was not established.

Stage-2 call, 2026-12-13: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1650 files, 7926 commits, 12 rules.

## Runner exploration — 2026-12-13

The phase-1 exploration for `job-record-in-tests` is below as prose for `plans/changes/job-record-in-tests/research.md`. I read only this worktree and did not edit any file.

**Neighbours, for the `neighbours:` header:** the existing `research.md` has no `neighbours:` line, so the header needs one before the gate can pass. The candidates I found are `plans/changes/archive/2026-11-26-detached-job-launcher/` (the job record and `scripts/jobs.py` origin) and `plans/changes/verify-lock-marker-race/` (the verify-lock path that `stage2.launch` calls through `verify_lock.end_lingering_group`). I did not check whether either one has a spec that covers the timeout tests.

---

### Research: job-record-in-tests

**What exists today**

- The topic is a red test run, not a job-record feature. The bead (`coding-harness-1cza`, quoted in the change's `research.md`) reports `tests/test_stage2.py::test_a_timeout_kills_the_whole_process_group` and `::test_a_timeout_does_not_wait_for_an_escaped_descendant` failing in a full `make verify` run. The failures were `communicate() got multiple values for argument 'timeout'` and then `never wrote its grandchild's complete pid`. Both tests pass when run alone.
- Both tests monkeypatch the global `subprocess.Popen` with a wrapper `popen(command, *args, **kwargs)` that returns a real `Popen` whose `communicate` is replaced by a closure `communicate(timeout=None)` (`tests/test_stage2.py::test_a_timeout_kills_the_whole_process_group` lines ~9040–9055; `::test_a_timeout_does_not_wait_for_an_escaped_descendant` lines ~29473–29488).
- The production timed path is `scripts/stage2.py::launch`. Its timed branch calls `subprocess.Popen(..., start_new_session=True)` and then `process.communicate(timeout=timeout)` by keyword (lines ~1267–1285). Its untimed branch calls `subprocess.run(...)` (lines ~1245–1255). The bounded kill drain is `process.communicate(timeout=KILL_DRAIN_SECONDS)` (line ~1296).
- The other test double in the same file, `ScriptedProcess` (`tests/test_stage2.py`, around lines 4091–4110), declares `communicate(self, timeout=None)` as well. Its own comment says the untimed `subprocess.run` path is not served by the double.
- `scripts/stage2.py` starts threads for the swarms (`stage2-swarm-*` near line 3910, `stage2-flash-*` near line 5677). Those threads are the only concurrency I found that could reach a `subprocess.run` call while a test's `Popen` patch stands.
- Bead `coding-harness-oag7` is the known flaky test `test_a_signal_during_process_creation_leaves_no_child[True-SIGTERM]`. Handovers record it as parked: `docs/journal/handover/2026-11-24-night-run-2026-11-23-a-morning.md` (20/20 and 50/50 green locally, next evidence wanted from a 2-core runner) and `docs/journal/handover/2026-12-11-night-end-claude-run-2026-12-10-a.md` (parked by the maintainer).
- `scripts/jobs.py::register_group` and `scripts/verify_lock.py::end_lingering_group` are both called on the timed launch path. `register_group` only writes the record when `HARNESS_JOB_RECORD` is set. `end_lingering_group` uses `os.killpg` and `time.sleep` and calls no `subprocess`.

**Where it lives**

- Failing tests: `tests/test_stage2.py`.
- Production code under test: `scripts/stage2.py` (`launch`, `KILL_DRAIN_SECONDS`, `StepTimedOut`).
- Patch point: the global `subprocess.Popen` and `os.killpg`, patched per test with `monkeypatch`.

**What is unclear**

- Which caller reaches `subprocess.run` during the patch window. The error text matches a call shape where `communicate` receives the stdlib's positional `input` argument alongside `timeout=`. I believe the standard library's `subprocess.run` makes that call, but I did not read the stdlib, since it is outside this worktree. The claim is unverified here.
- Why that caller reaches the patch only sometimes. The swarm threads are a candidate, but no test or log in the repository establishes it. The timing under load (three runner jobs on the machine in the failing run) fits a concurrent thread but does not prove it.
- Whether the double's `communicate` signature is the only mismatch. Fixing the signature is a design question, and I have not explored it.
- Whether `tests/test_stage2.py` already has a shared fixture that guards the `Popen` patch against other threads. I did not find one by grep, but I did not read the whole file.

**Which files a change would have to touch**

- `tests/test_stage2.py`: the two fake `Popen`/`communicate` closures and possibly the shared `ScriptedPrograms` double.
- `scripts/stage2.py`: only if the reproduction shows the production call shape is at fault. The bead's note says the change under test does not touch `scripts/stage2.py`.
- The bead `coding-harness-1cza`: the open question about the concurrent caller is the thing it would need to settle.

**Frontmatter note:** the change's `research.md` still says `provenance: human-written`. Once a language model fills it, the template expects `provenance: ai-drafted-reviewed` with `produced_by:` and `review:` fields. That edit belongs to the runner or the maintainer, not to this explorer.
