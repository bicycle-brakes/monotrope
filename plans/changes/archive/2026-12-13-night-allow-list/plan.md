---
title: "Plan — night-allow-list"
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
tags: [plan, night-profile]
---

# Plan — night-allow-list

```text
For you:     The night profile carries the recorded permissions and /night starts it in a new terminal.
Done when:   Permission, launcher and installer tests pass, and a live permission probe confirms the installed Claude Code behavior.
Appetite:    6 hours for implementation and repairs; stop at the limit.
Not now:     New permissions, other harnesses, merge-policy changes or automatic installation.
Pre-mortem:  suppose it failed: most likely because Claude Code matches permission paths differently from the recorded behavior.
Starts unless you say stop.
```

## Steps

1. Change `tools/claude-code/night-settings.json` to carry the recorded rules below, a worktree placeholder and this repository's origin; change `tools/claude-code/night.py` to expand the placeholder to the absolute `//` root only when Git identifies that origin, omit the repository rules otherwise, preserve source denies and asks-as-denies, and reject malformed rules. Handle `--` so a prompt beginning with a profile flag remains text without weakening option checks before the separator.
2. Create `scripts/terminal_dispatch.py` by moving the fixed AppleScript and dispatch unchanged from `scripts/stage2_session.py`; change the latter to use it without bypassing its checks or audit. Change `scripts/ci_gates.py` if its helper inventory requires the new module. Create `scripts/night_session.py` as the `/night` entry point: validate the repository origin by host, owner and name (SSH and HTTPS equivalent) and nonempty message, pass the caller’s `CLAUDE_CONFIG_DIR` to the new terminal, safely quote the working directory, launcher installed in the caller’s profile and `--`-separated message, call the shared dispatch and report failure. The child remains interactive. No foreign-model launch goes through this entry point.
3. Create `tools/claude-code/commands/night.md`: define `/night` with model invocation disabled and call the checked entry point with the supplied message. Change `tools/claude-code/install.sh` to install and back up the command; change `tools/claude-code/README.md` and `docs/WORKFLOW.md` to document the scoped permissions and launch limits. The orchestrator applies any held-path edits after the accepted implementation attempt.
4. Change `tests/test_night_profile.py` and `tests/test_stage2_session.py` for the ledger below, using temporary homes and profiles, Git repositories with matching SSH and HTTPS origins and nonmatching origins, and stand-ins. Exercise missing and unreadable origin, paths and messages with shell metacharacters, leading profile flags, installation backups and dispatch failures. Preserve the existing Stage-2 tests.
5. Run `python3 -m pytest tests/test_night_profile.py tests/test_stage2_session.py`, then `python3 scripts/jobs.py start -- make verify` and inspect the detached job result. With the maintainer's consent, probe the installed Claude Code as specified in criteria 14–17 in disposable files: an inside Edit must succeed; an Edit outside both the worktree and `~/.local/state/coding-harness/` must be denied; an Edit of `.omnigent/config.yaml` inside the worktree must be denied by the sourced deny; and `wc` must be denied by a probe-only `Bash(wc *)` ask in a scratch clone’s local settings despite the overlapping allow. The same probe also starts the installed launcher once with a first prompt that begins with a profile flag (`night.py -- --settings other.json`) and records that Claude Code takes it as prompt text, not as an option, for criterion 9. Record version, date, worktree, operations and results in the pull request; stop on a mismatch without adding permissions.

The recorded allow set is `Bash(python3 scripts/*)`, `Bash(.venv/bin/python *)`, `Bash(tools/bd *)`, `Bash(tools/pi/*)`, `Bash(bash tools/*)`, `Bash(make *)`, Git subcommands `status`, `diff`, `log`, `add`, `commit`, `fetch`, `merge`, `push`, `worktree`, `rev-parse`, `show` and `branch`, `Bash(gh pr create *)`, `Bash(gh pr view *)`, `Bash(gh pr list *)`, `Bash(gh pr checks *)`, `Bash(gh run view *)`, `Bash(gh run list *)`, `Bash(caffeinate *)`, `Bash(sleep *)`, `Bash(mkdir *)`, `Bash(ls *)`, `Bash(ps *)`, `Bash(date *)`, `Bash(date)`, `Bash(cat *)`, `Bash(grep *)`, `Bash(/usr/bin/grep *)`, `Bash(head *)`, `Bash(tail *)`, `Bash(wc *)`, `Bash(set -o pipefail*)`; Read and Edit on `~/.local/state/coding-harness/**`; Read on `~/.claude/**`; and Edit on the matching worktree.

The live probe also runs one command under each of `Bash(python3 scripts/*)`, `Bash(bash tools/*)` and `Bash(tools/pi/*)` and records the outcomes. Git config and `git -c` are denied; missing Git subcommands are not allowed.

## Criterion ledger

