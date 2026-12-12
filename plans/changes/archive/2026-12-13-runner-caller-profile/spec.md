---
title: "Spec — runner-caller-profile"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-m77s
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, runner]
class: bounded
appetite: 3
adr_files: []
---

# Spec — runner-caller-profile

The runner's subscription Claude calls use the calling session's selected Claude profile (bead `coding-harness-m77s`). Research: `research.md`. Decisions: `decisions.md`.

## Problem

On 2026-11-24, spec-review calls used the default Claude profile instead of the calling session's selected profile; the default profile had reached its usage limit and the calls fell back after failures. Research on 2026-12-05 identifies the missing `CLAUDE_CONFIG_DIR` in the runner's allowed environment and the same default-profile behavior in research-swarm Claude calls and their availability probe.

## Acceptance criteria

1. When a nonempty `CLAUDE_CONFIG_DIR` is set, every subscription Claude work call, including explicit `--stage2-off` routes, receives the selected profile path.
   *Refuted by:* a spec-review, automatic fallback or explicit Stage-1 call receives a different path or none.
2. When a nonempty `CLAUDE_CONFIG_DIR` is set, every Claude research-swarm call receives the selected profile path.
   *Refuted by:* a finder, merge, author or judge receives another path or none.
3. When a nonempty `CLAUDE_CONFIG_DIR` is set, the Claude availability probe receives the selected profile path.
   *Refuted by:* the probe receives another path or none.
4. When `CLAUDE_CONFIG_DIR` is relative and nonempty, its selected profile path is resolved to an absolute path against the runner's working directory at startup.
   *Refuted by:* a child resolves the path against its own scratch directory or receives the relative path.
5. When `CLAUDE_CONFIG_DIR` is unset or empty, subscription Claude calls and their probe omit it.
   *Refuted by:* a call receives an empty, synthesized or stale path.
6. When a keyed GLM call runs, it receives its own empty temporary Claude configuration directory.
   *Refuted by:* the call receives the caller's profile or a directory containing caller configuration.
7. When a non-Claude foreign call or runner-owned verification child runs, the change does not add the caller's `CLAUDE_CONFIG_DIR` to its environment.
   *Refuted by:* a Codex, Pi or verification child newly receives the variable through this change.
8. When an explore availability receipt is prepared, it records the selected profile identity, including the unset state.
   *Refuted by:* the receipt omits the profile identity or records a different one.
9. When explore receives a receipt prepared under a different selected profile, it refuses the receipt before starting research calls.
   *Refuted by:* a receipt for profile A or an unset profile starts research under profile B, or vice versa.
10. When the test suite runs with a real caller profile selected, its Claude test worlds use a synthetic temporary profile without reading the real profile.
    *Refuted by:* the fake Claude sees or lists the real profile, or receives the real path.

## Non-goals

- Changing model selection, retry or fallback policy, usage limits, or Claude's own profile behavior.
- Changing authentication for GLM, Codex or Pi; suppressing profile instructions or hooks; measuring their effects.
- Hard-coding a particular profile or changing existing user profiles.

## Protected areas

Credentials and real profile contents stay untouched; test worlds use a synthetic temporary profile.

## Definition of Done

- `make verify` green.
- `docs/WORKFLOW.md` describes the selected subscription profile and the retained GLM isolation in the same pull request; no ADR changes.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-m77s` and its last commit carries `Closes-Bead: coding-harness-m77s`.
- Special runs: none.

## Open decisions

[DETAIL] All subscription Claude calls include explicit Stage-1 routes and swarm seats; the probe uses the same profile to measure the account actually called. An empty value is unset, and a relative value is resolved at startup so different child working directories cannot select different profiles. The receipt binds that profile across invocations. Test worlds use temporary profiles to protect the real one. These choices implement the recorded round-1 resolutions in `decisions.md`. The three-hour implementation appetite, including repairs, is a reversible stop for this bounded change. No maintainer decision is open.
