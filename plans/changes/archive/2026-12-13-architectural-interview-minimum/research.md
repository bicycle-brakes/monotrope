---
title: "Research — architectural-interview-minimum"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-hg6w
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: bounded
---

# architectural interview minimum — Research

## Topic (bead coding-harness-hg6w)

> Class: bounded. Found by the ontology research swarm (run bb903f11, H-34), checked 2026-11-19: AGENTS.md's workflow table (row 1a) lists feature >= 3, ADR change >= 5, spike, bounded, but no architectural entry; scripts/check_interview_minimums.py MINIMUMS gives architectural 0, with five owed only when the change claims its ADR file. AGENTS.md is human-written, so an agent proposes the text: replace the 1a gate cell with 'the class minimums met — feature >= 3 · architectural 0, or 5 with its own ADR · ADR change >= 5 (feature with ADR: 5 total) · spike 3 topics or reasoned skip · bounded 1 or reasoned skip — gate interview-minimums'. The maintainer decides.

Stage-2 call, 2026-12-05: explore · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-haiku-5-5 · reason Z.ai answered unrecognized_model for glm-5.3-flash on 2026-12-05 · leak check clean over 1411 files, 6716 commits, 12 rules.

## Runner exploration — 2026-12-05

Research for `architectural-interview-minimum`, ready to append to `plans/changes/architectural-interview-minimum/research.md`. Read-only; nothing was edited or run.

## What exists today

**The answered decision.** `plans/changes/architectural-interview-minimum/decisions.md`, record `Q-1` (`answered_by: maintainer`, `status: answered`, with `context:` and a decision statement, dated 2026-12-04): an architectural change always owes five answered questions, with or without its own ADR. The record also says the proposed AGENTS.md text goes to the maintainer in the pull request, and that the maintainer chose this against the recommendation. This is the only interview record in the folder. `Q-1` counts as one for the change's own `bounded` minimum (`MINIMUMS["bounded"] == 1`).

**The gate's minimum table.** `scripts/check_interview_minimums.py`, constant `MINIMUMS`: `{"feature": 3, "spike": 3, "bounded": 1, "architectural": 0}`. The module docstring states the architectural rule as "five only when it claims the ADR file its diff edits" (ADR 0014). In `measure()`, the ADR-owner loop requires five counted records for any change that claims an edited file under `docs/adr/`, whatever its class. The class loop applies `MINIMUMS[klass]` only when the value is non-zero, so an architectural change with no ADR edit owes nothing today.

**Adoption day.** `decisions/adoption.yaml` has `interview-minimums: 2026-10-08`, read through `scripts/adoption.py`. `measure()` makes a change subject when its spec `date` is later than that day (or unreadable). The day already exists and already exempts older changes. The Q-1 wording "with an adoption day" therefore describes a mechanism that is already present.

**The wording that states the old rule.**
- `AGENTS.md`, table row `1a`: "feature ≥ 3 · ADR change ≥ 5 (feature with ADR: 5 total) · spike 3 topics or reasoned skip · bounded 1 or reasoned skip". No architectural entry.
- `docs/WORKFLOW.md`, paragraph under the phase table: "creating or changing an ADR owes five, whatever the class". No architectural entry.
- `docs/how-it-works.md`, class table, row `architectural`: "five when it creates or changes its ADR".
- `prompts/01a-interview.md`, opening paragraph: "Creating or changing an ADR owes five, whatever the class". No architectural entry.
- `docs/adr/0014-a-change-claims-its-adr-files.md`, point 2 and "What stays unheld": an architectural change's claim of its ADR is listed as not held by the gate.

**The gate itself.** Registered as `interview-minimums` in `decisions/gates.yaml`, run by `make verify` and `.github/workflows/ci.yml` (step `interview-minimums`). Its scope: `subsets: [docs]`, `enforcement: block`.

**Other readers of the same vocabulary.**
- `scripts/stage2.py` imports `check_interview_minimums`. It uses `maintainer_answers()` (around lines 4569 and 4592), builds `_MINIMUM_CLASSES` from `CLASSES` (line 14034), and has a path function `_interview_paths` for the `interview-minimums` gate (line 14121).
- `scripts/check_adr_answers.py` has its own `CLASSES` tuple.
- `scripts/check_question_context.py` mentions the minimum only in a comment.

**Tests.** `tests/test_check_interview_minimums.py` is in the kit manifest (`scripts/kit/manifest.yaml`). A search of that file for `architectural` and `MINIMUMS` found no match. Not found: no test pins the architectural minimum, or any value of `MINIMUMS`. I did not read the test bodies, so tests that assert via the class name indirectly are not ruled out.

