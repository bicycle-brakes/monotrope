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

1. When a focused run prepares a lens stage or its free round, no sidecar section of the change diff reaches a prompt, and a lens input the run takes is stored without sidecar sections.
   *Refuted by:* The section of an active or archived sidecar, added, modified, deleted, renamed or untracked, stands in a prompt of either stage kind, or a run that takes its lens input after this change saves or releases a state that holds one.
2. When the lens input is filtered, every other section, `research.md` with the judge's synthesis included, reaches the prompts unchanged across all chunks.
   *Refuted by:* A retained line is missing from the combined chunks, or a file under `research-evidence/` whose name is not a sidecar name is dropped.
3. When a lens stage or the free round takes up an input that holds a sidecar section, its input revision is computed over the filtered text, that section reaches no prompt, and seat answers of the unfinished round saved under another revision are not reused; rounds already written stay written.
   *Refuted by:* A new call holds the section, a seat answer saved under the unfiltered revision is counted, or a written round is run again.
4. When the filter leaves nothing of a non-empty lens input, the prepared stage is refused before any model call.
   *Refuted by:* A seat is called after the filter emptied the input, or that stage is recorded as clean.

## Non-goals

- Cutting inline `research-swarm/v2` records out of a legacy `research.md`: no current publication writes them, and a diff that edits such a file still carries them. The pull request names this limit (`decisions.md#Q-2`).
- Stopping a seat from opening a sidecar file with its read tools. The criteria bound what the prompt carries, not what a seat may read in the worktree; the pull request names this limit.
- Changing the existing skip of a text-only change on a fresh run: a change of sidecars only is such a change and never reaches a lens stage.
- Changing `research_records.is_evidence_path`, the paid review's input, the legacy `free` stage, research publication or evidence storage.
- A note in the prompt about the removed sections; the paid review writes none either.
- Rewriting a loop state that was stored or released before this change: a `Loop state:` line already in a `findings.md` keeps its records, and a diff that carries it carries them. No change folder of this repository's open lanes held such a line on 2026-12-13; the pull request names this limit.
- Guaranteeing a real review round completes within a given time or changing model, timeout, or review-round policy.

## Protected areas

`change_diff` keeps its output, so fingerprints, the availability binding and its other callers still see the sidecars. A `focused_input` stored before this change stays as stored; the filter applies where it is consumed. The runner split remains outside this repair; the maintainer granted this change an exception to its file lock.

## Definition of Done

- Focused regression tests and `make verify` are green.
- Documents, models and ADRs moved with code: `docs/WORKFLOW.md` says that the lens input of a focused run leaves sidecar sections out, where it names the free round's whole diff and the paid review's exclusion, and `docs/how-it-works.md` and `prompts/04b-review-loop.md` say it where they name the free round's whole diff. ADR 0030 stays as written: its "whole diff" contrasts with a repair-scoped diff.
- The pull request's file list confirms the protected areas and non-goals.
- The pull request closes `coding-harness-5lpq`; its last commit carries `Closes-Bead: coding-harness-5lpq`.
- Special runs: none.

## Open decisions

[DETAIL] Use a three-hour phase-4 appetite including repairs: this is a bounded change to review input and its regressions, with a stop if the legacy format takes longer.

[DETAIL] Apply the same exclusion to saved input at the point it is consumed: existing snapshots may predate the repair, and a changed input must have a distinct revision.

[DETAIL] S-9: the existing filter decides, header reading included, and it is not changed (Q-1, and the paid review shares it); criteria 1 and 2 are read over diff headers without a space or git quoting, the only form a change folder slug and a 32-hex sidecar name produce.

[DETAIL] S-10: the sentence in prompts/04b-review-loop.md describes the phase and is not the per-diff note the Non-goals exclude; it stands where the free round's whole diff is named, outside the "For the reviewer" section, so the free round's prompt does not carry it.
