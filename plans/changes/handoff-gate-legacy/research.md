---
title: "Research — handoff-gate-legacy"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-in27
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# handoff gate legacy — Research

## Topic (bead coding-harness-in27)

> Class: bounded. Measured 2026-10-31: scripts/check_research_handoff.py reports 'go-access-point: exempt - legacy, no research-swarm/v2 evidence' for a feature change opened that day (bead coding-harness-4tr4), whose phase 1 ran through Flash and a Haiku sub-agent by the maintainer's recorded exception. A new feature without swarm evidence should be a finding or a recorded exception, not legacy; otherwise the gate never holds a feature that skipped the swarm. Read the gate's legacy rule (adoption day vs evidence) before deciding.

Stage-2 call, 2026-12-13: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1655 files, 7983 commits, 12 rules.

## Runner exploration — 2026-12-13

I ran the read-only exploration. I did not run `stage2.py`: my instructions say the runner has already started this phase, so the prepare and explore steps belong to it. Below is the research to append to `research.md`; I have not edited any file.

## Research: the legacy exemption of `research-handoff` (bead coding-harness-in27)

### What exists today

- **The gate.** `scripts/check_research_handoff.py`, function `check_change`, reads a change's `research.md`. Its module docstring says: "A change without any v2 run is a reported legacy exemption." The only code path is `check_change`: when `parse_text` returns no runs (`if not runs:`), it appends the note `exempt - legacy, no research-swarm/v2 evidence` and returns with exit 0. The rule looks only at whether a `research-swarm/v2` envelope exists in the file. It does not compare any date.
- **No adoption day for this gate.** `decisions/adoption.yaml` lists five gates with an adoption day under `adopted:` (`interview-minimums`, `question-context`, `criterion-ledger`, `research-census`, `interview-minimums-architectural`). `research-handoff` is not among them. The file's header says these are the gates that "exempt the changes begun before them (ADR 0014)". `scripts/check_research_handoff.py` does not import `scripts/adoption.py`, and a search for "adoption" in the gate, `research_handoff.py` and `research_records.py` finds nothing. So the bead's phrase "adoption day vs evidence" has no adoption day on the gate's side; the only criterion is evidence.
- **The ADR's stance.** `docs/adr/0020-phase-1-research-swarm.md` (around line 237) says: "Older unstructured evidence is exempt; unread/ambiguous inputs are not success."
- **The go-access-point case.** `plans/changes/archive/2026-11-06-go-access-point/research.md` has frontmatter `class: feature` and `date: 2026-10-31`. Its Stage-2 call line reads `explore · attempt 1 · route flash · model glm-5.3-flash`. Its routing-exception note (around lines 30–31) says the bead is a `feature` but its subject blocks the research swarm. Around line 375 it says the file "used the recorded maintainer exception, so the formal swarm handoff is" not present, and it states that no complete `research-swarm/v2` run exists. `plans/changes/archive/2026-11-06-go-access-point/decisions.md` (around line 25) records "a Claude Haiku 5.5 sub-agent by the maintainer's exception of 2026-10-31". So the exception is written down in the change's own files, and the gate reads it as "legacy".
- **Tests that pin the current behaviour.** `tests/test_research_handoff.py::test_live_archive_and_legacy_handoff_scope` (around line 286) asserts exit 0, "legacy" and "exempt" for a folder with plain notes and no v2 run. `tests/test_stage2_research_deep_review.py` (around line 353) asserts `exempt - legacy`. A change to the rule would have to update both.
- **Prompts that point at the gate.** `prompts/01-explore.md`, `prompts/01a-interview.md` and `prompts/02-spec.md` describe `research-handoff` as holding a complete swarm run to its answers. `docs/WORKFLOW.md` (around line 82) describes phase 1 as "the `research-handoff` check for a complete swarm run, otherwise —".
- **The CI wiring.** `.github/workflows/ci.yml` (around line 141), `decisions/gates.yaml` (around line 256), `scripts/kit/manifest.yaml` (around lines 151–159) and `scripts/ci_gates.py` (around line 168) all name the gate and its script.

### Where it lives

- Gate script: `scripts/check_research_handoff.py`; shared derivation: `scripts/research_handoff.py`; envelope reader: `scripts/research_records.py`.
- Adoption registry: `decisions/adoption.yaml`, read by `scripts/adoption.py` for other gates.
- Tests: `tests/test_research_handoff.py`, `tests/test_stage2_research_deep_review.py`, `tests/test_stage2_swarm.py`.
- Change under study: `plans/changes/handoff-gate-legacy/research.md` (the file in this worktree is still the skeleton plus one Stage-2 call line; the git status shows it modified and uncommitted).

### What is unclear

- **Whether bead coding-harness-4tr4 says more than the research file.** The tracker database is not readable here. The go-access-point `research.md` says its bead text was "not read". I have not verified the bead's own wording.
- **The "Haiku sub-agent" detail.** The `research.md` Stage-2 line says `route flash`, while the bead and `decisions.md` describe a Haiku 5.5 sub-agent. Both are in the archive; I did not reconcile them beyond quoting each.
- **Whether a `feature` ever gets a v2 run in practice.** I did not check the other archived `feature` changes for v2 runs, so I cannot say how often the legacy path is taken for a new change.
- **Whether `decisions/adoption.yaml` is the intended home for a date.** The file's header says it records the day each gate adopted its exemption. I have not checked ADR 0014 to see whether `research-handoff` was meant to be dated.
- **The `research-census` gate.** It has an adoption day (2026-11-10) in `decisions/adoption.yaml`. I found its script `scripts/research_census.py` but did not read it, so I cannot say whether it covers the same ground.

### Which files a change would have to touch

If the change touches the legacy rule at all, the files that would have to change are `scripts/check_research_handoff.py` (`check_change`, the `if not runs:` branch and the module docstring), and possibly `decisions/adoption.yaml` if a date is chosen. Both tests named above would need updates. The gate's own description in `docs/WORKFLOW.md` and `docs/adr/0020-phase-1-research-swarm.md` would need matching wording. `scripts/kit/manifest.yaml` carries the gate, so the kit would travel with the change. These are facts about what a change would touch, not a recommendation.

### Header gaps in this change's `research.md`

The current `plans/changes/handoff-gate-legacy/research.md` frontmatter has no `neighbours:` line and no `class:` line. The topic text says "Class: bounded", but no header declares it. This is a fact the runner may need to know before it reads the class; I have not changed the file.
