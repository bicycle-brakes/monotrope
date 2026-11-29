---
title: "Spec — codeowners-coverage"
status: draft
implementation_status: none
date: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-11-29
supersedes: null
superseded_by: null
bead: coding-harness-5ane.25
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, gates]
class: bounded
appetite: 3
adr_files: []
---

# Spec — codeowners-coverage

Each path reserved for human decisions has its own named owner and a check that detects missing coverage (bead `coding-harness-5ane.25`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-29, `research.md` reports no repository CODEOWNERS file and no named coverage test. Rule RB-M7 therefore remains at review level with a ramp valve rather than an active enforcer. The documented due-valve test is also absent; the existing ramp-valves gate detects due valves.

## Terms

**Decision path:** a prefix whose allowed provenance classes are exactly `[human-decided]`, as used by the existing decision-path consumers.

## Acceptance criteria

1. When the coverage check runs on this repository, every decision path has its own exact CODEOWNERS entry with a named owner.
   *Refuted by:* a reserved prefix has no separate exact entry or has no owner, yet the check passes.
2. When a decision path's entry is removed while a catch-all entry remains, the coverage check fails.
   *Refuted by:* the planted omission passes.
3. When a new decision path is added to the provenance path map without an entry, the coverage check fails.
   *Refuted by:* the new uncovered prefix passes.
4. When the CODEOWNERS file is absent, the coverage check fails.
   *Refuted by:* an absent file passes.
5. When the enforcer exists, rule RB-M7 names it and the `codeowners-here` ramp valve is closed in the same change.
   *Refuted by:* the rule still names the valve, the valve remains registered, or the rule does not name the enforcer.
6. When the kit's existing empty-instance probe runs, the coverage check remains runnable and green for the instance's own decision paths.
   *Refuted by:* the probe fails because its coverage inputs or owner entries are missing or refer only to the source repository.

## Non-goals

Requiring GitHub code-owner approval, changing the provenance path classification, and adding a separate due-valve test are outside this change. The existing ramp-valves gate already checks due valves. Paths that merely allow human-decided provenance alongside other classes are not decision paths for this change.

## Protected areas

The provenance map and branch protection settings remain unchanged; they define existing policy and approval behavior.

## Definition of Done

- `make verify` green.
- The rule set, kit inputs and coverage check move together in the pull request.
- Protected areas remain untouched and non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes `coding-harness-5ane.25`; its last commit carries `Closes-Bead: coding-harness-5ane.25`.
- Special runs: none.

## Open decisions

[DETAIL] Use the exact reserved-path definition already shared by both existing decision-path consumers: it avoids giving this check a conflicting scope. Use `.github/CODEOWNERS` as the repository's owners file, the location named in the existing research, and the current roster handle for its entries; these are revisable within this change.

[DECISION] Rule enforcement level

Topic: How strongly the ownership rule is enforced.
Intention: The coverage check makes it possible to raise the rule beyond review, so its enforcement level must be chosen.
Today: The rule relies on review and an expiring ramp valve.
Repository change: The rule will name the coverage check and the ramp valve will be removed.
Architecture change: A reporting-only choice needs a change to the verification path; a blocking choice can use the existing blocking test path.

Goal in one sentence: Choose the consequence when a decision path lacks its own owner.

Options:
- Report the violation (level 3): maintainers see drift without blocking verification; downside: missing coverage can remain, and the current blocking test path must change.
- Block the violation (level 4): verification stops on missing coverage; downside: a missing entry can delay changes until repaired.

Recommendation: Block the violation — the existing gate runs the check and the rule requires coverage from day one.

If you say "ok": The rule is raised to level 4 and a missing entry fails verification.

What is lost: The reporting option would allow changes to continue while the omission is repaired.

Downside you accept: Reporting can leave missing coverage in place and requires a different verification path; blocking can delay changes until coverage is repaired.

Which downside do you accept: reporting (option 1) or blocking (option 2)?
