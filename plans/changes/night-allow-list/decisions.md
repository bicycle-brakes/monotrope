---
title: "Decisions — night-allow-list"
class: bounded
status: draft
implementation_status: none
date: 2026-12-04
last_reviewed: 2026-12-04
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-oswk
owner: Data Architect
provenance: ai-drafted-reviewed
review: {status: pending, approved_by: null, approved_at: null}
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-04"}
tags: [decisions]
---

# night allow list — Decisions

## SKIP · interview

status: skipped
reason: "Bounded change whose content the maintainer set in the bead (2026-11-16, coding-harness-oswk): the hand-kept night allow list moves into the repository without a home path, and /night opens the night launcher in a new terminal; run under the standing grant for bounded changes of 2026-11-25."

## Details decided by the orchestrator

- **[DETAIL] No new permission.** The repository list holds at most the rules of
  the maintainer's installed `~/.claude/night-settings.json` as read on
  2026-12-04. A rule the list lacks is a separate question for the maintainer.
- **[DETAIL] The maintainer merges.** The change decides what an unattended
  session may do, so its pull request is not enqueued by an agent.
- **[DETAIL] No home path.** The fragment names the repository with a
  placeholder; `night.py` puts the absolute root of the current Git worktree in
  when it builds the overlay. Outside Git no such rule is written.
- **[DETAIL] Denies win.** Every sourced deny and every ask turned into a deny
  stays in the overlay beside the list; a test holds that order.
- **[DETAIL] One way to open a terminal.** `/night` uses the dispatch of
  `scripts/stage2_session.py` and adds no second AppleScript.
- **[DETAIL] Claude Code only.** A start for other harnesses is the change
  `night-launcher` (bead `coding-harness-a6ns.5`).

## The installed list, read on 2026-12-04

With the maintainer's checkout written as `<repo>`:

- `Bash(...)`: `python3 scripts/*`, `.venv/bin/python *`, `tools/bd *`,
  `tools/pi/*`, `bash tools/*`, `make *`, `git *`, `gh pr create *`,
  `gh pr view *`, `gh pr list *`, `gh pr checks *`, `gh run view *`,
  `gh run list *`, `caffeinate *`, `sleep *`, `mkdir *`, `ls *`, `ps *`,
  `date *`, `date`, `cat *`, `grep *`, `/usr/bin/grep *`, `head *`, `tail *`,
  `wc *`, `set -o pipefail*`
- `Read`, `Write` and `Edit` on `~/.local/state/coding-harness/**`; `Read` on
  `~/.claude/**`; `Edit` and `Write` on `/<repo>/**`
