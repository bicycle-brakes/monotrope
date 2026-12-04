---
title: "Findings — advance-verb"
category: findings
status: draft
implementation_status: none
date: 2026-11-24
created: 2026-11-24
last_reviewed: 2026-11-24
updated: 2026-12-04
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
