---
title: "Spec — pi-pin-1-8-0"
status: draft
implementation_status: none
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-10
supersedes: null
superseded_by: null
bead: coding-harness-r2cn
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, pi, model-catalog]
class: bounded
appetite: 2
adr_files: []
---

# Spec — pi-pin-1-8-0

The repository uses Pi 1.8.0 and aligns its declared Go models with the measured catalog change (bead coding-harness-r2cn). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- On 2026-12-09 the Pi-version-dependent Go catalog listed models under 1.8.0 that it did not list under the repository's 1.5.0 pin; the repository still pins 1.5.0 (research, topic and pin sections; read 2026-12-10).
- Four declared Go models were listed only under the old pin in that measurement, and the shipped-catalog contract expects one of them (research, model declarations and contract suite; decision Q-1, 2026-12-10).
- Whether Pi 1.8.0 satisfies the existing offline contracts or any model answers was not measured in research.

## Acceptance criteria

1. When Pi is installed through the repository installer, the manifest, lock, installed package and wrapper agree on exact version 1.8.0.
   *Refuted by:* a floating or different version, a mismatched lock, installed package or wrapper output.
2. When the installed Pi 1.8.0 shipped Go catalog is checked, its contract asserts actual shipped model IDs and their API and base address.
   *Refuted by:* an assertion for a removed ID, fabricated catalog data, or a required asserted model with a missing or wrong API or base address passing.
3. When the offline Pi contract suite runs on the 1.8.0 installation, its existing runtime and provider contracts pass without weakening or skipping them.
   *Refuted by:* a failed, removed, weakened or skipped existing contract other than the authorized version and obsolete catalog expectation updates.
4. While the Go model list is declared, `beam-free`, `mimo-v2.5`, `mimo-v2.5-pro` and `step-5-preview` are absent from that list.
   *Refuted by:* any of the four IDs remaining in `opencode-go`'s `modelle` list.
5. While the Go model terms evidence is retained, the dated records for those four IDs remain unchanged.
   *Refuted by:* any of the four dated terms records being removed or altered.
6. While the two existing free-model exclusions `hy4-flash-free` and `longcat-2.5-free` are declared, they remain in both existing exclusion lists.
   *Refuted by:* either ID missing from either list.
7. When a fresh Go catalog contains `muse-ember-1.1-free` or `subq-savant-1.4-free`, the existing free-stage suffix policy admits that ID unless another existing eligibility rule excludes it.
   *Refuted by:* either ID being excluded for unknown terms or not admitted solely because it lacks an explicit inclusion.

## Non-goals

- Changing model selection policy, admitting new paid models, or proving that a model answers live.
- Removing inert exclusions or changing retained historical terms evidence.
- Changing the Node major, Pi runtime architecture, or model registry work owned by other changes; an incompatible Node requirement or broken contract is reported for separate resolution.

## Protected areas

Other provider routes, model declarations outside Q-1, historical evidence, the synthetic installer fixture, and existing run snapshots remain unchanged because this move does not decide them.

## Definition of Done

- The offline contracts and `make verify` pass.
- The Pi manifest and lock, Pi contract tests, and Go model declarations move together in the pull request; no ADR changes.
- The protected areas remain untouched and the non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes bead `coding-harness-r2cn` and its last commit carries `Closes-Bead: coding-harness-r2cn`.
- Special runs: none.

## Open decisions

[DETAIL] A two-hour phase-4 appetite is set as a reversible stop for this bounded move, including repairs; investigation that exceeds it returns evidence to the orchestrator.
