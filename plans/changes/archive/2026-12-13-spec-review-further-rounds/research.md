---
title: "Research — spec-review-further-rounds"
status: accepted
implementation_status: done
date: 2026-12-08
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-09", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# spec review further rounds — Research

## Topic (bead coding-harness-yv9i.6)

> Maintainer, 2026-12-08 (chat), on the parked night-launcher (bead coding-harness-a6ns.5): 'A – erst den Runner erweitern': a small change of its own lets a maintainer record admit one more Opus spec-review round each time.
>
> TODAY: review_round_open in scripts/stage2.py admits three rounds and a fourth by a record '## Q-<n> · Fourth spec-review round' answered by the maintainer (fourth_round_authorized). After round four a spec that was redrafted is stale for implement and no verb can review it again; night-launcher stands there after four rounds, an extra read by hand (rows S-79..S-88) and two redrafts.
>
> WANTED: each further round beyond the third needs its own answered maintainer record in the change's decisions.md; one record admits exactly one round (the fifth needs a second record, and so on). No round without a record. docs/WORKFLOW.md and prompts/02a-spec-review.md say so. The existing fourth-round record keeps working. Blocks: coding-harness-a6ns.5.

Stage-2 call, 2026-12-08: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1486 files, 7107 commits, 12 rules.

Stage-2 call, 2026-12-09: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1486 files, 7107 commits, 12 rules.

## Runner exploration — 2026-12-09

# Research: spec-review-further-rounds

Read-only exploration. I did not run `stage2.py`, edit a file, or read the tracker (`tools/bd` is not in my tools). Everything below is what the repository files say as of the worktree on `feat/spec-review-further-rounds`.

## Header items missing from `research.md`

- `research.md` has no `neighbours:` header. The runner requires one, so this file must not be written without it. Candidates I found, which the runner will check: `plans/changes/minor-rows-do-not-hold/spec.md` (active, `class: bounded`; its Scope names "the number of rounds … or maintainer authority over … fourth rounds" as out of scope), `docs/adr/0021-review-swarms-until-clean.md` (living ADR that names the review ladder), and `plans/changes/archive/2026-12-07-review-mechanism/spec.md` (archived; I confirmed it exists but did not read its body).
- `research.md` declares no class. The change's own folder has only `research.md`, so there is no `decisions.md` yet.

## What exists today

**The round gate.** In `scripts/stage2.py`, `review_round_open(root, change, rounds, recheck)` returns `recheck or rounds < 3 or (rounds == 3 and fourth_round_authorized(root, change))`. Two facts follow from that expression. A round beyond the fourth is never admitted, whatever the records say. And `recheck` (an Opus re-check of a fallback review) passes the gate at any round count and adds no round to the count.

**The fourth-round record.** `fourth_round_authorized` reads `plans/changes/<change>/decisions.md` through `check_interview_minimums.maintainer_answers`. It returns a bool: true when any record has a title matching `FOURTH_ROUND_TITLE` (`fourth spec-review round`, prefix match, case-insensitive) and an answer matching `FOURTH_ROUND_GRANT` (begins `authorized` or `authorised`). Two authorised records therefore give the same result as one. Its docstring says it "releases round four and nothing beyond it".

**Round counting.** `review_rounds(blocks)` in `scripts/stage2.py` counts qualifying spec-review blocks from `qualifying_reviews`, where a fallback and its Opus re-check count as one round.

**The refusal text.** `spec_review` (in `scripts/stage2.py`) refuses at `rounds` with the message "a fourth round runs only when decisions.md holds a question headed `Q-<n> · Fourth spec-review round` … the answer begins `authorized`, and no round runs after the fourth; otherwise the change is re-sliced." `review_admission` and `_review_part` repeat the same rule in their remedy texts ("the maintainer authorizes a fourth round in decisions.md", "a fourth round or re-slices the change").

**The documents that state the rule.**
- `docs/WORKFLOW.md`, section "The spec review before the plan card" and the draft chain (steps 5 and 6): "until the third review round has run … the maintainer … authorizes a fourth round, with a question … headed `Q-<n> · Fourth spec-review round` and answered `authorized`, or has the change re-sliced."
- `prompts/02-spec.md`, section "After the spec review": the same wording, with the form in backticks.
- `prompts/02a-spec-review.md`: its Gate line says "at most three spec-review rounds". It does not mention a fourth round.
- `AGENTS.md`, the workflow table row 2a: "a fourth round only by a recorded maintainer answer".

