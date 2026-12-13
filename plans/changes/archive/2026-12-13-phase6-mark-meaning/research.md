---
title: "Research — phase6-mark-meaning"
status: accepted
implementation_status: done
date: 2026-12-09
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-h9a7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-09", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# phase6 mark meaning — Research

## Topic (bead coding-harness-h9a7)

> Measured 2026-12-09 on runner-caller-profile (PR #523, head dfc568252): the Codex re-check marked all 22 released loop rows 'disagree — <the fault is fixed / not a fault>', i.e. it disagreed with the original finding, not with the recorded disposition (fixed/rejected). scripts/enqueue_pr.py::released_problems refuses the PR for every such row. prompts/06-review.md line 45 says only 'mark the Phase 6 cell of each loop row agree or disagree — <reason>' and the runner's Codex path fills the cell. Wanted: the prompt and the runner's instruction state that the mark judges the row's recorded disposition (agree = the fix or rejection stands), with a test on the instruction text; consider a closed third mark. Until then a re-check can refuse a clean change at random.

## Pointer from the orchestrator (2026-12-09)

- Measured on PR #523 (runner-caller-profile, head dfc568252) and PR #525 (night-allow-list): the phase-6 reviewer marked released loop rows `disagree — <the fault is fixed / is not a fault>`; `scripts/enqueue_pr.py::released_problems` refuses the pull request for every such row (22 rows on #523, 4 on #525). The marks are written once at release; a re-check does not change them (two re-checks of #523 measured).
- The instruction: `MARK_FORMAT` in `scripts/stage2.py` ("For each loop row answer one line … `<ID>: agree` or `<ID>: disagree — <reason>`") and `prompts/06-review.md` ("mark the `Phase 6` cell of each loop row `agree` or `disagree — <reason>`"). Neither says what the mark judges. `docs/WORKFLOW.md` says "Nothing is netted: the reviewer's view of the loop's rows is the information", while the queue script treats a disagreement as a refusal.
- Wanted (maintainer, 2026-12-09, interview question 7: P1, next): the mark judges the row's recorded disposition — agree means the fix or the rejection stands — and the instruction, the prompt and the queue script say the same thing, with a test. Open for the spec: what happens to marks already written under the old wording.

Stage-2 call, 2026-12-09: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1491 files, 7189 commits, 12 rules.

## Runner exploration — 2026-12-09

Research for `phase6-mark-meaning` (read-only pass, 2026-12-09). Nothing was run or changed; the facts below come from reading the files named.

**What exists today**

- **The instruction the reviewer gets for the marks.** `scripts/stage2.py`, constant `MARK_FORMAT` (line 423), reads: "For each loop row answer one line and nothing else: `<ID>: agree` or `<ID>: disagree — <reason>`." It does not say what a mark judges. It is sent in `review()` (`scripts/stage2.py`, around lines 5715–5718) together with the released rows as `- <id> [<reviewer>, <status>] <where>: <finding>` and the line "Your verdict stands and is not changed." (Correction, 2026-12-10, orchestrator, after loop row L1-3 and the phase-6 mark on it: the form given here is wrong. The code emitted `- <ID> [<Severity>, <Dimension>] <Where>: <Finding>`, without the Status cell, as the spec's Problem section states; the sentence above is left as the exploration wrote it.)
- **The Claude-path instruction.** `prompts/06-review.md`, lines 43–46: on the Claude path, run `release-loop` and "mark the `Phase 6` cell of each loop row `agree` or `disagree — <reason>`". The prompt does not define the mark either.
- **The parser and the writer.** `scripts/stage2.py`, `parse_marks` (around line 5726) accepts `<ID>: agree` or `<ID>: disagree`, case-insensitively, with optional text after it. A `disagree` without a reason is stored as the bare word `disagree`. Missing ids become `no answer` in `fill_marks` (around line 5739), which rewrites the `Phase 6` cell of the last released block only. `fill_marks` is called once, after `release()` in `review()`. I found no other call site in what I read.
- **The queue check.** `scripts/enqueue_pr.py`, `released_problems` (lines 631–664), works on the latest row per loop id. Its checks are:
  - `released loop row … stands … not fixed or rejected` when the status cell is not `fixed` or `rejected` (`settled()`, line 567);
  - `phase 6 has no answer` when the cell is `—`, `no answer` or empty;
  - `phase 6 disagrees with released loop row …` when the cell starts with `disagree`;
  - `phase 6 has an unrecognised mark` when the cell is neither `agree` nor `disagree` (`agreed()`, line 571).
  
  Any `disagree` therefore refuses the pull request. The check does not look at what the disagreement is about.
- **The documented meaning.** `docs/WORKFLOW.md` lines 2094–2100: the reviewer "marks each row in its `Phase 6` column, `agree` or `disagree — <reason>`. Nothing is netted: the reviewer's view of the loop's rows is the information." This sentence and the queue check point in different directions. The workflow treats `disagree` as information. The queue treats it as a refusal.
- **Existing tests that touch marks.**
  - `tests/test_stage2.py:2213`, `test_parse_marks_reads_agreement_and_disagreement`: parser only.
  - `tests/test_stage2.py` around lines 932, 10880, 11036, 11217: scripted Codex answers with `disagree — …`, asserting that the cell is written.
  - `tests/test_stage2.py:7841`: `fill_marks` stamps the file.
  - `tests/test_enqueue_pr.py:396–444`: a mark (including `disagree — the fix misses the case`) is accepted or refused by `released_problems`. Also lines 1135, 1338–1370.
  - Searches for `MARK_FORMAT` and for the phrase "Phase 6 cell" in `tests/` returned no matches. I found no test that asserts the instruction text.
- **Related prompts.** The same loop-mark mechanism is also described in `prompts/04b-review-loop.md` and `prompts/04-implement.md` (around line 135 and line 89 respectively), with "rejected with its reason and stays in `findings.md` as a disagreement". Those refer to rejected findings, not to phase-6 marks.
- **ADRs and specs.** No ADR or living spec in `docs/adr/`, `decisions/` or `plans/specs/` I searched defines the meaning of an `agree` or `disagree` mark. The word "agree" in the ADRs refers to other things (for example ADR 0014 on claims).
- **The change's own record.** `plans/changes/phase6-mark-meaning/research.md` holds the topic and the orchestrator's pointer (PR #523 and PR #525 measurements, the 22 and 4 refused rows, the two re-checks). I did not re-check those PR numbers or counts; they are in the orchestrator's note only.

**What is unclear**

- Whether a re-check (a new `## Phase 6` block) can rewrite marks that a previous release already wrote. In what I read, `fill_marks` touches only the last released block, and `release()` is the only path that creates one. I did not read `release()` or `returning_mechanism_notices` in full, so this stays open.
- Whether the Claude path (a human or Opus writing the cells) follows the same queue rule. The prompt says the same, but I did not find a separate writer on that path.
- The orchestrator's claim that the Codex re-check marked "the fault is fixed / not a fault" is not verifiable from this worktree. The findings files of PR #523 and #525 are not in it.
- Whether the three-part mark (agree, disagree, and a third closed value) would change the parser's `agreed()` and `released_problems` checks. Those are the only two places where the value set is enforced.

**Files a change would have to touch (as the topic describes them)**

- `scripts/stage2.py`: `MARK_FORMAT` (line 423), `parse_marks` (around line 5726), and the `review()` call for the marks (around lines 5715–5722).
- `prompts/06-review.md`: lines 43–46.
- `scripts/enqueue_pr.py`: `released_problems` (lines 631–664), `agreed()` (line 571).
- `docs/WORKFLOW.md`: lines 2094–2100, so that the sentence "Nothing is netted" and the queue rule say the same thing.
- `tests/test_stage2.py` (the parser and scripted-mark tests), `tests/test_enqueue_pr.py` (mark acceptance), and a new test on the instruction text, which does not exist yet.

Nothing was edited. `research.md` is unchanged; the runner writes the synthesis from this run.
