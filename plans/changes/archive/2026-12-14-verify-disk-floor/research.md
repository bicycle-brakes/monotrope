---
title: "Research — verify-disk-floor"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-87b0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# verify disk floor — Research

## Topic (bead coding-harness-87b0)

> Class: bounded. On 2026-11-01 about 19:40 UTC the disk filled (ENOSPC) while four lane jobs and make verify ran; every command stopped, including Claude Code's own temp files. The verify admission (bead coding-harness-p6mu) enforces a memory floor but no disk floor. Add a free-disk floor to the admission and let a waiting job report it, as it reports the memory floor. Found during the five-lane night 2026-11-01/02.

Stage-2 call, 2026-12-13: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1655 files, 7962 commits, 12 rules.

## Runner exploration — 2026-12-13

Read-only exploration of `verify-disk-floor` is done. I did not run `scripts/stage2.py`; the runner owns that step, and my tools here are read-only. Below is the prose for `research.md`. Nothing was written.

## What exists today

**Memory floor in the verify admission (the pattern a disk floor would copy)**
- `scripts/verify_lock.py` holds the admission. Its module docstring, "**Memory.**" paragraph (lines 68–75), states the rule: after the lock, the admission reads free memory and waits, rechecking every 30 s, while usable readings are below the floor. The default floor is 25 %, overridable by `HARNESS_VERIFY_MEMORY_FLOOR`. Equality admits. Readings below the floor for 60 min refuse the entry. An unreadable value is logged as unknown and the entry proceeds.
- Constants: `FLOOR_ENV`, `DEFAULT_MEMORY_FLOOR = 25.0`, `MEMORY_POLL_SECONDS = 30.0`, `MEMORY_DEADLINE_SECONDS = 3600.0`, `PROBE_SECONDS = 5.0` (`scripts/verify_lock.py`, lines 127–142).
- Reader: `read_available_memory(platform=None)` (`scripts/verify_lock.py`, line 523). On darwin it parses `memory_pressure` output with `MEMORY_FREE`; on linux it reads `MemAvailable / MemTotal` from `/proc/meminfo`. Any other platform, a failed probe or a malformed value returns `None`.
- Floor parser: `memory_floor()` (`scripts/verify_lock.py`, line 559). It raises `VerifyLockRefused` for a value that is not a finite percentage in [0, 100].
- Gate: `_memory_gate` on the admission class (`scripts/verify_lock.py`, lines 1072–1096). It runs after the queue wait, while the admission lock is held. It raises `MemoryFloorRefused` when the bound is hit.
- Refusal exit codes: `MemoryFloorRefused` maps to exit 3 in `verify_lock`'s `main` (`scripts/verify_lock.py`, around line 1323). `scripts/verify_run.py` (`run` entry, around lines 993–998) prints `[verify-lock] admission refused: …` and returns 3, while other `VerifyLockError`s return 2.
- Queue wait announcements use `_describe_occupancy` (`scripts/verify_lock.py`, line 403) and `_log`. The "waiting for admission" line is printed from `_queue_wait`.

**Other consumers of the memory reader**
- `scripts/verify_duration.py` calls `verify_lock.read_available_memory()` at lines 368 and 437 to record a `memory_pct` value. A change to that reader's shape or semantics reaches this module too.
- `scripts/run_report.py` has its own `MEMORY_FLOOR = 25.0` (line 76) and a `/proc/meminfo` `MEMINFO` regex (line 602). It is advice text only, not an admission gate. Its own floor is separate from `verify_lock`.

**Existing disk reader (in the night machine-facts tool, not in the admission)**
- `scripts/machine_facts.py`: `disk_field(statvfs, worktree, *, worktree_identified=True)` (line 92) computes `f_bavail * f_frsize` (user-available bytes) for the worktree filesystem. It labels the scope "filesystem of the invoking worktree", or "invoking directory; worktree not identified" as a fallback. The `statvfs` callable is injected (type `StatVfs`, line 49). It is read-only and gates nothing.
- Test coverage: `tests/test_machine_facts.py` covers `free disk` at lines 162–211, 338–426 and 512–573, including the failure label `not read (statvfs: unavailable)`.

**Earlier decisions that deferred this work**
- `plans/changes/archive/2026-11-16-verify-tmp-cleanup/decisions.md` line 166: "No free-disk check is added here. Reason: that is its own bead". `plans/changes/archive/2026-11-16-verify-tmp-cleanup/spec.md` lines 119–120 and `research.md` line 36 name bead `coding-harness-87b0` as the free-disk admission floor (minimum free disk space) and exclude it from that change.
- `plans/changes/archive/2026-11-16-night-machine-facts/research.md` line 54 records the boundary: `-yql7` reports facts at night-run start, `-87b0` is a floor in the admission. It states that whether `machine_facts` reads disk at all, or only gathers what exists, "is an interview question, not a settled fact". `spec.md` lines 111 and 118 say disk or memory floors, admission changes and automatic refusal are out of scope for `-yql7`.

