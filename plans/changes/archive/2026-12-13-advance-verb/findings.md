---
title: "Findings — advance-verb"
category: findings
status: accepted
implementation_status: done
date: 2026-11-24
created: 2026-11-24
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-z40g
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-24"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — advance-verb

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1196 files, 5612 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/advance-verb/design.md` +61 -0
> - `plans/changes/advance-verb/plan.md` +51 -0
> - `plans/changes/advance-verb/spec.md` +77 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 45 characters left out …]
> - `plan.md` does not open with the plan card (For you:, Done when:, Appetite:, Not now:, Pre-mortem:)
> ```

Stage-2 call, 2026-11-24: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1200 files, 5613 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

Stage-2 call, 2026-11-24: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1200 files, 5616 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-24

Spec fingerprint: sha256:1796815974ae53bb01a121c705917ad9cb7e8ee32bf2973c8c8db548a7f94cc3

Spec review commit: 7f4ec4882dde73439198108c44de5989014ac60b

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 5; decisions.md Q-7 | It is unclear what the maximum of two covers. Reading A: it counts verify-bearing steps across all lanes in one call. A call over three listed lanes with valid instructions then starts two steps and leaves the third lane idle until the next call. The spec gives no order for which lanes get the two steps, and criterion 1's "a valid listed lane is ignored" then appears to go red. Reading B: the limit applies to each lane within a call. The same call then starts up to six steps and runs six full `make verify`. Q-7 says "one advance call runs at most N", and its only example is one lane ("repair then review"), so it supports either reading. | Opus | in spec — decided by the maintainer, decisions.md Q-9 (2026-11-24) | — |
| S-2 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 6; decisions.md Q-7 | It is unclear whether a failed step or an open hand step ends the lane or the whole call. Q-7's answer says "A call stops at an open hand step ... or at a failed step". Criterion 6 says "the driver stops that lane". Reading A (Q-7): the first failure ends the call and the remaining lanes do not run. Reading B (spec): only that lane stops, and the driver goes on to the next listed lane. Take two lanes where the first lane's step fails: the two readings expect opposite results. | Opus | in spec — decided by the maintainer, decisions.md Q-9 (2026-11-24) | — |
| S-3 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 3 "through `scripts/stage2.py`"; research H-49 | It is unclear how a step is started. Reading A: a child process `python3 scripts/stage2.py <verb> <change>` for each step, so each step gets its own verify admission. Reading B: the driver imports `stage2` and calls its entry function in its own process. Per H-49, verify-two-slots criterion 6 allows one independent admission per process. Under Reading B the second verify-bearing step of a call is refused, so the default of two can never be reached, and every second step counts as a failed step under criterion 6. Q-7 lists H-49, but its answer does not choose. | Opus | in spec — decided by the maintainer, decisions.md Q-10 (2026-11-24) | — |
| S-4 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 3 "the runner's local record"; decisions.md Q-6; `docs/adr/0021-review-swarms-until-clean.md:296-298` | It is unclear where the `next:` instruction comes from. ADR 0021 says `review-loop` prints `next: repair <change>` or `next: review <change>` as one line on standard output. Q-6 and criterion 3 say the driver reads it from the loop record. Reading A: `ladder-next-step` must also write the line into `loop.md`. Neither the ADR nor any spec commits it to that, so the driver depends on producer behaviour nobody has declared. Reading B: the driver reads the standard output of a step it started itself. Then at the start of every call, and for every lane whose last step was run by hand, there is no instruction, and every lane stops under criterion 4. The ADR also names only `review-loop` as a producer. Q-7's chain "repair then review" needs `repair` to print `next: review`, and no source says it does. | Opus | in spec — decided by the maintainer, decisions.md Q-11 (2026-11-24) | — |
| S-5 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 4 "is not a supported runner step"; criterion 9 | It is unclear which verbs the driver may start. Reading A: any verb in `stage2.VERBS`. An instruction naming `implement`, `release-loop` or `spec-review` then starts that step, and the ADR amendment in criterion 9 must let the driver start any runner verb. Reading B: only `repair` and `review`, the two verbs the consumed-ladder hand-back names. Any other verb stops the lane, and the amendment covers only the hand-back. The choice sets how far the driver reaches and what the ADR amendment says. | Opus | in spec — decided by the maintainer, decisions.md Q-10 (2026-11-24) | — |
| S-6 | [AMBIGUITY] MAJOR | SPEC | base | spec.md Problem; criterion 1 "its locally defined lanes file"; decisions.md Q-6 | It is unclear which lanes file the driver reads. Reading A: the driver gives the existing night-run lanes file a parser and a format. The night run must then write that format, and its current free-text entries become invalid. Reading B: `scripts/lanes.py` owns a new file, the night-run file stays as it is, and the orchestrator keeps two lists. Neither reading gives the file's path (fixed, default or flag) or its format. So criterion 1's "valid listed lane" and criterion 2's "listed change" have no test input. It is also undecided what an invalid entry does: it could be skipped, stop that lane, or refuse the whole call. | Opus | in spec — decided by the maintainer, decisions.md Q-11 (2026-11-24) | — |
| S-7 | MAJOR | SPEC | base | spec.md criteria 1, 3; `scripts/stage2.py:5185-5191` | The spec does not say how a lane maps to its worktree. The loop record's key is `<change>@<digest of the repository root>`. So both the record holding a lane's instruction and the checkout its step must run in depend on that lane's worktree. The spec does not say whether a lane entry names its worktree, whether the driver works it out (from a branch name or a worktree directory, for example), or whether it uses its own root for every lane. If it uses its own root, lanes in other worktrees never find a record and all stop under criterion 4, or a step runs in the wrong checkout. | Opus | in spec — decided by the maintainer, decisions.md Q-11 (2026-11-24) | — |
| S-8 | MAJOR | SPEC | base | spec.md criterion 6 | The spec does not say how the driver recognises an open hand step. A repair with only held rows exits 0 (research H-48; repair-hand-held-rows criteria 4 and 11), so the exit code does not reveal it. The driver might read the runner's hand-step listing on standard output, the rows' Status in `findings.md` or the loop record, or treat a missing or different `next:` line as the signal; the spec picks none. Outside the repair case, "open hand step" has no definition, so the implementer decides which runner results count as one. | Opus | in spec — decided by the maintainer, decisions.md Q-12 (2026-11-24) | — |
| S-9 | MAJOR | SPEC | base | spec.md criteria 4, 6; decisions.md Q-5 | The spec does not say what a stop means once the call ends. If the driver starts a repair from `next: repair X` and the repair fails or is refused (for example because the record lock is held), the record still says `next: repair X`. The next call then starts the same step again. The same happens when the orchestrator has already run the step by hand. The spec does not say whether a stopped lane stays parked across calls, or how the driver tells a used instruction from a current one without writing to the record. Q-5 says "parked" is recorded "only in the lane log", but the spec never defines a lane log: where it lives, who writes it, or whether the driver reads it. | Opus | in spec — decided by the maintainer, decisions.md Q-12 (2026-11-24) | — |
| S-10 | MAJOR | SPEC | base | spec.md criterion 5 | "Verify-bearing step" is not defined. The spec does not list which runner verbs count, so a test cannot tell whether a given step uses up the limit. Steps that are not verify-bearing have no limit, so a chain of them within one call is unbounded. The central setting has no named file or key. The spec does not say which values are valid (0, more than 2, not a number) or what the driver does with an invalid one, and the refutation covers only a configured value below the default. | Opus | in spec — decided by the maintainer, decisions.md Q-10 (2026-11-24) | — |
| S-11 | [AMBIGUITY] MINOR | SPEC | base | spec.md criterion 7 | Both the scope and the fields of this criterion have two readings. Scope, Reading A: only the driver's own code must write nothing, and a header write by a runner step the driver starts is allowed. Scope, Reading B: no lifecycle field may change during an advance call. A started step that stamps `updated:` (the runner's `stamp_updated`, used by `release-loop`) then turns the criterion red, and the driver would have to block or undo that write. Fields: the criterion says "document lifecycle field", but the refutation names only `status` and `implementation_status`. Research H-5 counts four lifecycle fields, and Q-5 names the `updated:` risk, yet a driver that stamps `updated:` passes the refutation as written. | Opus | in spec — decided by the maintainer, decisions.md Q-12 (2026-11-24) | — |
| S-12 | MAJOR | SPEC | base | spec.md criterion 8 | This criterion cannot go red. Its refuting case is a step started "without local invocation", but the driver is a command-line tool that runs only when someone invokes it locally, so no implementation can produce that case. The criterion is meant to exclude a different case: a locally invoked driver that picks a lane or a step from a pull-request label, a comment, a remote branch name or a fetched lanes file. Those runs are locally invoked, so the refutation does not name them. No combination of input and state turns this criterion red. | Opus | in spec — decided by the maintainer, decisions.md Q-12 (2026-11-24) | — |
| S-13 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criteria 3, 4 | The spec does not say what makes an instruction valid, malformed or ambiguous. The grammar belongs to `ladder-next-step`, which has no spec yet (Q-3), and this spec gives none either. For "ambiguous" there are two readings. Reading A: more than one `next:` line in the record is ambiguous and stops the lane. If the record keeps a line from each loop run or restart, the lane then stops for good after its first restart. Reading B: the latest line governs and earlier lines are history, so an old line never causes a stop. A test for criterion 4's "ambiguous" case has no input until this is settled. | Opus | in spec — decided by the maintainer, decisions.md Q-11 (2026-11-24) | — |
| S-14 | MINOR | SPEC | base | spec.md criteria 2, 4, 6; `scripts/stage2.py:160` | The driver's exit status and the place it reports a stop reason are not defined. The runner has an exit contract of 0, 1 and 2. The spec does not say what the driver exits with when every lane advanced, when some lanes stopped, when the limit ended the call, or when the change argument is not in the lanes file. A scheduler judging whether a night run went well depends on this. "Stops with a reason" also names no channel: standard output, standard error, or the lane log from Q-5. | Opus | in spec — decided by the maintainer, decisions.md Q-12 (2026-11-24) | — |
| S-15 | MINOR | SPEC | base | spec.md criteria 1, 5 | The spec does not say whether listed lanes run one after another or at the same time. One after another, each verify-bearing step runs a full `make verify`, so later lanes in a call wait for earlier ones. At the same time, the driver needs a rule for parallel verify admissions and for one lane failing while another lane's step is still running. | Opus | in spec — decided by the maintainer, decisions.md Q-9 (2026-11-24) | — |

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1200 files, 5625 commits, 12 rules.

