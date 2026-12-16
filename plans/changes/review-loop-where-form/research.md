---
title: "Research — review-loop-where-form"
status: draft
implementation_status: none
date: 2026-12-16
last_reviewed: 2026-12-16
updated: 2026-12-16
supersedes: null
superseded_by: null
bead: coding-harness-76os
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-16", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# review loop where form — Research

## Topic (bead coding-harness-76os)

> Found in night run 2026-12-10-a (2026-12-11). Priority P1 proposed by the night and the watch session, to be confirmed by the maintainer. scripts/stage2_review_lenses.py admit_rows (criteria 27 and 28 of change review-fewer-rounds, focused lenses, merged with PR #540 on 2026-12-10 22:49Z) refuses every seat row without a parsed file and line ('no file and line (line 0 names an absent item)'); the rows are kept only as text under 'Kept from the loop record' and never reach triage. Measured on 2026-12-11 (grep over findings.md and the loop records): no-work-lost 7 rows dropped (deepseek-v4.1-flash N1-N5, step-5-preview NWL-1/NWL-2; its round 1 showed '0 rows from 2 of 2 members' and phase 6 then found P6-1/P6-2 MAJOR and P6-3 - the same gaps); pi-pin-1-8-0 3 rows (glm-5.3-flash SP-1 MAJOR, SP-2, SP-3); session-launch-length 2 rows (mimo-v2.6-flash R1-1 MAJOR, R1-2); runner-call-time-limits and implement-stop-report 0. The seats wrote Where as prose (paths with sections, test ids, line ranges in words), so the rule works as specified and still loses findings; a lane that reports 0 admitted rows is shown as clean. Goal: a row without a parseable location is repaired (asked again, or its first tracked path taken) or surfaced to the orchestrator for triage, never silently dropped; the loop's round line counts dropped rows. Changes scripts/stage2_review_lenses.py / stage2.py: after the module split (coding-harness-vg9).

Stage-2 call, 2026-12-16: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1727 files, 8293 commits, 12 rules.

## Runner exploration — 2026-12-16

I did not run phase 1. The steps need a shell, and this session has only Read, Grep and Glob.

**What is blocked:** The phase runs three commands from the main conversation: `python3 scripts/stage2.py prepare-explore review-loop-where-form`, then showing its selection report and receipt to you unchanged, then `python3 scripts/stage2.py explore review-loop-where-form --availability-reported <id>`. I cannot execute any of them. Nothing was changed, and no model was called.

**What I checked (read-only):**
- `plans/changes/review-loop-where-form/research.md` exists as a skeleton. Its topic is bead `coding-harness-76os`: `admit_rows` in `scripts/stage2_review_lenses.py` drops review rows that have no parseable file and line. The bead's measured losses are 12 rows, and the change is to repair or surface them, not drop them silently.
- `scripts/stage2.py` exists.
- The skeleton's `provenance: human-written` header conflicts with the AI-drafted output this phase would produce. The fill step should set `ai-drafted-reviewed` with `produced_by:` and `review:`. The runner does not write the header itself, so that edit belongs to whoever fills the file.

**Options:**
1. You run the three commands in a shell in this worktree. Send me the receipt output and I'll check that `research.md` reflects the run.
2. I do a read-only survey of the admission code and its neighbouring specs now, and give you prose for `research.md`. That is not the runner's complete eight-topic swarm, so it does not satisfy the phase gate, and the `neighbours:` header would be incomplete.

Which do you want?

## Orchestrator exploration — 2026-12-16

The runner's explore (job `20261216T000748Z-b5bac5`, route `haiku`, exit 0, 42 s) returned no exploration: the Haiku session believed it had to run the research swarm's commands and stopped (section above). It was not run again. The orchestrating sub-agent (Opus 5.5, Claude Code) read the sources below on `origin/main` at `28bcc4735` and wrote this section by hand.

### What the admission accepts

- `scripts/stage2_review_lenses.py:52` — `LOCATION = re.compile(r"([^\s`:,;()\[\]|]+):(\d+)")`. `location_of` (line 272) takes the **first** match anywhere in the Where cell (`search`, not `match`): a run of characters without whitespace, backtick, colon, comma, semicolon, parenthesis, bracket or `|`, then a colon, then decimal digits. Line 0 is accepted and "names an absent item" (`admit_rows`, line 245, reason text at line 259).
- Not a location under this rule: `path::function` (a second colon, not a digit), `path, function`, `path line 42`, `path lines 10-20`, `spec.md criterion 20`, a bare path. `path:10-20` is a location (line 10).
- `admit_loop_rows` (line 280) applies it to cell 5 (Where) of each parsed six-cell row; a refused row goes to the round's statements and the source rows with its reason, never to triage.
- `scripts/stage2.py:19231-19237`: the runner calls `admit_loop_rows` only for stage kinds `focused` and `free-round`, that is the focused seats and a focused run's free round.

