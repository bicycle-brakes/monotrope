---
title: "Plan — night-launcher"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-09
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
For you:     One command starts night sessions of admitted hosts under one rule list, one night profile and a recorded proof per host.
Done when:   The launcher, its adapters, and Pi's guard pass their tests, the kit probe carries them, and enabled hosts have recorded checks through the new launcher.
Appetite:    12 hours for phase 4 including repairs; a stop, not an estimate.
Not now:     The watchdog, the OpenCode program, a wake of its own, a dashboard, Claude Code's sandbox, night use of Codex, Pi or OpenCode, personal shell changes.
Pre-mortem:  suppose it failed: most likely because a host's guard does not see the calls its admission assumes.
Starts unless you say stop.
```

How `spec.md` is met, from `spec.md` and `design.md`. Phase 4 reads these two files and nothing else. The work stands in three slices, each of which leaves the tree green and usable on its own; the change ends in one pull request, and its last commit closes the bead.

## Before phase 4 — the orchestrator

- Sync the branch with `origin/main`; the kit change and the model registry merge first. Where the synced tree already holds what a step below writes — a manifest role for `monotrope/config/`, the central path lookup, a provenance entry — the synced tree wins and that part of the step is dropped.
- Codex ships disabled without a hook parser or registration. Measure Antigravity file-tool names and payloads in the attended check before claiming protection.

## Verification

```sh
python3 scripts/jobs.py start -- make verify
python3 scripts/kit/probe.py
```

The first is the full verification, detached as every `make verify` is; the second is the kit's empty-repository probe. Both run at the end of every slice and once more before phase 6.

The unresolved runner exemption in the spec blocks implementation until the maintainer decides it. The proposed independent authority must be bound to runner-controlled authority unavailable to the launched session, not an environment variable or child-supplied flag; test attempted spoofing. If that boundary cannot be made effective, stop and return the design gap instead of weakening the denial. The orchestrator widens `.claude/settings.json` and `.agents/hooks.json`; measure Antigravity file-tool names and payloads in the attended check before claiming that protection. The check also records settings re-read behavior. The launcher validates working-tree proof at every start; provisional entries work only in the attended host check.

The launcher accepts `night.py [start] <host> [--model <id>] [--run <id>] [-- <prompt>]` and `night.py record-check <host>` for an attended check and `night.py record-check <host> --observed <file>` to record observations; it validates models against the central declaration, creates a run id and directory before start, passes `HARNESS_RUN_ID`, and uses `--run` for an existing run. The profile's permitted options must not overlap forbidden options; adapter-built options are exempt. The attended check refuses a marked caller, permits provisional entries, and records reread behavior, waiting dialogs and Antigravity payloads. The child inherits the environment except `NODE_OPTIONS`, `DYLD_INSERT_LIBRARIES`, `LD_PRELOAD` and `PYTHONSTARTUP`; the launcher sets its marker and run id. The state root follows `XDG_STATE_HOME`. A network-off profile refuses guard-only hosts. Recognized shell writes and protected inputs are enumerated in the spec. Tests cover each, plus marker removal and unrecognized forms as documented limits, not guarantees. A lane handoff is trusted only as shipped; its deliberate removal is a documented limit.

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
- The attempt changes the renderer and tests; acceptance may have only the policy-drift gate red (Q-33). Immediately after acceptance the orchestrator runs `python3 scripts/agent_policy.py write` and commits `.claude/settings.json` and `.agents/hooks.json` before phase 6.

## Slice 2 — the launcher, the admission and the profile

- `scripts/night.py` — new; the launcher: three options, validate the main checkout working-tree admission, version, proof and profile before invoking the adapter; pass argument lists without a shell, settings files opened as regular files, the marker set by the launcher, signal forwarding, the removal of the overlay, the exit codes, the re-execution of the main checkout's copy, `record-check`.
- `scripts/night_hosts/*.py` — the start forms: `installed_version`, `render`, `night_argv`, `prepare`. Codex and Pi non-interactive; Claude Code and Antigravity interactive with every ask a deny; OpenCode delegates to Pi; Pi takes a private copy of its guard.
- `scripts/night_admission.py` — new; reads and validates the admission file and the check records, compares the installed version, resolves the proof.
- `scripts/night_profile.py` — new; reads and validates the night profile against the floor and the entry's level, and looks the configuration directory up.
- `scripts/night_profile.json` — new travelling floor with four writable places, network on and guard-only minimum; `monotrope/config/night-profile.json` is optional and stricter.
- `tools/claude-code/night.py`, `tools/antigravity/night.py` — thin files that pass the call on; the thin files find the main checkout through the shared Git directory.
- `tools/claude-code/install.sh` — ships the thin file and no fragment.
- `tools/claude-code/night_session.py`, `tools/claude-code/commands/night.md` — rewire `/night` to open a Terminal running only the main checkout launcher with `start claude`; admission replaces the fragment’s repository list.
- `tests/test_night_session.py` — verify the Terminal dispatch and admission refusal without the old repository list.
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
- Orchestrator, after the accepted attempt: `provenance.yaml` gets the admission file and the check records as `human-decided` and the night profile with the class of the code; then, in an attended session, the Claude Code and Antigravity host checks through the launcher — a provisional entry without a commit, the check session, `python3 scripts/night.py record-check <host> --observed <file>` — and with them `monotrope/config/night-admission.json` and `monotrope/config/night-checks/claude-code.json` and, only if its check proves its file-tool parser, `antigravity.json`; update the host table accordingly. The attended `record-check` runs in this branch’s lane without handoff; only ordinary `start` hands off to main. If the Antigravity check shows that its sandbox cannot stay on, no entry is written and the question goes to the maintainer before Antigravity is enabled.

## Slice 3 — Pi's guard and the drift gate

- `scripts/night_hosts/pi_guard.py` — new; a module of the Pi adapter: renders the data block of the extension from the rule list.
- `scripts/night_hosts/pi_guard.mjs` — new; the Pi adapter guard uses the rendered data block and shared check for shell and file tools; night Pi sessions load it. Attended sessions keep the runner's `scripts/stage2_session_policy.mjs` unchanged.
- `scripts/agent_policy.py` — Pi's ask patterns as one group of the list, evaluated only for Pi; render and drift-check the block.
- `scripts/night_hosts/codex.py` — keep Codex disabled without a parser or hook registration.
- `tests/test_pi_guard.py` — new.
- `tests/test_stage2_session.py` — check that attended Pi sessions retain the runner guard; retain existing tests.
- `scripts/stage2_session.py` — keep attended Pi sessions on the existing runner guard.
- Orchestrator, after the accepted attempt: the title and the reason of the gate `agent-policy-drift` in `decisions/gates.yaml` name every rendered configuration, and the row of `docs/governance/gate-catalog.md` is regenerated.

## What every slice keeps

- Every test function another plan's ledger names stays defined under its name: the sixteen in `tests/test_agent_policy.py`, the five in `tests/test_night_profile.py`, and those in `tests/test_stage2_session.py`, `tests/test_jobs.py` and `tests/test_kit.py`.
- Every `subprocess` call of the new modules passes a timeout except the launcher's wait on its child; where a test that scans for timeouts names its exceptions, that list grows, the scan does not shrink.
- No model identifier and no absolute home path is written into a module; the home and state directories are looked up through the environment.

## Held paths — the orchestrator, after the accepted attempt

The attempt edits none of these: `provenance.yaml`, `decisions/gates.yaml`, `.claude/settings.json`, `.agents/hooks.json`, `.codex/hooks.json`, `.pi/`, `.mcp.json`, `CLAUDE.md`, `AGENTS.md`, `README.md`, `prompts/`, `templates/`, `.github/`, `.beads/`, `docs/journal/` and `docs/adr/` beyond the one drafted record. Their edits are the bootstrap steps named in the slices above. The sentence for `AGENTS.md` and `templates/agents-working-pace.md` — night sessions start through the launcher — is proposed in the pull request, not written.

## What is not touched

- The session verb dispatch and attended permissions stay; attended Pi loads the runner guard.
- The wake paragraph's three means, `scripts/lanes.py` and the lane admission: these remain unchanged.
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
- 16: not yet written tests/test_agent_policy.py::test_pi_guard_and_codex_hooks_are_measured_by_the_drift_gate — red when a hand edit in Pi's data block passes the check; Codex has no rendered hook in this change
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
- 26: not yet written tests/test_night_profile.py::test_only_the_three_places_are_writable_at_night — red when, unattended, a write through a file tool or a recognized shell form into the main checkout or the home directory is allowed, or one into a lane worktree, the shared git directory or the run state directory is denied; also check temporary directories, protected settings, other runs and a stricter profile
- 27: not yet written tests/test_night_profile.py::test_a_profile_that_undercuts_the_floor_is_refused — red when a profile with an added writable place, a lower level or a forbidden host option starts a child
- 28: not yet written tests/test_night_admission.py::test_a_guard_only_entry_for_a_sandbox_host_names_its_open_test — red when such an entry is accepted without a named open test
- 29: not yet written tests/test_pi_guard.py::test_every_rule_of_pi_guard_comes_from_the_rule_list — red when the extension matches a pattern outside its rendered block, or a command the shared check denies runs
- 30: not yet written tests/test_agent_policy.py::test_unattended_edits_of_the_bounding_inputs_are_denied — red when, with the marker set, a file tool or a recognized shell form writing one of the paths is allowed on any host, or a call of the launcher is denied as an edit; cover every checkout and runner-only exemption without a session-controlled authority
- 31: not yet written tests/test_night_launcher.py::test_signals_are_forwarded_and_the_exit_code_follows — red when the child does not receive SIGTERM, or the launcher exits before the child has ended or with another code than 143
- 32: tests/test_night_profile.py::test_inherited_asks_become_denies — red when an ask of the user's settings is not a deny in the overlay
- 32: not yet written tests/test_night_profile.py::test_the_overlay_is_rendered_from_the_rule_list — red when a rule of the overlay is not in the rule list, or one of the old settings files is read
- 33: not yet written tests/test_night_launcher.py::test_the_network_is_on_in_every_night_start — red when a night form switches the network off; a stricter profile may disable the network
- 34: not yet written tests/test_night_admission.py::test_an_enabled_entry_needs_a_complete_record_of_the_same_version — red when an enabled entry points at no record, at another host's or version's record, or at one lacking a required case
- 34: not yet written tests/test_this_repository_night_admission.py::test_the_shipped_admission_enables_only_checked_hosts — red when an enabled host of this repository has no complete record
- 35: not yet written tests/test_night_docs.py::test_host_table_and_admission_agree — red when a row says recorded and the admission disables the host, or the other way round
- 36: not yet written tests/test_night_docs.py::test_waiting_dialogs_are_listed_for_the_interactive_hosts — red when the Claude Code or Antigravity row lacks a waiting dialog
- 37: not yet written tests/test_stage2_session.py::test_an_attended_session_verb_child_carries_no_marker — red when the child of the session verb holds the marker
- 38: not yet written tests/test_kit.py::test_night_modules_name_no_model_and_no_home_path — red when a model identifier or an absolute home path is found in a travelling module
- 39: not yet written tests/test_night_launcher.py::test_a_lane_worktree_starts_the_main_checkout_launcher — red when the shipped handoff lets a differing worktree copy decide the start or changes the admission or profile that runs; the main checkout working-tree admission and proofs are used
- 40: not yet written tests/test_agent_policy.py::test_attended_edits_of_the_bounding_inputs_are_not_denied — red when an attended edit of one of the paths is denied by the rule for unattended runs
- 41: tests/test_night_profile.py::test_install_backup_and_check_cover_night_assets — red when the installer installs a settings fragment, or a launcher that is not the thin file
- 42: not yet written tests/test_pi_guard.py::test_an_unattended_pi_session_blocks_asks_and_stays_inside_the_profile — red when an ask waits or a file tool or recognized shell form writes outside the writable places or edits a protected input
- 43: not yet written tests/test_pi_guard.py::test_an_attended_pi_session_keeps_the_limits_of_adr_0012 — red when an attended Pi session loses a path limit of ADR 0012, or its file tools are confined by the night profile
- 44: not yet written tests/test_night_launcher.py::test_a_start_has_the_level_its_entry_states — red when a start at sandbox-and-guard lacks the sandbox or the guard, or a guard-only start lacks the guard
- 45: not yet written tests/test_night_launcher.py::test_a_start_needs_no_change_name_and_opens_no_terminal_window — red when the launcher asks for a change name or a handover, or calls the session verb's dispatch into a Terminal window

- 46: not yet written tests/test_night_launcher.py::test_writable_working_directory_host_refuses_main_checkout — red when such a host starts from main or the refusal is not exit 2

- 47: not yet written tests/test_hook_behaviour.py::test_marked_file_writes_reach_guard_with_target — red when a registered file write bypasses the guard or an unmeasured Antigravity payload is counted as protected
- 48: not yet written tests/test_night_admission.py::test_host_check_records_settings_reread — red when the observation is omitted or an unmeasured host is treated as unable to reread

- 9: not yet written tests/test_night_launcher.py::test_passed_switches_require_registry_allowlist — red when an unlisted or forbidden profile option passes, or an adapter-owned option is rejected
- 18: not yet written tests/test_kit.py::test_night_profile_floor_travels — red when the shipped floor is missing in an empty receiving repository
- 21: not yet written tests/test_night_launcher.py::test_child_environment_removes_code_loading_variables — red when a named code-loading variable reaches the child or allowed state configuration is lost
- 22: not yet written tests/test_night_admission.py::test_only_attended_record_check_can_use_provisional_entry — red when a marked caller uses a provisional entry or the attended check child lacks the marker
- 26: not yet written tests/test_night_profile.py::test_run_identity_and_state_root — red when a new run has no id or own directory, a successor cannot select it, or another run is writable
- 30: not yet written tests/test_agent_policy.py::test_protected_inputs_cover_all_recognized_write_forms — red when a protected input is writable through a listed shell form or file tool
- 33: not yet written tests/test_night_profile.py::test_network_off_refuses_guard_only_hosts — red when a guard-only host starts with network disabled
- 34: not yet written tests/test_night_admission.py::test_check_record_requires_complete_host_observations — red when reread, dialogs or Antigravity file-tool observations are missing
- 39: not yet written tests/test_night_launcher.py::test_thin_entries_find_main_through_shared_git — red when a shipped entry executes the lane launcher instead of main
- 48: not yet written tests/test_night_docs.py::test_host_table_records_settings_reread — red when the recorded observation is missing from the host table

- 49: not yet written tests/test_night_session.py::test_night_dispatches_the_main_launcher_and_requires_admission — red when the old list is used or another start path runs

## Time used

2026-12-08 20:40:32–20:44:33 UTC, 241 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 21:33:28–21:37:58 UTC, 270 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 21:43:43–21:45:30 UTC, 107 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-09 18:53:47–18:57:24 UTC, 217 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