Stage-2 call, 2026-11-24: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1200 files, 5629 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-24

Spec fingerprint: sha256:d57f7cdf050f825f6789927aab3901ec4198a4e932109b8c0308d579cc557735

Spec review commit: 3a633673cc5d23f30f155f35b8db5d5ea92c9166

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-16 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criteria 6, 14, 17; `scripts/stage2.py:146-147` | It is unclear whether a lane with no `next:` line has nothing to do or has stopped. `release-loop` is an allowed verb. When it succeeds it deletes the loop record, and the loop record is where criterion 5 reads the instruction. A lane newly added to `lanes.yaml` has no record yet either. Reading A (criterion 6, "missing"): the lane stops, gets a park mark under criterion 14, and the call exits 1. Every lane that finishes its release, and every new lane, then ends parked and is reported as a stop until the orchestrator clears it. Reading B (criterion 17, "has nothing to do"): no record means nothing to do, so there is no park mark and the call exits 0; "missing" in criterion 6 then covers only a record that has no `next:` line. For a lane after a successful `release-loop`, a test expects exit 1 and a park mark under A, and exit 0 with no mark under B. | Opus | in spec — decided by the maintainer, decisions.md Q-13 (2026-11-24) | — |
| S-17 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 13 "When a step fails"; `scripts/stage2.py:160`, `scripts/stage2.py:5218-5220` | It is unclear what counts as a failed step. The runner exits 1 when a call or post-check failed and 2 when it refused. One refusal is another run holding the loop record. Reading A: any non-zero exit is a failure, so a short-lived lock refusal parks the lane until the orchestrator clears it. Reading B: only exit 1 is a failure. After exit 2 the latest `next:` line has not changed, so the driver starts the same step again. For an uncounted verb (`review-loop`, `release-loop`, `prepare-loop`), criterion 10 puts no bound on those repeats. A child that exits 2 leaves the lane parked under A and starts the same step again under B. | Opus | in spec — decided by the maintainer, decisions.md Q-14 (2026-11-24) | — |
| S-18 | MAJOR | SPEC | base | spec.md criteria 5, 7, 10; summary "within a bounded call" | The spec does not say how the driver tells an instruction it has just carried out from a new one. After a step exits 0, the latest `next:` line can still be the line just carried out. Either the step wrote no line (the spec does not require every allowed verb to write one), or it wrote the same line again. Criteria 5-7 then make the driver start that step again. Counted verbs repeat only up to the limit. Uncounted verbs repeat without end, because no criterion bounds uncounted steps, even though the summary promises a bounded call. The implementer has to invent the rule: an instruction started in this call counts as used, or an unchanged line stops the lane, or a cap applies to all steps of a lane. | Opus | in spec — decided by the maintainer, decisions.md Q-13 (2026-11-24) | — |
| S-19 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criteria 10, 14, 17 | It is unclear what the per-lane limit ends. Reading A: once a lane reaches the limit, it starts no further step of any kind in that call. Reading B: only counted steps are barred. The driver keeps starting uncounted allowed steps (`review-loop`, `release-loop`, `prepare-loop`) until the next instruction names a counted verb. Example: with limit 2, a lane runs `repair`, then `review`, and the record then says `next: release-loop`. A ends the lane there, and B runs the release. Criterion 10 also does not say how a lane held at the limit counts. It may count as advanced (exit 0, no park mark) or as stopped (exit 1, and a park mark under criteria 14 and 17). If it counts as stopped, every lane that used its two steps is parked. | Opus | in spec — decided by the maintainer, decisions.md Q-14 (2026-11-24) | — |
| S-20 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 16 "the job record"; decisions.md Q-12 | It is unclear what "the job record" is. The repository has no job record: the term appears only in this change's own files, and `scripts/` has no job launcher. `scripts/jobs.py` belongs to bead coding-harness-a6ns.1, which is not built. Reading A: the driver keeps a record of its own, and the spec gives no location, format or lifetime for it. Reading B: it is the record of the detached job launcher. A call started directly then has no job record, and criterion 16 cannot pass until a6ns.1 lands. As the spec stands, a test of criterion 16 has no second destination to inspect under either reading. | Opus | in spec — decided by the maintainer, decisions.md Q-16 (2026-11-24) | — |
| S-21 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 3 "invalid worktree entries" | It is unclear what makes a worktree entry invalid. Reading A: only the entry's form counts (a path is present and absolute). A lane whose worktree was removed after its merge then passes the check and stops only when its record or step cannot be found. Reading B: the path must exist and be a worktree of this repository, possibly also on the change's branch. One stale entry then refuses the whole call with exit 2, and no lane advances until the orchestrator edits the file. The spec also does not say whether a bad entry for another lane refuses `advance <change>` for a valid listed change. | Opus | in spec — decided by the maintainer, decisions.md Q-15 (2026-11-24) | — |
| S-22 | MAJOR | SPEC | base | spec.md criteria 3, 13, 14, 15; decisions.md Q-9; `scripts/stage2.py:5218-5220` | The spec does not say what happens when two `advance` calls run at the same time, or when both write `lanes.yaml`. Q-9 plans one job per lane through `scripts/jobs.py`. Also, a scheduled call can start while an earlier call is still busy, since lanes run one after another, each with full verifies. The second call reads the same latest `next:` line and starts the same step. The runner refuses it because the first call holds the loop record, and the lane may then be parked although its step is still running. Two park-mark writes to the same file can lose one of the marks (criterion 14 red). They can also leave a malformed file, which makes criterion 3 refuse every later call. The implementer has to invent the safeguard: a driver lock, a busy check per lane, or locked file writes. | Opus | in spec — decided by the maintainer, decisions.md Q-14 (2026-11-24) | — |
| S-23 | MAJOR | SPEC | base | spec.md Problem, Non-goals, Definition of Done; decisions.md Q-11; `docs/WORKFLOW.md:2277-2297`, `docs/WORKFLOW.md:2317-2321` | Q-11 decided that `lanes.yaml` replaces the night run's free-text lanes file, but no criterion, non-goal or Definition of Done item carries that decision. `docs/WORKFLOW.md` still prescribes a per-run `night/<run-id>/lanes.txt` holding lane id, worktree, current item and next authorised action. It allows concurrent runs on one date, and its 30-minute wake still serves an idle lane's next step by hand. The spec does not say whether this change rewrites that routine to call `lanes.py advance` and use the single `lanes.yaml` per machine. It also does not say how two concurrent night runs share that one file. The implementer decides whether `docs/WORKFLOW.md` changes, and no criterion connects the driver to the night-time idling the Problem describes. | Opus | in spec — decided by the maintainer, decisions.md Q-16 (2026-11-24) | — |
| S-24 | [AMBIGUITY] MINOR | SPEC | base | spec.md criteria 2, 14, 16, 17 | It is unclear how a parked lane counts toward the exit code. Take a call over lane A, which is parked, and lane B, which advances. Reading A: the parked lane counts as stopped. Every call then exits 1 until the mark is cleared, and a new stop cannot be told apart from an old one. Reading B: the parked lane counts as nothing to do, so the call exits 0 while the lane waits. For `advance A` with A parked, the spec allows exit 0, exit 1, or a refusal with exit 2. It also does not say whether the skipped lane's reason is written to standard error again under criterion 16. | Opus | in spec — decided by the maintainer, decisions.md Q-13 (2026-11-24) | — |
| S-25 | MINOR | SPEC | base | spec.md criterion 1 | Criterion 1's refutation cannot catch its order clause, and other criteria contradict it. A driver that sorts the lanes by name omits none and selects no absent lane, so "in file order" can never go red. Meanwhile, omitting a listed lane is exactly what criterion 2 requires for lanes other than the named change, and what criterion 14 requires for a parked lane. A correct driver therefore turns criterion 1 red, unless "omitted" means "not read" rather than "not run", and the spec does not say which. | Opus | in spec — wording fix for the redraft: criterion 1 tests the reading order, and omitted means not read (orchestrator, 2026-11-24) | — |
| S-26 | MINOR | SPEC | base | spec.md criteria 8, 9, 12 | Criterion 12 refuses an invalid limit, but the spec does not say what the driver does when one of the two central lists is invalid. That covers an allow list or counted list that is absent, is not a list, or names a verb outside `stage2.VERBS` (a typo, or `hand`). It also covers a counted list that names a verb that is not allowed. The driver could refuse the call, ignore the bad entry, or fall back to the initial values; all three are open. Criteria 8 and 9 test only the initial values. | Opus | in spec — decided by the maintainer, decisions.md Q-15 (2026-11-24) | — |
| S-27 | [AMBIGUITY] MINOR | SPEC | base | spec.md criterion 20 "allowed named steps"; criterion 8 | It is unclear what the ADR 0021 amendment permits. Reading A: it names the six initial verbs, so adding a verb to the central allow list needs a further ADR amendment. Reading B: it permits whatever the central allow list holds. Then one edit to a setting lets the driver start `spec-review`, `draft` or `triage` without any decision. The refutation ("forbids that action or weakens a stop") passes under both wordings. | Opus | in spec — decided by the maintainer, decisions.md Q-15 (2026-11-24) | — |
| S-28 | MINOR | SPEC | base | spec.md criteria 4, 7, 20; `scripts/stage2.py:214` | The spec does not say which copy of `scripts/stage2.py` a step runs. The runner takes its repository root from its own file path, not from the working directory. Running the driver's copy with the lane's worktree as working directory therefore acts on the driver's checkout and its record, which turns criterion 4 red. Only the lane worktree's own copy satisfies criterion 4, and then each lane runs the runner from its own branch. A branch cut before `ladder-next-step` has a runner that writes no `next:` line. A branch whose change edits `scripts/stage2.py` runs its own unreviewed runner, which bears on criterion 20's retained stops. The spec neither names the copy nor says what a lane with an older or edited runner does. | Opus | in spec — decided by the maintainer, decisions.md Q-15 (2026-11-24) | — |

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1200 files, 5638 commits, 12 rules.

