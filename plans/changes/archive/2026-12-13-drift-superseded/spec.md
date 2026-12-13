---
title: "Spec — drift-superseded"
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

Terms used below:

- **Change folder:** `plans/changes/<name>/` or `plans/changes/archive/<date>-<name>/`.
- **Closed-bead line:** the registry's existing drift for a bead that is closed while the artefact is not both `done` and archived.
- **Replaced folder:** a change folder whose `spec.md` reads `status: superseded` and names a bead the tracker reports closed.
- **Successor:** what `superseded_by` names, as one repository-relative path string that the registry lists as an artefact, outside the replaced folder.
- **Standing of a successor:** read from the `spec.md` of its change folder, whatever file of that folder the pointer names; a successor outside every change folder, or in a folder without a `spec.md`, is read from its own frontmatter. The standing is readable when that frontmatter parses and its `status` is one the registry knows.
- **Settled folder:** a replaced folder whose pointers lead to a successor with a readable standing other than `superseded`. A successor that is itself `superseded` is followed by the `superseded_by` of the file its standing was read from, under the same successor rule, and the chain never returns to an artefact or change folder it has passed. Mutuality of the pointers is not part of settling; it keeps its own finding.

1. In a settled folder no artefact receives the closed-bead line, whatever closed bead it names.
   *Refuted by:* The spec or a sibling still receives the line, in an active or an archived folder, directly or at the end of a chain.
2. A replaced folder whose spec has no successor pointer keeps the closed-bead line for every artefact that is not both `done` and archived.
   *Refuted by:* An artefact that is not both `done` and archived, an archived one with `implementation_status: none` included, avoids the line.
3. A replaced folder keeps the line likewise when its pointer names no successor (a path the registry does not list, a file that only exists on disk, a value that is not one path string, a file of the same folder) or when the chain does not end at a readable standing other than `superseded` (a standing that cannot be read, a `superseded` end without a pointer, a circle).
   *Refuted by:* In one of these cases an artefact that is not both `done` and archived, in an active or an archived folder, avoids the line.
4. A change folder is not exempted, whatever its pointer, when its spec is not `superseded` or the bead its spec names is not closed (open, or missing from the tracker).
   *Refuted by:* A draft or accepted spec with a valid successor, or a superseded spec on an open or unknown bead, drops the line of an artefact of its folder.
5. Settling drops the closed-bead line only; every other finding stays.
   *Refuted by:* A non-mutual pointer, a built-but-unarchived artefact, a `done` artefact with an open bead or a bead missing from the tracker loses its finding in a settled folder.

## Non-goals

Changing archive behaviour, editing any historical artefact, successor mutuality rules, other drift rules or tracker state is outside this change. That `make archive` rewrites a superseded spec to `accepted`/`done` is a separate bead; it runs by hand only. The two replaced folders behind the reported lines (`2026-12-08-model-registry-core`, `2026-12-08-one-model-registry`) get `status: superseded` and their pointers from pull request 563, not from this change.

## Protected areas

The tracker and existing change folders other than this one remain untouched: the rule must work on the records as they are on `main` without this change rewriting them.

## Definition of Done

- `make verify` green.
- Tests in the registry's test file, each red on the planted fault it names:
  - (1) a settled active folder; a settled archived folder; a two-step chain; a sibling naming another closed bead.
  - (2) no pointer, in an active folder and in an archived one with `implementation_status: none`.
  - (3) a missing path; a file outside the registry; a list as pointer; a file of the same folder; two folders pointing at each other; two folders naming each other's draft sibling; a return to the first folder through a different file; a chain ending at a `superseded` file without a pointer; a successor in a folder without `spec.md` and one outside every change folder, each `superseded` without a pointer; a successor whose standing cannot be read. At least one of these in an archived folder.
  - (4) a draft spec with a valid pointer, active and archived; a superseded spec on an open bead with a sibling naming a closed bead.
  - (5) each of the four findings, in a settled folder.
- The pull request states the closed-bead lines of the two replaced folders before and after, measured on a tree that holds pull request 563; if 563 has not merged, it says they are not measured.
- `plans/_README.md` describes the revised closed-bead rule alongside the code and tests; no ADR changes.
- Protected areas untouched and non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-0vzd`; its last commit carries `Closes-Bead: coding-harness-0vzd`.
- Special runs: none.

## Open decisions

[DETAIL] The folder's own `spec.md` supplies both superseded status and successor for its siblings: the interview skip specifies folder-level inheritance, and this avoids requiring historical siblings to acquire pointers.
[DETAIL] S8: a pointer that is not one path string is reported by the existing missing-target BLOCK of the pointer check instead of raising; that type guard belongs to this change and alters no other rule.
[DETAIL] S9: test list (3) covers both unreadable standings, frontmatter that does not parse and a `status` missing or unknown, and test list (4) also covers a superseded spec whose bead is missing from the tracker.
