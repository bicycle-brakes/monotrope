---
title: "Spec — lens-evidence-filter"
status: draft
implementation_status: none
date: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-5lpq
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, review-loop]
class: bounded
appetite: 3
adr_files: []
---

# Spec — lens-evidence-filter

Focused review seats receive the research judge's synthesis without raw swarm records (bead `coding-harness-5lpq`). Research: `research.md`. Decision: `decisions.md#Q-1`.

## Problem

The focused review chunks the entire change diff, research evidence sidecars included, while the paid review removes the sidecars first with `drop_evidence_files` (`research.md`, “What exists today”; `scripts/stage2.py`). The two oversized diffs the bead reports were measured by the sessions of 2026-12-13, not by the explorer. The bead names paths under `research/`; no commit of this repository ever held such a directory (`git log --all`, 2026-12-13), and the raw records lie in `research-evidence/` sidecars. The maintainer chose to apply the existing filter to the lens input as well (`decisions.md#Q-1`).

## Terms

A **sidecar** is a file `research_records.is_evidence_path` accepts: `research-evidence/<32 hex>.md` of an active or archived change. A **sidecar section** is a section of the change diff whose old or new path is a sidecar. The **lens input** is the diff a focused run's chunked stages read: the `focused` lens stages and the `free-round` stage.

## Acceptance criteria

1. When a focused run prepares a lens stage or its free round, no sidecar section of the change diff reaches a prompt.
   *Refuted by:* The section of an active or archived sidecar, added, modified, deleted, renamed or untracked, stands in a prompt of either stage kind.
2. When the lens input is filtered, every other section, `research.md` with the judge's synthesis included, reaches the prompts unchanged across all chunks.
   *Refuted by:* A retained line is missing from the combined chunks, or a file under `research-evidence/` whose name is not a sidecar name is dropped.
3. When a focused run resumes with a saved input that holds a sidecar section, that section reaches no prompt, and seats completed on the unfiltered revision are not reused.
   *Refuted by:* A new call holds the section, or a result saved under the unfiltered revision is counted.
4. When only sidecar sections would be reviewed, the stage is refused before any model call, as for an empty change diff.
   *Refuted by:* A seat is called with an empty diff, or the round reads as clean.

## Non-goals

- Cutting inline `research-swarm/v2` records out of a legacy `research.md`: no current publication writes them, and a diff that edits such a file still carries them. The pull request names this limit.
- Changing `research_records.is_evidence_path`, the paid review's input, the legacy `free` stage, research publication or evidence storage.
- A note in the prompt about the removed sections; the paid review writes none either.
- Guaranteeing a real review round completes within a given time or changing model, timeout, or review-round policy.

## Protected areas

`change_diff` keeps its output, so fingerprints, the availability binding and its other callers still see the sidecars. The saved `focused_input` stays as stored; the filter applies where it is consumed. The runner split remains outside this repair; the maintainer granted this change an exception to its file lock.

## Definition of Done

- Focused regression tests and `make verify` are green.
- Documents, models and ADRs moved with code: none beyond the change artifacts.
- The pull request's file list confirms the protected areas and non-goals.
- The pull request closes `coding-harness-5lpq`; its last commit carries `Closes-Bead: coding-harness-5lpq`.
- Special runs: none.

## Open decisions

[DETAIL] Use a three-hour phase-4 appetite including repairs: this is a bounded change to review input and its regressions, with a stop if the legacy format takes longer.

[DETAIL] Apply the same exclusion to saved input at the point it is consumed: existing snapshots may predate the repair, and a changed input must have a distinct revision.
