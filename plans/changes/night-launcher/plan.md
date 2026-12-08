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
produced_by: {kind: llm-session, name: codex, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [plan, night-launcher]
---

# Plan — night-launcher

```text
For you: One command starts supported night sessions with shared permission rules.
Done when: Adapter, policy, kit and host-proof checks meet the spec.
Appetite: 12 hours for phase 4 including repairs; stop at the limit.
Not now: OpenCode program, self-wake, dashboard or personal shell changes.
Pre-mortem: suppose it failed: most likely because a host cannot enforce the guard.
Starts unless you say stop.
```

## Steps and files

1. Add `scripts/night.py` as the sole launcher with self-contained adapters, argv-only dispatch, shared bypass refusal, fail-closed admission, environment marking, signal forwarding and overlay cleanup. Delegate `tools/claude-code/night.py` and `tools/antigravity/night.py` to it, preserving their public invocation forms. Route Codex and Pi through `scripts/stage2_session.py` and `scripts/stage2.py` session/cli_argv; retain pinned Pi for OpenCode models. Do not start Codex at night without the live guard proof required by the spec; leave Claude Code and Antigravity unsupported in the table until their host checks are recorded.
2. Extend `scripts/agent_policy.py` and `scripts/agent_policy_hooks.py` to render and enforce the single rule source for each host, deny unexpressible asks, use only the exact unattended marker, and tie registrations, parsers and ask capabilities together. Preserve unrelated settings; use the existing policy-drift gate. Update `scripts/stage2.py` to mark model-call environments and reject shared bypass flags at the common boundary. Preserve the enqueue rule.
3. Update `scripts/kit/manifest.yaml`, `scripts/kit/probe.py`, `tests/test_kit.py` and `tests/test_kit_probe.py` for transferable components and an empty receiving-repository probe; do not hardcode a model or home directory. Update `tests/test_agent_policy.py`, `tests/test_night_profile.py` and `tests/test_stage2_session_policy.py`; add `tests/test_night_launcher.py` to exercise the ledger's faults, including failures, signals, injection and cleanup.
4. After the accepted implementation attempt, the orchestrator alone updates held host registrations under `.claude/`, `.agents/` and `.codex/` as applicable and `decisions/gates.yaml` to protect the launcher and extend the existing drift gate; these edits belong in the decision pull request. The orchestrator updates `docs/WORKFLOW.md` with the command, limitations and verified host checks, proposes the `AGENTS.md` sentence in the pull request, and carries `docs/adr/0027-one-night-launcher.md`. Record actual host versions, commands, results and commit for the live checks; absent proof means no support claim for that host; Codex also cannot start at night without its guard proof. Preserve the external wake and watchdog.
5. Run `python3 scripts/kit/probe.py` and `make verify` through `python3 scripts/jobs.py start -- make verify`; conduct the live unattended Codex forbidden-command check and the Claude Code and Antigravity host checks in an appropriate controlled host. Do not touch the customer instance, personal settings, the OpenCode program or the wake scheduler.

## Criterion ledger

- 1: not yet written tests/test_night_launcher.py::test_entry_and_adapters — A host starts through an independent launcher or no adapter is selected.
- 2: not yet written tests/test_night_launcher.py::test_wrappers_delegate — Either wrapper retains an independent launch path.
- 3: not yet written tests/test_night_launcher.py::test_opencode_uses_pi — The OpenCode program starts or the selected model does not reach Pi.
- 4: not yet written tests/test_night_launcher.py::test_session_routes — A direct alternative invocation starts either host.
- 5: not yet written tests/test_night_launcher.py::test_children_are_marked — A launched child or runner model call lacks the exact marker.
- 6: not yet written tests/test_night_launcher.py::test_unattended_asks_denied — A policy ask is permitted or presented interactively.
- 7: not yet written tests/test_night_launcher.py::test_only_one_is_unattended — An empty, zero or other value activates unattended policy.
- 8: not yet written tests/test_night_launcher.py::test_unexpressible_rule_denied — An unrepresentable operation is allowed or asks.
- 9: not yet written tests/test_night_launcher.py::test_unknown_host_and_bypass_refused — An unknown host or bypass flag starts a child.
- 10: not yet written tests/test_night_launcher.py::test_codex_guard_and_sandbox — Codex starts without either protection.
- 11: not a test — phase-6 review checks the recorded host evidence and documentation; fault: Codex is enabled without recorded live proof of a blocked command.
- 12: not yet written tests/test_night_launcher.py::test_overlay_cleanup — The overlay survives a normal exit, launch failure or catchable signal.
- 13: not yet written tests/test_night_launcher.py::test_signal_exit — A signal exit returns a different code.
- 14: not yet written tests/test_night_launcher.py::test_unanswerable_prompt_ends — The session remains waiting for approval.
- 15: not a test — phase-6 review checks the external wake remains in the documented operation; fault: A host self-wake replaces the external wake.
- 16: not yet written tests/test_night_launcher.py::test_rendered_policy_drift — A changed rendered host configuration passes the gate.
- 17: not yet written tests/test_night_launcher.py::test_host_inventories_match — A host appears in only a subset of the three inventories.
- 18: not yet written tests/test_night_launcher.py::test_kit_transfer — The kit probe misses a required component or the launcher depends on a fixed model or home path.
- 19: not a test — phase-6 review checks the recorded host evidence and documentation; fault: A supported row lacks its host check or a host limitation is omitted.
- 20: not a test — phase-6 review checks the recorded host evidence and documentation; fault: The documentation still requires the separate shell function.
- 21: not yet written tests/test_night_launcher.py::test_untrusted_arguments — An input is executed as shell syntax instead of being passed as data or rejected.

- 22: not yet written tests/test_night_launcher.py::test_launcher_is_protected_input — An unprotected launcher edit passes the gate.

## Time used

2026-12-08 01:47:26–01:49:42 UTC, 137 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
2026-12-08 12:27:51–12:29:44 UTC, 113 s — draft · attempt 1 · route codex · model gpt-6.1-terra · accepted · document checks only, no tests ran; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: `docs-links` exited 1, `markdownlint` exited 1 · measured by the runner
