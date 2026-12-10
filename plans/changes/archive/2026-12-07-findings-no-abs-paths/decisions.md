---
title: "Decisions — findings-no-abs-paths"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-01
created: 2026-12-01
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-vu2h
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: antigravity, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, stage2]
---

# findings-no-abs-paths — Decisions

Class: bounded (bead coding-harness-vu2h).

## SKIP · interview

status: skipped
reason: "Bounded runner output fix (bead coding-harness-vu2h, filed from review row L3-3 of architecture-reconcile): runner-authored diagnostics and locators written into committed plans/changes/<name>/findings.md must use neutral/relative paths instead of absolute local paths containing the username; whether historical files are rewritten stays a separate maintainer decision."

## Orchestrator [DETAIL] notes for draft (2026-12-01, run 2026-12-01-a)

- [DETAIL] **Repair answer locator (`save_answer_evidence`):** Keep writing the evidence file inside the worktree's real git dir, and format the locator written into committed `findings.md` as `<git-dir>/stage2/attempts/<change>/<filename>` (matching the bead's example). Existing repair tests that read the saved answer back resolve `<git-dir>` via the worktree's git dir.
- [DETAIL] **Loop-record locator (`hand_step_listing` / `write_hand_listing`):** Format the loop-record path in committed `findings.md` using the established state-relative convention (`${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/<record-key>/loop.md`, mirroring `ARCHIVE_PATH_FORM`) instead of an absolute path.
- [DETAIL] **Single choke point for findings-bound output (refined per S-1/S-2):** Add one dedicated path-neutralization helper called at the findings-writing boundary (`attempt_block`, findings-bound locator lines, and `hand_step_listing`) — NOT inside `protect_diagnostics` — so `protect_diagnostics`, saved answer evidence files, retry prompts, and terminal stderr messages stay completely unchanged.
- [DETAIL] **Scope boundary:** Covers all runner-written content landing in committed `findings.md` (attempt diagnostics, answer locators, hand-step loop-record locators). Terminal stderr messages, retry prompts, saved local answer evidence files, verbatim reviewer rows carried by `release-loop`, and rewriting the existing ~110 historical tracked files are explicitly out of scope and keep their existing behaviour.

## Orchestrator [DETAIL] decisions on spec review round 1 (2026-12-01, run 2026-12-01-a)

- [DETAIL] **S-1 (other destinations untouched):** Reading A — terminal stderr messages, retry prompts, and `save_answer_evidence`'s returned absolute path keep today's behaviour unchanged. Path neutralization applies strictly at the findings-writing boundary (`attempt_block`, findings-bound locator formatting, and `hand_step_listing`).
- [DETAIL] **S-2 (saved answer evidence contents untouched):** Reading A — `save_answer_evidence` continues to store the model's secret-redacted answer without path rewriting; only the locator string written into committed `findings.md` uses `<git-dir>/stage2/attempts/<change>/<filename>`.
- [DETAIL] **S-3 (symlinked roots):** For each root (git dir, worktree root, XDG state root, `$HOME`), register both the configured spelling (e.g. `os.environ["HOME"]`, `record_base()`) and the `realpath`-resolved spelling, deduplicated, matching longest prefix first with path-separator boundaries, so neither spelling leaks when a root traverses a symlink.
- [DETAIL] **S-4 (unavailable roots and equal-length ties):** (1) If a root cannot be determined (e.g. `git rev-parse` fails), omit that root and still neutralize all remaining available roots without refusing; (2) when two distinct roots resolve to the same path (equal length), break ties by fixed precedence: `<git-dir>` > `<repo>` > `${XDG_STATE_HOME:-~/.local/state}` > `~`.

## Orchestrator [DETAIL] decisions on spec review round 2 (2026-12-01, run 2026-12-01-a)

- [DETAIL] **S-5 (reviewer-authored blocks stay verbatim):** Reading B — reviewer words written by `spec-review`, phase-6 `review` (`answer_block`, `rejected_review_block`), and `release-loop` are reviewer-authored and stay verbatim (preserving `_where_token_path` and `repair_hand_rows`). Path neutralization applies only to runner-authored diagnostic and locator blocks.
- [DETAIL] **S-6 (all runner-authored diagnostic blocks covered):** Reading A — every runner-authored diagnostic, locator, or call-failure block written to committed `findings.md` is neutralized (including `draft`'s failed-call `quote_block` error tail), not only the three sites named as examples in round 1.
- [DETAIL] **S-7 (start boundary for root matches in free text):** A root match starts only at start-of-string or immediately after a non-path character (not preceded by `[A-Za-z0-9._/-]`, except that `file://` immediately before the root's leading `/` is allowed so `file:///Users/u/x` becomes `file://~/x`). Thus `--basetemp=/Users/u/x` and `PYTHONPATH=/a:/Users/u/x` are neutralized, while `/Volumes/Backup/Users/u/f` is left untouched.

## Orchestrator [DETAIL] decisions on spec review round 3 (2026-12-01, run 2026-12-01-a, final draft)

- [DETAIL] **S-8 (`release-loop` stays byte-for-byte verbatim):** Reading B — everything `release-loop` writes (`release_block` / `kept_lines`) keeps the loop record's bytes unchanged, matching AC11 and preserving `Record identity`. Path neutralization covers runner-authored diagnostic/locator/call-failure blocks written directly to `findings.md` outside `release-loop`.
- [DETAIL] **S-9 (neutralize before `quote_block` cut, including `whole=`):** Neutralize both the diagnostic text and every string in `whole=` BEFORE `quote_block` applies `QUOTE_LINE_CHARS` (500), so `whole=` exemptions still match after neutralization and no root can ever be severed mid-username at column 500.
- [DETAIL] **S-10 (end boundary for root matches):** A root match ends when followed by `/`, end-of-string, newline, or any character outside `[A-Za-z0-9_-]` (so `rootdir: <worktree>\n`, `'<worktree>'`, `HOME=$HOME:`, `cwd=$HOME,`, and `$HOME.` all match cleanly, while `/Users/alice2` does not match `/Users/alice`).
