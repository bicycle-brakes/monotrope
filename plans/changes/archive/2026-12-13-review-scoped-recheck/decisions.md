---
title: "Decisions — review-scoped-recheck"
class: feature
status: accepted
implementation_status: done
date: 2026-12-08
created: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-har2
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-08", model: "claude-fable-5-2"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, interview]
---

# review scoped recheck — Decisions

Phase 1a for `review-scoped-recheck` (bead `coding-harness-har2`). The maintainer answered four grouped questions in the conversation on 2026-12-08, in German; the groups H1 to H6 and their recommendations stand in the bead notes of 2026-12-07. Each record links the items of the complete research run `44539d038484e5211b87abe209e83076` that its answer closes. The earlier run `79016d268f4ba5eebaba5dae3dd76422` was incomplete; both runs are recorded in `research.md`.

The maintainer's word of the same day for the neighbouring changes holds here too: modularity — the scope rule of a re-check is one function with one caller, not a condition repeated in each path.

## Q-1 · H1: what a phase-6 re-check reads

asked: 2026-12-08
answer: "Abhängig vom Befund"
answered_by: maintainer
status: answered
research_items:
  - 44539d038484e5211b87abe209e83076/H-1
  - 44539d038484e5211b87abe209e83076/H-3
  - 44539d038484e5211b87abe209e83076/H-6
  - 44539d038484e5211b87abe209e83076/H-8
  - 44539d038484e5211b87abe209e83076/H-10
  - 44539d038484e5211b87abe209e83076/H-17
  - 44539d038484e5211b87abe209e83076/H-18
  - 44539d038484e5211b87abe209e83076/H-20
  - 44539d038484e5211b87abe209e83076/H-29
  - 44539d038484e5211b87abe209e83076/H-39
  - 44539d038484e5211b87abe209e83076/H-41
  - 44539d038484e5211b87abe209e83076/H-42
  - 44539d038484e5211b87abe209e83076/H-45
  - 44539d038484e5211b87abe209e83076/H-49
  - 44539d038484e5211b87abe209e83076/H-52
  - 44539d038484e5211b87abe209e83076/H-62
  - 44539d038484e5211b87abe209e83076/H-68
  - 44539d038484e5211b87abe209e83076/H-70
  - 44539d038484e5211b87abe209e83076/H-72
  - 44539d038484e5211b87abe209e83076/H-73
  - 44539d038484e5211b87abe209e83076/H-80
  - 44539d038484e5211b87abe209e83076/H-82
  - 44539d038484e5211b87abe209e83076/H-85
  - 44539d038484e5211b87abe209e83076/H-86
  - 44539d038484e5211b87abe209e83076/H-89
  - 44539d038484e5211b87abe209e83076/H-91
  - 44539d038484e5211b87abe209e83076/H-98