**The tests that pin this.**
- `tests/test_stage2.py`, `spec_review_repeat_problems` and `test_doctrine_repeats_review_after_edit`: a doctrine check. It requires `docs/WORKFLOW.md` and `prompts/02-spec.md` to name the form `Q-<n> · Fourth spec-review round` (matched with `stage2.FOURTH_ROUND_TITLE`), requires the chain to say "authorizes a fourth round" and "re-sliced", and fails on any text saying a fourth round runs without authorisation. Any change to the form or the wording must keep this test green or change it.
- `test_spec_review_caps_the_fourth_round_without_authorization`: three seeded rounds, no record, exit code 2, no calls; then one `authorized` record, exit code 0, four blocks.
- `test_fourth_round_is_not_released_by_wording`: five parametrised non-releases (a declining note, a quoted rule, a declined answer, an agent answer, another question's title).
- `test_one_authorization_releases_exactly_one_extra_round`: with two authorised records, round four runs and then round five is refused (exit code 2). The test name says "one extra round" but it asserts a hard stop after round four, not a per-record count.
- `tests/test_stage2.py` line near `review_round_open(world.root, "demo", admission.rounds, False)` (test in the `minor-rows-do-not-hold` block) calls the same gate.

**The handover record of the rule in use.** `docs/journal/handover/2026-12-08-afternoon-claude-run-2026-12-07-a.md` states that a record headed "Fourth spec-review round" carried into a re-sliced folder releases a round there, and that the heading had to be reworded in the copy. Earlier handovers (2026-11-19, 2026-11-28, 2026-11-30) record the same fourth-round practice. Those are historical records and are not edited by a change.

## What is unclear

- **The form for round five and later.** The topic asks that each round beyond the third needs its own answered record. Nothing in the repository defines the heading for those records. Whether the heading stays `Fourth spec-review round`, or a fifth heading is added, is not stated anywhere I could read. `FOURTH_ROUND_TITLE` matches only the prefix `fourth spec-review round`.
- **Counting records versus rounds.** Today `fourth_round_authorized` returns a bool. A per-record rule would need a count of authorised records compared with the rounds already run. Whether a record that is answered but later re-sliced counts is not defined.
- **The recheck path.** `review_round_open` passes a fallback re-check at any round count. The topic's "no round without a record" does not say whether a re-check counts as a round needing a record. The code currently admits it without one.
- **The bead notes.** The topic cites bead `coding-harness-yv9i.6` and the blocked bead `coding-harness-a6ns.5` (night-launcher, rows S-79..S-88). I did not read either bead's notes; the topic text is the only source for them. The statement "after round four a spec that was redrafted is stale for implement" comes from the topic and I did not verify it against the code path.
- **Text beyond the listed matches.** The repository-wide grep over `prompts/`, `templates/`, `AGENTS.md`, `docs/adr/` and `tools/` returned more matches than its 60-result cap, so templates and tools beyond the matches listed above are unchecked.

## Files a change would have to touch

- `scripts/stage2.py`: `fourth_round_authorized`, `review_round_open`, the refusal text in `spec_review`, and the remedy texts in `review_admission` and `_review_part`. The constants `FOURTH_ROUND_TITLE` and `FOURTH_ROUND_GRANT` are read by the doctrine test.
- `docs/WORKFLOW.md`: the spec-review section and draft-chain steps 5 and 6.
- `prompts/02-spec.md`: the "After the spec review" section.
- `prompts/02a-spec-review.md`: the Gate line, which the topic says should name the per-round record rule.
- `AGENTS.md`: the workflow table row 2a.
- `tests/test_stage2.py`: `spec_review_repeat_problems` and its test; `fourth_round_record`; `test_spec_review_caps_the_fourth_round_without_authorization`; `test_fourth_round_is_not_released_by_wording`; `test_one_authorization_releases_exactly_one_extra_round`. The last asserts a hard stop at round four and conflicts with the per-record wording the topic asks for.
- `plans/changes/spec-review-further-rounds/research.md`: this file's header (`neighbours:`, class, provenance) must be settled before the file is written.

Historical handover files are not in scope.
