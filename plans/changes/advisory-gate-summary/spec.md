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

[DETAIL] F1-1, F4-3, F5-3: the file lies in the per-checkout git directory that `git rev-parse --git-dir` names (in a linked worktree its own `.git/worktrees/<name>`), as `verify-output/<gate id>.log`; the printed path is absolute.

[DETAIL] F1-3, F4-5: one file per gate id and checkout; each run replaces it whole by writing a temporary file and renaming it, so the file always holds one complete run's output, never a mix of two runs.

[DETAIL] F1-2, F3-1, F4-2, F5-2: the count, the excerpt and the path go to the run's standard output, beside the frames; for a summarized gate nothing of its output reaches the run's standard error.

[DETAIL] F1-4, F4-4, F5-1: for a local nonblocking gate the live relay goes to the file instead of the console; the console sees its output only through the summary after the gate ends. Blocking gates and `--ci` keep the live relay as today.

[DETAIL] F3-3, F5-5: replacing "in the order received" above, the file holds the gate's standard output whole, then its standard error whole, each under its own label line; the count and the excerpt read them in that order, standard output first.

[DETAIL] F1-5, F3-4, F4-1: the excerpt is exactly the first min(total, 20) lines in that order; a test of 25 lines expects lines 1 to 20 and no other.

[DETAIL] F4-9: every excerpt line is printed with a two-space indent, so no printed summary line can start with `── [`; the file keeps the lines unchanged.

[DETAIL] F1-7: any byte counts as output, so a gate that prints only a line break has one line; a gate with no byte on either stream prints no summary and leaves no file, and a file of an earlier run for that gate is removed.

[DETAIL] F1-8, F5-4: the file holds everything the runner received; output the runner drops after `OUTPUT_DRAIN_SECONDS` is missing there as it is missing on the console today, and the drop notice stays on standard error. An interrupted gate keeps what arrived in its file, and the run prints the summary before the interruption goes on.

[DETAIL] F3-2, F4-6: if the file cannot be written, the gate's output is printed in full as today, one line on standard error names the path and the error, and the gate's verdict and the run's exit status do not change.

[DETAIL] F4-7: the rule holds for every local call of `run_verification`, also the runner's in-process call with an injected executor, whose returned output is handled like the relayed one; `scripts/stage2.py` itself is not changed.

[DETAIL] S3-1 (maintainer, 2026-12-15 13:48 UTC, verbatim "B", relayed by the watch session; this line replaces the answer to F4-7 above wherever the two differ): the summary and the git-dir file apply only to the command-line run of `scripts/verify_run.py`; a call of `run_verification` with an injected executor, which is how the runner's in-process check in `scripts/stage2.py` calls it, prints the nonblocking gates' output in full as today and writes no file, so the runner's diagnostics stay as they are.

[DETAIL] F4-8: under `--ci` no file is written.

[DETAIL] S2-1: the count and the excerpt cover the gate's own output lines only, never a label line; a stream with no byte gets no label in the file; a standard-output part that ends without a line break gets one added before the standard-error label in the file only; the excerpt shows the line `  (standard error)` before the first standard-error line it shows, and that marker is not counted among the 20.

[DETAIL] S2-2: only `\n` ends a line, plus a final unterminated line; in the printed excerpt every other character that `str.splitlines` breaks on is shown as its Python escape (`\r` as the two characters backslash and r), so no printed line can start with `── [`; the file keeps the bytes unchanged.

[DETAIL] S2-3: the temporary file is opened before the gate starts; if that fails, the gate relays live to the console as today. If a write fails later, the rest of the output goes live to the console, the error line says the file holds only the first part, and the summary is not printed. If the final rename fails, the temporary file stays and the summary names its path. In every failure case the earlier run's file for that gate is removed, so the named path never shows an older run.

[DETAIL] S2-4: the file name is the gate id lowercased, with every character outside `a-z`, `0-9`, `.`, `_` and `-` replaced by `_`, followed by `-` and the first eight hex digits of the SHA-256 of the exact id, so ids that differ only in case or in replaced characters get distinct files and no id leaves `verify-output/`.

[DETAIL] S3-2: an interrupted gate's temporary file is renamed to `<name>.interrupted.log` beside the gate's usual file, the earlier `<name>.log` is removed, and the summary names the interrupted file; so the usual path holds only complete runs, and at most one interrupted file per gate exists, replaced by the next interrupted run.

[DETAIL] F1-9: criterion 7 is also refuted when a gate is left out or runs in another order, or when the run's exit status differs from today's for the same gate results.
