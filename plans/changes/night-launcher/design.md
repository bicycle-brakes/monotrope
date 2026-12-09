---
title: "Design — night-launcher"
category: design
created: 2026-12-08
updated: 2026-12-09
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.5
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, night-launcher]
---

# Design — `night-launcher`

The launcher, host admission and profile implement the first step in `spec.md`: guard-only hosts protect against oversight, not deliberate evasion (Q-30). The target boundary is an operating-system sandbox inherited by the process tree, with a broker outside it for signing and push; the follow-up builds it. The watchdog is a separate change (decision Q-25).

## Alternatives

- One registry with a thin adapter per host: one policy source and independently testable host boundaries, at the cost of maintaining adapters.
- Separate launchers and host-specific policies: fewer changes initially, but rules and admission can drift between hosts.

Chosen: one registry and adapters, because each host retains a testable boundary and every start shares admission and policy. Merge of the decision pull request decides the proposal.

## Interfaces

The person calls `python3 scripts/night.py <host> [--model <id>] [--run <id>] [-- <prompt>]`; the launcher checks the main checkout's working-tree admission, version and proof, validates its profile, and invokes the registered adapter without a shell. It refuses invalid inputs before a child. A lane handoff re-executes the main checkout's launcher; a host whose working directory is inherently writable is refused outside a lane. A provisional uncommitted admission is usable only by an attended host check, never an unattended start.

The shared rule list supplies native configuration and guards; file-tool hooks receive target paths, and shell rules check named targets. Runner implement and repair attempts need an exemption from bounding-input denial under Q-26, but a launcher-started session cannot confer that exemption on itself. The runner must establish this authority outside the session's control and retain its existing output and held-path checks; an environment variable or child-supplied argument alone is not authority. If this distinction cannot be enforced, implementation stops for a design decision.

The attempt changes the renderer and tests; it may be accepted with only the drift gate red, then the orchestrator renders and commits the held hook files before phase 6 (Q-33). `/night` opens a Terminal running only the main checkout launcher; admission replaces its repository list (Q-32). the attended Antigravity host check measures file-tool names and payloads before that protection is claimed. Pi's adapter owns the travelling guard extension, used by night Pi sessions; attended sessions keep the runner's existing policy extension unchanged.

## Data model

- `monotrope/config/night-admission.json`: host, enabled state, protection level, version, date and proof reference; maintained by the maintainer.
- `monotrope/config/night-checks/<host>.json`: host, version, date, commit, platform, observed required cases and whether the host rereads settings; written by the attended check's `record-check` command.
- `scripts/night_profile.json`: travelling floor with schema version, four writable places, network on and guard-only minimum; `monotrope/config/night-profile.json` is an optional stricter project profile. The launcher writes run ids and temporary settings under the selected run directory.
- Rendered per-start settings are temporary protected inputs; the launcher writes and removes them. Other runs' directories are protected even though the state root is writable for job records.

## ADR draft

`docs/adr/0029-one-night-launcher.md` is the proposed decision record; its merge is the decision.

## Architecture delta

```mermaid
flowchart LR
    person["Person: maintainer"] --> launcher["Component: night launcher"]
    launcher --> admission["Component: admission and profile"]
    launcher --> adapters["Component: host adapters"]
    adapters --> rules["Component: shared policy and guards"]
    adapters --> host["System: agent host"]
```

**Added**

- Launcher, admission, profile and host adapters with the relationships shown.

**Changed**

- Existing host hooks and policy rendering consume the shared registry and protect named file writes.

**Removed**

- The two old launchers' independent start logic; they delegate to the launcher.

## Reads left for phase 4

Read the installed Codex hook payload and switches and Antigravity file-tool payloads before implementing their adapters. Host checks record observed behavior rather than guesses.
