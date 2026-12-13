---
title: "Spec — drift-superseded"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-0vzd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, plans-registry]
class: bounded
adr_files: []
---

# Spec — drift-superseded

A replaced change can be settled without claiming it was implemented (bead coding-harness-0vzd). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-13, `research.md` found that `scripts/plans_registry.py` reports each artefact of a closed bead as drift unless it is both done and archived, even when the change was replaced. The maintainer reported 12 drift lines for two replaced folders on 2026-12-12; the research did not independently verify that count or those folders.

## Acceptance criteria

1. When a closed bead's change folder has a `spec.md` with `status: superseded` and a `superseded_by` pointer to a successor, the closed-bead drift is not reported for any artefact in that folder, whatever bead the artefact names. A change folder is `plans/changes/<name>/` or `plans/changes/archive/<date>-<name>/`. A successor is a registry artefact (a repository-relative path the registry itself reads) that lies outside that folder. Whether a successor is itself replaced is read from the `spec.md` of its change folder, whatever file of that folder the pointer names; a successor outside every change folder, or in a folder without a `spec.md`, is read from its own frontmatter. A replaced successor (`status: superseded`) is followed by the pointer of the file its standing was read from, under the same rule; the chain must reach a successor that is not replaced, without coming back to any artefact or folder it passed.
   *Refuted by:* A sibling artefact or the spec still receives the closed-bead drift despite the valid folder successor, directly or at the end of a chain.
2. When a closed bead's change folder has a superseded spec without a successor pointer, its artefacts still receive the closed-bead drift unless individually done and archived.
   *Refuted by:* An unfinished, unarchived artefact avoids that drift without a pointer.
3. When a closed bead's change folder has a superseded spec whose pointer names no successor — a path the registry does not read as an artefact, a file that only exists on disk, a file of the same folder, or a chain that runs in a circle or ends without a successor — its artefacts still receive the closed-bead drift unless individually done and archived.
   *Refuted by:* An unfinished, unarchived artefact avoids that drift for a missing path, a path outside the registry, or a pointer into its own folder.
4. When a change folder's spec is not superseded, its successor pointer does not exempt its artefacts from the closed-bead drift.
   *Refuted by:* A draft or accepted spec with a valid successor suppresses the drift for an unfinished, unarchived artefact.
5. While a successor qualifies a superseded folder as settled, the registry continues to report independent lifecycle and pointer findings under their existing rules.
   *Refuted by:* A non-mutual pointer, built-and-unarchived artefact, or done artefact with an open bead loses its existing finding.

## Non-goals

Changing archive behaviour, editing any historical artefact, successor mutuality rules, other drift rules or tracker state is outside this change. That `make archive` rewrites a superseded spec to `accepted`/`done` is a separate bead; it runs by hand only. The two replaced folders behind the reported lines (`2026-12-08-model-registry-core`, `2026-12-08-one-model-registry`) get `status: superseded` and their pointers from pull request 563, not from this change.

## Protected areas

The tracker and existing change folders other than this one remain untouched: the rule must work on the records as they are on `main` without this change rewriting them.

## Definition of Done

- `make verify` green.
- Tests in the registry's test file, each red on the planted fault it names: an exempted folder with an outside successor, in an active and in an archived folder (criterion 1); no pointer (2); a missing path, a file outside the registry and a pointer into its own folder, two folders pointing at each other and a chain ending at a superseded artefact without a pointer (3); a two-step chain with a valid end, and a sibling naming another closed bead (1); two folders whose pointers name each other's draft sibling, and a chain that returns to the first folder through a different file (3); a draft spec with a pointer (4); a non-mutual pointer, a built-but-unarchived artefact, and a `done` sibling with an open bead in a settled folder still reported (5).
- The pull request states the closed-bead lines of the two replaced folders before and after, measured on a tree that holds pull request 563; if 563 has not merged, it says they are not measured.
- `plans/_README.md` describes the revised closed-bead rule alongside the code and tests; no ADR changes.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-0vzd`; its last commit carries `Closes-Bead: coding-harness-0vzd`.
- Special runs: none.

## Open decisions

[DETAIL] The folder's own `spec.md` supplies both superseded status and successor for its siblings: the interview skip specifies folder-level inheritance, and this avoids requiring historical siblings to acquire pointers.
