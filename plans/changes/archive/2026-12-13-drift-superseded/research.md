---
title: "Research — drift-superseded"
status: accepted
implementation_status: done
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-0vzd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-13", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# drift superseded — Research

## Topic (bead coding-harness-0vzd)

> scripts/plans_registry.py asks every artefact of a closed bead for implementation_status done and an archive place; a change that was re-sliced and replaced can truthfully say only status superseded, so 12 drift lines stay (model-registry-core and one-model-registry, bead coding-harness-h3mp, PR #563). Maintainer 2026-12-12 23:54 UTC, relayed by the watch session: yes, count superseded as settled, only when the folder names its successor (superseded_by) and that successor exists; without the pointer the line stays. Test both cases. A small change of its own, not inside PR #563; rank after the runner split and the running lanes. Note: only spec.md of the two folders carries superseded_by today; whether the other artefacts need it or follow their folder's spec is for the change to settle.

Stage-2 call, 2026-12-13: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1640 files, 7911 commits, 12 rules.

## Runner exploration — 2026-12-13

# Research: drift-superseded (bead coding-harness-0vzd)

Everything below was read in this worktree (`fix/drift-superseded`) on 2026-12-13. Nothing was run and nothing was edited.

## What exists today

**The registry check.** `scripts/plans_registry.py`, function `check()`, walks every artefact under `plans/`. It has two lifecycle rules, both raised as DRIFT and only blocking under `--strict`:
- **Built and not archived** (`plans_registry.py`, `check()`, around lines 400–404): an artefact under `changes/` with `implementation_status: done` and outside `changes/archive/` produces the DRIFT line "built and not archived".
- **Closed bead against artefact** (`plans_registry.py`, `check()`, around lines 490–504): if the bead is `closed` in the tracker export, the artefact must be both `done` and archived. Otherwise the line "bead '…' is closed in the export, but the artefact is not 'done' and archived" is raised. The reverse case, `done` with the bead not closed, is also DRIFT.

The "12 drift lines" in the topic are presumably lines of the second kind. I did not read the tracker export, so I cannot count them from here.

**The supersession rule.** `plans_registry.py`, `check()`, around lines 446–455:
- If `superseded_by` is set and names no existing artefact, it is a **BLOCK**: "superseded_by points to '…', which does not exist".
- If it names an existing artefact whose `supersedes` does not point back, it is DRIFT: "the supersession is not mutual".

The function does not look at `status: superseded` in any way. That field is only checked against the allowed set `{draft, accepted, superseded}` (line 42, line 384).

**The closed-bead check has no exemption.** It treats any closed bead whose artefact is not `done` and archived as drift. Nothing in `check()` reads `superseded_by` when deciding that. So the change the maintainer approved (a superseded artefact with a live successor counts as settled) has no hook yet. The place for it is the closed-bead branch at `plans_registry.py` around line 491–498.

**Current data, in this checkout.** I searched the frontmatter for `status: superseded` and for a non-null `superseded_by`:
- No artefact has `status: superseded`.
- The one non-null `superseded_by` hit is `plans/changes/archive/2026-11-26-finder-partial-report/decisions.md:32`, which is a line in an answer block, not frontmatter. It is therefore not a pointer the registry reads.
- `plans/_README.md:49` defines the status set and `plans/_README.md:54` the `superseded_by: null` default. Its text was not read in full.

**Tests.**
- `tests/test_ci.py`, `test_the_drift_job_runs_the_plans_registry_strictly` (line 4495): pins that the `drift` job calls `plans_registry.py --strict`. It does not test the lifecycle rules themselves.
- `tests/test_plans_registry_branches.py`: the fixture helper at lines 85–101 builds a temporary plans tree and calls `plans_registry.check()`. It is the natural place for new cases. The grep for `closed`, `superseded` and `implementation_status` found no assertions about the closed-bead rule or the supersession rule. Those two rules appear to have no direct tests in this file. I did not read the whole file.
- `tests/test_archive_closed_changes.py` and `tests/test_stage2.py` contain fixture text with `superseded_by: null` and `supersedes: null`. They are not tests of the registry.

**Templates.** `scripts/new_change.py` (lines 113, 127, 132, 151) and `scripts/research_records.py` (line 105) write `implementation_status: none` and `superseded_by: null` into new artefacts. `scripts/archive_closed_changes.py` (lines 20, 38, 99, 263–265, 418, 503, 535) reads and rewrites the lifecycle fields during archiving.

## Where it lives

| Thing | Location |
|---|---|
| Registry check and rules | `scripts/plans_registry.py` · `check()` |
| Required fields and value sets | `scripts/plans_registry.py` · `REQUIRED`, `STATUS`, `IMPLEMENTATION` (lines 41–43) |
| Strict drift job wiring | `tests/test_ci.py` · `test_the_drift_job_runs_the_plans_registry_strictly` |
| Registry test fixtures | `tests/test_plans_registry_branches.py` · fixture around lines 85–101 |
| Archive tool (rewrites lifecycle fields) | `scripts/archive_closed_changes.py` |
| Pointer semantics | `plans/_README.md` (not read in full) |

## What is unclear

1. **The two named folders are not in this checkout.** `plans/changes/model-registry-core/` and `plans/changes/one-model-registry/` do not exist here. A glob for `*model-registry*` under `plans/` returns only `plans/changes/model-registry-admission/`. The topic cites PR #563, which is not in this checkout either. Their `superseded_by` values, and whether they are archived, can only be read from that PR or from `refs/dolt/data`. The topic's statement that "only spec.md of the two folders carries superseded_by today" cannot be verified from here.
2. **Which artefacts follow the folder's spec.** The topic leaves this to the change. The sources show that the registry reads `superseded_by` per artefact, and the mutuality check (`plans_registry.py` lines 449–455) is per artefact too. So a rule that follows the folder would need new code, not just a relaxed check. I did not find any existing code that reads a folder-level pointer.
3. **The 12 drift lines.** I did not query the tracker, so I cannot say which bead ids they belong to or whether they are all closed-bead lines. That needs `tools/bd` output or the render from `scripts/bead_render.py`.
4. **Whether `status: superseded` should also count.** No artefact carries that status now. The maintainer's rule speaks of "only status superseded". The change should decide whether the status alone is enough, or whether the pointer must also be there. The maintainer's wording says the pointer is required, so the status alone should not count.

## Which files a change would have to touch

- `scripts/plans_registry.py`, `check()`: the closed-bead branch (around lines 490–504) must accept "superseded, successor named and existing" as settled. The successor must be checked with the same lookup as the existing rule (`by_name`, line 447). The "without the pointer, the line stays" case must stay as it is.
- `tests/test_plans_registry_branches.py`: two new cases, one with a successor that exists and one without a pointer, as the topic asks. Each case should use the existing fixture helper.
- `tests/test_ci.py`: no change expected, unless the drift job wiring moves.
- `plans/_README.md`: its description of `superseded_by` may need a sentence on the new settled case. It was not read in full, so the change should check its wording first.
- `plans/INDEX.md`: regenerated by `make index` if any artefact header changes. This is generated, so it must not be edited by hand.
- Decision for the change, not for this research: whether a `done`-and-archived requirement is the only exemption to lift, or whether `archive_closed_changes.py` should also stamp the pointer when it archives a superseded folder (its lines 503 and 535 already write lifecycle fields).
