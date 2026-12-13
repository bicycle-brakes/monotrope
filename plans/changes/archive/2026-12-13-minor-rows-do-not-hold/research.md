---
title: "Research — minor-rows-do-not-hold"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-fyf8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: bounded
---

# minor rows do not hold — Research

## Topic (bead coding-harness-fyf8)

> Class: bounded. Why (2026-11-28, Run 2026-11-25-a): after round 3 the runner refuses implement when the spec changed ('the newest qualifying spec review is stale'), and a fourth round needs a maintainer-answered record in decisions.md, which an unattended orchestrator may not write; so every lane whose round 3 raised even one MINOR row parked (stamp-day-source, verify-lock-handle, restore-keeps-runner-entries, export-import-closure, triage-where-cell). Maintainer 2026-11-28: 'mache das' to the orchestrator's recommendation 'lever 2 as a rule the maintainer decides' — taken as the decision to build it; the AGENTS.md wording is the maintainer's to insert (AGENTS.md is human-written). What: (1) scripts/stage2.py: from round 2 on, rows of severity [AMBIGUITY] or MINOR that the orchestrator answers with a [DETAIL] line in the spec's Open decisions do not make the newest qualifying review stale, as long as only the Open decisions section changed; any change to Terms, Acceptance criteria, Non-goals or Protected areas still requires a new round. (2) AGENTS.md phase-2a rule text (proposed to the maintainer): 'From round two, only MAJOR and BLOCKER rows hold a change; [AMBIGUITY] and MINOR rows are answered by the orchestrator as [DETAIL] in Open decisions without a new round.' Acceptance: a test where round 3 leaves one MINOR row, the orchestrator adds a [DETAIL] line in Open decisions only, and implement starts; a test where the same answer edits a criterion and implement refuses as stale.

Stage-2 call, 2026-12-05: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1411 files, 6700 commits, 12 rules.

Stage-2 call, 2026-12-05: explore · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-haiku-5-5 · reason Z.ai answered unrecognized_model for glm-5.3-flash on 2026-12-05 · leak check clean over 1411 files, 6700 commits, 12 rules.

## Runner exploration — 2026-12-05

## Research: minor-rows-do-not-hold

Facts only, for `plans/changes/minor-rows-do-not-hold/research.md`. Nothing was edited or run. Files read: that change's `research.md` and `decisions.md`, `scripts/stage2.py` (the spec-review admission code), `docs/WORKFLOW.md` §4 "The spec review before the plan card", `templates/spec.md`, and the grep hits in `tests/test_stage2.py`.

### What exists today

**The maintainer's answer.** `decisions.md`, Q-1, is answered by the maintainer on 2026-11-28 ("mache das") and on 2026-12-04 (chat). It says: from round two on, `[AMBIGUITY]` and MINOR rows that the orchestrator answers as `[DETAIL]` in "Open decisions" do not stale the newest review. The AGENTS.md sentence is written by the orchestrator on the pull request, and the maintainer merges it. The topic in `research.md` (bead coding-harness-fyf8) adds the same two parts: a `stage2.py` change and the AGENTS.md wording. AGENTS.md, as read, has no phase-2a sentence about round two or about `[AMBIGUITY]`/MINOR rows. Its only round rule is "At most two review-loop rounds" (phase 4b).

**Staleness is a whole-body fingerprint.** `scripts/stage2.py`, `spec_body_of` / `spec_body_bytes` / `spec_body_fingerprint`: the fingerprint is SHA-256 over everything after the front matter. Any body edit changes it. `review_staleness` returns a reason whenever the block's `Spec fingerprint:` differs from `current`. For a legacy block without a fingerprint it uses `legacy_currency_problem`, which compares dates and the on-disk body with HEAD.

**Round rule in the admission.** `scripts/stage2.py`, `_review_part`:
- With `stale is not None`, `edits = edits if rounds >= 3 else None`. Below round three, any stale review refuses.
- From round three, `body_edits_after_review` counts body edits since the reviewed version. One edit is admitted (`edits > 1` refuses).
- `body_edits_after_review` finds the reviewed body in git history by its fingerprint, or by the commit in `Spec review commit:`.
- `review_rounds` counts qualifying blocks; a fallback and its Opus re-check count as one round.

**Open ambiguity is a separate gate.** `open_ambiguity_rows` returns rows whose Severity or Finding begins `[AMBIGUITY]` and whose Status begins `open`. `_review_part` refuses on any such row in the newest block, at any round. It is settled only through `ambiguity_settled` (a `Q-<n> · Ambiguity <row id>` question with a maintainer answer in `decisions.md`), and only once `review_round_open` says no round can run. An orchestrator `[DETAIL]` in the spec does not change the row's Status, so today it does not clear this gate.

**MINOR is not a hold.** `SEVERITIES = {"BLOCKER", "MAJOR", "MINOR"}`. Only `BLOCKER` holds after round three (`_review_part`, the `rounds >= 3` branch). MINOR rows never refuse implement by themselves. The refusal comes from the staleness of any later body edit, not from the severity.

