---
title: "Spec — night-allow-list"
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
produced_by: {kind: llm-session, name: codex, version: "2026-12-04", model: "gpt-6.1-terra"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, night-profile]
class: bounded
appetite: 6
adr_files: []
---

# Spec — night-allow-list

The installed night profile carries the recorded permissions and can be started from a running Claude Code session (bead `coding-harness-oswk`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- The repository fragment contains no allow rules, so installation replaces the separately maintained list with an allow-free fragment (`research.md`, 2026-12-04).
- A single-slash repository rule did not match the temporary overlay's absolute worktree path; unattended edits were denied (run 2026-11-16-a, measured 2026-11-16T22:55Z, `research.md`).
- No `/night` command starts the launcher from a running session (`research.md`, 2026-12-04).

## Acceptance criteria

1. When the night overlay is built, its allow rules contain exactly the shell and non-repository path rules recorded in `decisions.md` under “The installed list, read on 2026-12-04”.
   *Refuted by:* a recorded rule is absent or another shell or non-repository path rule is added.
2. When launched inside a Git worktree, the overlay contains the recorded Edit and Write rules scoped to that worktree's absolute root in Claude Code's absolute path form.
   *Refuted by:* either rule is absent, relative to the temporary overlay, or covers a different root.
3. When launched outside a Git worktree, the overlay contains no repository-scoped allow rule.
   *Refuted by:* the current non-Git directory or another path receives a repository-scoped rule.
4. While the fragment is stored in the repository, it contains no maintainer-specific home or checkout path.
   *Refuted by:* a literal such path occurs in the fragment.
5. When the overlay is built, every sourced deny and every sourced ask converted to a deny remains effective alongside the allow rules.
   *Refuted by:* a sourced deny or ask is lost, or an overlapping allow overrides it.
6. When `/night` is invoked in a running Claude Code session, it opens a new terminal in the invoking working directory running the installed night launcher with the supplied start message.
   *Refuted by:* no window is dispatched, the launcher receives a different message, or the working directory differs.
7. When a terminal dispatch fails, `/night` reports the failure to the invoking session.
   *Refuted by:* a failed dispatch is reported as successful or silently ignored.
8. When the kit is installed, the `/night` command and the night fragment are installed and differing existing files are backed up.
   *Refuted by:* either installed asset is missing or a differing prior asset is overwritten without backup.
9. When a terminal is opened for `/night`, it uses the existing shared terminal dispatch rather than a second AppleScript implementation.
   *Refuted by:* a separate terminal-opening AppleScript is introduced or the existing dispatch is bypassed.

## Non-goals

- Additional permissions beyond the list recorded on 2026-12-04, including new compound-shell permissions.
- Changing the Antigravity profile, other harness launchers, merge policy, or sourced permission layers.
- Automatically installing the kit in the maintainer's home or proving that a dispatched terminal completed its session.

## Protected areas

- Sourced user and project settings remain unchanged; the overlay is temporary.
- Existing Stage-2 session checks and its foreign-model launch boundary remain in force.

## Definition of Done

- `make verify` green; the pull request names the targeted tests and their commit.
- Documentation updated in `tools/claude-code/README.md` and `docs/WORKFLOW.md`; no ADR changes.
- Protected areas and non-goals checked against the pull request's file list.
- The pull request closes `coding-harness-oswk` and its last commit carries `Closes-Bead: coding-harness-oswk`.
- Special runs: a local Claude Code permission probe of the installed version, with version, date, worktree and results recorded in the pull request; do not claim a live match from mocked tests alone.

## Open decisions

- [DETAIL] Use a six-hour implementation and repair appetite: it bounds the work while allowing for the launcher, installer, shared dispatch and permission probe.
- [DETAIL] Treat dispatch acceptance as opening the window, not proof that the child started: terminal dispatch cannot observe the child's later outcome.