**Archived origin.** `plans/changes/archive/2026-10-08-interview-minimums/` holds the ten decisions that set the rule. Its `spec.md` says "nothing architectural is decided" in the context of the gate list. Its `research.md` names the four classes.

**Provenance state.** `research.md` frontmatter still reads `provenance: human-written` with the skeleton note. `decisions.md` already reads `provenance: ai-drafted-reviewed` with `produced_by` and `review: {status: pending}`. This research file must be updated to `ai-drafted-reviewed` with `produced_by:` and `review:` when filled, per the note in the file.

## Where it lives

| Subject | File | Symbol or section |
|---|---|---|
| Minimum per class | `scripts/check_interview_minimums.py` | `MINIMUMS`, `measure()`, `_counted`, `_counted_indices` |
| ADR owner duty (five) | same | `measure()`, loop `for owner in sorted(owners)` |
| Adoption day | `decisions/adoption.yaml` | key `interview-minimums` |
| Gate registration | `decisions/gates.yaml` | id `interview-minimums` |
| CI step | `.github/workflows/ci.yml` | step id `interview-minimums` |
| Agent text | `AGENTS.md` | table row `1a` |
| Human text | `docs/WORKFLOW.md` | phase table row `1a`; paragraph "Phase 1a is owed where a minimum stands" |
| Class table | `docs/how-it-works.md` | table "class … Interview" |
| Phase prompt | `prompts/01a-interview.md` | opening paragraph |
| Claim rule | `docs/adr/0014-a-change-claims-its-adr-files.md` | points 1–5, "What stays unheld" |
| Spec class header | `templates/spec.md` | line `class:` comment lists the four classes |
| Tests | `tests/test_check_interview_minimums.py` | no architectural case found |

## What is unclear

1. **Scope of "five always".** Q-1 says an architectural change owes five "with or without its own ADR". The code's ADR-owner rule gives five only when a change claims and edits an ADR. Setting `MINIMUMS["architectural"] = 5` would make an architectural change without an ADR edit owe five, and would also make an architectural change with an ADR edit owe five (no sum, because the owner loop and the class loop both reach five). I did not find a test that fixes either behaviour. Open: whether the maintainer wants the number to apply to every class value of `architectural` in `measure()`, or only through the spec's class header.
2. **Whether a `bounded` change may hold `class: architectural` later.** The research header and the bead's topic say `class: bounded`, while the change's subject is the architectural rule. The class of this change itself is therefore not settled by any record I found. Open: which class the spec of this change declares.
3. **Docstring and documentation drift.** The docstring of `check_interview_minimums.py` (lines 15–17) states the old rule, and `WORKFLOW.md`, `how-it-works.md` and `prompts/01a-interview.md` state "five when it creates or changes its ADR" or "whatever the class" without naming architectural. Open: whether the maintainer wants these texts changed in the same pull request or in a follow-up; Q-1 names only `MINIMUMS`, its tests, the WORKFLOW paragraph, and the AGENTS.md text.
4. **Who edits `AGENTS.md`.** Q-1 says the orchestrator hands the exact text to the maintainer in the pull request. The repository's agent rules call `AGENTS.md` human-written. Not decided in any record I read.
5. **Interaction with the research swarm.** `prompts/01-explore.md` routes `architectural` to the research swarm; `prompts/01a-interview.md` says the minimums are a floor. An architectural change at five answers after a swarm is consistent with that text, but no test covers the combination. I did not read `scripts/check_research_handoff.py` or the `stage2.py` path around line 14121 in full.
6. **Not read.** The bodies of `tests/test_check_interview_minimums.py`, `scripts/check_adr_answers.py` and `scripts/stage2.py` beyond the lines named above. The archived `decisions.md` of `2026-10-08-interview-minimums` was searched, not read in full.

## Which files a change would have to touch

- `scripts/check_interview_minimums.py`: `MINIMUMS` (architectural value) and the module docstring.
- `tests/test_check_interview_minimums.py`: one case for an architectural change with and without an ADR edit, asserting the five-answer finding.
- `AGENTS.md`: row `1a` cell. Human-owned; the exact text goes to the maintainer in the pull request.
- `docs/WORKFLOW.md`: the paragraph "Phase 1a is owed where a minimum stands".
- `docs/how-it-works.md`: the class table row `architectural`.
- `prompts/01a-interview.md`: the opening paragraph's minimum list.
- `plans/changes/architectural-interview-minimum/research.md`: provenance header, once this text is appended.
- Not required by Q-1: `decisions/adoption.yaml` (the existing day already applies) and `decisions/gates.yaml` (the gate is unchanged).
