---
title: "Spec — runner-caller-profile"
status: draft
implementation_status: none
date: 2026-12-05
last_reviewed: 2026-12-05
updated: 2026-12-05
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

1. When the caller sets `CLAUDE_CONFIG_DIR`, each subscription Claude work call receives that exact value.
   *Refuted by:* a spec-review or Stage-1 fallback call receives a different value or no value.
2. When the caller sets `CLAUDE_CONFIG_DIR`, each Claude research-swarm call receives that exact value.
   *Refuted by:* a Claude finder, merge, author or judge call receives a different value or no value.
3. When the caller sets `CLAUDE_CONFIG_DIR`, the Claude availability probe receives that exact value.
   *Refuted by:* the probe measures a different profile or receives no value.
4. When the caller does not set `CLAUDE_CONFIG_DIR`, subscription Claude calls and their probe omit that variable.
   *Refuted by:* any of those calls receives a synthesized or stale profile path.
5. When a keyed GLM call runs, it receives its own empty temporary Claude configuration directory rather than the caller's profile.
   *Refuted by:* the GLM call receives the caller's path or a directory containing caller configuration.
6. When a non-Claude foreign call or runner-owned verification child runs, the change does not add the caller's `CLAUDE_CONFIG_DIR` to its environment.
   *Refuted by:* a Codex, Pi or verification child newly receives the variable through this change.

## Non-goals

- Changing model selection, retry or fallback policy, usage limits, or Claude's own profile behavior.
- Changing authentication for GLM, Codex or Pi; suppressing profile instructions or hooks; measuring their effects.
- Hard-coding a particular profile or changing existing user profiles.

## Protected areas

Credentials and profile contents stay untouched; tests use synthetic paths and do not read a real profile.

## Definition of Done

- `make verify` green.
- `docs/WORKFLOW.md` describes the selected subscription profile and the retained GLM isolation in the same pull request; no ADR changes.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- The pull request closes `coding-harness-m77s` and its last commit carries `Closes-Bead: coding-harness-m77s`.
- Special runs: none.

## Open decisions

[DETAIL] The decision covers all subscription Claude calls, including swarm seats and the probe that measures their availability: this keeps the probe and calls on the same account. The three-hour implementation appetite, including repairs, is a reversible stop for this bounded change. No maintainer decision is open.
