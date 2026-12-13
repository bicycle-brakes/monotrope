---
title: "Findings — flaky-budget-test"
category: findings
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-q0l5
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — flaky-budget-test

Stage-2 call, 2026-12-12: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1629 files, 7864 commits, 12 rules.

Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7867 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7867 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7867 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7867 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7867 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7867 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-12

Flash round record: {"fingerprint": "sha256:9f7df018bf4660b5e08fc44946f2e8ed96f5b25d878256f070b301ebf1f6f65e", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F2-1", "F2-2", "F2-3", "F2-4", "F2-5", "F3-1", "F3-2", "F3-3", "F3-4", "F3-5", "F4-1", "F4-2", "F4-3", "F4-4", "F4-5", "F5-1", "F5-2", "F5-3"]}

- pass 1 (ambiguity): 5 rows
- pass 2 (testability): 5 rows
- pass 3 (contradiction): 5 rows
- pass 4 (gap): 5 rows
- pass 5 (role-free): 3 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md Problem and AC1–AC4 ("the budget test", "the test"); plan.md "Files and steps" 1; tests/test_stage2.py:4438 | "The budget test" has no fixed referent. Reading A: `test_before_admission_execution_budget_is_shared_and_wait_free` is rewritten in place, so the file afterwards contains no `/bin/sleep 1.5` gate, no `_real_holder` and no 0.02 s poll loop. Reading B: a new deterministic test is added beside it and "the test" in AC1–AC4 means the new one, leaving the sleeping, holder-based test in the suite. Input that separates them: the delivered `tests/test_stage2.py` — under B every AC is green and the DoD is met while the test that produced the 0.00149 s failure is unchanged, so the firings recorded in archived findings can recur. The spec never names the file or the function, and AC3's refutation ("the test's result depends on a real delay") is phrased as if only one budget test existed. (pass: ambiguity) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md AC4 (Refuted by "without executing a cheap gate, entering admission exactly once, or executing a protected gate") and AC3; tests/test_stage2.py:133, :4317-4341 (`_real_gate_shell`, `_gate_launch`, marker convention) | "Executing a gate" admits two readings. A: the scheduler dispatched the gate's own command to its executor, so a Python double standing in for `stage2.launch`, which records the argv and advances the controlled clock, counts as execution. B: a gate process must really start and its command really run — the file's existing convention (`_real_gate_shell`, the `marker` file the current test asserts equals "done"). Input: a version whose `stage2.launch` is a Python double — no subprocess starts and the scheduled `echo done > marker` never happens — passes under A and is refuted by AC4 under B. The two readings also decide different work: whether the `marker` assertion and `_real_gate_shell` stay in the test, and what evidence the pull request shows for the cheap phase. (pass: ambiguity) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F1-3 | [AMBIGUITY] | SPEC | base | spec.md Protected areas ("Production files, including `scripts/stage2.py` and `scripts/verify_run.py`, stay untouched") and Non-goals ("If a deterministic test requires changing production code, stop and return the constraint"); plan.md "Files and steps" 1 | "Untouched" / "changing production code" is unread: A = no file under `scripts/` is edited, so a test may still substitute `stage2.launch`, `stage2.VERIFY_SECONDS` and `stage2.verify_lock.hold_admission` at run time, as the current test and plan step 1 do; B = substituting production behaviour at run time also counts — a fake clock, scripted gate execution and a test-local admission context replace the very code being tested — so determinism cannot be reached and the change must stop and return the constraint. Input: plan step 1 exactly as written; under B the implementer halts before writing a test, under A they build it. Nothing in the spec says which side of the file boundary a monkeypatched `launch` or `hold_admission` falls on. (pass: ambiguity) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F1-4 | MAJOR | SPEC | base | spec.md AC3; plan.md "Criterion ledger" entry 3 ("not a test — phase-6 review inspects") | AC3 cannot go red. Its refutation exists only as a human reading of the test source: no input makes the suite fail when the violation is present. Input and state that would refute it: commit a version that reinstates `time.sleep(1.0)` inside the admission context together with a `time.sleep(0.02)` poll loop — the targeted run and `make verify` both stay green (nothing in the repository guards test modules against real sleeps), and only the flakiness returns. So AC3 is a statement of intent; a test that satisfies AC1, AC2 and AC4 while quietly keeping a real sleep is indistinguishable from a repaired one by any gate this spec names. (pass: ambiguity) | deepseek-v4.1-flash | taken — decisions.md FS-2 | — |
| F1-5 | [AMBIGUITY] | SPEC | base | spec.md AC1 and AC2 (their *Refuted by* clauses) and Definition of Done ("the fault checks in the plan pass", "Special runs: the targeted test and fault checks in the plan, with their commit in the pull request body"); plan.md "Files and steps" 2 | Whether the fault checks are delivered or one-off is unread. A: they are a manual experiment — each fault planted with test-local patches, the targeted test observed red, both faults restored before the change completes — so the delivered tree carries no fault-injection mechanism and "their commit" points at the change's own commit recorded in the pull request body. B: the delivered test must carry a repeatable way to re-inject each fault, so a later regression in the reset or extension logic is caught by CI rather than by a run that happened once. Input that separates them: a future pull request that re-adds a per-gate deadline reset in `_scheduled_verify`/`run_verification` — under A it passes `make verify` and AC1's sensitivity claim stays purely historical; under B it goes red. The divergence shows in the pull request's file list and in the evidence the DoD asks for, and under A no commit ever contains the fault, so the DoD's "with their commit" is unsatisfiable as written. (pass: ambiguity) | deepseek-v4.1-flash | taken — decisions.md FS-3 | — |
| F2-1 | [AMBIGUITY] | SPEC | spec | Problem; Acceptance criteria 3, 4; Non-goals | The spec never names the test file or the test id, so "the budget test" admits two readings. Reading A: only `tests/test_stage2.py::test_before_admission_execution_budget_is_shared_and_wait_free`, the test the bead reports. Reading B: that test together with `test_verification_admission_is_outside_execution_timeout` in the same file, which research records as the other real-holder admission test of the same shape. A one-function change; B widens the file list and makes Non-goals ("rewriting other timing tests") possibly forbid what criteria 1 and 2 require. (pass: testability) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F2-2 | [AMBIGUITY] | SPEC | spec | Acceptance criteria 3, 4; Definition of Done | The spec does not say at what level the test drives the runner, and both readings are implementable. Reading A keeps today's end-to-end `world.run("implement")` in a child process; the clock seam is `stage2.clock_now`, monkeypatched in the test process only, so no fake clock reaches the child and criterion 3 cannot hold as written while the test stays end-to-end. Reading B drives the verification path in-process (`stage2.verify_attempt` or `_scheduled_verify`, as the sibling admission test already does) and satisfies criterion 3, but no longer shows the cheap-then-admission path through the `implement` route — criterion 4's "exercises the verification scheduler's cheap and protected gate path" is then read either as the scheduler function or as the whole runner. (pass: testability) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F2-3 | [AMBIGUITY] | SPEC | spec | Acceptance criteria 1, 3, 4 | "Executing a cheap gate" and "executing a protected gate" (criterion 4) admit two readings. Reading A: the scheduler dispatched the gate's command to an executor double, as `ScriptedPrograms` does in this file today (matcher, scripted duration, no child process); the test then passes criterion 4 while no gate command ever runs, and "controlled execution time" (criterion 1) is the double's scripted duration. Reading B: the command really runs, in which case its duration is a real child's runtime unless `launch` is wrapped to advance the clock and then run it — the one remaining path by which a real-time margin can still reach the verdict that criterion 3 bans. Nothing in the spec chooses between them, and the plan's warning that doubles must not "silently bypass" the gate commands is the only place the distinction appears. (pass: testability) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F2-4 | MAJOR | SPEC | spec | Acceptance criterion 3 | Criterion 3 cannot go red: it states no input and no state that refutes it. Its red condition — "the test's result depends on a real delay, holder release, polling schedule or elapsed-time tolerance" — cannot be produced by a run: reintroducing a real delay that leaves the test green shows independence, not dependence, and showing dependence needs machine load, which is the non-determinism the change removes. The plan's own criterion ledger assigns criterion 3 to phase-6 inspection, which makes it a statement of intent rather than a criterion. Its terms are also undefined at the boundary: "a real delay" and "small wall-clock margin" do not say whether a bounded watchdog wait, a real child's own runtime or a queue timeout falls inside the ban. (pass: testability) | deepseek-v4.1-flash | taken — decisions.md FS-2 | — |
| F2-5 | [AMBIGUITY] | SPEC | spec | Acceptance criteria 1, 2; Definition of Done ("the fault checks in the plan pass", "Special runs") | The spec does not say whether the fault checks are a one-off demonstration or a permanent artifact. Reading A: the reset and charged-wait patches are applied by hand, the red runs recorded in the pull request body, and both restored — nothing in the tree then fails if a later edit drops the deadline assertion. Reading B: a permanent fault-injection check ships with the test, patching each fault and asserting the targeted test fails. The Definition of Done supports A ("Special runs ... with their commit in the pull request body") while the plan's step 2 requires both faults restored before the change completes, so under A no commit carrying the faults can exist; the spec is silent on which reading the DoD means. (pass: testability) | deepseek-v4.1-flash | taken — decisions.md FS-3 | — |
| F3-1 | [AMBIGUITY] | SPEC | base | spec.md, acceptance criterion 4 ("executing a cheap gate … executing a protected gate") against criterion 3; tests/test_stage2.py:4113 (`ScriptedPrograms`), :4188–:4250 (the sibling test's use), :4328 (`_real_gate_shell`) | It is unclear what "executing" a gate means once the verdict may not depend on real time. Reading A: a gate counts as executed when the scheduler dispatches it through `stage2.launch` and a double answers it, the shape `test_verification_admission_is_outside_execution_timeout` already uses for its doubled `sh -c "make verify"`; no command actually runs, the `gates.yaml` `/bin/sleep 1.5` entry and the `echo done > marker` file effect can be dropped entirely. Reading B: the gate command must still run under a real `sh` (as `_real_gate_shell` forces today) and only its timing is scripted, so the marker assertion and at least one real command survive. The two readings produce different tests: under A the whole gate set may be faked and the test can pass while every command is a lie; under B the test keeps file-effect evidence and is closer to what it replaces. The spec's criterion 4 refutation does not say which. (pass: contradiction) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F3-2 | [AMBIGUITY] | SPEC | base | spec.md, acceptance criterion 4; plan.md step 1 ("Exercise the actual scheduler through `_scheduled_verify` or its existing verification caller"); tests/test_stage2.py:4526 (`world.run("implement")`), tests/test_stage2.py:3314 (`uncovered_implementation`) | The spec keeps the test's name and says it "exercises the verification scheduler's cheap and protected gate path" but never names the entry point. Reading A: the test remains a route test — `world.run("implement")` over the world fixture, with model stand-ins and the starting-tree check still around it — so the route that failed on 2026-12-12 is still covered. Reading B: the test calls the scheduler or `_scheduled_verify` directly, as plan step 1 explicitly allows, which makes it cheaper and narrower and leaves the `implement` route untested. Under B the repaired test can stay green while the route never reaches the scheduler with a shared allowance, which is the path the recorded failure went through, so the two readings differ in what the change actually protects. (pass: contradiction) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F3-3 | [AMBIGUITY] | SPEC | base | spec.md, acceptance criterion 2 and Non-goals second sentence; scripts/verify_run.py:917–:925 (the admission-wait extension inside the scheduler body); Non-goals, Protected areas (`scripts/verify_run.py` untouched) | Criterion 2's refutation ("the protected gate's allowance is reduced by the simulated admission wait") does not say how the fault is planted, and the behaviour under test is one line inside `run_verification`'s body, not a seam. Reading A: the fault is expressed test-locally through the injected clock or the `hold_admission` double (a clock that moves backwards while the admission is entered makes `waited` negative, so `budget["deadline"] + waited` shrinks), and the change proceeds as a test-only fix. Reading B: no double can remove that line, so planting the fault means editing `scripts/verify_run.py`, which Protected areas forbid and Non-goals turn into "stop and return the constraint for a separate decision". The spec decides neither, so a builder either invents a contrived clock trick or returns a constraint, and the DoD ("fault checks in the plan pass") presumes the first. (pass: contradiction) | deepseek-v4.1-flash | taken — decisions.md FS-3 | — |
| F3-4 | MAJOR | SPEC | base | spec.md, acceptance criterion 3; plan.md "Criterion ledger" row 3 ("not a test — phase-6 review inspects the target test") | Criterion 3 cannot go red: no input and no state refutes it, because it constrains the test's own source rather than the runner's behaviour. Its refutation ("the test's result depends on a real delay, holder release, polling schedule or elapsed-time tolerance") is only observable as a flake, which by definition is not a reproducible red, and the plan's own ledger concedes the only closer is a phase-6 human read. So the criterion is a statement of intent, and the change's central claim — that the timing dependence is gone — rests on inspection alone while criteria 1, 2 and 4 carry red-able tests. (pass: contradiction) | deepseek-v4.1-flash | taken — decisions.md FS-2 | — |
| F3-5 | MINOR | SPEC | base | spec.md, Definition of Done bullets 1 and 5; plan.md step 2 ("Each fault must make the targeted test fail; restore both before completing the change") | The DoD asks that "the targeted test and the fault checks in the plan pass" and that the PR body carry "the targeted test and fault checks in the plan, with their commit", but a fault check succeeds by turning the test red, and step 2 requires both planted faults to be restored before the change completes, so no commit can hold them. The two readings of "their commit" — the delivered commit the checks were run against, or a commit carrying the fault patches (which contradicts step 2) — produce different evidence trails, and the wording "pass" for a run whose success is a red test leaves the recorded evidence open to being read either way. (pass: contradiction) | deepseek-v4.1-flash | taken — decisions.md FS-3 | — |
| F4-1 | [AMBIGUITY] | SPEC | base | spec.md criterion 4 (Refuted by "it passes without … executing a cheap gate") with criterion 3; plan.md step 1 ("ensure doubles run the intended gate commands rather than silently bypassing them") | "Executing a gate" admits two readings under controlled time. Reading A: the gate command still launches as a real subprocess through `stage2.launch` / `_real_gate_shell` and the test asserts its side effect (the marker, as today), while the fake clock advances on the launch; the test still proves the command runs and the production-supplied timeout/deadline. Reading B: `stage2.launch` is replaced by a recorder, no process starts, and "executes" means only that the scheduler selected and dispatched the gate with its command — criteria 1–3 are equally green, the test is faster and fully insulated from the machine. The two produce materially different tests (one still depends on `sh` and `/bin` availability, one does not) and the spec does not rule between them, while the plan decides in favour of A without recording it. (pass: gap) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F4-2 | MAJOR | SPEC | base | spec.md Problem (0.00149 s against the 0.8 s bound), criteria 1–3, Non-goals ("establishing the cause … outside this change"); tests/test_stage2.py:4483-4488, 4517-4522; scripts/verify_run.py:919-925 | No criterion covers the symptom that actually failed. The recorded reading is the measured wait itself near zero while the holder held the lock; the rewrite fabricates that wait from a test-local admission context, so a real admission that returns without waiting — a nested admission under an inherited lock (the suite itself running inside an admission), or a lock path that reports itself held at once — leaves the rewritten test green, because criteria 1 and 2 only test a reset deadline and a charged wait, and neither class produces a 0.0015 s read. With cause-finding excluded by the Non-goals, the spec must still decide whether the real `verify_lock.hold_admission` path is covered elsewhere for this signature, or whether that coverage is knowingly dropped when the fake replaces it. (pass: gap) | deepseek-v4.1-flash | taken — decisions.md FS-4 | — |
| F4-3 | MINOR | SPEC | base | spec.md criteria 1–4; neighbours: plans/changes/archive/2026-11-16-runner-clock/spec.md criterion 3 (Refuted by "a simulated over-budget check succeeding"); plan.md step 1 and the criterion ledger | The standing rule has two halves and the spec carries only one. Criteria 1 and 2 require the allowance not to be reset and the wait not to be charged; nothing in the acceptance criteria requires that a gate overrunning the shared allowance actually turns red, which is what runner-clock criterion 3 asks for ("a simulated over-budget check succeeding" refutes it). Only plan step 1 says "keep a check that a protected gate exceeding the remaining shared allowance fails", and the ledger maps no criterion to it, so an implementer following the spec's criteria can satisfy all four and deliver an allowance that is only ever observed as sufficient. (pass: gap) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F4-4 | MINOR | SPEC | base | spec.md criterion 3 and its Refuted by; plan.md criterion ledger, row 3 ("not a test — phase-6 review inspects") | Criterion 3's refutation is constructible (make real time unusable — refuse `time.sleep`, point the holder helpers at nothing — and require the verdict unchanged), but the delivered verification never produces that observation: the ledger records review by inspection, which has no red state, and the DoD's "the targeted test and the fault checks in the plan pass" does not include it. A passing and a failing criterion 3 therefore look identical in the change's evidence, and the spec does not say which observation counts as refuting it. (pass: gap) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F4-5 | [AMBIGUITY] | SPEC | base | spec.md Definition of Done ("Special runs: the targeted test and fault checks in the plan, with their commit in the pull request body"); plan.md step 2 ("restore both before completing the change") | The fault checks exist only temporarily, so "their commit" has no obvious referent. Reading A: one commit — the pull request's last commit — measured both the targeted run and the transient fault runs, and its SHA alone goes into the body. Reading B: the body must name the commit that contained each fault, which cannot exist beside plan step 2's "restore both before completing", so a reader creates a throwaway fault commit whose diff the pull request must then not carry. The two produce different pull-request bodies and, under B, a conflict with the plan's restore rule. (pass: gap) | deepseek-v4.1-flash | taken — decisions.md FS-3 | — |
| F5-1 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md` "Definition of Done" bullet 1 ("the fault checks in the plan pass"), "Non-goals" and "Protected areas"; `scripts/stage2.py` `_scheduled_verify` (`budget: dict[str, float] = {"deadline": clock_now().monotonic + VERIFY_SECONDS}`), `scripts/verify_run.py`:919-925 | Criteria 1 and 2 ask the test to go red for two faults that both live in production files the spec calls untouched: the one shared `budget["deadline"]` in `scripts/stage2.py` and its extension by the measured wait at `scripts/verify_run.py` (`budget["deadline"] = budget.get("deadline", 0.0) + waited`, :924-925). The spec never says whether the proof of that redness may be a temporary, reverted edit. Reading A: "Protected areas ... stay untouched" is absolute, so a fault may only be planted by a test-local double — but the double is what the assertion reads (the `deadline` kwarg of `launch`), so a patch that moves that value proves nothing about the scheduler and criteria 1 and 2 cannot be refuted at all; the Non-goal "if a deterministic test requires changing production code, stop and return the constraint" then ends this change. Reading B: an edit that is reverted before the commit is allowed, since the DoD's only check is "shown by the pull request's file list" — the change then completes with a transient mutation of a file the spec declares protected. The two readings decide different work: A stops after phase 3, B delivers. The DoD also outsources the evidence itself ("the fault checks in the plan pass") to a document the spec does not fix, so a weakened fault check in `plan.md` would satisfy the DoD while satisfying neither criterion. (pass: role-free) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |
| F5-2 | MAJOR | SPEC | base | `spec.md` criterion 3 and its *Refuted by*; "Definition of Done" bullets 1-2; "Non-goals" | Criterion 3 has no input and state that can refute it on the machine the test runs on, and that is exactly the case the change exists for. Its refutation — "the test's result depends on a real delay, holder release, polling schedule or elapsed-time tolerance" — is the defect as the Problem states it: the current test "uses a real sleeping gate, holder, polling and timing margins" and still passes most runs, including `make verify`; the reported failure was one occurrence in a merge queue. So the refuting state (a rewritten test that is still machine-dependent) is green under every check the DoD names: `make verify` green, the targeted test green, the fault checks green. Nothing in the spec states what observation would show the dependence gone, and the Non-goals refuse "establishing the cause or frequency of the reported CI failure", so the one measurement that would distinguish a fixed test from today's — the same test under the load and repetition that produced the flake — is neither required nor named. Concretely: a `test_before_admission_execution_budget_is_shared_and_wait_free` that keeps `time.sleep(1.0)` in its `release_when_queued`-style helper and only replaces the holder with a patch satisfies criteria 4 and 3's letter as written and passes every DoD bullet. (pass: role-free) | deepseek-v4.1-flash | taken — decisions.md FS-2 | — |
| F5-3 | MINOR | SPEC | base | `spec.md` criteria 1, 2 and 4; `tests/test_stage2.py`:4168-4186 (`ScriptedPrograms`), :4475-4479 (`launch` collecting `deadline` for any `_gate_launch(command)`) | Criterion 4 counts phases, not programs: "it passes without executing a cheap gate, entering admission exactly once, or executing a protected gate" is satisfied by three recorded launches and one recorded admission, whatever commands they carry. With the real gate program replaced by a scripted double, the test's own evidence that the *selected* gate ran disappears — today that evidence is the slow gate writing `marker` and the `_gate_launch(command)` order list. The spec leaves it to phase 4 whether the doubles must be keyed to the scheduler's selected commands and gate ids (as `ScriptedPrograms`' predicate does elsewhere), so a test whose double matches loosely can stay green while the scheduler launches the wrong cheap gate or launches the protected gate twice; the plan pre-mortem ("most easily because the simulated path bypasses the scheduler") records the risk but no criterion refutes it. (pass: role-free) | deepseek-v4.1-flash | taken — decisions.md FS-1 | — |

Stage-2 call, 2026-12-12: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1632 files, 7869 commits, 12 rules.

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1632 files, 7871 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:643b149900bc978539ddccf01aca4fa664df061349a1895452ad23289f03f24a

Spec review commit: 9e8a0e6b8d94ad939cf0bae6488f93072b76f211

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O-1 | [AMBIGUITY] | SPEC | base | spec.md AC3, the paragraph before the criteria ("drives the real verification scheduler in the test process"), Protected areas ("Test-local substitutions of clock, launch and admission functions"); scripts/verify_run.py:352-357, :717-724, :831-836, :895, :913, :932-946, :187-203; scripts/ci_gates.py:764-765; scripts/verify_duration.py:437-438; plan.md step 1 | AC3 bans starting "a real child" while the budget test runs. The real scheduler the spec requires starts children of its own, and none of them go through `launch`. `worker_default` runs `uname` and `sysctl`. `ci_gates.report_at` runs `git rev-parse` and `git merge-base`. `verify_duration.record_start` runs `git status` and reads memory. `tree_snapshot` runs `git ls-files` three times: before the cheap pass, after it, and at the admission boundary. Reading A: "a real child" means a gate or holder process, i.e. what `launch` or `_real_holder` would start. The scheduler's own git and tool children keep running for real, so the guard has to let them through, and a real child still starts during the test. Reading B: every child for the whole test. Then the guard breaks the scheduler itself, in one of two ways depending on the exception it raises. Either the run ends at `report_at` with exit 2 before any gate (verify_run.py:831-836). Or `_git_bytes` turns the error into `SnapshotUnusable`, `measure` returns None, and the cheap gates run again inside the admission (verify_run.py:932-946), which AC4's order check reads as repeated commands. Meeting B needs substitutes for `report_at`/`_git`, `tree_snapshot`, `worker_default` and the duration history. Protected areas does not list these among "clock, launch and admission functions", and the spec does not say whether that list is complete; if it is, the Non-goal's stop applies. Plan step 1 runs into B's conflict as written. The same criterion's "real admission holder" also has two readings. First: the `_real_holder` helper process, which only this test uses (tests/test_stage2.py:4469) and which the child ban already covers. Second: entering the real `verify_lock.hold_admission` in-process. Under the first, an admission double that hands off to the real lock, as today's wrapper does, passes AC3; under the second it fails. | Opus | taken — decisions.md FS-5 | — |
| O-2 | [AMBIGUITY] | SPEC | base | spec.md AC6, AC1 and AC2 *Refuted by*, Protected areas; plan.md step 2 ("supplies the corresponding wrong allowance to that check"); scripts/stage2.py:10246, :10272-10274; scripts/verify_run.py:919-925 | AC6 does not say where the fault is planted relative to the scheduler. It also uses "the budget check", a term AC1–AC5 do not use (they say "the budget test"). Reading A, the plan's: the fault double replaces the values the check reads, i.e. the timeouts and deadlines the launch double recorded, with what a resetting or charging scheduler would have produced, and the fault check asserts that the comparison fails. The real scheduler never runs with the fault. Reading B: the fault double changes what the real scheduler hands to `launch`, and the whole budget exercise must go red. Examples: a wrapper around `verify_run.run_verification` that resets `budget["deadline"]` before each executor call; a budget whose admission extension is thrown away; a clock that adds the wait outside the measured `entered`…`waited` window. Input that separates them: a rewritten test whose launch double records a deadline it computes itself from the fake clock, instead of the `timeout`/`deadline` the scheduler passed. Under A both fault checks stay green, because the comparison still rejects the planted numbers, so AC1's and AC2's refutations are only ever shown against the comparison. Under B both go red. B also needs a substitute (`run_verification`, or a clock that counts reads) that the Protected areas list of "clock, launch and admission functions" may or may not cover. FS-3 settled that the checks are persistent and test-local; it did not settle this layer. | Opus | taken — decisions.md FS-5 | — |
| O-3 | [AMBIGUITY] | SPEC | base | spec.md AC5 and the paragraph before the criteria ("scripted launch double"); scripts/stage2.py:1264-1266, :1285, :10244, :10267-10283 | Once `stage2.launch` is replaced by the scripted double, nothing in the scheduler decides that a gate overran. The real `launch` did that from `timeout` and `deadline` (stage2.py:1264-1266, :1285); now the double decides. Reading A: the double compares the protected gate's scripted duration with the `timeout`/`deadline` the scheduler handed it. The duration is above the correct remaining allowance but within a fresh one, so AC5 goes red when the scheduler hands over a reset or over-extended allowance. Reading B: the double is scripted to overrun outright, either as a fixed timeout outcome or with a duration beyond `VERIFY_SECONDS`. Then AC5 only shows that the double's timeout propagates; under a reset allowance the over-budget gate still fails and the check stays green. The spec also leaves open what "verification fails" means in-process. It could mean `StepTimedOut` raised out of `_scheduled_verify` (a stopped gate "raises to the caller's handlers", stage2.py:10244, :10283). Or it could mean a nonzero exit code from a double that returns a failed process. The two readings produce different doubles and catch different faults. | Opus | taken — decisions.md FS-5 | — |
| O-4 | MINOR | SPEC | base | spec.md Definition of Done bullet 3, Non-goals ("other existing tests stay unchanged"), Protected areas ("even temporarily"); tests/test_stage2.py:4227 | The DoD offers the pull request's file list as proof that protected areas and non-goals are untouched, but two of them cannot show up in a file list. `test_verification_admission_is_outside_execution_timeout` and every other existing test live in `tests/test_stage2.py`, the file the change must edit. A pull request that also rewrites a neighbouring test therefore shows the same file list as one that does not. "Even temporarily" is about edits that are reverted before the final diff, and a file list never shows those. Input that should refute the DoD item: an edit to `test_verification_admission_is_outside_execution_timeout` (tests/test_stage2.py:4227) in the same pull request. The stated evidence stays clean. | Opus | taken — decisions.md FS-5 | — |

Stage-2 call, 2026-12-12: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1632 files, 7873 commits, 12 rules.

Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7876 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-12-12

Spec fingerprint: sha256:519d88b4132f45d63eb05ceaeefa5a4fb98352bed216ef94af081d418cf7b72d

Spec review commit: bc2c1ee6b66eb59eac279cba7f8184baa333476d

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O2-1 | [AMBIGUITY] | SPEC | base | spec.md AC1 ("each dispatched gate"), AC3, AC6 ("the whole budget exercise"); tests/test_stage2.py:4317-4330, 4438-4530; scripts/stage2.py:15972 (`ENTRY_SECONDS`), :16319-16326 (`entry_preflight`), :15709-15712 (implement routes) | The extent of "the budget exercise" is unread. Reading A: the exercise is the one `_scheduled_verify` run over the verify selection, so every other launch of the drive — the starting-tree preflight's document gates, which go through `run_gates` to the same `launch` with a deadline of `ENTRY_SECONDS` (360 s) rather than the budget's `VERIFY_SECONDS` (2700 s), and the model stand-in calls — lies outside AC1's allowance checks and outside AC3's guard. Reading B: the exercise is the test's drive of the route (`world.run("implement")`, as the current test does and as the route that produced the failure does), so the launch double sees those preflight gate launches and the guard must let the `claude`/`codex`/`make` stand-in children start, which AC3's "the scheduler's own git and tool processes may run" does not clearly name. Input that separates them: a delivered test that keeps today's route drive — the double records N preflight launches whose deadline is 360 s, so AC1's "exact remaining allowance" already fails for them unless the unstated `STAGE2_ENTRY_PREFLIGHT` filter is applied, and a guard built from AC3's words refuses the model child and ends the run before any verification. Both are implementable; the spec never says which, nor whether the filter that selects "the exercise's" dispatches is part of the test. | deepseek-v4.1-flash | taken — decisions.md FS-6 | — |
| O2-2 | [AMBIGUITY] | SPEC | base | spec.md AC4 ("exactly one admission between them") and AC5 ("checks that verification times out"); scripts/stage2.py:10272-10283, :11485-11486, :15709-15712; scripts/verify_run.py:913-946 | AC5 does not say at which level the timeout is observed, and one reading of it collides with AC4. Reading A: scheduler level — the double fails as the real launch does, `StepTimedOut` leaves `_scheduled_verify` (the launch at :10272, only `NotStarted` caught at :10281-10283), and the test asserts the raise. Reading B: `full_verify`/`verify_attempt` level — the timeout becomes the problem "`make verify` did not finish" (:11485-11486) and the test asserts that list. Reading C: route level — `world.run("implement")` exits non-zero, and the implement verb's second route (:15709-15712, "first implement post-run check failed") runs the whole verification again: the cheap gates again, a second admission, a second protected dispatch. Under C the AC5 run cannot also carry AC4's "exactly one admission between them", so the two criteria need separate exercises — which the spec never states — and the repair call must be scripted. Input that separates them: a delivered test whose timeout segment drives the route; its launch records two admissions and two cheap passes, so an AC4 asserted over that run is false while the timeout was observed correctly. | deepseek-v4.1-flash | taken — decisions.md FS-6 | — |
| O2-3 | MAJOR | SPEC | base | spec.md AC6 ("each expect the whole budget exercise to fail", *Refuted by*), AC1, AC2 | AC6 accepts a fault check whose exercise fails for any reason, so the check can be green while proving nothing about the allowance. Reading A: "the whole budget exercise fails" is any failure of the exercise. Reading B: the failure must be the AC1/AC2 allowance comparison itself. Refuting input: the reset fault planted by a double that hands the launch double a deadline of the wrong shape, so the double's duration comparison or the allowance assertion raises `TypeError` instead of the budget mismatch; the fault check wraps the exercise in a failure expectation and stays green. Equally, a fault double that starts a child trips the AC3 guard, the exercise fails, and AC6 is satisfied with the budget comparison never evaluated. AC6's *Refuted by* ("either fault passes the exercise") excludes neither, so both fault checks can be delivered as vacuous reds while the reset and the charged wait are never actually compared. | deepseek-v4.1-flash | taken — decisions.md FS-7 | — |

Stage-2 call, 2026-12-12: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1632 files, 7881 commits, 12 rules.

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1632 files, 7882 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:af0239682b09f50d28d14a6d3be2e8f1838a24af835b7740beb3294c750e7fbd

Spec review commit: 6ac29078bfd61ed3c6f1bc4bc7dec877936384b5

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| O3-1 | [AMBIGUITY] | SPEC | base | spec.md AC1 ("the exact remaining allowance for each dispatched gate"), AC2, AC6 ("fail specifically at the corresponding allowance comparison, identified by its assertion message"; *Refuted by* "an unrelated failure satisfies a fault check"); tests/test_stage2.py:944-971 (the world's verify selection: one cheap gate `docs-all`, one protected gate `verify-all`); scripts/stage2.py:10272-10274 | The spec does not say which comparison owns the protected gate's allowance, yet AC6 needs each fault to fail at a comparison of its own. Take cheap time c, admission wait w and allowance V = `VERIFY_SECONDS`. The correct protected allowance is V−c. A reset hands over V. A charged wait hands over V−c−w. Reading A: AC1's "each dispatched gate" includes the protected gate, so an exact check expecting V−c fails under both faults. The world selects only one cheap gate, so a reset first shows at the protected gate too. Whichever protected-gate assertion runs first then catches both faults under its own message. Either one fault check sees the other criterion's message and goes red, or the two share one message and the reset check accepts the charged-wait failure, which AC6's refutation forbids. The builder must invent a split that the spec does not state, for example two one-sided halves of the exact check carrying the two messages. Reading B: AC1 judges only the gates dispatched before admission, and AC2 alone judges the protected gate. AC1 can then see a reset only if the selection holds at least two cheap gates, so the test must add a cheap gate to `decisions/gates.yaml` (the world has one) and plant the reset before every gate. A reset planted only at the protected dispatch still fits AC1's refutation ("a reset to a fresh allowance after cheap work"), but it fails under AC2's message and turns the reset fault check red. The readings differ in the gate selection, in where the reset is planted and in the assertion structure the fault checks match. | Opus | taken — detail answer in spec.md | — |
| O3-2 | MINOR | SPEC | base | spec.md acceptance-criteria preamble ("rewritten in place"), AC3, Non-goals ("other existing tests stay unchanged"), Definition of Done bullet 3; tests/test_stage2.py:4188-4224, :4469, :4506 | Only the budget test calls `_real_holder` and `_holder_acquired` (tests/test_stage2.py:4469, :4506). Under AC3 the rewritten test may call neither, so after the rewrite both are dead code. The spec does not say whether they are deleted or kept. Deleting them edits the file outside the one named function, in the diff the orchestrator inspects for changes to other existing code. Keeping them leaves helpers that start holder processes with nothing calling them. No gate in `decisions/gates.yaml` reports unused functions, so the builder makes this choice silently either way. | Opus | taken — detail answer in spec.md | — |

Stage-2 call, 2026-12-12: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1632 files, 7884 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-12: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7893 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7900 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7902 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7903 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7904 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7904 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7904 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7904 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7904 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7905 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7906 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7906 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7906 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7911 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7911 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7911 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7912 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7912 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7912 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7912 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7912 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7912 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7913 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7913 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7913 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7913 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7916 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7917 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7919 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7924 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7924 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7924 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7924 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7924 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7924 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7924 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7924 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7925 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7925 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7930 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7930 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7930 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7933 commits, 12 rules.

Loop attempt: 2026-12-13 — no round was written; the review-loop calls above consumed no stage; audit calls: 3

Notice: the data terms of longcat-2.0 expire on 2026-12-14 (1 day left).

Notice: the data terms of glm-5.2 expire on 2026-12-14 (1 day left).

Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (1 day left).

Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (1 day left).

Notice: the data terms of gemini-4-argon expire on 2026-12-14 (1 day left).

Notice: the data terms of step-5-preview expire on 2026-12-14 (1 day left).

Notice: the data terms of beam-free expire on 2026-12-14 (1 day left).

mimo-v2.6-flash was asked again with the format reminder: the first answer was malformed

mimo-v2.6-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/flaky-budget-test/tools/pi/pi was stopped by the round time limit of 45 minutes (511 seconds were left for this call); the round time limit expired; no substitute starts

mimo-v2.6-flash failed: /Users/mikypiky/coding-harness/.claude/worktrees/flaky-budget-test/tools/pi/pi was stopped by the round time limit of 45 minutes (511 seconds were left for this call); no eligible substitute answered

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gemini-decision-1: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/gpt-6-luna-decision: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Address notice: opencode-go/jev-1.14: wire api "typesafe-system-one" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

The answers of deepseek-v4.1-flash are saved with the run; the next call resumes this round on the same input without calling them again.

From mimo-v2.6-flash:

mimo-v2.6-flash's first answer, which was not in the required format:

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.
