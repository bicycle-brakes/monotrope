---
title: "Spec — advisory-gate-summary"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-rj7b
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, verification]
class: bounded
appetite: 2
adr_files: []
---

# Spec — advisory-gate-summary

Local verification makes nonblocking gate output concise while preserving the full output for inspection (bead `coding-harness-rj7b`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-12-15, research found that the local gate runner forwards gate output in full and that nonblocking output can bury useful failures in verification logs. The earlier noisy markdownlint observation in the research is reported from the bead, not independently rechecked. The current process also relays output while a gate runs (`scripts/verify_run.py`, inspected at commit `81be82193`).

## Terms

**Nonblocking gate:** a gate with `advisory` or `report` enforcement.

## Acceptance criteria

1. When a local nonblocking gate produces output, its complete standard output and standard error are retained together in a gate-specific file under the checkout's git directory.
   *Refuted by:* either stream is missing or truncated, gates share an output file, or the file is outside that directory.
2. When a local nonblocking gate produces output, the console reports the total number of its output lines.
   *Refuted by:* the count is missing or differs from the retained output's line count.
3. When a local nonblocking gate produces output, the console shows at most the first 20 output lines and the retained file's path before its verdict.
   *Refuted by:* an early line or path is missing, a later output line appears, or the summary follows the verdict.
4. When a local nonblocking gate produces no output, it prints no output summary.
   *Refuted by:* a count, excerpt, or file path is printed for the empty gate.
5. When a blocking gate runs or verification runs with `--ci`, the gate's standard output and standard error remain unsummarized and are forwarded as before.
   *Refuted by:* such output is omitted, summarized, or redirected to the nonblocking output file.
6. When any gate finishes, its existing verdict frame and the final verification banner retain their existing form.
   *Refuted by:* a frame or banner changes, or a summary line starts with `── [`.
7. When a gate returns an exit code, its recorded result, the selection and order of gates run, and the overall verification exit status follow the existing rules.
   *Refuted by:* a nonblocking failure stops the run, a blocking failure is ignored, or a gate's recorded exit code changes.

## Non-goals

- Changing the runner's failure diagnostics or `scripts/stage2.py`: that work waits for the runner split (bead `coding-harness-vg9`).
- Changing gate enforcement, commands, CI output, or which gates are selected.

## Protected areas

`scripts/stage2.py` and diagnostic extraction remain untouched under the maintainer's 2026-12-14 decision.

## Definition of Done

- `make verify` green, and the targeted tests in the plan pass.
- Documents, models and ADRs moved with the code: none beyond this change's artifacts.
- The protected areas remain untouched and the non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes bead `coding-harness-rj7b` and its last commit carries `Closes-Bead: coding-harness-rj7b`.
- Special runs: none.

## Open decisions

[DETAIL] Count lines in the retained combined output, including a final unterminated line; this gives the reader a reproducible count. Preserve each stream's contents and combine them in the order received; concurrent writes have no guaranteed cross-stream ordering.

[DETAIL] Use a two-hour phase-4 appetite including repair: it bounds this local change without expanding its scope.
