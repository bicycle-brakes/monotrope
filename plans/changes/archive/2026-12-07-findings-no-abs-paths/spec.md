---
title: "Spec — findings no absolute paths"
status: accepted
implementation_status: done
date: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-07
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
3. When a runner-authored diagnostic, locator, or call-failure block written directly to findings outside `release-loop` contains a configured or realpath-resolved spelling of the git directory, worktree root, XDG state root, or home directory as a path, findings replace it with `<git-dir>`, `<repo>`, `${XDG_STATE_HOME:-~/.local/state}`, or `~` respectively.
   *Refuted by:* either spelling of an available planted root remaining in findings.
4. When matching available roots in findings, the longest eligible prefix is used; a match starts at the beginning of text or after a character outside `[A-Za-z0-9._/-]`, with `file://` immediately before the leading slash also allowed, and ends before `/`, the end of text, a newline, or any character outside `[A-Za-z0-9_-]`.
   *Refuted by:* a nested root receiving the shorter root's marker, `--basetemp=/Users/u/x`, `PYTHONPATH=/a:/Users/u/x` or `file:///Users/u/x` retaining the home root, or `/Volumes/Backup/Users/u/f` being altered when the home root is `/Users/u`; a quoted root, a root followed by a newline, colon, comma or period not receiving its marker; or `/Users/alice2` being matched as `/Users/alice`.
5. When available roots have the same path, findings choose the marker in this order: `<git-dir>`, `<repo>`, `${XDG_STATE_HOME:-~/.local/state}`, `~`.
   *Refuted by:* a lower-precedence marker for two equal roots.
6. If a root cannot be determined, findings still neutralize the remaining available roots without refusing the operation.
   *Refuted by:* a failed git-directory lookup stopping the operation or an available home root remaining unmodified.
7. When diagnostics are protected, existing secret redaction and refusal behavior remains effective.
   *Refuted by:* a protected secret appearing in output or a previously blocking match being allowed.
8. When answer evidence is saved, its secret-redacted body retains local paths from the model's answer.
   *Refuted by:* a planted local path in the saved body being replaced with a neutral marker.
9. When answer evidence is saved, its existing protection, exclusive creation and alias safeguards remain effective.
   *Refuted by:* a missing or unprotected answer, overwritten evidence, or an accepted aliased destination.
10. When diagnostics and evidence locators also reach retry prompts or terminal messages, those destinations retain their existing path behavior.
    *Refuted by:* a planted absolute path or the absolute evidence locator being neutralized in a retry prompt or terminal message.

11. When spec-review or phase-6 review writes reviewer-authored text to findings, that text remains verbatim.
    *Refuted by:* a planted home path in a reviewer answer or row being replaced.

12. When `release-loop` writes its block to findings, its output preserves the loop record's carried text byte-for-byte, including runner-authored call-failure lines.
    *Refuted by:* a planted home path in a carried call-failure line being neutralized or any other carried text being changed.
13. When a findings-bound diagnostic line is shortened, root neutralization happens before the 500-character quote cut.
    *Refuted by:* a root straddling the cut leaving a fragment of the local username in findings.
14. When a findings-bound diagnostic line is exempt from the quote cut, root neutralization preserves that exemption.
    *Refuted by:* a neutralized scope line or fixed-lines claim longer than 500 characters being cut.

## Non-goals

Rewriting historical findings requires a separate maintainer decision. Retry prompts, terminal messages, saved evidence bodies, reviewer-authored text from `spec-review` and phase-6 `review`, all text carried by `release-loop`, and neutralizing unrelated temporary paths are outside this change; their existing path behavior remains unchanged.

## Protected areas

None beyond the non-goals.

## Definition of Done

- `make verify` green.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes bead `coding-harness-vu2h`, and its last commit carries `Closes-Bead: coding-harness-vu2h`.
- Special runs: none.

## Open decisions

[DETAIL] Apply a single neutralization rule at the findings-writing boundary, as recorded in `decisions.md`; this preserves the existing behavior of other destinations. Root spelling, precedence, unavailable-root behavior and path start boundaries are recorded there because they are reversible implementation choices. Reviewer text and all `release-loop` output remain verbatim; directly written runner-authored diagnostic and call-failure blocks are covered. Neutralization precedes quote cutting and applies equally to cut exemptions so neither a partial root nor a lost exemption results; the stated end boundary recognizes punctuation and line endings without matching a longer name. No maintainer decision is open.