Stage-2 call, 2026-11-24: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1200 files, 5639 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-24

Spec fingerprint: sha256:124171854930bce9f1748e07e82a9905db1c828e8cdc7e5b0b438af5edca7e13

Spec review commit: d511e509b1bd1b36e4bd1b50397f45775da58c16

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-29 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criterion 25; decisions.md Q-14 | Criterion 25 demands a per-lane lock but does not say what a call does when another advance call already holds it, and each reading yields a different exit code. Reading A: the driver blocks until the lane is free, so a second night call can wait behind a lane that runs two full `make verify`, and criterion 17's outcome is reached only after the wait. Reading B: the driver tries the lock without blocking and skips the lane as nothing to do under criteria 21 and 23, so the call exits 0 while the step runs elsewhere. Reading C: contention refuses the call with exit 2, which Q-14 named only for the rejected whole-call lock. The per-lane lock is exactly what makes concurrent runs (criterion 29) safe, so a test of test_lane_lock must pick one reading, and tests of criterion 17 expect 0, 1 or 2 accordingly. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-17 (2026-11-24) | — |
| S-30 | [AMBIGUITY] MAJOR | SPEC | base | spec.md criteria 17, 24, 27 | Criterion 17 sorts every lane into advanced, nothing to do, or stopped, but two lane endings fit none of the three and set the call's exit code differently under each reading. (a) A runner step exits 2: criterion 24 says the lane "ends for this call without a park mark". Reading A, exit 0: criterion 14 ties a park mark to a stop, so an unparked ending is not a stop and a call whose only lane was refused exits 0, which a scheduler reads as success. Reading B, exit 1: the lane neither advanced nor had nothing to do, so it stopped without a park mark and 17's "any lane stops" applies. (b) A selected lane's worktree path is invalid: criterion 27 parks it. Reading A, exit 1: parking is what criterion 14 does to a stopping lane, so the call reports a stop. Reading B, exit 0: criterion 23 counts a parked lane as nothing to do and this call completed. A test over two lanes, one refused or invalid and one advancing, expects opposite numbers under the two readings, and criterion 16's stderr reason follows the same choice. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-18 (2026-11-24) | — |
| S-31 | MINOR | SPEC | base | spec.md criterion 19 | No input and state refutes criterion 19. The driver's only inputs are the lanes file and the loop record (criteria 1, 4), so a run in a repository that has a remote branch, a pull-request label or a fetched file present behaves exactly as one without them, and any test that leaves a lane out of lanes.yaml already goes red under criterion 3 or 21. Its refutation needs an implementation that reads remote data, which is a property of the code, not a case a test can construct; the criterion is a statement of intent, yet the plan's ledger lists tests/test_lanes.py::test_remote_ignored for it. | deepseek-v4.1-flash | in spec — decided by the maintainer, decisions.md Q-19 (2026-11-24) | — |

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1200 files, 5653 commits, 12 rules.

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1200 files, 5659 commits, 12 rules.

Stage-2 call, 2026-11-24: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1201 files, 5664 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-24

Spec fingerprint: sha256:89e32b5c9c38a82c231774aa3a23f398ad1e2c0b85954bb68a7e9493338c973d