### What the prompt says

- `prompt_for` (`scripts/stage2.py:18788-18830`) builds a focused seat's prompt from the lens questions, `focused_review_requirements(frozen)` (line 3416), the round head, `MECHANISM_ROW_INSTRUCTIONS` (line 329), `ANSWER_FORMAT` (line 318), `READ_REQUEST` and the diff. A focused run's free round gets `focused_free_review_body` (the reviewer section of `prompts/04b-review-loop.md`), the same `focused_review_requirements`, then the same tail. The legacy free swarm (`kind == "free"`) uses `free_round_prompt` and is not admitted by `admit_loop_rows`.
- None of these texts asks for `path:line`. `MECHANISM_ROW_INSTRUCTIONS` asks to "name every affected place you can establish in the Where cell" — which invites the prose lists the seats write. `prompts/04b-review-loop.md` ("For the reviewer", the answer-format paragraph) states the six cells and the mechanism suffix, but no location form.
- `focused_review_requirements` is the one text both admitted prompt kinds share; the asked-again call after a malformed answer resends the whole prompt (`retry_prompt`, line 19083), so it carries the requirement too.

### Measured effect

- Change night-status, loop record `~/.local/state/coding-harness/stage2/night-status@3da9ff51/loop.md`, read 2026-12-16: 19 rows not admitted, all 19 with "no file and line (line 0 names an absent item)", 0 admitted, over two focused rounds. Their Where cells name files and functions in prose, for example `` `scripts/jobs.py` `_wait_arguments`; `tests/test_jobs.py` `test_wait_refuses_an_unknown_or_unreadable_job` `` or `plans/changes/night-status/spec.md criterion 20 with criterion 12`.
- The counts over five merged changes (14 to 35 rows not admitted per change against 3 to 17 admitted) come from two other agents' reading on 2026-12-15/16; not re-measured here. The bead's own counts (2026-12-11 and 2026-12-14) stand in its description and notes.

### Existing tests that pin the prompt

- `tests/test_stage2_review_lenses.py::test_prompt_requires_self_check`, `::test_the_runner_owns_the_review_prompt_and_its_cap` (asserts `"five" not in requirements`) and `::test_focused_requirements_define_review_rules` read `focused_review_requirements`; none of them is contradicted by an added sentence that avoids the word "five".
- `tests/test_stage2.py:2491` asserts the self-check sentence in a built prompt.

### The maintainer's earlier answer on the bead

On 2026-12-11 the maintainer chose, relayed by the watch session (bead notes): a row without file and line goes back once to the review model for correction instead of being dropped. That asked-again path is not built here; it is the follow-up. This change only states, in the prompt, the form the admission already requires, which lowers how many rows need that path and contradicts nothing in it.

### Neighbouring work

- Change triage-where-cell (bead coding-harness-3ha6, parked) concerns how the `triage` verb classifies a Where cell, not the loop's admission; no overlap.
- Change routes-without-codex (bead coding-harness-363r.7) rewrites the phase-6 route in `scripts/stage2.py` (lines around 3950 and 5966-9555 on its branch); it touches neither `focused_review_requirements` nor `scripts/stage2_review_lenses.py`.
