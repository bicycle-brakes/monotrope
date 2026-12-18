---
title: "Research — origin-cell-form"
status: draft
implementation_status: none
date: 2026-12-18
last_reviewed: 2026-12-18
updated: 2026-12-18
supersedes: null
superseded_by: null
bead: coding-harness-mwzv.14
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-18", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# origin cell form — Research

## Topic (bead coding-harness-mwzv.14)

> Seen 2026-12-16 on review-loop-where-form: nearly every reviewer wrote an Origin outside base / fix-r<N>; review_loop and repair refuse while a taken row carries one, so every taken finding needs a hand correction in the loop record (the maintainer granted one for row L2-2). Same kind of fault as coding-harness-76os: the prompt does not state the form the runner requires. Wanted: the prompt states the allowed values, a test pins prompt and rule together. Maintainer asked for this bead on 2026-12-16.

Stage-2 call, 2026-12-18: explore · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-haiku-5-5 · reason Codex subscription ended 2026-12-15; the implement retry moves in slice 4 of routes-without-codex · leak check clean over 1742 files, 8411 commits, 12 rules.

## Runner exploration — 2026-12-18

Phase 1 for `origin-cell-form` is done. I read only the repository, made no edits, and ran no commands. Below is the research prose for `research.md`. The runner writes that file, so I did not touch it.

## Research — origin-cell-form (bead coding-harness-mwzv.14)

**Stale statement in the current draft.** The skeleton's `Runner exploration` text of 2026-11-07 (archived in `plans/changes/archive/2026-11-16-origin-cell/research.md`) says the runner has no Origin validation. That was true at its baseline and is no longer true. The archived change `2026-11-16-origin-cell` (spec `implementation_status: done`) added it. Do not carry that statement forward.

### Topic (as recorded in this change's `research.md`)

The bead's text, quoted in this change's `research.md` header, says: on `review-loop-where-form` on 2026-12-16, nearly every reviewer wrote an Origin outside `base` and `fix-r<N>`. `review-loop` and `repair` then refused while a taken row carried one. The wanted outcome is that the prompt states the allowed values and a test pins prompt and rule together. The bead's text is not readable from the tree; this comes from the skeleton's own copy.

### What exists today

**Runner validation (exists).** `scripts/stage2.py`:
- `ORIGIN_VALUE = re.compile(r"base|fix-r[1-9][0-9]*")`: the only definition of the valid vocabulary in code. It is a full-match, case-sensitive pattern.
- `origin_refusal`: refuses while an accepted row (`taken` or `fixed`) in the loop record or the newest phase-6 table has an Origin that is not `ORIGIN_VALUE`. Its message names each row and place and tells the orchestrator to write `base` or `fix-r<N>`. It says "correct the cell, not the reviewer's answer".
- `target_origin_refusal`: the same check for the rows that `repair` selects, via the resolver used for target selection. The message names the file as `loop.md` or `findings.md`.
- `origin_refusal` is called from the entry paths of `review-loop`, `review`, `release` and `repair`, and `target_origin_refusal` from `repair` (grep of `origin_refusal` and `target_origin_refusal`).

**Orchestrator documentation (exists).** `docs/WORKFLOW.md`, the phase-4b paragraph on deciding rows (grep for `also sets each accepted row's`): the orchestrator sets `base` or `fix-r<N>` and never leaves it to a reviewer. The vocabulary is also in §2 (`docs/WORKFLOW.md`, the Origin paragraph) and in `templates/findings.md` (the Origin section). `tests/test_templates.py` pins the template's Origin list, including the phrase "repair brake".

**Tests (exist).** `tests/test_stage2.py`:
- `INVALID_ORIGINS` and the helpers `set_row_origin` and `decide_record`, which set Origin on the record rows.
- A criterion-1 test (near the `INVALID_ORIGINS` block) that pins the `docs/WORKFLOW.md` row-decision paragraph. The needles are "also sets each accepted row's `Origin`" and "`fix-r<N>` (N a positive whole number without a leading zero)".
- Refusal tests for each verb, plus tests that accepted valid rows pass.
- The test-side verification pattern is `verification_doctrine_problems`, which pins needles in `prompts/04b-review-loop.md` for the verification section. No test pins any Origin text in that file.

**Reviewer prompt (does not state the values).** `prompts/04b-review-loop.md`:
- Section "For the reviewer" gives the six-cell row format `| ID | Severity | Dimension | Origin | Where | Finding |` and names no Origin values.
- Section "For the orchestrator" gives steps 1 to 4. They write `Status`, `Broke a test`, and the release. No step mentions Origin.
- A grep of this file for `Origin` finds only that one header line.

**Runner answer instruction (does not state the values).** `scripts/stage2.py`, constant `ANSWER_FORMAT`: names the six-cell format with the Origin column and says the severity cell is free text. It names no Origin values. It is the only line in `scripts/stage2.py` that puts the word Origin into prompt text. `FREE_REVIEW_BODY` contains no Origin word (grep).