Spec review commit: 5a717d08dbfbaf6779a79e3b859654b0546226c2

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-32 | MAJOR | SPEC | base | spec.md criteria 14, 25, 28; Non-goals; `docs/WORKFLOW.md:2294-2295`, `docs/WORKFLOW.md:2322-2334` | The spec does not say who writes lanes.json apart from `advance`, or how. Criterion 14 lets a parked lane run again only after "the orchestrator clears the mark". Criterion 28 has concurrent night runs share one lanes.json "under the specified locks". But the only lock holder the spec names is `advance` itself (criterion 25), and `advance` is the only subcommand it names. The night routine also has to add a lane when its work starts and remove it when the work is complete. The Non-goals limit the driver's inputs to lanes.json and next.json, so today's `busy/<lane-id>` marker for hand work outside a runner call can no longer hold a lane back from `advance`. The implementer has to choose one of two things. The first is more `lanes.py` subcommands that add, remove, clear or hold a lane under the lock, which is scope the spec does not list. The second is hand edits of the JSON outside the lock, which a concurrent `advance` that rewrites the file under its lock can overwrite, contradicting criterion 28. The order of removal also matters. If a merged lane's worktree is removed before its entry, criterion 26 parks the lane and the call exits 1. | Opus | in spec — decided by the maintainer, decisions.md Q-22 (2026-11-24) | — |
| S-33 | MAJOR | SPEC | base | spec.md summary "within a bounded call"; criteria 9, 10, 21; decisions.md Q-3, Q-13, Q-20 | No criterion bounds the steps that are not verify-bearing, and since Q-20 the "used" rule no longer bounds them either. Q-13 ended a lane when the latest instruction was still the one just started. Q-20 changed this: an instruction now counts as used only when the file's content, including its written time, is unchanged. Under Q-3, the producer writes after every runner step, so a successful step always leaves a fresh written time. Criterion 21 then catches only a step that wrote no file at all. Criterion 10 caps only `implement`, `repair` and `review`. Here is a case that stays green under all 28 criteria. A stub runner exits 0 from `review-loop X` and rewrites next.json to name `review-loop X` again with a new time (or `prepare-loop` and `review-loop` name each other). The call then runs paid review steps without end. Whether this happens depends on the ladder-next-step grammar, which this spec leaves to that change. So the "bounded call" promise rests on a contract nobody has written yet, or the implementer invents a cap. | Opus | in spec — decided by the maintainer, decisions.md Q-22 (2026-11-24) | — |
| S-34 | [AMBIGUITY] MINOR | SPEC | base | spec.md criteria 6, 10, 13, 14 | It is unclear whether the step that reaches the limit is judged by the next.json it leaves behind. Take limit 1 and next.json naming `repair X`. The stub repair exits 0 and writes a hand instruction. Reading A: the limit ends the lane before the driver reads the new file. The lane counts as advanced, gets no park mark, and the call exits 0; the next call reads the hand instruction and parks the lane. Reading B: the driver reads the file first. The hand instruction stops and parks the lane now ("even if the preceding repair exited successfully"), and the call exits 1. Both readings pass both refutations. Criterion 10's refutation forbids only "a park mark for reaching it", and criterion 13's forbids only a subsequent step starting. The same split applies when that step leaves a schema-invalid file (criteria 6, 14). | Opus | in spec — decided by the maintainer, decisions.md Q-23 (2026-11-24) | — |
| S-35 | [AMBIGUITY] MINOR | SPEC | base | spec.md criteria 1, 3, 17 | No criterion covers a lanes.json that does not exist, as on a machine before its first lane is added or after its last lane is removed. Reading A: a missing file is "unreadable" under criterion 3, so the call is refused with exit 2, and the night routine's first call on a fresh machine reports a configuration error. Reading B: a missing file lists no lanes, so the call has nothing to do and exits 0 under criterion 17. A test that runs `lanes.py advance` with XDG_STATE_HOME pointing at an empty directory expects 2 under A and 0 under B. | Opus | in spec — decided by the maintainer, decisions.md Q-24 (2026-11-24) | — |
| S-36 | MINOR | SPEC | base | spec.md criteria 1, 14, 22, 24, 28 | The spec does not say when a call reads the park marks and entries it acts on. It may read them once at call start (criterion 1), or again under the lane's lock when that lane's turn comes. Criterion 28 makes overlapping calls normal. Take two calls over lanes W and X. Call B starts first and is busy on W. Meanwhile call A fails X's step, parks X and releases X's lock. If marks are read once at call start, B reaches X with its old copy and starts the step that A just failed and parked. If they are read again, B skips X under criterion 22. Neither outcome goes red. Criterion 14 forbids only "a later call" retrying a parked lane, and B started earlier. Criterion 24 does not apply, because A no longer holds the lock. The same choice decides whether a call drives a lane that was added or removed while it ran. | Opus | in spec — decided by the maintainer, decisions.md Q-25 (2026-11-24) | — |
| S-37 | MINOR | SPEC | base | spec.md criteria 13, 17, 23; `scripts/stage2.py:13965-13971` | The spec says what happens to a lane only when its step exits 0, 1 (criterion 13) or 2 (criterion 23). The runner also returns 128 plus the signal number when SIGTERM, SIGHUP or SIGQUIT stops it, and it re-raises Ctrl-C. A child killed outright has no exit code at all. For such a child, the implementer has to decide three things: whether the lane is parked as failed, ends without a mark like a refusal, or stops the whole call; and which of 0, 1 or 2 the call exits with. The spec also does not say what the driver does with its running child, or what it exits with, when the driver itself is terminated during a step. | Opus | in spec — decided by the maintainer, decisions.md Q-25 (2026-11-24) | — |

Stage-2 call, 2026-11-24: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1201 files, 5673 commits, 12 rules.

