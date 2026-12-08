---
title: "Plan — night-launcher"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.5
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, night-launcher]
---

# Plan — night-launcher

```text
For you:     One command starts night sessions of admitted hosts under one rule list, one night profile and a recorded proof per host, and a watchdog restarts an ended or stalled session through the same launcher.
Done when:   The launcher, its adapters, Pi's guard and the watchdog pass their tests, the kit probe carries them, and the Claude Code and Antigravity host checks are recorded through the new launcher.
Appetite:    12 hours for phase 4 including repairs; a stop, not an estimate.
Not now:     The OpenCode program, a wake of its own, a dashboard, Claude Code's sandbox, night use of Codex, Pi or OpenCode, personal shell changes.
Pre-mortem:  suppose it failed: most likely because a host's guard does not see the calls its admission assumes.
Starts unless you say stop.
```

How `spec.md` is met, from `spec.md` and `design.md`. Phase 4 reads these two files and nothing else. The work stands in four slices, each of which leaves the tree green and usable on its own; the change ends in one pull request, and its last commit closes the bead.

## Before phase 4 — the orchestrator

- This comes before anything else. Remove the two stale drafts of the record on this branch: `docs/adr/0027-one-night-launcher.md` (tracked, so `git rm` and a commit of the removal) and `docs/adr/0028-one-night-launcher.md` (untracked, so delete it). While they exist, the runner's draft check counts more than one new record file, refuses every draft attempt and runs no gate. Only `docs/adr/0029-one-night-launcher.md` stays.
- Sync the branch with `origin/main`; the kit change and the model registry merge first. Where the synced tree already holds what a step below writes — a manifest role for `monotrope/config/`, the central path lookup, a provenance entry — the synced tree wins and that part of the step is dropped.
- Take the reads that `design.md` lists under "Reads left for phase 4" before the slice that needs them, from the documentation of the installed version.

## Verification

```sh
python3 scripts/jobs.py start -- make verify
python3 scripts/kit/probe.py
```

The first is the full verification, detached as every `make verify` is; the second is the kit's empty-repository probe. Both run at the end of every slice and once more before phase 6.

## Slice 1 — one registry, one marker, edits a night session cannot make

- `scripts/night_hosts/__init__.py` — new; the registry: one row per host with program, ask capability, payload parser, guard registration, forbidden switches, permitted switches, sandbox, night form and adapter module.
- `scripts/night_hosts/claude_code.py`, `scripts/night_hosts/antigravity.py`, `scripts/night_hosts/codex.py`, `scripts/night_hosts/pi.py`, `scripts/night_hosts/opencode.py` — new; the adapters. This slice writes their host facts; slice 2 adds their start forms.
- `scripts/agent_policy.py` — takes the registrations from the registry; holds the protected inputs; answers for any host whether a path may be written when unattended (inside a writable place, not a protected input), as `decide --write PATH`.
- `scripts/agent_policy_hooks.py` — takes the ask table, the parsers and the registrations from the registry; `is_unattended` accepts only `1`; the registrations cover the file tools of a host; a payload whose path cannot be read is denied when unattended.
- `scripts/stage2.py` — the environment of a headless model call holds `HARNESS_UNATTENDED=1`; the child of the session verb does not.
- `scripts/merge_guard.py` — the docstring names the one value of the marker.
- `tests/test_agent_policy.py` — the `true` case of `test_unattended_asks_are_denied` turns around; the two `…_night_child_environment` functions keep their names and measure the child the launcher starts; new cases for file tools, for the value `1` alone and for the bounding inputs, attended and unattended.
- `tests/test_stage2.py`, `tests/test_stage2_session.py` — one new function each: the marker on a headless call, none on the child of the session verb; every existing function keeps its name.
- `tests/test_night_hosts.py` — new; the registry test.
- `tests/test_hook_behaviour.py`, `tests/test_hooks_registered.py` — fixtures that pin the old matchers follow the new ones; every function keeps its name.
- Orchestrator, after the accepted attempt: `python3 scripts/agent_policy.py write` re-renders the held `.claude/settings.json` and `.agents/hooks.json`.

