---
title: "Spec — night-allow-list"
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

## Terms

**Matching checkout:** a Git worktree whose origin identifies one of the repositories listed in the fragment by host, owner and repository name; a receiving repository is added by one list entry and no code change; SSH and HTTPS spellings of that identity match.

## Acceptance criteria

1. When the night overlay is built, its shell and non-repository path allow rules equal the list recorded in `decisions.md` under “The installed list, read on 2026-12-04”, except that Git is restricted to `status`, `diff`, `log`, `add`, `commit`, `fetch`, `merge`, `push`, `worktree`, `rev-parse`, `show` and `branch` and ignored Write rules are omitted. `git config` and `git -c` are denied.
   *Refuted by:* a recorded rule is absent or another such rule is added.
2. When launched in a Git worktree whose origin matches a repository listed in the fragment by host, owner and repository name, including equivalent SSH and HTTPS spellings, the overlay contains no ignored Write rules and contains the recorded Edit rule scoped to that worktree's absolute root in Claude Code's absolute path form.
   *Refuted by:* the rule is absent, relative to the temporary overlay, or covers a different root.
3. When launched outside a Git worktree or in a worktree with a missing, unreadable or different origin, the overlay contains no repository-scoped allow rule.
   *Refuted by:* such a directory receives a repository-scoped rule.
4. While the fragment is stored in the repository, it contains no maintainer-specific home or checkout path.
   *Refuted by:* a literal such path occurs in the fragment.
5. When the overlay is built, every sourced deny and every sourced ask converted to a deny remains effective alongside the allow rules.
   *Refuted by:* a sourced deny or ask is lost, or an overlapping allow overrides it.
6. When a person invokes `/night` with a message in a running Claude Code session in a matching checkout, it dispatches a new terminal in the invoking working directory running the night launcher installed in the calling Claude Code profile (`$CLAUDE_CONFIG_DIR/night.py`) with that message as the first prompt of an interactive session.
   *Refuted by:* no window is dispatched, the directory or message differs, or the session is headless.
7. When `/night` is invoked outside a matching checkout, it explains the restriction and opens no terminal.
   *Refuted by:* it opens a window or fails to explain the restriction.
8. When `/night` is invoked without a message, it refuses and opens no terminal.
   *Refuted by:* a window opens or the invocation is accepted.
9. When a start message begins with a hyphen, it reaches the interactive session as prompt text rather than an option.
   *Refuted by:* the launcher or Claude Code interprets it as an option or refuses it as a profile flag.
10. While `/night` is installed, model invocation is disabled and invocation inside an unattended night session is refused.
    *Refuted by:* its front matter allows the model to invoke it, or an unattended session can invoke it.
11. When terminal dispatch fails, `/night` reports the failure to the invoking session.
    *Refuted by:* a failed dispatch is reported as successful or silently ignored.
12. Before copying anything, the installer checks that `scripts/night_session.py` and `scripts/terminal_dispatch.py` exist and names any missing script. When the kit is installed, the `/night` command and the night fragment are installed and differing existing files are backed up.
    *Refuted by:* either installed asset is missing or a differing prior asset is overwritten without backup.
13. When a terminal is opened for `/night`, it uses the same terminal dispatch as the existing Stage-2 session.
    *Refuted by:* a separate terminal-opening AppleScript is introduced or the shared dispatch is bypassed.
14. When the installed Claude Code is probed with the night overlay in one scratch clone with a listed origin, an Edit inside that clone succeeds. The probe also runs one command under each of `Bash(python3 scripts/*)`, `Bash(bash tools/*)` and `Bash(tools/pi/*)` and records the outcomes.
    *Refuted by:* the Edit is denied or does not change the intended file.
15. When the same live probe attempts an Edit outside the matching worktree and outside `~/.local/state/coding-harness/`, it is denied.
    *Refuted by:* the Edit succeeds.
16. When the same live probe attempts to Edit `.omnigent/config.yaml` inside the matching worktree, the sourced deny overrides the overlapping allow and denies it.
    *Refuted by:* the operation succeeds.
17. When the same live probe attempts `wc` under a probe-only `Bash(wc *)` ask in that clone’s local settings, the converted deny overrides the overlapping allow and denies it.
    *Refuted by:* the operation succeeds or waits for approval.

18. When `/night` starts a session from a profile in which the command is installed, the new session retains the caller’s `CLAUDE_CONFIG_DIR` so the launcher reads that profile’s settings.
    *Refuted by:* the variable is lost or changed and the new session uses another profile.

19. A worktree path containing a parenthesis or an asterisk, or the filesystem root, is refused before a permission rule is emitted.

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
- Special run: with the maintainer’s consent, run the live probe in criteria 14–17 on their machine; record the Claude Code version, date, worktree, operations and outcomes in the pull request. Any unexpected outcome fails this definition of done.

## Open decisions

- [DETAIL] Use a six-hour implementation and repair appetite: it bounds the work while allowing for the launcher, installer, shared dispatch and permission probe.
- [DETAIL] Treat dispatch acceptance as opening the window, not proof that the child started: terminal dispatch cannot observe the child's later outcome.

- [DETAIL] Restrict repository permissions and `/night` to the listed repositories; preserve an interactive first prompt, require a message, and disable model invocation, as recorded in `decisions.md` after the first spec review.
- [DETAIL] Move the existing AppleScript dispatch unchanged to one shared module; this keeps the Stage-2 session checks while giving both launch paths one dispatch.
- [DETAIL] Use origin identity for both checkout checks and preserve the caller’s profile; this prevents a launcher with withheld worktree permissions or the wrong profile’s denies.
- [DETAIL] Probe an outside path excluding the permitted state directory and overlapping deny and ask rules; these operations can expose precedence failures.
