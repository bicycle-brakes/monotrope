---
title: "Decisions — night-allow-list"
class: bounded
status: accepted
implementation_status: done
date: 2026-12-04
last_reviewed: 2026-12-13
updated: 2026-12-13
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

## Orchestrator `[DETAIL]` resolutions for round-1 spec review (S-1..S-7, 2026-12-04)

Where a row touches permissions, the narrower reading holds.

- **[DETAIL] S-1:** reading B. `/night` works in a checkout of this repository;
  elsewhere it says so and opens nothing.
- **[DETAIL] S-2:** reading B. The Edit and Write rules are written only when the
  worktree's `origin` is the one the fragment names; any other Git worktree gets
  none.
- **[DETAIL] S-3:** reading A. The message is the first prompt of an interactive
  session, and the window stays open.
- **[DETAIL] S-4:** reading A. Only the person can invoke `/night`: model
  invocation is switched off in its front matter, and a test holds that.
- **[DETAIL] S-5:** the live probe names its operations and their expected
  outcomes: an Edit inside the repository succeeds; an Edit outside it, a sourced
  deny and a converted ask are denied. Another outcome fails the definition of
  done. The probe needs the maintainer's machine and is run with their consent.
- **[DETAIL] S-6:** the AppleScript dispatch moves unchanged into one shared
  module that `stage2_session.py` and `/night` both use.
- **[DETAIL] S-7:** without a message `/night` refuses. The message is passed as
  text after `--`, so it can never be read as an option.

## Orchestrator `[DETAIL]` resolutions for round-2 spec review (S-8..S-11, 2026-12-04)

- **[DETAIL] S-8:** the probe for a denied Edit uses a path outside the worktree
  and outside `~/.local/state/coding-harness/`.
- **[DETAIL] S-9:** the probe names operations that an allow rule overlaps. Deny:
  an Edit of `.omnigent/config.yaml` inside the worktree. Converted ask: a
  probe-only ask on `Bash(wc *)` in the local settings of a scratch clone. Both
  must be denied although the list allows them otherwise.
- **[DETAIL] S-10:** `/night` passes the caller's `CLAUDE_CONFIG_DIR` on, so the
  new session keeps the profile and `night.py` reads that profile's denies and
  asks. The command exists only in a profile it was installed into.
- **[DETAIL] S-11:** reading A. The origin test of criterion 2 decides for both;
  SSH and HTTPS spellings of the same host, owner and name are equal.

## Q-1 · Ambiguity S-12

asked: 2026-12-04
answer: "Reading A — maintainer answered on 2026-12-04 (AskUserQuestion): the live test runs in one scratch clone."
answered_by: maintainer
status: answered
context: |
  Topic: where the live test of the night allow list runs.
  Intention: unblock implement; round 3 was the last allowed spec review.
  Today: no such test exists.
  Repository change: criteria 14 to 17 of spec.md.
  Architecture change: none.

In the context of the live test, facing a choice between one scratch clone and the maintainer’s worktree, we decided on the clone, to leave the worktree untouched, accepting that it is created and deleted — 2026-12-04

## Q-2 · Ambiguity S-13

asked: 2026-12-04
answer: "Reading A — maintainer answered on 2026-12-04 (chat): /night takes the launcher of the calling profile; it must also work in other repositories and later from other harnesses."
answered_by: maintainer
status: answered
context: |
  Topic: which launcher /night runs when several Claude profiles exist.
  Intention: unblock implement; round 3 was the last allowed spec review.
  Today: one hand-kept launcher in ~/.claude.
  Repository change: criterion 6 and the term matching checkout in spec.md.
  Architecture change: none.

In the context of several Claude profiles, facing a choice between the calling profile and ~/.claude, we decided on the calling profile, to keep its rules, accepting that the launcher is installed in each profile — 2026-12-04

- **[DETAIL]** Other repositories: the fragment lists the repositories it covers. Other harnesses come with the common launcher (bead `coding-harness-a6ns.5`).