Stage-2 call, 2026-12-02: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1395 files, 6506 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +66 -50
> - `lane-driver.yaml` +13 -0
> - `plans/changes/advance-verb/plan.md` +33 -33
> - `scripts/lanes.py` +693 -0
> - `scripts/lanes_schema.json` +16 -0
> - `scripts/next_step.py` +13 -1
> - `tests/test_lanes.py` +1032 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/lanes.py`, `tests/test_lanes.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_lanes.py:315:85: ARG001 Unused function argument: `case`
>     |
> 313 |     ],
> 314 | )
> 315 | def test_invalid_file_refused(machine: Machine, capsys: pytest.CaptureFixture[str], case: str, text: str) -> None:
>     |                                                                                     ^^^^ ARG001
> 316 |     """Criterion 3: any malformed entry refuses the call before a step starts."""
> 317 |     lanes.lanes_path().parent.mkdir(parents=True, exist_ok=True)
>     |
>
> tests/test_lanes.py:488:78: ARG001 Unused function argument: `case`
>     |
> 486 |     ],
> 487 | )
> 488 | def test_invalid_limit(machine: Machine, capsys: pytest.CaptureFixture[str], case: str, line: str) -> None:
>     |                                                                              ^^^^ ARG001
> 489 |     """Criterion 12: a limit outside 1 through 5 refuses the call before a step starts."""
> 490 |     alpha = machine.worktree("alpha")
>     |
>
> tests/test_lanes.py:767:13: F841 Local variable `entries` is assigned to but never used
>     |
> 765 |         deadline = time.monotonic() + 2.0
> 766 |         while time.monotonic() < deadline and worker.is_alive():
> 767 |             entries = machine.lanes_file()  # the file stays whole and readable throughout
>     |             ^^^^^^^ F841
> 768 |             assert machine.park_reason("alpha") is None
> 769 |             time.sleep(0.05)
>     |
>     = help: Remove assignment to unused variable `entries`
>
> tests/test_lanes.py:823:83: ARG001 Unused function argument: `case`
>     |
> 821 |     ],
> 822 | )
> 823 | def test_invalid_verb_lists(machine: Machine, capsys: pytest.CaptureFixture[str], case: str, text: str) -> None:
>     |                                                                                   ^^^^ ARG001
> 824 |     """Criterion 27: absent, malformed, unknown-verb or inconsistent lists refuse the call."""
> 825 |     alpha = machine.worktree("alpha")
>     |
>
> tests/test_lanes.py:906:88: ARG001 Unused function argument: `case`
>     |
> 904 |     ],
> 905 | )
> 906 | def test_invalid_all_steps_limit(machine: Machine, capsys: pytest.CaptureFixture[str], case: str, line: str) -> None:
>     |                                                                                        ^^^^ ARG001
> 907 |     """Criterion 33: an all-step limit outside 1 through 20 refuses the call before a step."""
> 908 |     alpha = machine.worktree("alpha")
>     |
>
> tests/test_lanes.py:920:29: ARG001 Unused function argument: `machine`
>     |
> 920 | def test_missing_lanes_file(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
>     |                             ^^^^^^^ ARG001
> 921 |     """Criterion 34: no lanes file, no lanes; an untargeted call exits 0 and creates nothing."""
> 922 |     assert lanes.main(["advance"]) == 0
>     |
>
> tests/test_lanes.py:973:59: ARG001 Unused function argument: `case`
>     |
> 971 | )
> 972 | def test_signalled_child_parks(
> 973 |     machine: Machine, capsys: pytest.CaptureFixture[str], case: str, step: dict, fragment: str
>     |                                                           ^^^^ ARG001
> 974 | ) -> None:
> 975 |     """Criterion 36: a signalled step parks its lane with its reason and contributes exit 1."""
>     |
>
> Found 7 errors.
> No fixes available (1 hidden fix can be enabled with the `--unsafe-fixes` option).
> ```

Stage-2 call, 2026-12-02: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1399 files, 6507 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_lanes.py` +8 -8
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>
>     def test_park_persists(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
>         """Criterion 14: a parked lane is not run again until `clear` lifts the mark."""
>         alpha = machine.worktree("alpha")
>         machine.add_lane("alpha", alpha)
>         plant_instruction("alpha", alpha, "repair")
>         machine.plan({"alpha": [{"exit": 1}]})
>         assert lanes.main(["advance"]) == 1
>         assert "failed with exit code 1" in capsys.readouterr().err
>         machine.plan({"alpha": [{"exit": 0}]})
>         assert lanes.main(["advance"]) == 0
>         assert "parked" in capsys.readouterr().err
> >       assert machine.log_lines() == []
> E       AssertionError: assert [{'argv': ['/...s0/wt-alpha'}] == []
> E         
> E         Left contains one more item: {'argv': ['/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw1/test_park...var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw1/test_park_persists0/wt-alpha'}
> E         Use -v to get more diff
>
> tests/test_lanes.py:536: AssertionError
> _____________________________ test_stop_reporting ______________________________
> [gw3] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/advance-verb/.venv/bin/python3
>
> machine = Machine(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-.../folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw3/test_stop_reporting0/plan.json'))
> capsys = <_pytest.capture.CaptureFixture object at 0x10b0e2ea0>
>
>     def test_stop_reporting(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
>         """Criterion 16: every stop names its lane and its reason on standard error."""
>         names = {}
>         for name in ("alpha", "beta", "gamma", "epsilon"):
>             names[name] = machine.worktree(name)
>             machine.add_lane(name, names[name])
>         machine.add_lane("delta", machine.root / "gone")  # a worktree that never existed
>         plant_instruction("alpha", names["alpha"], "repair")
>         plant_instruction("beta", names["beta"], "hand")
>         write_raw_instruction("gamma", names["gamma"], b"nope")
>         plant_instruction("epsilon", names["epsilon"], "repair")
>         machine.plan({"alpha": [{"exit": 1}], "epsilon": [{"exit": 2}]})
>         assert lanes.main(["advance"]) == 1
>         err = capsys.readouterr().err
>         assert "lane alpha: stopped" in err and "failed with exit code 1" in err
>         assert "lane beta: stopped" in err and "hand action" in err
>         assert "lane gamma: stopped" in err and "not valid JSON" in err
>         assert "lane delta: stopped" in err and "does not exist" in err
> >       assert "lane epsilon: stopped" in err and "refused" in err
> E       AssertionError: assert ('lane epsilon: stopped' in 'lane alpha: stopped - the step failed with exit code 1.\nlane beta: stopped - the instruction asks for a hand action .../var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw3/test_stop_reporting0/gone)\n')
>
> tests/test_lanes.py:573: AssertionError
> _____________________________ test_runner_refusal ______________________________
> [gw4] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/advance-verb/.venv/bin/python3
>
> machine = Machine(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-.../folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw4/test_runner_refusal0/plan.json'))
> capsys = <_pytest.capture.CaptureFixture object at 0x106c6fe30>
>
>     def test_runner_refusal(machine: Machine, capsys: pytest.CaptureFixture[str]) -> None:
>         """Criterion 23: exit 2 stops the lane for this call, without a mark - and the next call
>         retries it."""
>         alpha = machine.worktree("alpha")
>         machine.add_lane("alpha", alpha)
>         plant_instruction("alpha", alpha, "repair")
>         machine.plan({"alpha": [{"exit": 2}]})
>         assert lanes.main(["advance"]) == 1
>         err = capsys.readouterr().err
>         assert "refused" in err and "no park mark" in err
>         assert machine.park_reason("alpha") is None
>         machine.plan({"alpha": [{"exit": 0}]})
>         assert lanes.main(["advance"]) == 0
> >       assert len(machine.log_lines()) == 1
> E       AssertionError: assert 2 == 1
> E        +  where 2 = len([{'argv': ['/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw4/test_run...r/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw4/test_runner_refusal0/wt-alpha'}])
> E        +    where [{'argv': ['/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw4/test_run...r/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw4/test_runner_refusal0/wt-alpha'}] = log_lines()
> E        +      where log_lines = Machine(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-.../folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4783/popen-gw4/test_runner_refusal0/plan.json')).log_lines
>
> tests/test_lanes.py:716: AssertionError
> ----------------------------- Captured stderr call -----------------------------
> lane alpha: the instruction is unchanged after the step - used up, nothing more this call.
> =========================== short test summary info ============================
> FAILED tests/test_lanes.py::test_park_persists - AssertionError: assert [{'ar...
> FAILED tests/test_lanes.py::test_stop_reporting - AssertionError: assert ('la...
> FAILED tests/test_lanes.py::test_runner_refusal - AssertionError: assert 2 == 1
> 3 failed, 75 passed in 3.60s
> ```

Stage-2 call, 2026-12-02: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1399 files, 6507 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/lanes.py` +2 -1
> - `tests/test_lanes.py` +8 -5
>
> Diagnostics:
> ````text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `lane-driver.yaml` is an input kind the targeted selector does not cover
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 155 lines of this gate left out …]
> tests/test_kit.py:59: AssertionError
> _____________ test_every_script_has_a_caller_or_a_declared_reason ______________
> [gw2] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/advance-verb/.venv/bin/python3
>
>     def test_every_script_has_a_caller_or_a_declared_reason() -> None:
>         """A tool without a caller cannot be told apart from a forgotten one.
>     
>         On 2026-08-14, nine of twenty-one scripts had none — and nowhere did it say
>         which of them were intentional. Since then the rule is: every script —
>         `*.py` as well as `*.sh` — stands either in a `run:` step (`ci.yml`, both
>         jobs) or in `ci_gates.OHNE_AUFRUFER` with a reason (RB-G3).
>     
>         `ci_gates.py` itself is the caller of the local runner; it counts as wired
>         as soon as `verify_all.sh` starts it.
>         """
>         from ci_gates import OHNE_AUFRUFER
>     
>         ci = CI_FILE.read_text(encoding="utf-8")
>         runner = RUNNER.read_text(encoding="utf-8")
>     
>         inventar = _scripts()
>         assert inventar, "the script inventory is empty — this check ran over the empty set"
>         heimatlos = _heimatlose_namen([p.name for p in inventar], ci, runner, OHNE_AUFRUFER)
> >       assert not heimatlos, (
>             "Without a caller and without a reason:\n  "
>             + "\n  ".join(heimatlos)
>             + "\n\nEither a step in ci.yml or a line in ci_gates.OHNE_AUFRUFER."
>         )
> E       AssertionError: Without a caller and without a reason:
> E           lanes.py
> E         
> E         Either a step in ci.yml or a line in ci_gates.OHNE_AUFRUFER.
> E       assert not ['lanes.py']
>
> tests/test_ci.py:3578: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   /Users/mikypiky/coding-harness/.claude/worktrees/advance-verb/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=36026) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   /Users/mikypiky/coding-harness/.claude/worktrees/advance-verb/tests/test_stage2.py:29086: DeprecationWarning: This process (pid=36017) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_kit.py::test_the_role_check_goes_red_when_a_rule_is_removed
> FAILED tests/test_kit.py::test_every_tracked_file_has_a_role - AssertionError...
> FAILED tests/test_ci.py::test_every_script_has_a_caller_or_a_declared_reason
> 3 failed, 7820 passed, 17 skipped, 6 warnings in 1076.05s (0:17:56)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 80757 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ````

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1399 files, 6499 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1399 files, 6500 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1399 files, 6500 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1399 files, 6500 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1399 files, 6500 commits, 12 rules.

Stage-2 call, 2026-12-02: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1399 files, 6500 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1399 files, 6500 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1399 files, 6500 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1399 files, 6500 commits, 12 rules.

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1412 files, 6560 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +9 -10
> - `docs/orchestration.md` +5 -4
> - `plans/changes/advance-verb/plan.md` +1 -1
> - `scripts/lanes.py` +38 -16
> - `tests/test_lanes.py` +56 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_findings_per_model.py`, `tests/test_frontmatter_current.py`, `tests/test_lanes.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1; a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: gate `frontmatter-current` (block) exited 1
> plans/changes/advance-verb/decisions.md: stale — updated 2026-11-24 is older than its last change 2026-12-03 (bf63ee0b6)
> plans/changes/advance-verb/spec.md: stale — updated 2026-11-24 is older than its last change 2026-12-03 (bf63ee0b6)
> fix: python3 scripts/check_frontmatter_current.py --stamp
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/advance-verb/attempt-1-20261203T235654307736Z-815c3918.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1412 files, 6562 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1412 files, 6564 commits, 12 rules.

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1412 files, 6566 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +2 -0
> - `plans/changes/advance-verb/design.md` +6 -5
> - `scripts/lanes.py` +18 -4
> - `tests/test_lanes.py` +36 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_lanes.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L2-1: tests/test_lanes.py::test_clean_review_loop_exit_three: the setup phase of `tests/test_lanes.py::test_clean_review_loop_exit_three` ended failed; red first needs passing setup and teardown
> - L2-6: tests/test_lanes.py::test_running_lane_job_prevents_duplicate: the setup phase of `tests/test_lanes.py::test_running_lane_job_prevents_duplicate` ended failed; red first needs passing setup and teardown
> - L2-11: tests/test_lanes.py::test_launcher_missing_tmux_refuses_without_park: the setup phase of `tests/test_lanes.py::test_launcher_missing_tmux_refuses_without_park` ended failed; red first needs passing setup and teardown
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/advance-verb/attempt-1-20261204T002949539971Z-c5ab6653.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1412 files, 6566 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged

Stage-2 call, 2026-12-04: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1412 files, 6570 commits, 12 rules.

## Phase 6 — Codex, 2026-12-04

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/lanes.py:614 | The `add`, `remove`, `clear` and `hold` commands take only the file lock, not the lane lock held by `advance`. For example, `hold` can return successfully while `advance` is running a step; after that step finishes, `advance` can start another step without rereading the new hold mark. Operator changes must use the same locks as `advance`. [Criterion 29] | Codex | fixed — tests/test_lanes.py::test_operator_waits_for_lane_lock | yes — tests/test_lanes.py::test_operator_waits_for_lane_lock |
| F-2 | MAJOR | SPEC | base | scripts/lanes.py:193 | If an existing `lanes.json` contains invalid UTF-8 bytes, `read_text` raises `UnicodeDecodeError`, which is not caught by the read-error handler. The command terminates with a traceback and exit 1 instead of refusing the malformed file with exit 2. [Criteria 3 and 17] | Codex | fixed — tests/test_lanes.py::test_invalid_utf8_file_refused | yes — tests/test_lanes.py::test_invalid_utf8_file_refused |
| F-3 | [AMBIGUITY] MAJOR | SPEC | base | scripts/next_step_schema.json:11; tests/test_lanes.py:447 | The spec names `implement`, `prepare-loop` and `release-loop` among the six allowed steps, but also requires the driver to validate instructions against the existing next-step contract. That contract permits only `review`, `repair`, `review-loop` and `hand`, so an instruction naming any of those three allowed steps is rejected before it can run. The acceptance test exercises only the other three allowed verbs. It is unclear whether the contract must be extended or those steps are intentionally unreachable. [Criteria 5 and 8] | Codex | fixed — tests/test_stage2.py::test_f3_runner_publishes_admitted_next_steps | — |

Reviewed commit: 62fae821dd5f689a94ff83173f7aaf0a56bcfa34

Phase 6 verdict: codex 01a23ecb-1659-7782-92cf-0e91b118f04a, 2026-12-04
Reviewer session: codex 01a23ecb-1659-7782-92cf-0e91b118f04a — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-04

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | BLOCKER | SPEC | base | scripts/lanes.py, docs/WORKFLOW.md, plans/changes/advance-verb/spec.md | The driver starts every lane step as a direct child of `scripts/lanes.py`, and the rewritten night routine says so ("the runner steps of the watched lanes are the driver's own child processes inside `python3 scripts/lanes.py advance`"). Accepted ADR 0026 says every runner verb and every bare `make verify` must use `python3 scripts/jobs.py start`, and the detached-job-launcher decision (Q-1) says `lanes.py advance` uses that launcher. This change amends only ADR 0021 and names only it in `adr_files`; it neither amends ADR 0026 nor records why the lane path is exempt, so merging leaves two accepted ADRs in conflict and drops the launcher's survival and job-record guarantee for exactly the steps this driver automates. | deepseek-v4.1-flash | fixed — tests/test_lanes.py::test_step_uses_detached_job_and_record | yes — tests/test_lanes.py::test_step_uses_detached_job_and_record | disagree — The current driver launches lane steps through `jobs.py start`, and the workflow says the same. |
| L1-2 | MINOR | MAINT | base | docs/WORKFLOW.md | The rewritten launcher rule has no readable predicate: "Every runner verb and every bare `make verify` a night-run session starts itself begins through `python3 scripts/jobs.py start`" ("starts itself begins"). It leaves open which commands must use the launcher, and together with the next sentence it reads as an unstated exemption for lane steps — the exemption that conflicts with ADR 0026. | deepseek-v4.1-flash | rejected — Repaired with L1-6. |  | disagree — The cited wording is no longer present; the current rule names the launcher for runner verbs and verification. |
| L1-3 | MINOR | MAINT | base | docs/orchestration.md, docs/WORKFLOW.md | The lane doctrine still says the one orchestrating session "starts the runner's verbs"; after this change the lanes file and `advance` start them. The change rewrites only `docs/WORKFLOW.md`, so the two descriptions of who starts a lane step now disagree, and the page's "as of 2026-11-24" note predates the feature. | deepseek-v4.1-flash | fixed — not a test — orchestration guidance names the lane driver | no — not a test | disagree — `docs/orchestration.md` now says the lane driver starts runner steps and identifies the update. |
| L1-4 | MINOR | MAINT | base | scripts/kit/manifest.yaml, docs/WORKFLOW.md | The change declares `lane-driver.yaml` as "bestand" but leaves `scripts/lanes.py`, `scripts/lanes_schema.json` and `tests/test_lanes.py` under the `scripts/` and `tests/` catch-alls, also "bestand", so a kit copy omits the driver while the travelling `docs/WORKFLOW.md` tells a kit instance to run `python3 scripts/lanes.py advance`; the sibling launcher `scripts/jobs.py` is declared "mechanismus". The new mechanism is therefore only half carried. | deepseek-v4.1-flash | rejected — The lane driver stays in this repository for now; the manifest declares it that way and no criterion asks for it in the kit. |  | agree |
| L1-5 | MINOR | SPEC | base | scripts/next_step.py, plans/changes/advance-verb/plan.md | Plan step 6 tells the attempt not to change the next-step producer, and neither the plan nor the decisions records an edit to the `ladder-next-step` contract, yet the diff modifies `scripts/next_step.py` to expose `problems_against` and refactor `problems_of`. The split preserves behaviour, but the plan gives no account of why another change's module changed, so a maintainer cannot reconcile the diff with the stated boundary. | deepseek-v4.1-flash | rejected — Repaired with L1-13. |  | disagree — The current plan records the behavior-preserving schema-engine split and prohibits changing the producer’s behavior. |
| L1-6 | MAJOR | MAINT | base | docs/WORKFLOW.md | The two adjacent paragraphs contradict each other about where a runner step runs. The first still says "Every runner verb and every bare `make verify` of a night run starts through `python3 scripts/jobs.py start -- <command>`", while the next says "the runner steps of the watched lanes are the driver's own child processes inside `python3 scripts/lanes.py advance`: ... the session never hand-starts a lane's runner step". A reader cannot tell whether a lane's repair/review step appears as a `jobs.py list` record to check at wake or only as an unrecorded child of `advance`, so the wake's job-completion check has no defined target for those steps. | mimo-v2.6-flash | fixed — not a test — workflow describes the detached launcher path | no — not a test | disagree — Both current paragraphs describe lane steps using the detached launcher. |
| L1-7 | MAJOR | SPEC | base | docs/adr/0021-review-swarms-until-clean.md | The amendment says the driver reads `next.json` "written by change `ladder-next-step`, bead coding-harness-hwll", and the same paragraph's Status says no part applies "before `ladder-next-step` has merged" — but this change's own WORKFLOW rewrite instructs sessions to run `lanes.py advance` at every wake with no such precondition, and nothing in the diff guarantees `next.json` exists on the lanes it drives. On a worktree whose branch predates that change the driver finds no instruction, so the night routine this diff prescribes silently does nothing for exactly the lanes it was written to serve. | mimo-v2.6-flash | rejected — scripts/next_step.py is on origin/main and every lane merges origin/main before a run; a lane without an instruction is reported on standard error. |  | disagree — A missing instruction is explicitly reported on standard error and treated as nothing to do under criterion 20. |
| L1-8 | MINOR | MAINT | base | lane-driver.yaml, plans/changes/advance-verb/plan.md | The central setting's comment tells the maintainer that `per_lane_limit` "defaults to 2 when the key is absent", yet the same comment says the driver "refuses the call when ... a limit is out of range" and Q-10's recorded answer says "an invalid value refuses the call". An absent key and an out-of-range key are treated differently with no stated reason, and plan step 3 repeats "defaults to two if absent" beside "an invalid value ... refuses the call"; a maintainer editing the file cannot tell which of the two rules a missing key falls under. | mimo-v2.6-flash | rejected — An absent key takes the default and a present key out of range is refused; criteria 11 and 12 ask for exactly that. |  | disagree — The setting distinguishes an absent limit, which defaults to two, from a present out-of-range value, which is refused. |
| L1-9 | MAJOR | MAINT | base | plans/changes/advance-verb/findings.md | The change's own record shows the full `make verify` is red on its head: `tests/test_ci.py::test_every_script_has_a_caller_or_a_declared_reason` fails with "Without a caller and without a reason: lanes.py", alongside two role-check failures. `scripts/lanes.py` was added without a `ci.yml` caller or an `ci_gates.OHNE_AUFRUFER` entry, so the new entry point is unwired by the repository's own rule and the diff carries no fix for it. | mimo-v2.6-flash | rejected — The quoted red run is an earlier rejected attempt; scripts/ci_gates.py declares lanes.py on this head. |  | disagree — `scripts/ci_gates.py` now declares why `lanes.py` has no CI caller; the earlier test failure alone does not establish a failure on the current head. |
| L1-10 | MINOR | MAINT | base | docs/WORKFLOW.md | The wake order says to "call `python3 scripts/lanes.py advance` once" and then "read its standard error, where every stop and skip names its lane and reason", but the earlier paragraph says a lane skipped because another run held its lock "advance skips as nothing to do", and the summary-line rule says such a lane is logged as `unknown` rather than healthy. A skip therefore both counts as nothing to do for the exit code and must be logged as an unchecked lane; the text never says how the session reconciles "reported on standard error by advance" with "logged as unknown because it could not check". | mimo-v2.6-flash | fixed — not a test — workflow says a lane skipped for a held lock is logged as unknown | no — not a test | disagree — The text distinguishes the command’s exit classification from the summary’s assessment of an unchecked lane. |
| L1-11 | MAJOR | SPEC | base | lane-driver.yaml, scripts/next_step_schema.json, scripts/lanes.py | The allow list admits six verbs, but the landed instruction contract's enum contains only four (`review`, `repair`, `hand`, `review-loop`), so no schema-valid instruction can ever name `implement`, `release-loop` or `prepare-loop`; such an instruction is rejected by the contract validation and parks the lane as an invalid instruction, never reaching the disallowed-verb branch, which is therefore dead code under the initial lists. The ADR amendment's promise that the driver may start all six verbs cannot hold for three of them, and criterion 8 is testable for only three verbs — `tests/test_lanes.py::test_allow_list` tests just those three and its docstring concedes the gap instead of a change resolving the mismatch between the central setting and the producer contract. | glm-5.3-flash | rejected — Criterion 8 and the ADR amendment set the allow list as an upper bound; the producer may emit fewer verbs. |  | agree |
| L1-12 | MINOR | SPEC | base | docs/WORKFLOW.md | The rewritten routine states that every stop parks its lane until the mark is lifted, but this change's own rule (also in the ADR amendment text of the same diff) is that a runner refusal (exit 2) stops the lane for the call without any park mark, and the implementation follows criterion 23; a session following the routine text would look for a mark that a refused lane never has and could wait for a `clear` that never applies. | glm-5.3-flash | fixed — not a test — workflow distinguishes runner refusal from a parked lane | no — not a test | disagree — The current workflow explicitly says a runner refusal stops without a park mark. |
| L1-13 | MINOR | MAINT | base | scripts/next_step.py, plans/changes/advance-verb/plan.md | The change edits the dependency's module that the next-step change owns, although the plan's step 6 says not to change the next-step producer and the protected-areas note names only the runner's registries; the edit is a behavior-preserving refactor for the shared schema engine, but nothing in the plan records the authorized touch of that file, so a maintainer diffing the pull request sees a dependency file modified without a stated permission. | glm-5.3-flash | fixed — not a test — plan records the behavior-preserving next-step schema split | no — not a test | disagree — The current plan records the split in `scripts/next_step.py` and its boundary. |
| L2-1 | BLOCKER | SPEC | base | scripts/lanes.py:523-524, scripts/stage2.py:291 | The runner has a fourth exit status: a `review-loop` call whose last round was clean exits 3, not 0/1/2, and the runner was given that code specifically so automation can tell a finished loop from a refusal. The driver maps any non-zero, non-2 code to `step_failure_reason`, so the first driver-started `review-loop` after a clean round parks the lane with "the step failed with exit code 3" — a successfully finished loop is recorded as a failure and needs a hand `lanes.py clear`, the exact hand action this change exists to remove. Spec criteria 13, 17 and 23 and ADR 0021's amendment name only 0, 1 and 2; no test plants exit 3. | qwen3.8-flash | fixed — tests/test_lanes.py::test_clean_review_loop_exit_three | yes — tests/test_lanes.py::test_clean_review_loop_exit_three | disagree — The current driver treats exit 3 from `review-loop` as an advanced lane, and a test covers that case. |
| L2-2 | MAJOR | SPEC | base | scripts/lanes.py, plans/changes/advance-verb/spec.md, scripts/stage2.py:14513 | The hand stop that criterion 13 and Q-12 rest on is never produced. The only two publishers of the instruction write `review`/`repair` (`_name_next_step`) and `review`/`review-loop` (`repair`); nothing in the runner ever publishes verb `hand`, although `next_step.VERBS` and the schema allow it. A repair that handed rows to the orchestrator (`scripts/stage2.py:14306-14309`, the "hand steps for the orchestrator" commit) still leaves `next: review-loop`, so the driver immediately starts another paid round over rows a person has to decide — the case Q-12 decided must stop the lane. `tests/test_lanes.py::test_hand_and_failure` only plants a hand file by hand, so nothing goes red. | qwen3.8-flash | rejected — The instruction is written by the next-step producer, which this change must not alter (plan step 6); a follow-up bead covers the missing hand instruction. |  | agree |
| L2-3 | MAJOR | SPEC | base | lane-driver.yaml:11-12, scripts/next_step_schema.json, plans/changes/advance-verb/spec.md | Three of the six allowed verbs are unreachable and the release transition is missing. The landed instruction schema admits only `review`, `repair`, `hand`, `review-loop`, so a `next.json` naming `implement`, `prepare-loop` or `release-loop` is schema-invalid and parks the lane instead of starting (the driver's schema check runs before the allow-list check in `read_instruction`/`drive`), and criterion 9's claim that `implement` counts as verify-bearing is dead configuration. Nothing ever names `release-loop`, and a clean round publishes no file at all, so a lane whose loop finished is reported as "nothing to do" with exit 0 and silently idles — while `docs/WORKFLOW.md` now forbids hand-starting a lane step. `tests/test_lanes.py::test_allow_list` states in its own docstring that only three of the six verbs are exercised. | qwen3.8-flash | rejected — duplicate of L1-11: the allow list is an upper bound. |  | agree |
| L2-4 | MAJOR | MAINT | base | scripts/lanes.py:433, scripts/stage2.py:14619 | A step is always started with no verb options, so a driver-started `review-loop` on a fresh run carries no `--availability-reported`; with the availability rule present the runner refuses ("run prepare-loop and report its fresh selection ... pass its --availability-reported id"), exit 2. Under criterion 23 that stop takes no park mark, so every later call re-reads the unchanged instruction and re-runs the same refused step forever — a lane that needs round 1 never advances and never escalates. The same applies to `release-loop --restart/--supersedes`. `docs/WORKFLOW.md` ("The session never hand-starts a lane's runner step") removes the hand path that used to supply the receipt. | qwen3.8-flash | rejected — An instruction naming review-loop is written only for a run that already has its selection; a fresh run starts with prepare-loop by hand. |  | disagree — A fresh review loop needs the receipt, but it deletes the previous instruction when it starts; the claimed repeated retry of that unchanged instruction does not follow. |
| L2-5 | MAJOR | MAINT | base | scripts/lanes.py:451-461 | The wait for the job record has no deadline: the driver holds the lane lock and blocks indefinitely. Because lanes run sequentially (`drive`/`advance_command`), one hung runner step stops every later lane in the file, the `advance` call never returns, and the night session never writes the "exactly one UTC summary line" its own routine demands. Nothing in spec, decisions or WORKFLOW bounds a step's wall time (the only declared deadline, `REVIEWER_MINUTES`, is inside a reviewer call). | qwen3.8-flash | rejected — Every reviewer and model call inside a step has its own deadline, and a lost job ends the wait. |  | agree |
| L2-6 | MAJOR | MAINT | base | scripts/lanes.py:146-160, docs/WORKFLOW.md | If the driver itself is killed or its session dies mid-step, the job it launched keeps running, the lane lock dies with the driver, and `next.json` is still the unchanged instruction — so the next `advance` call starts a second runner step for the same change and record. The plan calls this a "named limit", but the same diff deletes the busy-marker rule ("never launch a duplicate") that used to prevent exactly this, and neither `lanes.py` nor `WORKFLOW.md` replaces it with a check of `jobs.py list` for a running job of the lane. | qwen3.8-flash | fixed — tests/test_lanes.py::test_running_lane_job_prevents_duplicate | yes — tests/test_lanes.py::test_running_lane_job_prevents_duplicate | disagree — The current driver checks job records for an active runner in the lane before starting another step. |
| L2-7 | MAJOR | SPEC | base | plans/changes/advance-verb/design.md | The decision record in this same pull request contradicts the decision it records. The ADR 0021 lane-driver amendment says the driver "starts the named step as a child process `scripts/stage2.py <verb> <change>`", and `design.md` repeats "separate runner child processes" with a diagram of driver → runner; `decisions.md` Q-27 (2026-12-03) decided the opposite, spec criterion 7 now demands `python3 scripts/jobs.py start`, and `scripts/lanes.py:431-470` implements the launcher per ADR 0026. The amendment's citation list (`Q-1, Q-4, Q-10, Q-15, Q-20, Q-22, Q-26`) omits Q-27. Phase 6 is told to judge the ADR text as the decision, so it reads a permission the code no longer uses. | qwen3.8-flash | fixed — not a test — Der Designentwurf beschreibt den beschlossenen Job-Starter und dessen Aufrufweg. | no — not a test | disagree — The current ADR and design both specify the detached launcher and cite the launcher decision. |
| L2-8 | MINOR | SPEC | base | plans/changes/advance-verb/spec.md | The amendment bounds "all steps of one call" at 6, while the implementation and criteria 31/32 apply the all-step limit per lane per call, so a file with N lanes can start 6N steps (and up to 5N verify-bearing ones, since `per_lane_limit` allows 5) in one unattended call. A maintainer reading only the ADR gets a different worst case from the one the code permits. | qwen3.8-flash | rejected — duplicate of L2-7: the ADR now names the limit per lane and call. |  | disagree — The current amendment states that the all-step limit applies per lane and call. |
| L2-9 | MINOR | MAINT | base | scripts/lanes.py:301-341 | The central setting and the verb registry are read from the driver's own checkout (`load_config(REPO_ROOT)`, `_known_verbs()` importing the driver's `stage2`), while criterion 4 and Q-15 make each step run the *lane worktree's* `scripts/stage2.py` — and the launcher that is actually run is the lane worktree's `scripts/jobs.py`, which no criterion names. A verb the driver's runner knows but the lane's branch does not (or a lane whose `jobs.py` prints a different start line) is not caught by validation and degrades into the exit-2 retry loop of L2-4. | qwen3.8-flash | rejected — Every lane merges origin/main before a run, so both checkouts know the same verbs; a difference ends as a reported refusal. |  | agree |
| L2-10 | MINOR | MAINT | base | scripts/lanes.py:131-136 | `check_name` reproduces only the form half of `stage2.folder_of` and never requires `plans/changes/<change>/` to exist in the lane's checkout, so a misspelled or stale lane entry reaches the runner, is refused (exit 2), takes no park mark and is retried on every call forever. Also `read_entries()` runs again inside a lane's turn (`find_entry`, `park`), so a file that becomes malformed or duplicated mid-call raises `Refused` and the call exits 2 *after* steps started, against criterion 3's "refused before starting a step"; a change name containing a newline or an overlong name escapes into a lock path and surfaces as an `OSError` traceback instead of a refusal. | qwen3.8-flash | rejected — A refused lane is reported with exit 1 on every call (criterion 23) and starts nothing. |  | agree |
| L2-11 | MINOR | MAINT | base | scripts/lanes.py:441-449 | A launcher refusal is mapped to a failed step: `jobs.py start` exits 2 when tmux or `ps` is missing ("no command was run"), and `start_step` turns any non-zero launcher status into return code 1, so one machine without tmux parks every lane in the file with "job launch failed" as if the step had run and failed. Criterion 23 reserves the park-free stop for a *runner* refusal, and `docs/WORKFLOW.md` now says the session "never clears one to get a lane running again", so those marks need per-lane hand clearing after installing a package. | qwen3.8-flash | fixed — tests/test_lanes.py::test_launcher_missing_tmux_refuses_without_park | yes — tests/test_lanes.py::test_launcher_missing_tmux_refuses_without_park | disagree — The current driver maps launcher exit 2 to an unparked stop, and a test covers missing tmux. |
| L2-12 | MINOR | MAINT | base | scripts/lanes_schema.json, scripts/lanes.py:471-491 | The docs distinguish a park (a stop the orchestrator must repair) from a hold (a maintainer question), and the wake paragraph tells the session to log a lane it could not check as `unknown`; the schema keeps one `park_reason` field for both and the driver prints the same "lane X: parked (...)" line for a held lane, a parked lane and a lane whose lock was contended (contended is printed as "nothing to do"). From `advance`'s output alone a maintainer, or the next session, cannot tell a stop's park from an operator hold or from a lane another run is working. | qwen3.8-flash | rejected — The reason text in the park mark names the cause; no criterion asks for a second field. |  | disagree — Lock contention has a distinct message; the schema and workflow do not require separate stored types for holds and parks. |

Rounds run: 2

Record digest: sha256:61eafa452bf3bd5c6ae86d0c6284cbdc2a66de9f356eb899defc667d41a041a4

Record identity: sha256:89fa10cfae7344244e381db3515990516e6bd9716fa68fa0992b8ed3a2c2ca0d

Cut rounds: 1, 2

Loop state: {"availability": {"checked_at": "2026-12-02T22:46:34+00:00", "failed": {"deepseek-v4-pro": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "glm-5.3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "grok-4.7": "pi call failed: exit 1: opencode-go API error (403): {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy4-flash-free": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model hy4-flash-free isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "hy4-preview": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "kimi-k2.7-code": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model kimi-k2.7-code isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "kimi-k3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}", "qwen3.8-max": "pi call failed: exit 1: 403 {\"type\":\"error\",\"error\":{\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "glm-5.2": "absent from the fresh provider catalog", "hy4": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": []}, "consumed": ["flash", "rung:qwen3.8-flash"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-02T22:38:34+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796251113306, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: hy4, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen4-max.
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 60070 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 60224 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.

<!-- End of released loop record -->

Stage-2 call, 2026-12-04: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1412 files, 6570 commits, 12 rules.

Stage-2 call, 2026-12-05: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1419 files, 6668 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/advance-verb/attempt-1-20261205T020541153648Z-4b729dd4.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1419 files, 6669 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/advance-verb/attempt-2-20261205T020541153648Z-4b729dd4.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1419 files, 6670 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/lanes.py` +29 -11
> - `tests/test_lanes.py` +57 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_lanes.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - F-3: the line is neither `<ID>: fixed — tests/<path>::<function>`, `<ID>: fixed — guard test — tests/<path>::<function>` nor `<ID>: fixed — not a test — <reason>`
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/advance-verb/attempt-3-20261205T020541153648Z-4b729dd4.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1419 files, 7009 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1419 files, 7019 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| R-1 | MAJOR | SPEC | base | scripts/lanes.py:370 | If `next.json` contains invalid UTF-8 bytes, `json.loads` raises `UnicodeDecodeError`, which is not caught. The driver exits with a traceback instead of parking that lane, and later lanes are not processed. An invalid instruction must stop and park only its lane. [Criteria 6, 14 and 15] | Codex | rejected — not reproducible: UnicodeDecodeError is a subclass of ValueError and the existing `except ValueError` at scripts/lanes.py already parks the lane; the targeted test was green on 79ea7daa0 (Codex repair attempt 1, 2026-12-08) | — |
| R-2 | MAJOR | MAINT | base | scripts/stage2.py:13792; scripts/lanes.py:477 | After an accepted implementation, the runner publishes `prepare-loop`. A successful `prepare-loop` leaves that instruction unchanged and asks for its availability report to be shown before `review-loop` runs. The driver therefore ends the lane; on the next wake it runs `prepare-loop` again. The night routine forbids hand-starting the next runner step, so the lane cannot reach review through the prescribed routine and repeats the probes instead. | Codex | fixed — tests/test_lanes.py::test_acknowledged_report_starts_review_loop | — |

Reviewed commit: 79ea7daa0eb79a611d75384fbb54c2ec12f2c5a8

Phase 6 verdict: codex 01a255dc-3e90-7542-833e-e995eedaac3a, 2026-12-08
Reviewer session: codex 01a255dc-3e90-7542-833e-e995eedaac3a — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1419 files, 7020 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/advance-verb/attempt-1-20261208T144031680605Z-93e0d20f.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1419 files, 7022 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/advance-verb/attempt-2-20261208T144031680605Z-93e0d20f.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1419 files, 7022 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/lanes.py` +4 -1
> - `tests/test_lanes.py` +18 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_lanes.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - R-2: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/advance-verb/attempt-3-20261208T144031680605Z-93e0d20f.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1419 files, 7034 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1419 files, 7045 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | fix-r2 | scripts/lanes.py:493 | After an availability report is acknowledged, a launcher refusal consumes the acknowledgement even though `review-loop` never starts. The unchanged instruction still names `prepare-loop`, so the next advance starts preparation again instead of preserving the acknowledged handoff. [Criteria 37–38] | Codex | fixed — tests/test_lanes.py::test_launcher_refusal_keeps_the_acknowledged_report | — |
| P6-2 | MAJOR | MAINT | base | scripts/lanes.py:449 | One unreadable job record stops every lane, including lanes unrelated to that job. The driver cannot associate the unreadable record with a lane, but treats it as a stop for each one; consequently, a stale or damaged job record prevents all otherwise valid lane work. | Codex | rejected — deliberate fail-closed: a job record the driver cannot read may belong to any lane, and starting a step in a lane whose job is still running would start it twice (ADR 0026, one job per lane). The reason on standard error names the record; the operator removes or repairs it. Narrowing the stop to one lane needs the record to be readable. | — |

Reviewed commit: 09342f7fbb79040079aca94599b6d9338934c13d

Phase 6 verdict: codex 01a256fa-5952-7a23-9d0e-c1d4e571c8d7, 2026-12-08
Reviewer session: codex 01a256fa-5952-7a23-9d0e-c1d4e571c8d7 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1419 files, 7046 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/advance-verb/design.md, plans/changes/advance-verb/plan.md, plans/changes/advance-verb/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1419 files, 7054 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.

Reviewed commit: 38a6ac685abf0e85962f2557374a1a2ffe92c12c

Phase 6 verdict: codex 01a25731-de15-7d90-9fc1-0600cc343989, 2026-12-08
Reviewer session: codex 01a25731-de15-7d90-9fc1-0600cc343989 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
