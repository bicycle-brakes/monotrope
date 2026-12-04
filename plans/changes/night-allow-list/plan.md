---
title: "Plan — night-allow-list"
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

1. Change `tools/claude-code/night-settings.json` to carry exactly the rules recorded in `decisions.md`, using a placeholder for the worktree root; change `tools/claude-code/night.py` to resolve that placeholder only for a successful Git root lookup, using the absolute `//` permission spelling, and omit those rules outside Git. Preserve source denies and asks-as-denies and fail closed on malformed fragment rules.
2. Change `scripts/stage2_session.py` to expose its existing fixed AppleScript and dispatch as a reusable terminal-opening operation; preserve all checks and the audit of the existing Stage-2 session. Change `scripts/stage2.py` to expose a night launch route that calls that operation with safely quoted current directory, installed launcher and message; do not route Claude through the foreign-model session's model selection. Report dispatch errors.
3. Create `tools/claude-code/commands/night.md` as the `/night` command, passing the supplied start message to the checked route. Change `tools/claude-code/install.sh` to install and back up that command alongside the existing fragment; change `tools/claude-code/README.md` and `docs/WORKFLOW.md` to describe the actual permissions, command and dispatch limits.
4. Change `tests/test_night_profile.py` for the recorded allow set, worktree and non-Git roots, overlapping denies, installation and the command. Change `tests/test_stage2_session.py` to test the shared dispatch, quoting, failure and unchanged session checks. Use temporary homes, Git worktrees and stand-in executables; never write the actual home in tests.
5. Run `python3 -m pytest tests/test_night_profile.py tests/test_stage2_session.py` and `make verify` (the latter through `python3 scripts/jobs.py start -- make verify`). With the installed Claude Code version, probe the same repository Edit/Write scope and representative recorded shell rules, including a conflicting deny, from a temporary worktree and overlay; record version, date, commands and results in the pull request. Stop and report if the live behavior does not match; do not add permission to make it pass.

No named implementation path is held. If a held path becomes necessary, the orchestrator edits it after the accepted implementation attempt; the attempt does not edit it.

## Criterion ledger

- 1: not yet written tests/test_night_profile.py::test_overlay_carries_recorded_allow_set — a recorded rule is missing or an extra rule appears.
- 2: not yet written tests/test_night_profile.py::test_worktree_rules_use_absolute_root — a worktree rule targets the overlay or another root.
- 3: not yet written tests/test_night_profile.py::test_non_git_directory_has_no_repository_allow — a non-Git directory gets a repository rule.
- 4: not yet written tests/test_night_profile.py::test_fragment_has_no_personal_checkout_path — a personal home or checkout path is embedded.
- 5: not yet written tests/test_night_profile.py::test_sourced_denies_override_allows — an ask or deny is lost or an overlapping allow wins.
- 6: not yet written tests/test_stage2_session.py::test_night_dispatch_preserves_directory_and_message — the launcher receives the wrong directory or message.
- 7: not yet written tests/test_stage2_session.py::test_night_dispatch_failure_is_reported — a failed dispatch reports success.
- 8: not yet written tests/test_night_profile.py::test_install_backs_up_night_command_and_fragment — an asset is missing or overwritten without backup.
- 9: not yet written tests/test_stage2_session.py::test_night_uses_shared_terminal_dispatch — night uses another dispatch or AppleScript.

## Do not touch

Do not change the user's source settings, Antigravity profile, merge policy, foreign-model session checks, or any permissions absent from the recorded list.

## Time used

2026-12-04 05:03:51–05:07:12 UTC, 202 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
