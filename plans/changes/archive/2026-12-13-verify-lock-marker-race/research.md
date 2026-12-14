---
title: "Research — verify-lock-marker-race"
status: accepted
implementation_status: done
date: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-tw6g
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-12", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# verify lock marker race — Research

## Topic (bead coding-harness-tw6g)

> Class: bounded (proposed 2026-10-31). A test fix, no ADR.
>
> Seen 2026-10-31: tests/test_verify_lock.py::test_exit_interrupt_and_dead_waiter_release_admission failed inside the full make verify of a stage-1 repair attempt of architecture-reconcile (bead coding-harness-190) while five lanes loaded the machine, and voided an otherwise accepted text-only attempt. Not reproduced alone (not tried).
>
> Needed: run it 20 times under load, find the timing it depends on, and make it wait on a condition instead of a fixed time; record the rate before and after.

Stage-2 call, 2026-12-12: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1622 files, 7829 commits, 12 rules.

## Runner exploration — 2026-12-12

I could not run the phase's commands. This session has only Read, Grep and Glob, with no shell, so `prepare-explore` and `explore` were not run. `research.md` is unchanged. Below is the read-only research the phase asks for, as prose to append to `research.md`.

## Research: verify-lock-marker-race (bead coding-harness-tw6g)

**What exists today**

- `plans/changes/verify-lock-marker-race/research.md` is still the skeleton. It holds the bead's topic and one Stage-2 line, `explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5`, dated 2026-12-12. It has no `neighbours:` header and no class header. The topic gives the class as `bounded`.
- The bead's topic: `tests/test_verify_lock.py::test_exit_interrupt_and_dead_waiter_release_admission` failed inside a full `make verify` on 2026-10-31, while five lanes loaded the machine. It voided an otherwise accepted text-only attempt. Not reproduced alone (not tried). The required work is to run it 20 times under load, find the timing it depends on, and make it wait on a condition.
- `scripts/verify_lock.py` is the machine-wide admission. Its module docstring defines two slots, the `verify.lock` compatibility lock, per-slot locks and holder records under `verify.holder.*.json`, a registration-order queue under `verify.queue/`, and the nested-work marker `HARNESS_VERIFY_LOCK_HELD` plus `HARNESS_VERIFY_LOCK_TOKEN`. The marker is honoured only when a published record names its pid and token and its lock is genuinely held (`_nested_record`, `scripts/verify_lock.py`).
- Holder records are published in `_Admission._publish` (called from `enter`) before the memory gate, and before any child starts. `_Admission.release` removes them only while they still name this process.
- `tests/test_verify_lock.py` gives the target test at line 417. Its body runs in four sections. (1) A victim supervisor is killed with SIGKILL together with its child, then a survivor must admit. (2) A waiter is killed in the queue, then a follower must admit. (3) SIGTERM must clean up the child before release. (4) SIGKILL of the supervisor alone leaves an orphaned child (`PROBE_SLEEP` 1.2 s) holding a slot; a successor with `HARNESS_VERIFY_SLOTS=1` must start only after the orphan's end.
- The target test does not set or read `HARNESS_VERIFY_LOCK_HELD` or the token. The word "marker" in the change name is therefore not about that test's body. Whether the change means the holder record publication or the nested marker is an open question.
- Helpers used by the test: `_slot_record` (line 1318), `fake_holder` (line 126), `_wait_until` (line 173, default 10 s), `_supervised` (line 96).

**Where it lives**

- Code: `scripts/verify_lock.py`. Test: `tests/test_verify_lock.py`. Test helpers are defined in the same file, not in `tests/conftest.py`.
- A `grep` for `verify-lock|verify_lock` under `plans/specs/` found no match. The module docstring cites a spec "Boundary" that I could not locate there. Whether the spec lives elsewhere is an open question.

**Timing dependencies in the target test (read, not run)**

- Fixed waits that the test relies on: `1.2` s and `0.1` s child sleeps, `5` s and `30` s sleeps, `-0.05` s tolerance on interval comparisons, and `Popen.wait` timeouts of 10 s (lines 435, 445, 477) and 30 s (line 459).
- Condition waits with a 10 s default that run before the work under test: `holder_file.is_file` (line 430), `started.is_file` (line 431), queue registration `len(_records(state)) >= 1` (line 443), `started_c.is_file` (line 456), `started_d.is_file` (line 475). Under load a cold Python start can exceed 10 s before the condition is met. This is a plausible cause of the 2026-10-31 failure, but it is a hypothesis, not a finding. The bead's report carries no assertion message.
- The ordering claim in section 4 (successor after the orphan's end) depends on the orphan's own sleep, not on a condition.
- The bead does not record the failing assertion. Without it, the cause is not confirmed.

**What is unclear**

- Which assertion failed on 2026-10-31. Not recorded in the bead as far as the topic shows.
- Whether the change targets the test's timing (the bead's stated scope) or the nested marker (the change name).
- Whether the 2-slot default (`DEFAULT_SLOTS = 2`) changes section 4's behaviour. The test pins `SLOTS=1` for the successor; the victim's slot choice in section 1 is not pinned.
- The Stage-2 line says `explore` ran on 2026-12-12 with a clean leak check. I did not verify that run's output.

**Files a fix would touch**

- `tests/test_verify_lock.py` (target test and its wait helpers). Scripts and specs are not implicated by the read so far.

## Steps not run

- `python3 scripts/stage2.py prepare-explore …` and `explore … --availability-reported …` need a shell. The class is `bounded`, so the single Haiku explorer route applies, not the research swarm. Someone with a shell can run `python3 scripts/stage2.py explore verify-lock-marker-race` (or with `--stage2-off <REASON>`). The runner then writes `research.md`.
- Not done: the 20-run load measurement the bead asks for. It needs a shell.

Next action: run `python3 scripts/stage2.py explore verify-lock-marker-race` from a shell. If you want the research to reflect the failing assertion, first check `jobs.py` or CI logs for the 2026-10-31 run.