**Tests that touch the memory gate (what a disk gate would have to coexist with)**
- `tests/test_verify_lock.py`: about 105 matches on `memory`, `floor` and `MemoryFloorRefused`.
- `tests/test_jobs.py` line 951 forces refusal by monkeypatching `v.read_available_memory = lambda: 0`, with shortened `MEMORY_POLL_SECONDS` and `MEMORY_DEADLINE_SECONDS`. Any new disk check in the same path would read the real disk in such tests unless it is also stubbed; I did not verify that they would stay green.
- `tests/test_outcome_test.py` line 60 generates a stub `memory_floor()`.
- `scripts/outcome_test_questions.json` lines 20 and 27 are outcome-test questions about `DEFAULT_MEMORY_FLOOR` and `FLOOR_ENV`. A new floor constant may need a matching question or a note that the existing ones still hold.

**Provenance of the memory floor**
- The memory floor was introduced by bead `coding-harness-p6mu`, archived as `plans/changes/archive/2026-11-06-verify-machine-lock/` (spec, plan, decisions). Its `research.md` line 57 notes the bead text was taken from a handover, not the tracker.

**The incident (from the topic in `research.md`)**
- 2026-11-01, about 19:40 UTC: the disk filled (ENOSPC) while four lane jobs and `make verify` ran. Claude Code's temp files were also affected. The topic is on the research file's topic section, quoted from the bead description.
- `docs/journal/handover/2026-11-02-five-lane-night.md` and `docs/journal/handover/2026-11-06-heartbeat-night.md` mention "disk" in the search; I did not open them.

## Where it lives (summary)
- Admission and floor: `scripts/verify_lock.py` (`memory_floor`, `read_available_memory`, `_memory_gate`, constants at lines 127–142, docstring lines 68–83).
- Exit mapping: `scripts/verify_lock.py` `main` and `scripts/verify_run.py` (lines 993–998).
- Disk measurement precedent: `scripts/machine_facts.py` (`disk_field`, injected `statvfs`).
- Consumers: `scripts/verify_duration.py` (368, 437); `scripts/run_report.py` (76, 602, 723).
- Tests: `tests/test_verify_lock.py`, `tests/test_jobs.py` (951), `tests/test_machine_facts.py`, `tests/test_outcome_test.py` (60).

## What is unclear
- Whether the disk reading would take the same path as memory (`read_available_memory` under the lock, `None` for unknown) or be a different reader.
- Whether a disk refusal would share exit code 3 with `MemoryFloorRefused` or get its own, and whether `verify_run.py` (line 993) would need a second `except` branch.
- Whether a below-floor disk reading should wait and recheck like memory, or refuse at once. The incident was a full disk, where waiting does not free space.
- Which volume is measured: the worktree filesystem (as `machine_facts` does) or the repository root or state directory that `verify_lock` writes to. The lock state lives under `state_base()` / `state_root()` (`scripts/verify_lock.py`, lines 217–231); I did not check whether those share a volume with worktrees.
- Whether the default threshold should be a percentage or an absolute GiB value. The memory floor is a percentage; `machine_facts` reports GiB.
- Whether `tests/test_jobs.py` line 951 and other stubs of `read_available_memory` would still isolate the tests once a disk reading is added.
- I did not open the full bead `coding-harness-87b0` in the tracker (no tracker read here), nor the two handovers above, nor the open pull requests.

## Files a change would have to touch (identified, not decided)
- `scripts/verify_lock.py`: a floor constant and env name, a reader, a floor parser, a gate step inside the admission, the module docstring's "Memory" paragraph.
- `scripts/verify_run.py`: exit handling if a new refusal type is added.
- Possibly `scripts/machine_facts.py` if the disk reader is shared rather than duplicated (the reader is currently separate).
- `tests/test_verify_lock.py`, `tests/test_jobs.py` (stubs), and `tests/test_outcome_test.py` only if the outcome-test questions use the same constants.
- `scripts/outcome_test_questions.json` if a new constant is to be asked about.

## Header gap for the runner
`research.md` has no `neighbours:` header and no class declaration in its frontmatter; the swarm would refuse without them. Neighbouring specs I already know (paths only, for the runner to confirm):
- `plans/changes/archive/2026-11-06-verify-machine-lock/spec.md`
- `plans/changes/archive/2026-11-16-verify-tmp-cleanup/spec.md`
- `plans/changes/archive/2026-11-16-night-machine-facts/spec.md`

The topic says the class is `bounded`. The frontmatter and `research.md` do not yet carry a class header that the runner could check against it.
