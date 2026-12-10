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
   *Refuted by:* a floating or different version, or a mismatch in the lock, installed package or wrapper output.
2. When the shipped Go catalog contract runs, it checks three named literal IDs for each of `openai-completions` and `anthropic-messages`, including their API and base address, against the installed package's bundled data.
   *Refuted by:* fewer than three IDs on either wire API, or a missing ID or wrong API or base passing.
3. When the installed 1.8.0 completions bundle has an ID absent from the 1.5.0 bundle, the completions contract asserts at least one such ID.
   *Refuted by:* a new bundled ID exists but none is asserted.
4. While existing Pi runtime and provider contracts run on 1.8.0, their behavior remains required without weakening or skipping.
   *Refuted by:* a changed runtime expectation, deleted fault case, skipped contract or unreported failure.
5. When offline swarm preparation encounters a bundled `-free` ID planted as paid in a copied declaration, it skips that ID as paid, including in the existing planted-fault cases.
   *Refuted by:* the collision being admitted as free or its fault cases no longer detecting the fault.
6. While the Go model list is declared, `beam-free`, `mimo-v2.5`, `mimo-v2.5-pro` and `step-5-preview` are absent from that list.
   *Refuted by:* any of the four IDs remaining in `opencode-go`'s `modelle` list.
7. While the four dated Go terms records are retained, they remain byte for byte unchanged.
   *Refuted by:* any byte of those records being removed or altered.
8. When an inconclusive 410 result is the only evidence for removing a model, the existing removal guard continues to reject its removal.
   *Refuted by:* the guard accepting removal on that evidence alone, or disappearing when its old examples are removed.
9. While the exclusions `hy4-flash-free` and `longcat-2.5-free` are declared, both remain in each of the two existing exclusion lists.
   *Refuted by:* either ID missing from either list.
10. When an offline catalog fixture supplies `muse-ember-1.1-free` and `subq-savant-1.4-free` to each of `free_stage` and `research_swarm.online_free`, both rules admit both IDs.
    *Refuted by:* either rule rejecting either ID or either exclusion list naming one of them.
11. When a current-pin name, docstring or comment in the Pi contract suite identifies the version, it names 1.8.0.
    *Refuted by:* text presenting 1.5.0 as the current pin; dated historical statements are not current-pin text.
12. If 1.8.0 requires another Node major, an existing runtime contract fails, or the bundle has no `-free` collision ID, the change does not ship the pin or the four model removals and reports the evidence.
    *Refuted by:* shipping any of those changes despite such a failure, or failing to report the contract output and versions.

The installed bundle, not the measured live catalog, determines shipped assertions. An asserted ID changes only if absent from the 1.8.0 bundle; the Go completions, Go messages and Zen bundled API/base facts may be updated from that bundle. If no new completions ID exists, the pull request records that fact. The two mimo guards may use remaining or planted declarations, but retain their protection. The four historical terms records retain their original citations; a model-list comment records Q-1 and its date.

## Non-goals

- Changing model selection policy, admitting new paid models, or proving that a model answers live.
- Removing inert exclusions or changing retained historical terms evidence.
- Changing the Node major, Pi runtime architecture, or model registry work owned by other changes; an incompatible Node requirement or broken contract is reported for separate resolution.

## Protected areas

Other provider routes, model declarations outside Q-1, historical evidence, the synthetic installer fixture, and existing run snapshots remain unchanged because this move does not decide them.

## Definition of Done

- The offline contracts and `make verify` pass.
- The Pi manifest and lock, Pi contract tests, model-endpoint tests, and Go model declarations move together in the pull request; no ADR changes.
- The protected areas remain untouched and the non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes bead `coding-harness-r2cn` and its last commit carries `Closes-Bead: coding-harness-r2cn`.
- Special runs: none.

## Open decisions

[DETAIL] A two-hour phase-4 appetite is set as a reversible stop for this bounded move, including repairs; investigation that exceeds it returns evidence to the orchestrator.
