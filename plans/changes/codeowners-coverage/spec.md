---
title: "Spec — codeowners-coverage"
status: draft
implementation_status: none
date: 2026-11-29
last_reviewed: 2026-12-04
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-5ane.25
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, gates]
class: bounded
appetite: 3
adr_files: []
---

# Spec — codeowners-coverage

Each path reserved for human decisions has its own effective ownership entry and a blocking coverage check (bead `coding-harness-5ane.25`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-29, `research.md` found no repository CODEOWNERS file or named coverage test. Rule RB-M7 remained at review level with a ramp valve; the existing ramp-valves gate detects due valves.

## Terms

**Decision path:** a provenance prefix whose allowed classes are exactly `[human-decided]`, matching the existing decision-path consumers.

**Own entry:** a CODEOWNERS pattern covering the same root-anchored paths as a decision path, rather than a broader catch-all. For a directory, `/docs/adr/`, `docs/adr/`, and `/docs/adr/**` are equivalent examples. Entries may have several owners or a trailing comment.

**Roster owner:** a non-null handle in the local `provenance.yaml` roles.

## Acceptance criteria

1. When the check runs on this repository, every decision path has its own entry with at least one roster owner.
   *Refuted by:* a path lacks an own entry or its entry names no roster owner and the check passes.
2. When a later matching entry overrides an own entry for a decision path, the check fails unless that later entry is itself an own entry with a roster owner.
   *Refuted by:* a later catch-all or broader pattern takes ownership away and the check passes.
3. When a decision path's own entry is removed while a catch-all remains, the check fails.
   *Refuted by:* the planted omission passes.
4. When a new decision path is added without an own entry, the check fails.
   *Refuted by:* the uncovered prefix passes.
5. When no CODEOWNERS file exists in `.github/`, the repository root, or `docs/`, the check fails.
   *Refuted by:* the missing file passes.
6. When more than one of those files exists, the check uses the first in the order `.github/`, root, then `docs/`.
   *Refuted by:* a lower-priority file determines the result.
7. When the coverage check fails, `make verify` fails.
   *Refuted by:* verification succeeds with an uncovered decision path.
8. When the enforcer exists, rule RB-M7 names it at blocking level 4 and the `codeowners-here` valve is closed in the same change.
   *Refuted by:* the rule names another level or the valve, omits the enforcer, or the valve remains registered.
9. When the kit's empty-instance probe runs, it executes and passes the coverage check using a probe-written owners file and roster with a handle different from this repository's.
   *Refuted by:* the check fails, is skipped or exempted, or passes using only this repository's owner identity.
10. When an instance uses the kit, its repository-settings guidance describes creating an owners file for its own roster.
    *Refuted by:* the travelling guidance omits that setup or instructs the instance to use this repository's owner.

## Non-goals

Required GitHub code-owner approvals, provenance reclassification, and a separate due-valve test are outside this change. Paths allowing human-decided provenance alongside other classes are outside the decision-path definition. This repository's owners file does not travel with the kit.

## Protected areas

The provenance map and branch protection settings remain unchanged; they define existing policy and approval behavior.

## Definition of Done

- `make verify` green.
- The coverage check, owners file, rule set and kit guidance move together in the pull request.
- Protected areas remain untouched and non-goals unbuilt, as shown by the pull request's file list.
- This is a decision pull request: `decide(governance):` title, `decision` label and decision template; the orchestrator commits exactly the planned rule-set edit on the branch (maintainer, 2026-12-04), and the maintainer decides it with the merge.
- The pull request closes `coding-harness-5ane.25`; its last commit carries `Closes-Bead: coding-harness-5ane.25`.
- Special runs: none.

## Open decisions

None open. [DETAIL] The strict reserved-path definition matches existing consumers; GitHub's file precedence and last-match behavior make the check reflect the file GitHub uses. Equivalent root-anchored patterns, roster handles, and probe-specific inputs are used so formatting and the source repository's identity do not dictate instance ownership. The maintainer chose blocking level 4 and instance-specific ownership guidance on 2026-12-02.