**Provenance.** `provenance.yaml`, entry for prefix `prompts/`: allowed class `human-written`, frontmatter `none`. So a change to `prompts/04b-review-loop.md` is a change to a human-written file under the class rule.

**The earlier decision.** `plans/changes/archive/2026-11-16-origin-cell/decisions.md`, Q-1 (answered 2026-11-07; the maintainer's night-run answer of 2026-10-25, answer 4): "the orchestrator sets the Origin cell when it decides a row; the runner refuses a taken row whose Origin is neither `base` nor `fix-r<N>`; no prompt change." The archived spec's Non-goals say "No reviewer prompt changes, including embedded runner answer instructions", and its Protected areas list `prompts/`, `templates/` and "runner prompt constants".

**The observed fault.** `plans/changes/review-loop-where-form/decisions.md`, Q-1 (2026-12-16): loop row L2-2 was taken with the reviewer's Origin `impl`. The refusal blocked lenses 3 to 5 and the repair, so the orchestrating session hand-corrected the cell to `base`. The same record states that `docs/WORKFLOW.md` §4 has the orchestrator set Origin by hand and that no runner verb writes it. I searched `scripts/stage2.py` for Origin writers and found none; `record_identity` assigns to a local copy only.

### Where it lives

- Prompt for reviewers and orchestrator: `prompts/04b-review-loop.md`.
- Runner answer instruction: `scripts/stage2.py`, `ANSWER_FORMAT`; validation: `ORIGIN_VALUE`, `origin_refusal`, `target_origin_refusal`.
- Doctrine: `docs/WORKFLOW.md` (§2 Origin paragraph; §4 row-decision paragraph); `templates/findings.md`; `docs/adr/0021-review-swarms-until-clean.md` decision 7 (the brake).
- Tests: `tests/test_stage2.py` (`INVALID_ORIGINS`, `set_row_origin`, `decide_record`, the criterion-1 WORKFLOW test, the refusal tests); `tests/test_templates.py` (the template's Origin list).
- Decisions: `plans/changes/archive/2026-11-16-origin-cell/decisions.md` (Q-1); `plans/changes/review-loop-where-form/decisions.md` (Q-1 hand correction, 2026-12-16).

### What is unclear

1. **The "no prompt change" answer.** The bead of 2026-12-16 asks that the prompt state the values, and the archived Q-1 and spec exclude prompt changes. No source I read says whether the 2026-12-16 request supersedes Q-1. The bead text is not in the tree.
2. **Which "prompt".** The topic could mean `prompts/04b-review-loop.md`, the runner constant `ANSWER_FORMAT` (protected as a "runner prompt constant" in the archived spec), or both. Only the first is a file under `prompts/`.
3. **Human-written class.** `provenance.yaml` allows only `human-written` under `prompts/`. Whether an orchestrator-drafted edit there is allowed is not stated in any source I read.
4. **Which rule the pinning test uses.** Existing pins are needles in text; no test links a prompt sentence to `ORIGIN_VALUE`. Whether the new test links them by a shared constant, by text needles, or by generating the prompt sentence from the regex is not stated.
5. **Free rounds.** The free-round prompt is confined to the implementation diff with nothing else (`docs/WORKFLOW.md`, phase 4b, "Input"). Whether the values belong in that prompt too is not stated.
6. **Why reviewers write Origin at all.** The runner discards a reviewer's Origin on accepted rows and the orchestrator must rewrite it anyway (`review-loop-where-form/decisions.md` Q-1). Whether the reviewer's cell should stay at all is not stated in any source; I have not decided it.
7. **Bead coding-harness-76os**, named in the topic as "the same kind of fault": not readable from the tree; "not found" in any file I searched.

### Which files a change would have to touch

- `prompts/04b-review-loop.md`, if the prompt text is to name the values.
- `scripts/stage2.py`, if `ANSWER_FORMAT` is part of the prompt the topic means.
- `tests/test_stage2.py`, for the pinning test that links prompt and rule.
- `docs/WORKFLOW.md`, if its §2 or §4 text is to change along with the prompt.
- `templates/findings.md` and `tests/test_templates.py`: already define the values; no change is evident from what I read.

### Neighbours

```
neighbours:
  - plans/changes/archive/2026-11-16-origin-cell/spec.md
  - plans/changes/review-loop-where-form/spec.md
  - plans/changes/routes-without-codex/spec.md
  - plans/changes/archive/2026-11-06-review-loop-deep-b/spec.md
```

- `archive/2026-11-16-origin-cell`: the predecessor that added the runner check and holds the Q-1 answer.
- `review-loop-where-form`: where the fault was observed and corrected by hand.
- `routes-without-codex`: the active change that removed Codex from the routes; it appears in this change's Stage-2 call.
- `archive/2026-11-06-review-loop-deep-b`: origin of the DL-B-9 finding, the first mention of the Origin cell.

The `neighbours` list should stay as the header of `research.md` states; the runner adds any neighbours the finders suggest.

---

I did not write `research.md` or any other file: the runner writes it from the evidence. The phase's output is this prose, ready for the runner to record. Next step for the maintainer, once the runner has recorded the result: decide whether the 2026-12-16 request supersedes the "no prompt change" answer in archived Q-1, since the spec and the prompt rule depend on it.

## Orchestrator exploration — 2026-12-18

Added by the orchestrating sub-agent (Fable 5.2, Claude Code) after the runner's explore (job `20261218T000259Z-2dc331`, exit 0), from its own reading of `origin/main` at `0a75d4d3a`. Facts only; the design question they raise is in "What is unclear", point 8.

### The bead and its precedent, read from the tracker

- Bead coding-harness-mwzv.14 (read with `tools/bd show`, 2026-12-18): text as quoted under "Topic"; one note of 2026-12-17 adds an unparseable Where cell (change setup-timeout-test-clock, loop row L2-2).
- Bead coding-harness-76os (the precedent, read with `tools/bd show`): solved for the Where form by change review-loop-where-form (`plans/changes/review-loop-where-form/spec.md`, merged with pull request #588). That change did not edit `prompts/04b-review-loop.md`; it added one sentence as a code constant (`LOCATION_SENTENCE` in `scripts/stage2_review_lenses.py`, inserted by `focused_review_requirements` in `scripts/stage2.py`) and tests that hold sentence and rule together (`tests/test_stage2_review_lenses.py`, the tests reading `lenses.LOCATION_SENTENCE`).

### Which prompts carry the Origin column

- `ANSWER_FORMAT` (`scripts/stage2.py`) is appended to every loop prompt: the focused seat and the focused run's free round (the two prompt builders that call `focused_review_requirements`), the legacy free swarm (`free_round_prompt`), the paid round (`loop_round_prompt`) and the format retry (`FORMAT_REMINDER` followed by `ANSWER_FORMAT`).
- Phase 6 and the spec review derive their format from the same constant (`PHASE6_ANSWER_FORMAT` by `ANSWER_FORMAT.replace(...)`, `SPEC_REVIEW_ANSWER_FORMAT` by `spec_review_answer_format(ANSWER_FORMAT)`), so a sentence added inside `ANSWER_FORMAT` reaches them too; `origin_refusal` also reads the newest phase-6 table.
- No round head tells a reviewer which repair round preceded it: not found in `focused_review_requirements`, `free_round_prompt` or `loop_round_prompt`. A reviewer has nothing to derive `fix-r<N>` from.

### Who can write the cell today

- Intake copies the reviewer's Origin verbatim (`answer_block`: the six cells, then reviewer, `open`, `—`). `tests/test_stage2.py::test_reviewer_origin_is_not_filled_automatically` (criterion 6 of the archived origin-cell spec) holds that intake neither defaults nor rewrites it.
- `triage` (`scripts/stage2.py`, `triage` and `_write_triage_row`) writes only the Status cell; `docs/WORKFLOW.md` §4 says so in its verb list ("only that row's `Status` cell changes"), and `prompts/04b-review-loop.md`, "For the orchestrator", step 1, repeats it.
- No runner verb writes Origin. `docs/WORKFLOW.md` §4 ("the orchestrator corrects the cell and runs the verb again") therefore means an edit of the loop record by hand; `tests/test_stage2.py::test_origin_workflow_assigns_provenance_to_the_orchestrator` pins that paragraph's sentences, among them "never leaves it to a reviewer" and "the orchestrator corrects the cell".

### What the check is for

- `fix_r_only` and the repair brake (ADR 0021, decision 7) read the cell: two consecutive rounds whose accepted rows all begin `fix-r` stop the loop. A fresh focused run (ADR 0030) has one focused round and at most one free round; a run started before the focused loop has more.
- A reviewer-written `base` on a taken row passes `origin_refusal` unchanged: the check reads the vocabulary, not who wrote the value (archived origin-cell spec, [DETAIL] "Validate vocabulary, not causality").

### The Where case named beside it

- Loop row L2-2 of change setup-timeout-test-clock (bead note of 2026-12-17) was held by a second, stricter reader than the admission: `where_locations` (`scripts/stage2.py`), used by `where_is_test_only` in `triage`. It splits the cell on whitespace, commas and semicolons, strips only balanced wrappers around one token, and refuses any path-like token that is not an exact tracked path with a line suffix ("unrecognised Where location"). A parenthesis around several comma-separated places leaves tokens such as `(path:12` that the admission's `LOCATION` accepts and `where_locations` refuses.
- `LOCATION_SENTENCE` already tells focused seats that the path holds no parenthesis; it does not say that a place may not be wrapped in one. The two readers are two grammars for one cell.

### What is unclear, continued

8. **Who writes the valid value, and through what.** Three routes fit the bead's goal (no hand edit of the loop record) and each reverses a different standing statement: the prompt names the values to the reviewer (against archived origin-cell Q-1 "no prompt change" and the WORKFLOW sentence "never leaves it to a reviewer"; a reviewer's `base` then passes the check unseen); `triage` writes Origin together with the decision (against the WORKFLOW sentence that triage changes only the Status cell; keeps Q-1); intake blanks an invalid value (against criterion 6 of the archived origin-cell spec). Only the maintainer decides which statement gives way.