## Slice 2 — the launcher, the admission and the profile

- `scripts/night.py` — new; the launcher: three options, the order of a start of `design.md`, argument lists without a shell, settings files opened as regular files, the marker set by the launcher, signal forwarding, the removal of the overlay, the exit codes, the re-execution of the main checkout's copy, `record-check`.
- `scripts/night_hosts/*.py` — the start forms: `installed_version`, `render`, `night_argv`, `prepare`. Codex and Pi non-interactive; Claude Code and Antigravity interactive with every ask a deny; OpenCode delegates to Pi; Pi takes a private copy of its guard.
- `scripts/night_admission.py` — new; reads and validates the admission file and the check records, compares the installed version, resolves the proof.
- `scripts/night_profile.py` — new; reads and validates the night profile against the floor and the entry's level, and looks the configuration directory up.
- `monotrope/config/night-profile.json` — new; the three writable places, the network on, the host options.
- `tools/claude-code/night.py`, `tools/antigravity/night.py` — thin files that pass the call on; the thin Claude Code file finds the repository launcher through the current Git root.
- `tools/claude-code/install.sh` — ships the thin file and no fragment.
- `tools/claude-code/night-settings.json` — deleted.
- `tests/test_night_launcher.py`, `tests/test_night_admission.py`, `tests/test_this_repository_night_admission.py`, `tests/test_night_docs.py` — new; the tests of the ledger.
- `tests/test_night_profile.py` — the five functions another plan's ledger names stay, with bodies that measure the launcher; the tests of the removed fragment go with it; three functions are added.
- The tests of the launcher run a copy of its modules in a temporary repository with a fake host program, an admission and a check record of their own. No test enables a host in this repository, and the launcher has no switch that opens a start without an admission.
- `scripts/kit/manifest.yaml`, `scripts/kit/probe.py`, `tests/test_kit.py` — the launcher, the adapter package, the admission and profile modules, the night profile and their tests travel as `mechanismus`; the admission file and the check records stay `bestand`. Their tests build their own files and are green in the probe, so `REIST_NICHT` does not grow and the cap stays.
- `docs/WORKFLOW.md` — the marker sentence; the host table with one row per registered host and the columns of criterion 19; the night profile paragraph with the start command, the admission and the exit codes; the host check as a procedure (provisional entry, the cases, `record-check`).
- `docs/orchestration.md` — the start command replaces the two launcher paths.
- `tools/claude-code/README.md` — the rows of the thin launcher and of the removed fragment; the usage line.
- `scripts/agent_policy_hooks.py` — the docstring names every registration the registry holds.
- `docs/adr/0029-one-night-launcher.md` — the drafted record, already in the tree; the merge of the pull request decides it.
- Orchestrator, after the accepted attempt: `provenance.yaml` gets the admission file and the check records as `human-decided` and the night profile with the class of the code; then, in an attended session, the Claude Code and Antigravity host checks through the launcher — a provisional entry without a commit, the check session, `python3 scripts/night.py record-check <host> --observed <file>` — and with them `monotrope/config/night-admission.json` and `monotrope/config/night-checks/claude-code.json` and `antigravity.json`; then the two cells of the host table that say "recorded". The checks are taken in a checkout of this branch whose working directory is the repository's root, because a launcher started from a worktree re-executes the main checkout's copy. If the Antigravity check shows that its sandbox cannot stay on, no entry is written and the question goes to the maintainer before Antigravity is enabled.

## Slice 3 — Pi's guard and the drift gate

