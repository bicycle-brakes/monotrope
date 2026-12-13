---
title: "Findings — verify-disk-floor"
category: findings
status: draft
implementation_status: none
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-87b0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — verify-disk-floor

Stage-2 call, 2026-12-13: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1656 files, 7967 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/verify-disk-floor/plan.md` +61 -0
> - `plans/changes/verify-disk-floor/spec.md` +74 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 20 characters left out …]
> - Runner targeted checks: gate `interview-minimums` (block) exited 1
> 1 finding(s):
>   - verify-disk-floor (bounded): neither an interview record answered by the maintainer nor a reasoned skip stands in decisions.md
> ```

Stage-2 call, 2026-12-13: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1659 files, 7967 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 20 characters left out …]
> - Runner targeted checks: gate `interview-minimums` (block) exited 1
> 1 finding(s):
>   - verify-disk-floor (bounded): neither an interview record answered by the maintainer nor a reasoned skip stands in decisions.md
> ```

Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7969 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7969 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7969 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7969 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7969 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-13

Flash round record: {"fingerprint": "sha256:3ab09b3a6553dcf924b898a7262c827d011ebc4d13091365dd97b0ae50a9be75", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F1-6", "F1-7", "F1-8", "F2-1", "F2-2", "F2-3", "F2-4", "F2-5", "F2-6", "F2-7", "F2-8", "F3-1", "F3-2", "F3-3", "F3-4", "F3-5", "F4-1", "F4-2", "F4-3", "F4-4", "F4-5", "F4-6", "F4-7", "F4-8", "F5-1", "F5-2", "F5-3", "F5-4", "F5-5"]}

- pass 1 (ambiguity): 8 rows
- pass 2 (testability): 8 rows
- pass 3 (contradiction): 5 rows
- pass 4 (gap): 8 rows
- pass 5 (role-free): 5 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md AC 1 | AC 1 measures "on the filesystem of the worktree being verified" but names no path and no process. Reading A: the checkout the entry verifies — `verify_run`'s resolved root (`--root`, else the repository root). Reading B: the directory the admission process runs in (what `statvfs(".")` gives). Input `python3 -m scripts.verify_run --root /mnt/b/checkout` started from a worktree on `/mnt/a`: A reads `/mnt/b`, B reads `/mnt/a`, and the direct entry `python3 -m scripts.verify_lock -- CMD` has no root argument at all, so under A it has no defined subject. AC 1's refutation ("a different filesystem determines the reading") cannot separate the two, since both are a filesystem of the same worktree. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md AC 6, AC 7 | Neither criterion says whether the disk wait happens while the admission lock is held, before it, or before the queue, nor how it is ordered against the memory gate. Reading A: a step beside `_memory_gate` inside the held admission (the memory pattern) — an entry waiting on its own filesystem blocks every other entry, including one whose filesystem has room, for up to 60 minutes, and memory and disk deadlines then run one after the other so the lock can be held two hours. Reading B: the disk reading is taken before the queue, so a below-floor entry holds nothing. Observable: whether a second entry logs `admitted after Ns` while the first is still waiting at the disk floor. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-3 | [AMBIGUITY] | SPEC | base | spec.md AC 10 | "Both public verification entry points" is unnamed. Reading A: `python -m scripts.verify_lock -- CMD` and `scripts/verify_run`'s CLI, the two paths that print `[verify-lock] admission refused` and map refusal to a status. Reading B: `scripts/verify_run` and the `make verify` shell path (`scripts/verify_all.sh`, `scripts/jobs.py`), where no per-entry exit mapping exists. The reading decides which files change and which tests are written. AC 10 also omits whether the disk refusal is a new exception type added to both `except` branches or reuses `MemoryFloorRefused`: under reuse the criterion is satisfied by code this change never touches and cannot go red; under a new type it can. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-4 | [AMBIGUITY] | SPEC | base | spec.md AC 4, AC 10 | AC 10 pins the status only for "a sustained low reading". AC 4's refusal for an invalid override has no stated status. Reading A: 3, the resource-refusal status, because AC 4 sits among the floor criteria. Reading B: 2, as `memory_floor()`'s invalid value reaches `VerifyLockRefused` at both entries today. Observable: a job wrapper or the runner branching on the exit code of an admission started with `HARNESS_VERIFY_DISK_FLOOR=nan`. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-5 | [AMBIGUITY] | SPEC | base | spec.md AC 7 | AC 7 says refuse "for 60 minutes from the first low reading", while its own refutation forbids continuing "beyond the deadline's next check". Reading A: refuse at the first check at which 60 minutes have elapsed — with 30-second polls that check exists at 3600 s. Reading B: the check after the 3600 s one, i.e. 3630 s, which is what "the deadline's next check" names. A test with shortened poll and deadline constants asserts one or the other and cannot satisfy both. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-6 | [AMBIGUITY] | SPEC | base | spec.md AC 6 | "Reports the reading and floor" fixes neither the cadence nor the units. Reading A: the values are logged on every below-floor recheck (the memory gate's behaviour), in the units each criterion uses — floor in GiB (AC 2, AC 3), reading in bytes (AC 1). Reading B: one line when the first low reading is seen, both values converted to one unit. Input: a 4.8 GiB reading with the default floor — A prints `4.8 GiB below the 5 GiB floor` on each of two rechecks, B prints `5153960755 bytes below the 5368709120 bytes floor` once; a test asserting either text fails the other. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-7 | MAJOR | SPEC | base | spec.md Definition of Done | The DoD reads as a closed list of changed documents — "this spec and `plan.md`; no ADR". The behaviour it adds is stated in two operator-facing places that then contradict it: `scripts/verify_lock.py`'s "**Memory.**" paragraph and `docs/WORKFLOW.md`'s admission paragraph, both of which tell a reader that admission reads free memory and names only `HARNESS_VERIFY_MEMORY_FLOOR`. The spec assigns neither, so whether they are updated is decided while building. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-8 | MAJOR | SPEC | base | spec.md AC 6, AC 7 (missing) | No criterion says whether disk waiting counts as admission wait — the published `HARNESS_VERIFY_ADMISSION_WAIT`/holder `admission_wait`, the `admission_wait_seconds` `verify_duration` records and `run_report` shows — and whether it extends a caller's execution bound (`verify_run` extends `budget["deadline"]` by the measured wait; `docs/WORKFLOW.md` states that queue and memory waits consume no runner step limit). Reading A: counted, so a caller's limit moves and durations shift. Reading B: not counted, so a 60-minute disk wait inside a 30-minute verify step is killed by the runner's limit and reported as a timeout rather than a refusal. Both are implementable; nothing in the spec chooses. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F2-1 | [AMBIGUITY] | SPEC | base | `spec.md` criteria 6, 7, 9, 11; `scripts/verify_lock.py` `_Admission.enter` (queue wait → publish → `_memory_gate`) | The spec never says whether the disk wait happens while the admission slot is held, as the memory gate does, or before/outside it. Reading A (copy memory): the gate runs inside `enter()` after `_queue_wait()`, so a machine low on disk keeps a job holding one of two machine-wide slots for up to 60 min and then refuses it — stalling both slots for every other lane, the "stops every lane at once" outcome Q-1 says the floor must prevent — and `wait_seconds` grows by the disk wait. Reading B: measure before queueing and refuse fast, so a low disk never occupies a slot, the reading may be stale when the slot is granted, and criterion 9's "job waits at the disk floor" means a different output. Also unstated: the gate order and which diagnostic is reported when memory and disk are both low. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-2 | [AMBIGUITY] | SPEC | base | `spec.md` criteria 2, 3, 4; `scripts/verify_lock.py` `FLOOR_ENV`, `memory_floor` | The spec says "override" without naming it or its surface. Reading A: an environment variable beside `HARNESS_VERIFY_MEMORY_FLOOR` (`HARNESS_VERIFY_DISK_FLOOR`), read and validated by a `memory_floor`-shaped parser; reading B: a setting in one of the repository's configuration surfaces. Criterion 2's "or it is empty" hints at the environment but does not settle it, and criteria 2–4 cannot be tested until the name and surface are fixed: a test setting the name the implementation did not choose is green for the wrong reason. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-3 | [AMBIGUITY] | SPEC | base | `spec.md` criterion 8 vs 6, 7; `scripts/verify_lock.py` `_memory_gate` (`if reading is None: … return` on every pass) | The spec does not say whether an unmeasurable reading admits only as the first measurement or also at a later recheck mid-wait. Reading A (memory behaviour): any `None` proceeds, so a job drops out of the wait the moment `statvfs` fails and work starts on a disk just measured full — criterion 8's refutation ("silently passes") is met by a faithful copy. Reading B: an unknown admits only before any low reading; afterwards the wait keeps its last known reading until it recovers or the 60 min deadline refuses. The same input sequence (low, then unmeasurable) gives opposite outcomes and opposite tests. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-4 | [AMBIGUITY] | SPEC | base | `spec.md` criterion 1; `scripts/verify_run.py` `--root`; `verify_lock.hold_admission`, `supervise` (no root parameter) | "The filesystem of the worktree being verified" is not connected to the entry points, which take no root. Reading A: measure the admission process's own worktree (cwd/`REPO_ROOT`), so `verify_run --root <other checkout>` measures the caller's volume — the pre-mortem's stated most likely failure — and the differential test passes only through an injected `statvfs`. Reading B: thread the verified root through `hold_admission`/`supervise`/`inherit_env`, changing the admission API. Criterion 1's refutation ("A different filesystem … determines the reading") does not tell which case refutes it. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-5 | [AMBIGUITY] | SPEC | base | `spec.md` criterion 4, criterion 10; `scripts/verify_lock.py` `supervise` (`3 if isinstance(refused, MemoryFloorRefused) else 2`); `scripts/verify_run.py` `main` | Criterion 4 requires an invalid override to refuse but gives no exit status and no entry-point behaviour, while criterion 10 fixes the status only for the sustained-low refusal. Reading A: an invalid value is the same class of configuration refusal as memory's `VerifyLockRefused`, so both entries return 2; reading B: it is a resource refusal and returns 3, as a caller that retries on 3 would treat it. A test written to either passes while the other is unimplemented, and criterion 4's refutation ("refused without identifying the configuration error") cannot see the difference. The spec also names no "both public verification entry points" (no ADR, no `neighbours`), so an implementer must infer `verify_lock`'s and `verify_run`'s CLIs. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-6 | [AMBIGUITY] | SPEC | base | `spec.md` criterion 3; `scripts/verify_lock.py` `inherit_env` (copies `FLOOR_ENV` into local children) | The spec fixes what the configured floor means but not how far it reaches. `inherit_env` copies `HARNESS_VERIFY_MEMORY_FLOOR` into every local check's environment; reading A: the disk override travels the same way, so a child that enters an independent admission uses the configured floor; reading B: it does not, so that child falls back to 5 GiB and the same machine runs two floors depending on which process measured. Criterion 3's refutation (value ignored or mis-unit) catches neither, and criterion 11 covers only the reused admission. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-7 | MINOR | SPEC | base | `spec.md` criterion 9 vs criterion 6 | Criterion 9 has no constructible input that fails it alone. Any output satisfying criterion 6 ("available disk 3.9 GiB below the 5 GiB floor; waiting") already identifies disk space, and a message carrying "3.9 / 5 GiB" without the word disk is not clearly red — so the row is a statement of intent, and its refutation restates the criterion. The spec also names no output channel (admission log on stderr vs the detached job's record), while the plan's test asserts a detached job's output. What would make it red: named required content (reading, floor, and the reason as disk) and a named channel, so a test can assert absence. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-8 | MINOR | SPEC | base | `spec.md` Definition of Done vs `scripts/verify_lock.py` module docstring (lines 68–83, "**Memory.**"), `docs/orchestration.md:57,171`, `docs/WORKFLOW.md:659` | The DoD names only this spec and `plan.md` as documents changed with the code, so nothing goes red when the admission's stated policy stays as it is. It says the admission holds a memory floor (25 % default, `HARNESS_VERIFY_MEMORY_FLOOR`) and would be incomplete or false after the change, and no mechanical gate reads prose content. The spec is silent on whether the module docstring's policy paragraph and the two pages that describe the admission's floors must be updated, so the decision is made silently while building. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F3-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("the filesystem of the worktree being verified"); decisions.md, Q-1 ("the filesystem of the worktree the check runs in"); plan.md, steps 1–3 | The spec does not say which path is measured, and the two readings diverge on a supported invocation. Reading A (AC1, plan step 2): the verification root, including `--root`, the checkout named at `scripts/verify_run.py:983-989`. Reading B (decisions Q-1): the admission entry's own directory, which is where `_Admission.enter` and `hold_admission` live (`scripts/verify_lock.py:743,1100`) and which take no path argument at all. On `verify_run.py --root <other checkout>` reading B measures a different filesystem than the worktree being verified — the state AC1's own refutation calls a failure — and reading A leaves the direct `verify_lock.py` entry with no worktree to measure, so criterion 10's second entry point has no defined reading. plan.md's pre-mortem names this exact divergence as the likely failure, and its step-3 test ("a distinct worktree and state filesystem") cannot be written until one reading is fixed. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-2 | [AMBIGUITY] | SPEC | base | spec.md, AC6, AC7, AC9, and the absent Terms section; scripts/verify_lock.py, `_memory_gate` and `_Admission.enter`; docs/WORKFLOW.md, admission section | The placement of the disk wait relative to the memory wait is unstated; the spec defines no term for "admission" and no criterion orders the two gates. Reading A: a second gate after `_memory_gate` (`scripts/verify_lock.py:1075-1096`), each loop with its own clock, so a job low on both waits up to 120 minutes inside one held admission, and AC6/AC7 are measured from the disk loop's own first low reading. Reading B: one loop reading disk and memory together under one 60-minute bound from the first low reading of either, so AC7's "from the first low reading" changes meaning and one refusal covers both. AC9's output differs too: under A a disk line appears only after the memory gate admits, under B both reasons can appear in the first line. The ledger's tests for 6, 7, 9 and 10 assert different things under the two readings. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-3 | MAJOR | SPEC | base | spec.md, Definition of Done ("Documents changed with the code: this spec and `plan.md`; no ADR"); plan.md, steps 1–4; docs/WORKFLOW.md, admission section | The DoD limits changed documents to this spec and `plan.md`, but `docs/WORKFLOW.md` states "free disk space is not checked (bead coding-harness-87b0)" and describes admission as queue wait followed by a memory reading only. Implemented as written, the pull request leaves the repository's own description asserting the opposite of the code, and `plan.md` has no step that touches it. The predecessor change that added the memory floor listed `docs/WORKFLOW.md` in its DoD (`plans/changes/archive/2026-11-06-verify-machine-lock/spec.md:181-184`), so the omission is a choice this spec makes without saying so; either the DoD is wrong or the change ships a stale promise. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-4 | [AMBIGUITY] | SPEC | base | plan.md, step 1 ("include disk waiting in the published wait time"); spec.md, acceptance criteria (no criterion for it); scripts/verify_lock.py:131-134; scripts/verify_run.py:924-925 | Whether the disk wait counts in the published admission wait is mandated by the plan but absent from the spec, and the two readings produce different records. Reading A: unchanged — `HARNESS_VERIFY_ADMISSION_WAIT` stays "the measured queue-plus-memory seconds" (`scripts/verify_lock.py:131-134`), the runner's budget extension keeps its meaning, and the disk wait is invisible in the wait figure and in `verify_duration`'s recorded admission wait. Reading B: the field now includes the disk wait, so its documented meaning, the `docs/WORKFLOW.md` sentence that admission wait is reported separately, and the duration record all change — and the DoD's document list excludes that edit. No criterion states either, so nothing in the spec refutes an implementation that omits what plan step 1 requires. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-5 | MINOR | SPEC | base | spec.md, AC4 against AC11; scripts/verify_lock.py:1139-1144 | AC4 refuses unconditionally when the override is not a finite nonnegative number, while AC11 says a protected child acquires no second disk admission and the code records that "a nested entry … parses nothing" (`scripts/verify_lock.py:1141-1144`). The spec does not say which wins for a nested entry running with an unusable `HARNESS_VERIFY_DISK_FLOOR`, so a test written for AC4 can assert a refusal that AC11 forbids, or omit the case and leave the unconditional wording unmeasured. It also does not say whether validation happens before the queue wait or inside the held admission, so the diagnostic in AC4 may arrive only after a long queue, which AC4 neither requires nor excludes. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F4-1 | [AMBIGUITY] | SPEC | base | spec.md criterion 1 ("the filesystem of the worktree being verified"); plan.md step 2, Pre-mortem; scripts/verify_run.py:983, :921; scripts/verify_lock.py:751, :1117 | Criterion 1 does not say which directory the reading is taken from when they differ. Reading A: the verification root — the checkout `--root` names, so `verify_run.py --root /elsewhere` measures /elsewhere (verify_run.py:983, :987). Reading B: the invoking worktree/admission's own directory, as `machine_facts.disk_field` labels it, so the same invocation measures the checkout it was started from. `hold_admission(command)` (verify_lock.py:1100) carries no path at all, so the implementer also invents how the root reaches the gate, and for the direct CLI whether cwd, its parent mount, or `git rev-parse --show-toplevel` is used. The two readings give different waits and refusals — the plan's own pre-mortem names this failure — and a test written for either passes criterion 1's stated refutation. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-2 | [AMBIGUITY] | SPEC | base | spec.md criteria 6, 7 and 8; scripts/verify_lock.py:1072–1096 (`_memory_gate`) | The spec does not say what an unreadable reading does once the wait has started. Reading A: criterion 8 governs every unreadable reading, so the first unknown poll logs it and admits — the accumulated low-since clock and the remaining wait are dropped, and a disk that becomes unreadable just below the floor is admitted immediately. Reading B: criterion 6's "while readable disk measurements remain below the floor" governs the wait, so an unknown poll is logged and skipped, waiting continues, and the entry can still refuse at 60 minutes on a later readable reading. Each satisfies one criterion and violates the other's plain sense; the memory gate's `return` on `None` (verify_lock.py:1076–1078) points to A but its loop shape points to B. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-3 | MAJOR | SPEC | base | spec.md criterion 4, criterion 10; scripts/verify_lock.py:83, :561–569; scripts/verify_run.py:993–998 | Criterion 4 requires a refusal with a diagnostic but names no exit status, and criterion 10 fixes a status only for a sustained low reading. Today an invalid memory override raises `VerifyLockRefused` and exits 2, while a floor refusal exits 3 (verify_lock.py:83), and verify_run.py has exactly one `except` per status (:993–998). The implementer must decide whether an invalid `HARNESS_VERIFY_DISK_FLOOR` is a configuration fault (2) or a resource refusal (3), and whether verify_run.py needs a third branch; the criterion's stated refutation is satisfied either way, so a wrong choice passes. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-4 | MAJOR | SPEC | base | spec.md criteria 6 and 7; plan.md criterion ledger rows 6 and 7; scripts/verify_lock.py:139–142; tests/test_jobs.py:951 | Criteria 6 and 7 fix "every 30 seconds" and "60 minutes from the first low reading" but never say whether these are the memory gate's existing constants or new ones, and nothing in the spec makes the deadline observable in test time. If the disk gate uses `MEMORY_POLL_SECONDS`/`MEMORY_DEADLINE_SECONDS`, existing tests that shorten them for the memory floor (tests/test_jobs.py:951) also shorten the disk deadline, so a passing criterion-7 test may prove nothing about the disk gate; if the disk gate hardcodes 3600 s, criterion 7 cannot go red at all without an hour-long test. A third reading — separate `DISK_*` constants — needs a name and a fixture the spec does not name. The plan's ledger asks for a deadline test but not for the constant it patches. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-5 | MINOR | SPEC | base | spec.md criteria 6, 7, 9; criterion 2 (GiB defined for configuration only); scripts/verify_lock.py:1082, :1091–1095 | Criteria 6 and 7 require the diagnostic to report "the reading and floor" but never state a unit or precision, and the only unit the spec defines (GiB, criterion 2/3) is defined for the override, not the output. Bytes, integer GiB and fractional GiB ("3.7 GiB below the 5 GiB floor") all satisfy the wording, so whoever writes the line and its test fixes a format the spec leaves open, and criterion 9's "identifies disk space" check has nothing to match against. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-6 | MINOR | SPEC | base | spec.md criteria 6, 7, 9; scripts/verify_lock.py:743–756 (`enter`), :1040–1069 (`_queue_wait`), :1136–1140 (`inherit_env`) | The spec never places the disk gate in the admission sequence. Three choices are open and give different blocking: before the queue wait (a low-disk job never takes a turn, and the other lanes proceed), inside the gate as the memory check runs (after `_queue_wait` and `_publish`, holding the slot for up to 60 minutes, verify_lock.py:743–751), or after the memory gate (a job that passes memory can then hold the slot for an hour, with no memory recheck). Whether the disk wait counts in the recorded admission wait — `enter` sets `wait_seconds` after the memory gate (:754) and the plan step 1 says it must include disk waiting — is likewise not in the spec, and criterion 9's wait report depends on where the wait sits. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-7 | [AMBIGUITY] | SPEC | base | spec.md criterion 10 ("both public verification entry points"); scripts/verify_lock.py:83, :1345; scripts/verify_run.py:993–998; scripts/jobs.py:70 | Neither entry point is named. Reading A: the two CLIs that map refusals — `python -m scripts.verify_lock -- COMMAND` (verify_lock.py:1345) and `scripts/verify_run.py` — so both must return 3. Reading B: the shell entries users invoke — `make verify` and `scripts/jobs.py start` — where jobs.py only carries the admission variables (:70) and never calls `hold_admission` itself. A test written against one pair satisfies criterion 10 and its stated refutation while leaving the other pair free to return 2 (verify_run.py:997) or start work. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-8 | MINOR | SPEC | base | spec.md criterion 4 ("refuses before protected work"); scripts/verify_lock.py:751, :559–569 | Criterion 4 does not say when an invalid override refuses. The memory pattern parses the floor inside the gate, after `_queue_wait` and `_publish` (verify_lock.py:751), so an invalid `HARNESS_VERIFY_DISK_FLOOR` would queue behind busy lanes and only then refuse — technically "before protected work". A fail-fast reading refuses before any queue record is written. The two differ under contention, and a criterion-4 test with free slots cannot tell them apart, so the choice lands in the implementation unremarked. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F5-1 | [AMBIGUITY] | SPEC | spec | `spec.md` § Acceptance criteria 2 and 4 | Criterion 2 says an empty override uses the 5 GiB default; criterion 4 says an override that is "not a finite nonnegative number" refuses. The empty string is not a number, so the two criteria cover the same input with opposite outcomes: reading (a) `HARNESS_VERIFY_DISK_FLOOR=` (or whitespace) yields 5120 MiB and work proceeds, reading (b) it is a configuration error and admission refuses at exit 2/3. A test author writing the invalid-override and the default test must pick one, and whichever picks 2 fails criterion 4 literally, whichever picks 4 fails criterion 2 literally. The Open-decisions note ("an empty value using the default") states reading (a) but is not part of the criteria, so the criteria themselves still read both ways. (pass: role-free) | deepseek-v4.1-flash | taken | — |
| F5-2 | [AMBIGUITY] | SPEC | spec | `spec.md` § Acceptance criteria 4 and 10 | Criterion 10 fixes the exit status for a refusal "for a sustained low reading" (the memory floor's resource status, 3); criterion 4 requires a refusal for an invalid override but names no status. Two readings: (a) an invalid override is a configuration error and returns the non-resource status 2, as `memory_floor()`'s `VerifyLockRefused` does today; (b) every disk-floor refusal, being new, returns 3 through the resource path. The outcome differs for `make verify` and for `scripts/jobs.py`, and only `verify_run.py`'s `except` branches at lines 993–998 would tell them apart — a caller cannot decide which status to expect from the spec. (pass: role-free) | deepseek-v4.1-flash | taken | — |
| F5-3 | MINOR | SPEC | spec | `spec.md` § Acceptance criteria 2–4 | The acceptance criteria never name the override's configuration surface — not the variable, not that it is read from the admission process's environment. "No disk-floor override is set" / "a valid disk-floor override is set" identify the concept only; `plan.md` step 1 names `HARNESS_VERIFY_DISK_FLOOR` and `decisions.md` Q-1 says only "an environment override". Criterion 4's refutation also requires the diagnostic to "identify the configuration error", which cannot be checked without the name. An implementer working from the criteria alone invents a name, and every test of criteria 2–4 asserts on it. (pass: role-free) | deepseek-v4.1-flash | taken | — |
| F5-4 | MINOR | SPEC | spec | `spec.md` § Acceptance criteria 6, 7, 8 | "Reports the reading and floor" / "reports the floor and last reading" fix neither the unit nor the form: bytes as a raw integer, GiB with a unit suffix, or both are all compliant, and the floor could be reported in GiB (5) while the reading is reported in bytes. Since the criteria are the only source for the diagnostics, a test asserting the two values must invent the rendering, and an implementation that prints a bare byte count satisfies criterion 6 while being useless to the reader the incident was about. Criterion 8's "reports the unknown reading" has the same gap, and none of the three criteria says whether the line belongs to the admission log or the job's output the way criterion 9 does. (pass: role-free) | deepseek-v4.1-flash | taken | — |
| F5-5 | MINOR | SPEC | spec | `spec.md` § Acceptance criteria 6, 7, 9 | Nothing states the disk check's position relative to the memory floor within one admission, so the implementer must decide it silently. Two arrangements satisfy every criterion: disk first (a job on a low-disk, low-memory machine sees the disk reading and floor, and may consume its own 60 minutes before the memory diagnostic ever appears) or memory first (the same machine shows the memory wait and can be refused by the memory deadline before any disk line is printed). Criterion 7's "60 minutes from the first low reading" fixes the disk deadline but not whether memory waiting already consumed the job's patience, and criterion 9's "identifies disk space as the reason for waiting" is only observable in the first arrangement when both floors are low. (pass: role-free) | deepseek-v4.1-flash | taken | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1659 files, 7970 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:dbee80e7ab08b35278de16988a6fb616b11ab97ea516c280f41a185e213f29b6

Spec review commit: fe4ed658f258e4fa57ab2b80ad5b8472c7f81cfd

Opus reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.

Stage-2 call, 2026-12-13: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1659 files, 7971 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 7985 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 7988 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 7988 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 7988 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7988 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 7988 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 7988 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 7988 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 7988 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 7989 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 7989 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 7989 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7989 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 7991 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1659 files, 8007 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/how-it-works.md` +1 -1
> - `docs/orchestration.md` +3 -3
> - `scripts/verify_duration.py` +2 -2
> - `scripts/verify_lock.py` +14 -11
> - `scripts/verify_run.py` +1 -1
> - `tests/test_verify_lock.py` +18 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/verify-disk-floor/plan.md, plans/changes/verify-disk-floor/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/verify_lock.py` is shared execution infrastructure
> - L1-5: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/verify-disk-floor/attempt-1-20261213T104655502207Z-e29f92e4.md
> ```

Stage-2 call, 2026-12-13: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1659 files, 8009 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/verify-disk-floor/plan.md, plans/changes/verify-disk-floor/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/verify_lock.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/verify-disk-floor/attempt-2-20261213T104655502207Z-e29f92e4.md
> ```

Stage-2 call, 2026-12-13: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1659 files, 8009 commits, 12 rules.

Runner restoration, 2026-12-13: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/verify-disk-floor/plan.md, plans/changes/verify-disk-floor/spec.md — unchanged
