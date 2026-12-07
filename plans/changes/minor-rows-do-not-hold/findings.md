---
title: "Findings — minor-rows-do-not-hold"
category: findings
status: draft
implementation_status: none
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-fyf8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — minor-rows-do-not-hold

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1411 files, 6701 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6702 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:6c3790c05d1b4740b8eb6fc0bbd7b78f3f8e5526deb0ec06a73645f02c10fe93

Spec review commit: 793aa86e21c8f0587e390e0edfe2c9332d6b05ca

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md AC2, Non-goals; decisions.md Q-1 | It is unclear whether a detail answer releases the open-ambiguity hold or only stops the review going stale. Reading A: Q-1's answer says only that answered [AMBIGUITY] and MINOR rows "do not stale the newest review". The Non-goals keep "maintainer authority over substantive decisions", and WORKFLOW §4 step 4 and the phase-2a prompt have the human settle every [AMBIGUITY]. Under this reading the row keeps refusing implement until a maintainer answers `Q-<n> · Ambiguity <row id>`, and AC2 is out of scope. Reading B (AC2 as written): the orchestrator's [DETAIL] alone releases the row. Take a round-two spec whose only open row is an [AMBIGUITY] answered by a detail: A refuses implement and B admits it. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md AC2, AC3, AC8 | It is unclear whether AC2's release of an [AMBIGUITY] row needs the exception itself to apply. Reading A: the row is released only when the only body changes since the review are eligible detail answers (AC1's condition). Reading B: any detail answer that names the row releases it, however the review is otherwise admitted. Input: after round three, one final-draft edit that changes a criterion and adds a [DETAIL] for an open [AMBIGUITY] row. A refuses and names the row. B admits it through the final-draft rule, so the orchestrator settles the ambiguity in the same edit as a substantive change. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md AC3, AC8, Open decisions second [DETAIL] | It is unclear whether body versions that only add detail answers count against the one body edit the final draft may make after round three. Today `body_edits_after_review` counts every changed body version. Input: after round three, commit 1 adds a detail answer and commit 2 edits a criterion (or the other order). Reading A: they count, so there are two edits and the review is refused as stale. Reading B: they do not count, so the criterion edit is the one final draft and is admitted. "Separate admission routes" names both routes but not how they combine across versions. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md AC8; research.md Topic (Acceptance) | The bead's acceptance asks for "a test where round 3 leaves one MINOR row ... and a test where the same answer edits a criterion and implement refuses as stale"; Q-1 accepted this recommendation for building. AC8 and the second Open-decisions [DETAIL] admit exactly that input, because one body edit after round three passes as the final draft. Reading A (bead): a round-three answer that also edits a criterion is refused. Reading B (spec): it is admitted. Under the spec, the bead's second test cannot pass. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md AC1 Refuted by | AC1's refuting case cannot go red against today's code. After round three, a single body edit is already admitted as the final draft (`_review_part`: with `rounds >= 3`, only `edits > 1` refuses). So a third-round MINOR row answered by one detail-only edit is admitted with or without this change. The spec does not name the inputs that today's code refuses and the change must admit: the newest review at round two plus a detail-only edit, or round three plus two separate detail-only commits. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md Terms (Detail answer), AC4 | The spec does not define the form a detail answer takes, so the implementer would have to invent it. Undecided: what one entry is (a single line beginning [DETAIL], or a paragraph up to the next [DETAIL]). How an entry "identifies a row": a bare ID, an ID qualified by block or round, or an ID anywhere in the text. What happens when an entry names two rows, or a row ID that occurs twice in the newest block or also in older blocks (WORKFLOW §4 lets IDs repeat across tables). Whether "states the answer and its reason" is checked at all or is only a convention. Until this is fixed, no test input can be built for AC4's "unrelated, missing or major-row reference". | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | spec.md AC5, AC9, Open decisions first [DETAIL] | AC9 requires the documents to describe the section boundary, but the spec defines neither the boundary nor an "unreadable section". Undecided: whether Open decisions ends at the next `## ` heading or at end of file. What holds when the heading is missing, duplicated, renamed, inside a fenced block, or followed by another section. Whether blank lines or a changed trailing newline around an appended entry still "preserve the reviewed section's existing text". So no input refutes AC5's "unreadable section". AC5's other case, a reviewed fingerprint in no commit, is already refused by the existing early return in `_review_part` before the exception runs, so that case cannot tell a built exception from none. | Opus | in spec | — |
| S-8 | [AMBIGUITY] | SPEC | base | spec.md Open decisions first [DETAIL]; templates/spec.md Open decisions | The template has an empty Open decisions section say "None open." Reading A (only additions; existing text must stay): the first detail answer must leave "None open." standing above it, because replacing the line voids the exception and makes the review stale. Reading B: removing the placeholder is allowed. Take a round-two spec whose Open decisions read "None open.": A refuses a clean answer that replaces the line, and B admits it. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md Terms, AC1, AC2, AC4 | A row may have Severity MAJOR or BLOCKER and still start its Finding with [AMBIGUITY]; `open_ambiguity_rows` reads both cells. Reading A: such a row counts as an [AMBIGUITY] row and is eligible, so at round two the orchestrator can answer a MAJOR- or BLOCKER-weight ambiguity with a detail. Reading B: its MAJOR or BLOCKER severity excludes it (AC4's "major-row reference"), so it holds as today. | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | spec.md AC1; WORKFLOW §4 "The Opus re-check" | The spec does not say what happens when the newest review is a fallback block. The Opus re-check is defined as "the next spec-review call on the unchanged spec", and the admission sets `recheck` only when `stale is None`. Undecided: whether a fallback review kept current only by detail answers qualifies for the exception. Whether the inventory still lists it for an Opus re-check. Whether the next Opus call on the detail-edited spec is a re-check (no new round) or a new round. At round three a new round is refused without fourth-round authorization. | Opus | in spec | — |
| S-11 | MINOR | SPEC | base | spec.md AC9, Definition of Done | AC9 goes red only if a document says that all spec edits or all ambiguity rows pass. WORKFLOW line 2434 tells the night-run orchestrator to write non-BLOCKER answers "as [DETAIL] in decisions.md", and §4 step 4 has the maintainer answer every [AMBIGUITY]. Documents that keep either sentence next to a new exception paragraph still pass AC9, yet an orchestrator following line 2434 never triggers the exception. The Definition of Done also does not list `prompts/02a-spec-review.md` among the documents that change, although AC2 contradicts its rule "the human settles it, never you". | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6703 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6709 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:7560a03cdc516532271f9140c5867d72c11bf30a6c37ed06e92197c5dd13930d

Spec review commit: 05388367ecd30acd799cde011d4cc4febde2efc5

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md AC1, AC11, Non-goals; research.md Topic (proposed AGENTS.md sentence); decisions.md S-9 | It is unclear whether open MAJOR and BLOCKER rows hold admission once the exception applies. Reading A, the bead's proposed sentence "From round two, only MAJOR and BLOCKER rows hold a change": an open MAJOR or BLOCKER row in the newest review stops the exception, or refuses implement. Reading B, decisions.md S-9 "holds as today": severity changes nothing. Today an open MAJOR row never refuses a current review, and neither does an open BLOCKER row below round three (`_review_part` checks BLOCKER only at `rounds >= 3`). Input: a round-two review with open MAJOR row S-1 and MINOR row S-2, and one commit that adds only `[DETAIL] S-2: x`. A refuses implement. B admits it with S-1 not worked in. The AGENTS.md sentence that AC11 asks for says different things under each reading. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md Terms (Detail answer), AC1, AC2 | It is unclear whether a detail-answer line that the newest review already read counts as a matching detail answer. The Term defines a detail answer by its form and an ID in the newest block, not as a line added since that review. AC1's condition also holds vacuously when the body is unchanged. Row IDs restart in each round (round one and this round both begin at S-1). Input: round two's MINOR row S-2 was answered by `[DETAIL] S-2: x`. Round three ran on that body and raised an open `[AMBIGUITY]` row also called S-2. The spec is not changed after round three. Reading A: only lines added since the newest review match, and the exception needs at least one such line. S-2 holds and implement refuses. Reading B: the old line names S-2, which occurs once in the newest block, so the row is released and implement admits. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md Terms (Detail answer), AC3, AC4, AC8 | The Term counts "naming exactly one row ID that occurs exactly once in the newest qualifying review block" as part of what a detail answer is. AC4 still calls answers with a missing, duplicated or multiple reference detail answers. So it is unclear what "a detail answer is added" covers in AC3 and AC8. Input: after round three, one commit edits a criterion and adds `[DETAIL] S-9: x`, and the newest block has no row S-9. Reading A (the Term): no detail answer was added, so AC8's final-draft route admits the edit. Reading B (AC4's usage): an ineligible detail answer was added, so AC3 refuses the review as stale. The same split holds for a line naming two IDs, or an ID that occurs twice in the block. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md AC5, AC3, AC8 | It is unclear whether AC5 only takes the exception out of play or refuses implement. Input: after round three, one commit duplicates the `## Open decisions` heading and adds `[DETAIL] S-2: x` for a MINOR row S-2. Reading A ("the exception does not admit"): the existing rules decide. With the section unreadable, no line stands "in Open decisions", so AC8's final-draft route admits the single edit. Reading B: an unreadable section refuses implement. At round two both readings refuse; the outcomes differ only after round three. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | base | spec.md AC4; prompts/02a-spec-review.md (Severity cell) | The review prompt allows a Severity cell that begins with `[AMBIGUITY]` and continues, such as `[AMBIGUITY] BLOCKER`, and `review_severity` accepts it. AC4 says the Severity cell "is" `MINOR` or `[AMBIGUITY]`. Reading A (exact cell): a row with Severity `[AMBIGUITY] BLOCKER` is ineligible and holds as today. Reading B (the cell begins with the mark, the way `open_ambiguity_rows` reads it): the row is eligible, so at round two a detail answer releases a BLOCKER-weight ambiguity. The same question applies to a lowercase `minor`, which the reader accepts as a severity. | Opus | in spec | — |
| S-6 | [AMBIGUITY] | SPEC | base | spec.md AC1, AC9 | No document defines "full Opus review". The Opus re-check of a fallback is written as an Opus block headed `## Phase 2a — Opus 5.5 (Opus re-check of the fallback review, same round), …`. Reading A: the re-check is an Opus review, so once it is the newest block the exception applies. Reading B: "full" excludes the re-check, which stands for the fallback's round, so AC9's existing rules apply. Input: a round-two fallback block, then its Opus re-check with a MINOR row S-1, then one commit that adds only `[DETAIL] S-1: x`. A admits implement; B refuses the review as stale. | Opus | in spec | — |
| S-7 | [AMBIGUITY] | SPEC | base | spec.md AC11, AC3, AC4; docs/WORKFLOW.md night-run rule 3 | The night-run rule today has the orchestrator answer every row except BLOCKERs as `[DETAIL]`, MAJOR rows included. AC11 forbids sending "the night-run answer" to `decisions.md`, while AC4 makes a detail answer to a MAJOR row ineligible. Reading A: every night-run answer, MAJOR included, now goes into the spec's Open decisions. A MAJOR answer then makes the review stale, and after round three AC3 also refuses the final draft that works the row in. Reading B: only MINOR and `[AMBIGUITY]` answers move to the spec. MAJOR answers stay out of Open decisions, either in `decisions.md` (which AC11's refuting case as written counts as red) or not given by the orchestrator at all. Input: round three leaves one MAJOR row S-1, and a final draft works it into a criterion. Under A the orchestrator also writes `[DETAIL] S-1: x` and implement refuses. Under B it does not, and the final draft is admitted. | Opus | in spec | — |
| S-8 | [AMBIGUITY] | SPEC | base | spec.md Terms (Open decisions section), AC5 | It is unclear whether a fenced `## Open decisions` line anywhere in the body makes the section unreadable, or only when no unfenced heading exists. Input: a spec whose Terms quote the template in a fenced block that contains `## Open decisions`, with one real section at the end, and one round-two commit that adds an eligible detail answer. Reading A (any fenced occurrence is a "fenced heading"): the section is unreadable and the review is stale. Reading B (fenced lines are ignored, as they are when finding the section's end): the section is readable and the review stays current. | Opus | in spec | — |
| S-9 | MINOR | SPEC | base | spec.md Terms (Detail answer); prompts/02a-spec-review.md | The Term requires the row ID in the form `S-<n>`, but neither the review prompt nor the runner fixes that form; the reviewer chooses the ID. The spec does not say whether this change makes the prompt or the runner require `S-<n>`, or whether the syntax accepts whatever ID the row carries. As written, a review whose rows are named, for example, `R-1` can never be answered under the exception. | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | spec.md AC2 Refuted by | The second refuting case cannot change the admission outcome. When another body change prevents the exception, the review is stale. Below round three it is refused, and from round three AC3 refuses it. So implement refuses whether or not the row was released; only the reason it names would differ, and the spec does not say which reason admission must name. A build that releases the row in this case therefore still passes the criterion. | Opus | in spec | — |
| S-11 | MINOR | SPEC | base | spec.md AC11 Refuted by, Definition of Done | AC11 counts AGENTS.md among the documents that describe the exception, but its refuting cases name only the workflow and the prompt. An AGENTS.md that gains no sentence about the exception refutes nothing listed, and neither does one that contradicts the admission. The Definition of Done only asks that AGENTS.md "move" in the same pull request, so one unrelated line passes too. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6712 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6714 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:fcb8926ec5a6897cc9cc9472585b3490d8229fa068b3042cd9cd71b3aa31a785

Spec review commit: 9e5b75c348c8cbe2133ea854dac546cf54ae4062

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md AC3, AC9, Terms (Detail line); decisions.md round-one S-10 | It is unclear whether criterion 3's refusal of the final-draft route also applies when the newest qualifying review is a fallback block. Reading A: the Detail line term and criterion 3 name no reviewer, so a detail line counts against any newest qualifying review, a fallback included. Reading B: criterion 9 keeps "the existing fallback and Opus re-check rules … without the exception", and round-one S-10 says "a fallback block keeps today's rules", which include the final-draft route. Input: round three ran as a fallback block with no re-check yet, and one commit edits a criterion and adds `[DETAIL] S-1: x` for a MINOR row S-1. Under A, implement refuses the review as stale. Under B, today's code admits the single edit as the final draft. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md AC3, AC1; research.md Topic; Open decisions second [DETAIL] | It is unclear what "another part of the spec body" in criterion 3 covers. Reading A (the bead's "as long as only the Open decisions section changed"): a part is a section, so only changes outside Open decisions trigger the refusal. Reading B (the second Open-decisions line, "edits accompanying any detail answer do not use the final-draft route"): any change except added detail lines and blank lines triggers it. Input: after round three, one commit adds `[DETAIL] S-2: x` for a MINOR row S-2, with the answer wrapped onto a second line that does not begin `[DETAIL]`, or with a reviewed line of the section removed. The exception does not apply under either reading. Under A, criterion 3 is silent and the existing rules admit the single edit as the final draft. Under B, implement refuses the review as stale. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md AC5 (last sentence), AC3, Terms (Detail line) | It is unclear which rule decides when the reviewed Open decisions section is unreadable but the current one is readable. Reading A (criterion 5): "either" section being unreadable leaves admission to the existing rules, the final-draft route included. Reading B (the Term plus criterion 3): a line beginning `[DETAIL]` in the readable current section that the reviewed body does not hold is an added detail line, so criterion 3 refuses the final-draft route. Input: after round three, the reviewed body has no `## Open decisions` heading, and one commit appends that heading with `[DETAIL] S-2: x` for a MINOR row S-2 and also edits criterion 4. Under A, the single edit is admitted as the final draft. Under B, implement refuses the review as stale. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md AC11 Refuted by; docs/WORKFLOW.md night-run rule 3 | Criterion 11 can stay green while night-run rule 3 still says "(security, `Boundary` and spec/criterion changes still park)". Under this change, a detail answer is an edit to `spec.md`. An orchestrator that follows that sentence parks the lane on every detail answer, so lanes keep parking on small rows, the problem this change exists to fix. None of the refuting cases covers this sentence: only a `decisions.md` destination, a maintainer-only ambiguity rule, or an `AGENTS.md` gap or contradiction makes the criterion red. | Opus | in spec | — |

Stage-2 call, 2026-12-06: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6763 commits, 12 rules.

Stage-2 call, 2026-12-06: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1414 files, 6765 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +38 -12
> - `plans/changes/minor-rows-do-not-hold/plan.md` +10 -10
> - `scripts/stage2.py` +277 -33
> - `tests/test_stage2.py` +421 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/stage2.py`, `tests/test_stage2.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>             opus_review_block(world, 1),
>             opus_review_block(world, 1),
>             detail_review_block(world, [("S-1", "MINOR", "open")]),
>         )
>         commit_detail_body(
>             world,
>             decisions_body(criterion="The criterion stands, and the final draft adds this sentence."),
>             "the final draft without answers",
>         )
> >       admission = stage2.review_admission(world.root, "demo")
>
> tests/test_stage2.py:10637: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
> scripts/stage2.py:4611: in review_admission
>     return _review_part(root, change, klass)
> scripts/stage2.py:4661: in _review_part
>     answers = detail_outcome(root, change, newest, disk, rounds)
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> root = PosixPath('<tmp>/pytest-of-<user>/pytest-5315/popen-gw2/test_final_draft_route_remains0/repo')
> change = 'demo'
> newest = SpecReviewBlock(heading='## Phase 2a — Opus 5.5, 2026-11-19', audit='Stage-2 call, 2026-11-19: spec-review · endpoint ...721881c1fe06935337', commit='84922a4840804c47e781ee38f28cfaa81cf399db', table_readable=True, clean=False, bad_row=None)
> disk = b'\n# Spec\n\nThe criterion stands, and the final draft adds this sentence.\n\n## Open decisions\n\nNone open.\n'
> rounds = 3
>
>     def detail_outcome(root: Path, change: str, newest: SpecReviewBlock, disk: bytes, rounds: int) -> DetailOutcome:
>         """The detail-answer exception's read of the body history after the newest qualifying review.
>     
>         The exception runs only for an Opus review - an Opus re-check included, a fallback block
>         never (criterion 9) - from the second round (criterion 6), on a fingerprinted review whose
>         reviewed body and both Open decisions sections can be established (criterion 5); anything
>         else leaves the existing admission rules in force. It admits (criterion 1) when at least
>         one eligible answer was added and every version transition since the review is
>         exception-clean, and then releases the open ambiguity rows with a matching answer
>         (criterion 2). A `[DETAIL]` line added to a readable current section arms criterion 3 even
>         when no answer is eligible; the outcome then reports `restricted` when any version also
>         changed in another way.
>         """
>         if rounds < 2 or newest.fingerprint is None or newest.is_fallback:
>             return DetailOutcome()
>         bodies = spec_body_history_after_review(root, change, newest, disk)
>         if bodies is None or len(bodies) < 2:
>             return DetailOutcome()
>         try:
>             texts = [body.decode("utf-8") for body in bodies]
>         except UnicodeDecodeError:
>             return DetailOutcome()
>         reviewed_section = open_decisions_section(texts[0])
>         current_section = open_decisions_section(texts[-1])
>         detail_added = False
>         if current_section.readable:
>             prior = [_line_text(line) for line in reviewed_section.lines]
>             if not reviewed_section.readable:
>                 prior = [_line_text(line) for line in texts[0].splitlines(keepends=True)]
>             detail_added = any(
>                 _line_text(line).startswith(DETAIL_MARK) and _line_text(line) not in prior for line in current_section.lines
>             )
>         exception_clean = reviewed_section.readable and current_section.readable
>         detail_only = True
>         eligible: set[str] = set()
> >       for prev, nxt in zip(texts, texts[1:], strict=True):
> E       ValueError: zip() argument 2 is shorter than argument 1
>
> scripts/stage2.py:4475: ValueError
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_detail_exception_requires_eligible_review_row[duplicated-row]
> FAILED tests/test_stage2.py::test_detail_exception_rejects_other_body_edits
> FAILED tests/test_stage2.py::test_detail_exception_requires_eligible_review_row[major-row]
> FAILED tests/test_stage2.py::test_detail_answer_settles_open_ambiguity - Valu...
> FAILED tests/test_stage2.py::test_detail_exception_requires_eligible_review_row[finding-mark-only]
> FAILED tests/test_stage2.py::test_detail_only_answers_keep_review_current - V...
> FAILED tests/test_stage2.py::test_detail_exception_requires_eligible_review_row[blocker-row]
> FAILED tests/test_stage2.py::test_detail_exception_requires_eligible_review_row[two-ids]
> FAILED tests/test_stage2.py::test_detail_exception_requires_eligible_review_row[missing-row]
> FAILED tests/test_stage2.py::test_detail_exception_excludes_fallback_review
> FAILED tests/test_stage2.py::test_detail_exception_requires_reviewed_body - V...
> FAILED tests/test_stage2.py::test_detail_section_preserves_reviewed_lines - V...
> FAILED tests/test_stage2.py::test_unanswered_ambiguity_still_holds - ValueErr...
> FAILED tests/test_stage2.py::test_final_draft_route_remains_independent - Val...
> 14 failed, 1 passed in 7.07s
> ```

Stage-2 call, 2026-12-06: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1414 files, 6767 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1414 files, 6781 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6781 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1414 files, 6781 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1414 files, 6782 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1414 files, 6782 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1414 files, 6782 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1414 files, 6783 commits, 12 rules.

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6787 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +12 -10
> - `scripts/stage2.py` +32 -7
> - `tests/test_stage2.py` +59 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/minor-rows-do-not-hold/plan.md, plans/changes/minor-rows-do-not-hold/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L1-3: tests/test_stage2.py::test_placeholder_removal_after_first_answer_is_stale: pytest ended 0 on the baseline's code; red first needs exit 1 with an assertion failure or pytest's own failed outcome; the recorded outcome: the named test passed; no selected call failed
> - L1-5: tests/test_stage2.py::test_placeholder_removal_after_first_answer_is_stale: pytest ended 0 on the baseline's code; red first needs exit 1 with an assertion failure or pytest's own failed outcome; the recorded outcome: the named test passed; no selected call failed
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/minor-rows-do-not-hold/attempt-1-20261206T192925827678Z-a1bf406d.md
> ```

Stage-2 call, 2026-12-06: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1414 files, 6795 commits, 12 rules.

Runner restoration, 2026-12-06: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/minor-rows-do-not-hold/plan.md, plans/changes/minor-rows-do-not-hold/spec.md — unchanged

Stage-2 call, 2026-12-06: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1414 files, 6800 commits, 12 rules.

Stage-2 call, 2026-12-06: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6807 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +4 -2
> - `scripts/stage2.py` +24 -26
> - `tests/test_stage2.py` +66 -4
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/minor-rows-do-not-hold/plan.md, plans/changes/minor-rows-do-not-hold/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L2-4: tests/test_stage2.py::test_round_three_detail_releases_ambiguity: pytest ended 0 on the baseline's code; red first needs exit 1 with an assertion failure or pytest's own failed outcome; the recorded outcome: the named test passed; no selected call failed
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/minor-rows-do-not-hold/attempt-1-20261206T214331348508Z-a21ec6b3.md
> ```

Stage-2 call, 2026-12-06: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1414 files, 6817 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/minor-rows-do-not-hold/plan.md, plans/changes/minor-rows-do-not-hold/spec.md — unchanged

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1414 files, 6828 commits, 12 rules.

Loop attempt: 2026-12-07 — no round was written; the review-loop calls above consumed no stage; audit calls: 1

Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1414 files, 6832 commits, 12 rules.

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6834 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 1 · route codex — lifecycle fields: plans/changes/minor-rows-do-not-hold/plan.md, plans/changes/minor-rows-do-not-hold/spec.md — unchanged

Stage-2 call, 2026-12-07: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1414 files, 6836 commits, 12 rules.

Stage-2 call, 2026-12-07: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6837 commits, 12 rules.

Runner restoration, 2026-12-07: repair · attempt 1 · route codex — lifecycle fields: plans/changes/minor-rows-do-not-hold/plan.md, plans/changes/minor-rows-do-not-hold/spec.md — unchanged