- `scripts/night_hosts/pi_guard.py` — new; a module of the Pi adapter: renders the data block of the extension from the rule list.
- `scripts/stage2_session_policy.mjs` — its own lists are replaced by the rendered block; it reads the marker; every `bash` command goes through the shared check; its file tools read the writable places and the protected inputs. An attended session asks as before.
- `scripts/agent_policy.py` — Pi's ask patterns as one group of the list, evaluated only for Pi; the render of the block; the drift check of the block and of a rendered Codex hook file.
- `scripts/night_hosts/codex.py` — the registration, once its event name and payload form are read.
- `tests/test_pi_guard.py` — new.
- `tests/test_stage2_session_policy.py`, `tests/test_stage2_session.py` — follow the data block; every function keeps its name.
- `scripts/stage2_session.py` — not changed: the attended form of each transport stays the one it is.
- Orchestrator, after the accepted attempt: `.codex/hooks.json` re-rendered when the registry holds a Codex registration; the title and the reason of the gate `agent-policy-drift` in `decisions/gates.yaml` name every rendered configuration, and the row of `docs/governance/gate-catalog.md` is regenerated.

## Slice 4 — the watchdog

- `scripts/night_watchdog.py` — new; a module of its own: `arm`, `check`, `finish`, `install-scheduler`, `remove-scheduler`; a supervision needs its stated end, and `arm` refuses with the marker set; the rules of `design.md` for one check; every record it reads is validated JSON.
- `tests/test_night_watchdog.py` — new; it runs against a fake job launcher and a fake launcher and writes nothing outside its temporary directory.
- `tests/test_night_docs.py` — the sentence about the two-hour sidecar.
- `scripts/kit/manifest.yaml`, `tests/test_kit.py` — the watchdog travels.
- `docs/WORKFLOW.md` — Night runs rule 5: the repository's watchdog replaces the personal sidecar, the sidecar is switched off first, `arm`, `install-scheduler` run by the maintainer; the paragraph "Detached runner jobs (ADR 0026)" names the watchdog as the one scheduler-started restart (ADR 0029).
- The last commit of this slice carries `Closes-Bead: coding-harness-a6ns.5`. The pull request is a decision pull request, because `docs/adr/` is human-decided: title `decide(night-launcher): …`, label `decision`, body from the decision template.

## What every slice keeps

- Every test function another plan's ledger names stays defined under its name: the sixteen in `tests/test_agent_policy.py`, the five in `tests/test_night_profile.py`, and those in `tests/test_stage2_session.py`, `tests/test_jobs.py` and `tests/test_kit.py`.
- Every `subprocess` call of the new modules passes a timeout except the launcher's wait on its child; where a test that scans for timeouts names its exceptions, that list grows, the scan does not shrink.
- No model identifier and no absolute home path is written into a module; the home and state directories are looked up through the environment.

## Held paths — the orchestrator, after the accepted attempt

The attempt edits none of these: `provenance.yaml`, `decisions/gates.yaml`, `.claude/settings.json`, `.agents/hooks.json`, `.codex/hooks.json`, `.pi/`, `.mcp.json`, `CLAUDE.md`, `AGENTS.md`, `README.md`, `prompts/`, `templates/`, `.github/`, `.beads/`, `docs/journal/` and `docs/adr/` beyond the one drafted record. Their edits are the bootstrap steps named in the slices above. The sentence for `AGENTS.md` and `templates/agents-working-pace.md` — night sessions start through the launcher, an ended or stalled session is restarted only by the watchdog — is proposed in the pull request, not written.

## What is not touched

- `scripts/stage2_session.py` and the dispatch of the session verb: the attended form of each transport stays.
- The wake paragraph's three means, `scripts/lanes.py` and the lane admission: the watchdog adds a restart behind them and changes none of them.
- `.codex/config.toml`, `decisions/gates.yaml` beyond the title and the reason of the one gate, and the texts of ADR 0012 and ADR 0026: ADR 0029 amends them, it does not edit them.
- The customer instance, the maintainer's home and shell configuration, and the personal Antigravity sidecar: read, never written; the sidecar's removal is the maintainer's act.
- No Stage-1 route is recorded in `research.md`, so no Explore fallback is carried forward.

## Criterion ledger

