---
title: "Spec — findings no absolute paths"
status: draft
implementation_status: none
date: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-vu2h
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, stage-2]
class: bounded
appetite: 3
adr_files: []
---

# Spec — findings no absolute paths

Runner-authored findings use neutral local path forms while retaining retrievable evidence (bead coding-harness-vu2h). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- At commit `9ada3f92`, repair answer locators and hand-step loop locators used absolute local paths in committed findings; captured verification output could also include the worktree and home paths (`research.md`, 2026-12-01).
- At the same cutoff, the diagnostics protection point redacted secrets but did not neutralize paths; existing tests did not assert their absence (`research.md`, 2026-12-01).

## Acceptance criteria

1. When a repair writes an answer-evidence locator into findings, it uses `<git-dir>/stage2/attempts/<change>/<filename>` and identifies the saved answer under that worktree's real git directory.
   *Refuted by:* a locator containing the absolute git directory or resolving to a missing or different answer.
2. When a repair writes a hand-step loop-record locator into findings, it uses `${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/<record-key>/loop.md`.
   *Refuted by:* an absolute state directory or an incorrect record key in the locator.
3. When runner diagnostics contain the resolved git directory, worktree root, XDG state root, or home directory as a path, findings replace those roots with `<git-dir>`, `<repo>`, `${XDG_STATE_HOME:-~/.local/state}`, or `~` respectively, preferring the longest matching root and respecting path boundaries.
   *Refuted by:* a planted root surviving as a path, a nested root receiving the wrong marker, or a longer unrelated path being altered.
4. When diagnostics are protected, existing secret redaction and refusal behavior remains effective.
   *Refuted by:* a protected secret appearing in output or a previously blocking match being allowed.
5. When answer evidence is saved, its contents remain retrievable and its existing protection, exclusive creation and alias safeguards remain effective.
   *Refuted by:* a missing or unprotected answer, overwritten evidence, or an accepted aliased destination.

## Non-goals

Rewriting historical findings requires a separate maintainer decision. Terminal-only messages, reviewer text carried verbatim by `release-loop`, paths sent to models as a separate concern, and neutralizing unrelated temporary paths are outside this change.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-vu2h`, and its last commit carries `Closes-Bead: coding-harness-vu2h`.
- Special runs: none.

## Open decisions

[DETAIL] Use the path forms and the diagnostics protection point recorded in `decisions.md`: they preserve the existing evidence location and apply one consistent rule to runner diagnostics. These reversible choices need no maintainer decision.