context: |
  Topic: the input of a phase-6 re-check after a repair. The maintainer first asked: "Können wir die ersten Review Runden alles machen und dann irgendwann nur noch die Änderung?" — yes: the first phase-6 review and the review loop before it read the whole change; the question was from which round on the re-check narrows.
  Intention: a lane ends when its repair is right; a re-check does not keep finding new places in code the repair never touched, as on 2026-12-08 in night-allow-list (three phase-6 rounds).
  Today: every re-check reads the whole phase-6 input again (ADR 0017 item 5; ADR 0021's consumed-ladder sentence "the reviewer's read of the whole diff"; `docs/WORKFLOW.md`; `prompts/06-review.md`).
  Offered: from the first re-check on (recommended by the orchestrator); from the second re-check on; depending on the finding (chosen).
  Repository change: a re-check reads the whole change as long as the previous phase-6 round had a MAJOR or BLOCKER row, and only the scope of the repair once the previous round had MINOR rows only. The fresh full `make verify` before every phase-6 call stays unchanged. The scope instruction lives in the runner, so kit instances receive it; the sentences that state the whole diff (ADR 0021's consumed-ladder amendment, `docs/WORKFLOW.md`, the Input line of `prompts/06-review.md`, criterion 11 of ladder-next-step) are amended for the scoped case in this change's decision pull request.
  Architecture change: none; the read boundary of the reviewer (a request on the Pi path, the CLI's confinement on the Codex path) stays as documented.

In the context of re-checks that read the whole change every round, facing a choice between narrowing at once, narrowing one round later and narrowing by severity, we decided that a re-check reads the whole change while the previous round had a MAJOR or BLOCKER row and only the repair's scope once it had MINOR rows only, to keep a full second look where something serious was found, accepting the most complicated of the three rules — 2026-12-08

## Q-2 · H2: findings a re-check makes outside the repair

asked: 2026-12-08
answer: "Kleine sofort beheben, Rest sammeln"
answered_by: maintainer
status: answered
research_items:
  - 44539d038484e5211b87abe209e83076/H-2
  - 44539d038484e5211b87abe209e83076/H-4
  - 44539d038484e5211b87abe209e83076/H-5
  - 44539d038484e5211b87abe209e83076/H-7
  - 44539d038484e5211b87abe209e83076/H-9
  - 44539d038484e5211b87abe209e83076/H-19
  - 44539d038484e5211b87abe209e83076/H-21
  - 44539d038484e5211b87abe209e83076/H-22
  - 44539d038484e5211b87abe209e83076/H-23
  - 44539d038484e5211b87abe209e83076/H-30
  - 44539d038484e5211b87abe209e83076/H-34
  - 44539d038484e5211b87abe209e83076/H-37
  - 44539d038484e5211b87abe209e83076/H-38
  - 44539d038484e5211b87abe209e83076/H-40
  - 44539d038484e5211b87abe209e83076/H-43
  - 44539d038484e5211b87abe209e83076/H-44
  - 44539d038484e5211b87abe209e83076/H-65
  - 44539d038484e5211b87abe209e83076/H-69
  - 44539d038484e5211b87abe209e83076/H-71
  - 44539d038484e5211b87abe209e83076/H-74
  - 44539d038484e5211b87abe209e83076/H-79
  - 44539d038484e5211b87abe209e83076/H-81
  - 44539d038484e5211b87abe209e83076/H-83
  - 44539d038484e5211b87abe209e83076/H-84
  - 44539d038484e5211b87abe209e83076/H-87
  - 44539d038484e5211b87abe209e83076/H-90
context: |
  Topic: a MINOR finding of a re-check that lies outside the repair. The maintainer first asked: "Bekommen wir keine bead s Schwemme wenn wir Minor auslagern?" — one bead per finding would be one; the offer was changed to at most one bead per change.
  Intention: no further round for a small side finding, and no flood of beads.
  Today: every finding is repaired in the change or rejected with a reason; house rule 10 allows a follow-up bead for a MINOR finding of display, messages or rare edge cases.
  Offered: one collecting bead per change (recommended by the orchestrator); fix the small ones at once and collect the rest (chosen); move nothing.
  Repository change: a MINOR finding outside the repair that the orchestrator can fix by hand in a few lines is fixed in the change; the rest goes into one collecting bead per change, created by the orchestrator, and its row reads `rejected — moved to bead <id>` — a form the closed status grammar and the merge gate already accept, no new status and no new next-step verb. MAJOR and BLOCKER findings stay in the change; "below MAJOR" means the Severity cell is exactly `MINOR`. The second-finding-of-one-mechanism rule stays authoritative and is not replaced; house rule 10's conditions hold for what may be moved.
  Architecture change: none.

In the context of side findings that open another round each, facing a choice between a collecting bead, fixing small ones at once and moving nothing, we decided that the orchestrator fixes what is a few lines by hand and moves the rest into one collecting bead per change, to end the lane without losing the finding, accepting that "a few lines" is the orchestrator's judgement — 2026-12-08

## Q-3 · H3 and H4: scope, texts, class and ADR form

asked: 2026-12-08
answer: "Ja, so"
answered_by: maintainer
status: answered
research_items:
  - 44539d038484e5211b87abe209e83076/H-16
  - 44539d038484e5211b87abe209e83076/H-24
  - 44539d038484e5211b87abe209e83076/H-25
  - 44539d038484e5211b87abe209e83076/H-26
  - 44539d038484e5211b87abe209e83076/H-27
  - 44539d038484e5211b87abe209e83076/H-28
  - 44539d038484e5211b87abe209e83076/H-31
  - 44539d038484e5211b87abe209e83076/H-32
  - 44539d038484e5211b87abe209e83076/H-33
  - 44539d038484e5211b87abe209e83076/H-35
  - 44539d038484e5211b87abe209e83076/H-36
  - 44539d038484e5211b87abe209e83076/H-46
  - 44539d038484e5211b87abe209e83076/H-50
  - 44539d038484e5211b87abe209e83076/H-51
  - 44539d038484e5211b87abe209e83076/H-53
  - 44539d038484e5211b87abe209e83076/H-57
  - 44539d038484e5211b87abe209e83076/H-58
  - 44539d038484e5211b87abe209e83076/H-60
  - 44539d038484e5211b87abe209e83076/H-61
  - 44539d038484e5211b87abe209e83076/H-64
  - 44539d038484e5211b87abe209e83076/H-66
  - 44539d038484e5211b87abe209e83076/H-75
  - 44539d038484e5211b87abe209e83076/H-76
  - 44539d038484e5211b87abe209e83076/H-93
  - 44539d038484e5211b87abe209e83076/H-95
  - 44539d038484e5211b87abe209e83076/H-96
  - 44539d038484e5211b87abe209e83076/H-97
context: |
  Topic: what this change amends and in which form.
  Intention: one small feature change; the round rules stay where they are decided.
  Today: ADR 0017 item 5 and the 4b and phase-6 texts state the whole diff; ADR 0017 item 6 (three rounds) is superseded history, amended by ADR 0021; part (c) of the bead (findings name their mechanism) shipped as `coding-harness-har2.1` (review-mechanism).
  Offered: as proposed (chosen); a new ADR file; merge into `coding-harness-3rtn`.
  Repository change: class `feature`; a dated amendment section in `docs/adr/0017-codex-repairs-taken-findings.md`, no new ADR file and no new number; item 5 and the 4b and phase-6 texts are amended; part (c) is recorded as delivered by har2.1 and is not built again; the two-round rule and every round ceiling stay with `coding-harness-3rtn` and ADR 0021 and are not restated here. The prompts are held: the orchestrator carries their edits on the branch for the maintainer's merge, as the decision pull request.
  Architecture change: none; no interface breaks, so the class is not architectural.

In the context of a rule that touches an ADR, two prompts and the workflow text, facing a choice between an amendment section, a new ADR and merging into the review-loop change, we decided for class feature with a dated amendment in ADR 0017, to keep the change small and the round rules in one place, accepting that ADR 0017 grows a further section — 2026-12-08

## Q-4 · H5 and H6: details and what stays outside

asked: 2026-12-08
answer: "Ja, beides so"
answered_by: maintainer
status: answered
research_items:
  - 44539d038484e5211b87abe209e83076/H-11
  - 44539d038484e5211b87abe209e83076/H-12
  - 44539d038484e5211b87abe209e83076/H-13
  - 44539d038484e5211b87abe209e83076/H-14
  - 44539d038484e5211b87abe209e83076/H-15
  - 44539d038484e5211b87abe209e83076/H-47
  - 44539d038484e5211b87abe209e83076/H-48
  - 44539d038484e5211b87abe209e83076/H-54
  - 44539d038484e5211b87abe209e83076/H-55
  - 44539d038484e5211b87abe209e83076/H-56
  - 44539d038484e5211b87abe209e83076/H-59
  - 44539d038484e5211b87abe209e83076/H-63
  - 44539d038484e5211b87abe209e83076/H-67
  - 44539d038484e5211b87abe209e83076/H-77
  - 44539d038484e5211b87abe209e83076/H-78
  - 44539d038484e5211b87abe209e83076/H-88
  - 44539d038484e5211b87abe209e83076/H-92
  - 44539d038484e5211b87abe209e83076/H-94
  - 44539d038484e5211b87abe209e83076/H-99
  - 44539d038484e5211b87abe209e83076/H-100
research_neighbours: {keep: [plans/changes/review-mechanism/spec.md, plans/changes/adr-0021-consumed-ladder/spec.md, plans/changes/ladder-next-step/spec.md, plans/changes/phase6-guard-evidence/spec.md, plans/changes/repair-scope-guard/spec.md, plans/changes/red-first-baseline/spec.md, plans/changes/review-loop-deep-a/spec.md, plans/changes/review-diff-4000/spec.md], drop: [plans/changes/cut-rounds-no-headings/spec.md], add: []}
context: |
  Topic: the remaining items of the research run — details of the build and items outside this change.
  Intention: every open item has an answer before the spec is drafted.
  Today: a re-check is opened by any heading that starts with `## Phase 6`; the research header declares two neighbours and the packet suggests seven more; AGENTS.md carries dated sentences on DeepSeek and GLM.
  Offered: both as described (chosen); H5 as described and a bead for H6; show the items one by one first.
  Repository change: a re-check is recognised by the strict heading grammar of the findings reader (`## Phase 6 — …`), not by the bare prefix; the neighbours are the two given and the packet's suggestions except cut-rounds-no-headings; ladder-next-step stays a neighbour because its criterion 11 is amended with Q-1; the `next: review` route this change relies on is the one in the tree. `review_round_open` governs spec-review rounds only and is not touched. Outside this change: the dated DeepSeek and GLM sentences of AGENTS.md (the maintainer's text; GLM is handled by `coding-harness-wq1m` Q-45), the governance of model names and subscription dates, and the online topics (SARIF as interchange, public advisories on incomplete fixes).
  Architecture change: none.

In the context of twenty items that are details or lie outside, facing a choice between settling them together, a bead for the outside ones and a one-by-one reading, we decided to settle them together as described, to let the draft start, accepting that the stale AGENTS.md sentences stay until their own change — 2026-12-08

## Spec review round 1 — settled by the orchestrator (2026-12-08)

Thirteen rows (S-1 to S-13). The line through all of them: when the runner cannot tell that a narrow re-check is safe, it reviews the whole change. A whole-change review is today's behaviour, so falling back to it loses nothing; a refusal would close a lane for good, because a recorded verdict cannot be edited.

- **[DETAIL] S-1:** the repair's scope is the change's own commits after the reviewed commit — the non-merge commits on the first-parent chain. A clean merge of main is not part of it. When a merge after the reviewed commit resolved a conflict, or the reviewed commit is not an ancestor of HEAD (a rebase), the re-check reads the whole change.
- **[DETAIL] S-2:** a re-check after a clean round (no rows) reads the whole change.
- **[DETAIL] S-3:** only a round whose every row has the Severity cell exactly `MINOR` narrows the next re-check. Any other Severity text — `[AMBIGUITY]`, a misspelt word, free text — counts as serious, and the whole change is read. What the Finding cell begins with does not matter.
- **[DETAIL] S-4:** the Severity counts as written, whatever the row's Status: a rejected MAJOR row still makes the next re-check a whole-change one.
- **[DETAIL] S-5:** the scoped re-check is given the rows of the preceding block that a repair addressed (Status `fixed`, or `taken` before the repair's mark), and judges their class; rejected rows, moved rows and the rows of earlier rounds are not given.
- **[DETAIL] S-6 and S-7 (MAJOR, settled here and in the plan):** criterion 4 refuses nothing. When the preceding block's severities or its `Reviewed commit:` line cannot be read, the re-check reads the whole change and says so in its call line. The transition of `prompts/07-commit.md` step 4 (a block that predates the `Reviewed commit:` line gets a re-check, which writes it) therefore stays open and that file is not changed.
- **[DETAIL] S-8 (MAJOR, settled here and in the plan):** the reviewer gets the scope as a commit range and the list of files the repair changed, in the runner's instruction; it reads the read-only tree itself, as today. No diff is written into the prompt, so the 4,000-line cut of review-diff-4000 does not apply.
- **[DETAIL] S-9:** an out-of-repair finding is a row of a scoped re-check whose `Where` names no file of the repair's file list. Rows of the first review and of a whole-change re-check are never out-of-repair; they are decided as today.
- **[DETAIL] S-10:** the two mechanical rules are gated: the findings gate that already reads duplicate marks refuses a `rejected — moved to bead <id>` row whose Severity is not exactly `MINOR`, and a change whose phase-6 blocks name more than one bead id in such rows. Everything else in criteria 7 to 10 is doctrine in the texts of S-12.
- **[DETAIL] S-11 (MAJOR, settled here and in the plan):** "a few lines by hand" is the orchestrator's judgement (Q-2) and no test can refute it. Criteria 7 and 8 become one: an out-of-repair MINOR finding is either fixed in the change or moved to the change's one collecting bead; the criterion goes red only on what S-10 gates. The ledger entry for the judgement itself is "not a test".
- **[DETAIL] S-12:** the texts are, by name: `docs/adr/0017-codex-repairs-taken-findings.md` (dated amendment; item 5), `docs/adr/0021-review-swarms-until-clean.md` (the consumed-ladder sentence on the whole diff, read with this amendment), `docs/WORKFLOW.md` (phase 4b, phase 6, night-run rule 1, "Hand repairs"), `prompts/04b-review-loop.md`, `prompts/06-review.md`, and criterion 11 of ladder-next-step. ADR 0025 is not amended: the fresh full `make verify` before every phase-6 call stays.
- **[DETAIL] S-13:** the two by-hand paths (the night run's read-only Sonnet sub-agent and the spike's Opus review) follow the same rule from the doctrine text; the orchestrator states the scope in its request and in the block it records. No runner check applies to them, and the spec says so.

## Q-5 · The ADR answer of this change: an amendment of accepted ADRs is an ADR change

asked: 2026-12-09
answer: "Antwort auf „ja“ korrigieren"
answered_by: maintainer
status: answered
context: |
  Topic: which answer the ADR question of this change carries once it amends ADR 0017 and ADR 0021.
  Intention: the recorded answer and the files the change edits say the same thing.
  Today: `decisions/answers/review-scoped-recheck/adr.yaml` answers "no" (no new ADR), the spec header claims both ADR files since plan step 4, and the gate `interview-minimums` is red (loop row L2-1). Offered: correct the answer to "yes" (the orchestrator's recommendation); move the two ADR amendments into a decision pull request of their own.
  Repository change: the ADR answer of this change reads "yes"; the spec header keeps `adr_files` with both ADRs; the pull request is a decision pull request and the maintainer merges it.
  Architecture change: none beyond the two dated amendments (Q-3).

In the context of a change that amends two accepted ADRs, facing a choice between correcting its ADR answer and splitting the amendments off, we decided to correct the answer to "yes", to keep the rule, its texts and its ADR wording in one reviewed pull request, accepting that the pull request becomes a decision pull request. — 2026-12-09

## Q-6 · After the repair of loop round 2: one further round

asked: 2026-12-09
answer: "Genau eine weitere Runde"
answered_by: maintainer
status: answered
context: |
  Topic: what follows the repair of loop round 2, two of whose taken rows (L2-3, L2-5) have their origin in the first repair.
  Intention: the repair brake of the workflow hands this decision to the maintainer.
  Today: the next round is refused while accepted rows begin `fix-r`. Offered: exactly one further round (the orchestrator's recommendation); straight to phase 6; stop and look for the cause.
  Repository change: none; exactly one further loop round runs after the repair. If it again finds faults a repair introduced, the orchestrator stops and asks again.
  Architecture change: none.

In the context of a repair that introduced two faults, facing a choice between one more loop round, phase 6 at once and a stop, we decided that exactly one further round runs, to have the second repair read by the loop before phase 6, accepting one more round. — 2026-12-09