**The spec's "Open decisions" section.** `templates/spec.md`, section headings: `## Problem`, `## Terms`, `## Acceptance criteria`, `## Non-goals`, `## Protected areas`, `## Definition of Done`, `## Open decisions` (last, "None open" when empty). No code parses the "Open decisions" section; `grep` finds the name only in prompt text in `scripts/stage2.py` (around line 463).

**Documentation of the same rule.** `docs/WORKFLOW.md` §4, "The spec review before the plan card": "What makes it current" (any body change is stale), "Open ambiguity" (refuses implement, settled in `decisions.md`), "Three rounds" (one final draft after round three, a fourth round only by the `Q-<n> · Fourth spec-review round` answered `authorized`). The night-run section of WORKFLOW (around line 2434, a grep hit only, not read in full) says the orchestrator decides non-BLOCKER spec-review rows as `[DETAIL]` "in `decisions.md`". The topic and Q-1 say "Open decisions" in the spec. The two destinations disagree in the text.

**Tests that cover the current behaviour** (names seen in `tests/test_stage2.py`; bodies not read): `test_implement_refuses_missing_stale_or_unreadable_review` (~line 9689), `test_stale_legacy_blocks_still_count_as_rounds` (~9992), `test_an_ambiguity_with_no_round_left_is_settled_in_decisions` (~10030), `test_final_draft_after_three_spec_review_rounds` (~10206), `test_spec_review_caps_the_fourth_round_without_authorization` (~10332), `test_open_third_round_blocker_refuses_implement_and_inventory` (~34972).

### Where it lives

- `scripts/stage2.py`: `qualifying_reviews`, `review_staleness`, `body_edits_after_review`, `review_admission` / `_review_part`, `open_ambiguity_rows`, `ambiguity_settled`, `review_round_open`, `review_rounds`, `spec_body_of`, `LEGACY_SPEC_REVIEW_DAY`, `FINGERPRINT_LINE`, `SPEC_AUDIT_LINE`.
- `docs/WORKFLOW.md` §4 "The spec review before the plan card"; the night-run section (grep hit near line 2434).
- `templates/spec.md`, section `## Open decisions`.
- `AGENTS.md`, phase table row 2a (no sentence yet).
- `tests/test_stage2.py`: the tests listed above.
- `plans/changes/minor-rows-do-not-hold/decisions.md` (Q-1) and `research.md`.

### What is unclear

1. **The `[DETAIL]` destination.** The topic says "Open decisions" in the spec. WORKFLOW's night-run text says `decisions.md`. Which one the orchestrator writes to decides which file the new rule reads. Not settled in any file read.
2. **Clearing an open `[AMBIGUITY]` row.** `open_ambiguity_rows` reads Status in `findings.md`. Nothing read shows how an orchestrator-answered `[AMBIGUITY]` row would change its Status, or whether the rule would bypass the gate. The topic's acceptance test (round three leaves one MINOR row) does not cover an `[AMBIGUITY]` row.
3. **How "only the Open decisions section changed" is measured.** The fingerprint covers the whole body. Measuring the change needs the reviewed body (from git history, as `body_edits_after_review` already does) and a comparison with the Open decisions section removed. Whether the existing history search is enough, and whether the section's boundary is well-defined (`## Open decisions` runs to end of file), was not checked.
4. **Round two.** The topic says "from round two on". The current code refuses any stale review below round three. Whether "round two" means the newest review being round two or round three, and how it interacts with `review_rounds` and the fallback re-check, is not settled.
5. **Changed text outside Open decisions.** The topic lists Terms, Acceptance criteria, Non-goals and Protected areas as still requiring a new round. Whether Problem, Definition of Done and the front matter count is not stated.
6. **The AGENTS.md sentence's effect on the existing "At most two review-loop rounds" rule.** Not checked whether the wording collides.
7. **Neighbours.** No `neighbours:` key in `research.md`'s header. For a `bounded` change with one explorer this may not be required, but the header does not carry it. Specs that touched the same admission code (`plans/changes/archive/2026-11-06-review-release-lock`, `…/2026-11-26-mandatory-spec-review`, and the change folders named in the topic: stamp-day-source, verify-lock-handle, restore-keeps-runner-entries, export-import-closure, triage-where-cell) were not opened.

### Files a change would have to touch

- `scripts/stage2.py`: `_review_part` (round rule and staleness branch), `review_staleness` or a new helper for the Open-decisions-only comparison, `open_ambiguity_rows` (only if the `[AMBIGUITY]` case is in scope), and the `implement` refusal text.
- `tests/test_stage2.py`: new tests for the two acceptance cases in the topic, plus the `[AMBIGUITY]` case.
- `docs/WORKFLOW.md` §4 "The spec review before the plan card": the "What makes it current" and "Three rounds" bullets, and the night-run destination of `[DETAIL]`.
- `AGENTS.md`: the phase-2a sentence (written on the pull request, merged by the maintainer, per Q-1).
- `templates/spec.md`, only if the Open decisions section needs a marker for the comparison.
- `plans/changes/minor-rows-do-not-hold/`: the `research.md` and `decisions.md` headers (Q-1 says `status: answered`; `research.md` still says `provenance: human-written` and has no `produced_by:` or `review:` for an AI-written fill).
