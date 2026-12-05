---
title: "Decisions — codeowners-coverage"
category: decisions
status: draft
implementation_status: none
date: 2026-11-29
created: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-12-05
supersedes: null
superseded_by: null
bead: coding-harness-5ane.25
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-29", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, gates]
---

# Decisions — codeowners-coverage

Phase-1a record for `codeowners-coverage` (bead `coding-harness-5ane.25`).

## SKIP · interview

status: skipped
reason: "Bounded enforcer the bead fully specifies, run autonomously under the bounded standing grant (2026-11-25) and the maintainer's 2026-11-25 order to build the audit-437 enforcers (bead coding-harness-5ane.1): tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path holds today and fails on a planted fault, then the ramp valve 'codeowners-here' is due and rule RB-M7 is raised. No product or architectural choice is open."

## The maintainer's answers of 2026-12-02

Given in the conversation of 2026-12-02 and recorded in bead
`coding-harness-5ane.25` the same day; repeated here for the redraft:

1. Rule RB-M7 goes to level 4: the check blocks.
2. `.github/CODEOWNERS` stays in this repository and does not travel with the
   kit. `templates/repo-settings.md` gets a section on the owners file, and the
   check travels and reads each instance's own roster.

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-1..S-10, 2026-12-04)

- **[DETAIL] S-1:** the last matching pattern counts, as on GitHub. A later line
  that takes a decision path away from its owner fails the check.
- **[DETAIL] S-2:** patterns that cover the same root-anchored paths are equal
  (`/docs/adr/`, `docs/adr/`, `/docs/adr/**`).
- **[DETAIL] S-3:** the owner must be a handle of the roster in
  `provenance.yaml`; any other name fails.
- **[DETAIL] S-4:** settled by answer 2.
- **[DETAIL] S-5:** in the kit probe the check runs against a roster and an owners
  file the probe writes itself, with a handle that is not this repository's.
- **[DETAIL] S-6:** a skipped check in the probe counts as a failure of the
  criterion.
- **[DETAIL] S-7:** settled by answer 2; the rule row keeps "applies in" as it is.
- **[DETAIL] S-8:** the check looks where GitHub looks, in its order: `.github/`,
  the root, `docs/`; the first file found counts.
- **[DETAIL] S-9:** a criterion demands that `make verify` ends red when the
  check fails.
- **[DETAIL] S-10:** this is a decision pull request. The maintainer applies the
  edit of `docs/governance/regelwerk.md`; the pull request carries it as a tested
  patch.

## Orchestrator `[DETAIL]` resolutions for round-2 spec review (S-11, S-13, 2026-12-04)

- **[DETAIL] S-11:** reading A. Any later pattern that matches a file below a
  decision path and names another owner fails the check.
- **[DETAIL] S-13:** an empty set of decision paths fails the check.

S-12 is open for the maintainer: who commits the edit of the rule set (bead
`coding-harness-5ane.25`, notes of 2026-12-04).

## Q-1 · Ambiguity S-12

asked: 2026-12-04
answer: "Reading A — maintainer answered on 2026-12-04 (AskUserQuestion, then chat): the orchestrator commits exactly the planned rule-set edit on the decision branch; the merge stays the maintainer's decision."
answered_by: maintainer
status: answered
context: |
  Topic: who writes the rule edit in docs/governance/regelwerk.md on a decision branch.
  Intention: rule row, valve and test change in one tree, so make verify can be green before the merge.
  Today: the file is reserved for the maintainer; the plan said the maintainer applies a tested patch.
  Repository change: the rule row of RB-M7, its version and history entry, on this branch.
  Architecture change: none.

In the context of a rule edit that must stand in the same tree as its test, facing a choice between the orchestrator committing it and the maintainer applying a patch, we decided on the orchestrator committing exactly the planned edit, to keep the change unblocked, accepting that a model writes into the rule set before the merge — 2026-12-04