- 1: not yet written tests/test_night_launcher.py::test_the_launcher_starts_a_host_through_its_adapter — red when a child's arguments come from the launcher instead of the adapter
- 2: not yet written tests/test_night_launcher.py::test_the_earlier_launchers_only_pass_the_call_on — red when either thin file builds arguments, an overlay or a child environment itself
- 3: not yet written tests/test_night_launcher.py::test_opencode_starts_the_pinned_pi_and_never_the_opencode_program — red when the started program is not the pinned Pi, or OpenCode has no entry of its own
- 4: not yet written tests/test_night_launcher.py::test_codex_and_pi_start_non_interactively — red when the Codex or Pi night form is interactive or runs without its guard
- 5: tests/test_agent_policy.py::test_claude_night_child_environment — red when the started child's environment lacks `HARNESS_UNATTENDED=1`
- 5: tests/test_agent_policy.py::test_antigravity_night_child_environment — red when the started child's environment lacks `HARNESS_UNATTENDED=1`
- 5: not yet written tests/test_stage2.py::test_headless_runner_calls_carry_the_marker — red when a headless model call of the runner starts without the marker
- 6: tests/test_agent_policy.py::test_unattended_asks_are_denied — red when an ask stays an ask with the value `1`
- 7: tests/test_agent_policy.py::test_attended_environment — red when an absent marker turns an ask into a deny
- 7: not yet written tests/test_agent_policy.py::test_only_the_value_one_is_unattended — red when `true`, `yes` or `2` turns an ask into a deny
- 8: tests/test_agent_policy.py::test_unrepresentable_ask_denies — red when a host without a way to render an ask lets it run
- 8: not yet written tests/test_agent_policy.py::test_a_rule_a_host_cannot_render_is_enforced_by_its_guard — red when the writable places are not enforced for a host whose native configuration cannot express them
- 9: not yet written tests/test_night_launcher.py::test_an_unknown_host_or_switch_is_refused_before_any_child — red when a child starts, or the exit code is not 2
- 9: not yet written tests/test_night_launcher.py::test_an_unknown_host_option_is_refused_before_any_child — red when a host option from the profile reaches the host although the registry forbids it
- 10: not yet written tests/test_night_launcher.py::test_codex_starts_with_workspace_write_network_and_two_roots — red when the Codex argument list lacks the sandbox mode, the network or one of the two roots, or the registry holds no guard for Codex
- 11: not yet written tests/test_night_admission.py::test_no_start_goes_through_without_a_recorded_proof — red when a host is enabled with no record holding a denied forbidden command
- 12: tests/test_night_profile.py::test_a_failing_child_is_forwarded_and_the_overlay_is_cleaned — red when the overlay remains after a failed launch
- 12: not yet written tests/test_night_launcher.py::test_the_overlay_is_removed_on_every_end_of_a_start — red when the overlay remains after a normal end, a failed launch or a signal
- 13: not yet written tests/test_night_launcher.py::test_a_child_signal_becomes_128_plus_the_signal — red when a child killed by SIGTERM gives any code other than 143
- 13: tests/test_night_profile.py::test_a_failing_child_is_forwarded_and_the_overlay_is_cleaned — red when the launcher returns another code than the child's own
- 14: tests/test_night_profile.py::test_launcher_forces_noninteractive_permissions — red when the Claude Code or Antigravity night form has a print mode or lacks the setting that makes every ask a deny
- 15: not yet written tests/test_night_docs.py::test_the_wake_paragraph_still_names_its_three_means — red when the documentation drops one of the three means, or the launcher gains a scheduling switch
- 16: tests/test_agent_policy.py::test_generated_configuration_drift_fails — red when a hand edit in a rendered Claude Code or Antigravity file passes the check
- 16: not yet written tests/test_agent_policy.py::test_pi_guard_and_codex_hooks_are_measured_by_the_drift_gate — red when a hand edit in Pi's data block or in a rendered Codex hook file passes the check
- 17: not yet written tests/test_night_hosts.py::test_one_registry_holds_every_part_of_a_host — red when the host list, the ask table, the parsers or the registrations differ from the registry, or an entry lacks the parser or registration its guard needs
- 18: not yet written tests/test_kit.py::test_night_launcher_travels_with_its_modules_and_refuses_without_admission — red when the probe lacks one of the six, or a start succeeds without an admission file
- 19: not yet written tests/test_night_docs.py::test_every_registered_host_has_its_row_with_every_column — red when a registered host has no row or an empty column
- 20: not yet written tests/test_night_docs.py::test_the_night_command_is_the_launcher — red when the documentation asks for `agy-night` or for `night.py -p`
- 21: not yet written tests/test_night_launcher.py::test_inputs_are_taken_as_untrusted — red when an argument reaches a shell, a declaration names another executable, a symbolic link is read as a settings file, or a variable outside the allow-list changes the start
- 22: not yet written tests/test_night_admission.py::test_a_missing_or_malformed_admission_file_refuses_with_exit_2 — red when a child starts, or the exit code is not 2
- 22: not yet written tests/test_night_admission.py::test_a_host_the_admission_does_not_enable_is_refused — red when a disabled host starts a child
- 23: not yet written tests/test_night_admission.py::test_an_installed_version_the_entry_does_not_name_is_refused — red when a start goes through on another installed version
- 24: not yet written tests/test_this_repository_night_admission.py::test_the_shipped_admission_enables_only_checked_hosts — red when the repository's admission file enables a host other than Claude Code or Antigravity
- 24: not a test — the phase-6 review reads the shipped admission file: Claude Code and Antigravity enabled, each on a record of this repository; the attempt writes no admission file and the orchestrator writes it after the two checks
- 25: not yet written tests/test_night_admission.py::test_an_enabled_entry_states_its_four_fields — red when an enabled entry without level, version, date or proof starts a child
- 26: not yet written tests/test_night_profile.py::test_only_the_three_places_are_writable_at_night — red when, unattended, a write through a file tool or a shell command naming a path into the main checkout or the home directory is allowed, or one into a lane worktree, the shared git directory or the run state directory is denied
- 27: not yet written tests/test_night_profile.py::test_a_profile_that_undercuts_the_floor_is_refused — red when a profile with an added writable place, a lower level or a forbidden host option starts a child
- 28: not yet written tests/test_night_admission.py::test_a_guard_only_entry_for_a_sandbox_host_names_its_open_test — red when such an entry is accepted without a named open test
- 29: not yet written tests/test_pi_guard.py::test_every_rule_of_pi_guard_comes_from_the_rule_list — red when the extension matches a pattern outside its rendered block, or a command the shared check denies runs
- 30: not yet written tests/test_agent_policy.py::test_unattended_edits_of_the_bounding_inputs_are_denied — red when, with the marker set, a file tool or a shell call writing one of the paths is allowed on any host, or a call of the launcher is denied as an edit
- 31: not yet written tests/test_night_watchdog.py::test_an_ended_or_stalled_session_is_restarted_through_the_launcher — red when a restart is anything but the launcher with the recorded host, model, prompt and directory
- 32: not yet written tests/test_night_watchdog.py::test_a_refused_restart_ends_the_retrying — red when a start follows a restart the launcher refused with exit 2
- 33: not yet written tests/test_night_launcher.py::test_signals_are_forwarded_and_the_exit_code_follows — red when the child does not receive SIGTERM, or the launcher exits before the child has ended or with another code than 143
- 34: tests/test_night_profile.py::test_inherited_asks_become_denies — red when an ask of the user's settings is not a deny in the overlay
- 34: not yet written tests/test_night_profile.py::test_the_overlay_is_rendered_from_the_rule_list — red when a rule of the overlay is not in the rule list, or one of the old settings files is read
- 35: not yet written tests/test_night_launcher.py::test_the_network_is_on_in_every_night_start — red when a night form switches the network off
- 36: not yet written tests/test_night_admission.py::test_an_enabled_entry_needs_a_complete_record_of_the_same_version — red when an enabled entry points at no record, at another host's or version's record, or at one lacking a required case
- 36: not yet written tests/test_this_repository_night_admission.py::test_the_shipped_admission_enables_only_checked_hosts — red when an enabled host of this repository has no complete record
- 37: not yet written tests/test_night_docs.py::test_host_table_and_admission_agree — red when a row says recorded and the admission disables the host, or the other way round
- 38: not yet written tests/test_night_docs.py::test_waiting_dialogs_are_listed_for_the_interactive_hosts — red when the Claude Code or Antigravity row lacks a waiting dialog
- 39: not yet written tests/test_stage2_session.py::test_an_attended_session_verb_child_carries_no_marker — red when the child of the session verb holds the marker
- 40: not yet written tests/test_night_watchdog.py::test_a_stalled_session_is_ended_only_as_a_job — red when a stalled session is restarted while alive, or ended by any means but the job launcher's stop
- 41: not yet written tests/test_night_watchdog.py::test_nothing_starts_after_the_stated_end_or_finish — red when a start follows the stated end or `finish`
- 42: not yet written tests/test_night_watchdog.py::test_one_run_has_one_instance_and_one_session — red when two instances pass the lock, or a second session starts while one runs
- 43: not yet written tests/test_night_watchdog.py::test_only_the_attended_command_writes_a_scheduler_entry — red when `check`, `arm` or a test writes under the scheduler's directory, or `install-scheduler` writes with the marker set
- 44: not yet written tests/test_night_docs.py::test_the_watchdog_documentation_names_the_sidecar — red when the sentence about the two-hour sidecar is missing
- 45: not yet written tests/test_kit.py::test_night_modules_name_no_model_and_no_home_path — red when a model identifier or an absolute home path is found in a travelling module
- 46: not yet written tests/test_night_launcher.py::test_a_lane_worktree_starts_the_main_checkout_launcher — red when a differing copy in the worktree changes the launcher, the admission or the profile that runs
- 47: not yet written tests/test_agent_policy.py::test_attended_edits_of_the_bounding_inputs_are_not_denied — red when an attended edit of one of the paths is denied by the rule for unattended runs
- 48: tests/test_night_profile.py::test_install_backup_and_check_cover_night_assets — red when the installer installs a settings fragment, or a launcher that is not the thin file
- 49: not yet written tests/test_pi_guard.py::test_an_unattended_pi_session_blocks_asks_and_stays_inside_the_profile — red when an ask waits, a write lands outside the writable places, or a protected input is edited
- 50: tests/test_stage2_session_policy.py::test_a_dangerous_command_asks_and_runs_only_on_yes — red when an attended Pi session loses an ask of ADR 0012
- 50: not yet written tests/test_pi_guard.py::test_an_attended_pi_session_keeps_the_limits_of_adr_0012 — red when an attended Pi session loses a path limit of ADR 0012, or its file tools are confined by the night profile
- 51: not yet written tests/test_night_watchdog.py::test_three_failed_starts_in_a_row_end_the_retrying — red when a fourth start follows three failed ones
- 52: not yet written tests/test_night_launcher.py::test_a_start_has_the_level_its_entry_states — red when a start at sandbox-and-guard lacks the sandbox or the guard, or a guard-only start lacks the guard
- 53: not yet written tests/test_night_watchdog.py::test_the_watchdog_writes_no_sign_of_life — red when the watchdog appends to the run's log of life, or its own writing delays the stall of a silent session
- 54: not yet written tests/test_night_watchdog.py::test_an_unattended_session_cannot_arm_or_prolong_a_supervision — red when arming, or a second arming that moves the stated end, succeeds with the marker set
- 55: not yet written tests/test_night_launcher.py::test_a_start_needs_no_change_name_and_opens_no_terminal_window — red when the launcher asks for a change name or a handover, or calls the session verb's dispatch into a Terminal window
- 56: not yet written tests/test_agent_policy.py::test_unattended_direct_writes_to_the_supervision_record_are_denied — red when, with the marker set, a file tool or a shell call writing `watch.json` or `watchdog-state.json` is allowed on any host
- 56: not yet written tests/test_night_watchdog.py::test_finish_runs_with_the_marker_set — red when `finish` refuses with the marker set

## Time used
