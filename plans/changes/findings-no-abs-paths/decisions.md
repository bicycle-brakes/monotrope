---
title: "Decisions — findings-no-abs-paths"
category: decisions
status: draft
implementation_status: none
date: 2026-12-01
created: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-01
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
- [DETAIL] **Single choke point for quoted gate/pytest output:** Add one path-neutralization helper called inside `protect_diagnostics` (the existing single choke point for diagnostics), replacing longest-match-first (boundary-aware on path separators): resolved git dir -> `<git-dir>`, resolved worktree root -> `<repo>`, resolved XDG state root -> `${XDG_STATE_HOME:-~/.local/state}`, and resolved `$HOME` -> `~`.
- [DETAIL] **Scope boundary:** Covers all runner-written content landing in committed `findings.md` (attempt diagnostics, answer locators, hand-step loop-record locators). Terminal stderr messages, verbatim reviewer rows carried by `release-loop`, and rewriting the existing ~110 historical tracked files are explicitly out of scope.