- 1: tests/test_night_profile.py::test_overlay_carries_recorded_allow_set — a recorded rule is missing or an extra rule appears.
- 2: tests/test_night_profile.py::test_matching_origin_worktree_rules_use_absolute_root — a matching worktree gets the wrong scope.
- 3: tests/test_night_profile.py::test_other_origins_and_non_git_have_no_repository_allow — a nonmatching or unidentified root gets a rule.
- 4: tests/test_night_profile.py::test_fragment_has_no_personal_checkout_path — a personal path is embedded.
- 5: tests/test_night_profile.py::test_sourced_denies_and_asks_are_preserved — a deny or ask is lost.
- 6: tests/test_stage2_session.py::test_night_dispatch_preserves_directory_and_interactive_prompt — the invocation changes the directory or prompt or uses headless mode.
- 7: tests/test_stage2_session.py::test_night_refuses_outside_repository — a window opens or no explanation is returned.
- 8: tests/test_stage2_session.py::test_night_refuses_empty_message — an empty message dispatches.
- 9: tests/test_night_profile.py::test_leading_flag_message_is_prompt_text — a leading flag is interpreted as an option; the live probe of step 5 sends one such prompt to the installed Claude Code.
- 10: tests/test_night_profile.py::test_night_command_disables_model_invocation — the command permits model invocation.
- 11: tests/test_stage2_session.py::test_night_dispatch_failure_is_reported — a failed dispatch reports success.
- 12: tests/test_night_profile.py::test_install_backs_up_night_command_and_fragment — an asset is missing or overwritten without backup.
- 13: tests/test_stage2_session.py::test_night_uses_shared_terminal_dispatch — night bypasses the shared dispatch.
- 14: not a test — the live probe performs an Edit inside the matching worktree and requires success; it also records one command under each of the three shell prefix rules.
- 15: not a test — the live probe performs an Edit outside the matching worktree and the permitted state directory and requires denial.
- 16: not a test — the live probe attempts an Edit of `.omnigent/config.yaml` inside the worktree and requires denial despite the overlapping allow.
- 17: not a test — the live probe attempts `wc` with a probe-only `Bash(wc *)` ask in a scratch clone’s local settings and requires denial without waiting despite the overlapping allow.
- 19: tests/test_night_profile.py::test_unsafe_worktree_path_is_refused — unsafe roots are refused.
- 18: tests/test_stage2_session.py::test_night_preserves_caller_profile — the dispatched session loses or changes `CLAUDE_CONFIG_DIR`.

## Do not touch

Do not change the user's source settings, Antigravity profile, merge policy, foreign-model session checks, or any permissions absent from the recorded list. The maintainer merges the pull request.

## Runner route — 2026-12-05

Stage-1 route: repair · model claude-sonnet-5-5 · reason: two Codex post-run checks failed.

## Time used

2026-12-04 05:03:51–05:07:12 UTC, 202 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 05:11:17–05:15:04 UTC, 228 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-04 05:20:04–05:21:55 UTC, 110 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-05 02:14:04–02:35:09 UTC, 1265 s — implement · attempt 1 · route flash · model glm-5.3-flash · rejected · measured by the runner
2026-12-05 03:27:46–03:29:26 UTC, 99 s — repair · attempt 1 · route codex · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 03:29:46–03:30:47 UTC, 61 s — repair · attempt 2 · route codex-repair · model gpt-6.1-terra · rejected · measured by the runner
2026-12-05 03:31:07–03:52:12 UTC, 1265 s — repair · attempt 3 · route stage-1 · model claude-sonnet-5-5 · rejected · measured by the runner
2026-12-08 12:32:07–13:07:01 UTC, 2094 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `tools/claude-code/README.md` is an input kind the targeted selector does not cover · measured by the runner
2026-12-08 14:40:49–15:03:42 UTC, 1372 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `tools/claude-code/install.sh` is an input kind the targeted selector does not cover · measured by the runner
2026-12-08 15:41:57–16:08:44 UTC, 1608 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `tools/claude-code/install.sh` is an input kind the targeted selector does not cover · measured by the runner
2026-12-08 18:21:26–19:15:01 UTC, 3215 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · full `make verify` ran (result: green) because the targeted coverage was not safe: `tools/claude-code/install.sh` is an input kind the targeted selector does not cover · measured by the runner
2026-12-08 20:22:22–20:33:17 UTC, 655 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agent_policy.py`, `tests/test_night_profile.py`, `tests/test_stage2_session.py`; extra ruff targets `tools/claude-code/night.py`; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 02:05:24–02:35:22 UTC, 1798 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_night_profile.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_session.py`, `tests/test_tracker_trust.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
2026-12-09 09:02:50–09:34:10 UTC, 1881 s — repair · attempt 1 · route codex · model gpt-6.1-terra · accepted · targeted verification, not the full `make verify`; result: green; test files `tests/test_agent_policy.py`, `tests/test_night_profile.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_session.py`; extra ruff targets `tools/claude-code/night.py`; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6 · measured by the runner
