---
title: "Spec — pi-pin-1-8-0"
status: draft
implementation_status: partial
date: 2026-12-10
last_reviewed: 2026-12-10
updated: 2026-12-11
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

The repository uses Pi 1.9.0 and aligns its declared Go models with the measured catalog change (bead coding-harness-r2cn). Research: `research.md`. Decisions: `decisions.md`.

## Problem

- The maintainer moved the target from 1.8.0 to 1.9.0 on 2026-12-10 (`decisions.md` Q-7): `muse-ember-1.1-free` needs Pi 1.9.
- On 2026-12-09 the Pi-version-dependent Go catalog listed models under 1.8.0 that it did not list under the repository's 1.5.0 pin; the repository still pins 1.5.0 (research, topic and pin sections; read 2026-12-10).
- Four declared Go models were listed only under the old pin in that measurement, and the shipped-catalog contract expects one of them; a later installed-bundle check also found `glm-5.2` absent (research and decisions Q-1 and Q-6, 2026-12-10).
- Whether Pi 1.9.0 satisfies the existing offline contracts or any model answers was not measured in research.

## Acceptance criteria

1. When Pi is installed through the repository installer, the manifest, lock, installed package and wrapper agree on exact version 1.9.0.
   *Refuted by:* a floating or different version, or a mismatch in the lock, installed package or wrapper output.
2. When the shipped Go catalog contract runs, it checks at least three named literal IDs for each of `openai-completions` and `anthropic-messages`, including their API and base address, against the installed package's bundled data.
   *Refuted by:* fewer than three IDs on either wire API, or a missing ID or wrong API or base passing.
3. When the installed 1.9.0 completions bundle has an ID absent from the 1.5.0 bundle, the completions contract asserts at least one such ID.
   *Refuted by:* a new bundled ID exists but none is asserted.
4. While existing Pi runtime and provider contracts run on 1.9.0, their behavior remains required without weakening or skipping.
   *Refuted by:* a changed runtime expectation, deleted fault case, skipped contract or unreported failure.
5. When offline swarm preparation encounters a bundled `-free` ID planted as paid in a copied declaration, it skips that ID as paid, including in the existing planted-fault cases.
   *Refuted by:* the collision being admitted as free or its fault cases no longer detecting the fault.
6. While the Go models are declared in `opencode-go`'s `modelle_terms`, `beam-free`, `mimo-v2.5`, `mimo-v2.5-pro`, `step-5-preview` and `glm-5.2` each carry `uebersprungen: "2026-12-10"` and a `grund` citing Q-1 (Q-6 for `glm-5.2`) and Q-9, so none is ever selected (Q-9: since the one central list, a record cannot leave its subgroups and stay).
   *Refuted by:* any of the five records without that mark or that reason.
7. While the five dated Go terms records are retained, their dated reading fields (`gelesen`, `valid_until`, `quelle`, `aufbewahrung`, `training`, `anfragen_*`) and `purposes` stay unchanged; only the `uebersprungen` and `grund` lines of criterion 6 are added or replaced.
   *Refuted by:* a record removed, or any other line of it altered.
8. When an inconclusive 410 result is the only evidence for removing a model, the existing removal guard continues to reject its removal.
   *Refuted by:* the guard accepting removal on that evidence alone, or disappearing when its old examples are removed.
9. While the exclusions `hy4-flash-free` and `longcat-2.5-free` are declared, both remain in the one shared exclusion list, `free_stage.exclude` (`research_swarm.online_free` is removed on main, bead coding-harness-wq1m).
   *Refuted by:* either ID missing from that list.
10. When an offline catalog fixture supplies `muse-ember-1.1-free` and `subq-savant-1.4-free` to `free_stage`, the one free rule admits both IDs.
    *Refuted by:* the rule rejecting either ID or its exclusion list naming one of them.
11. When a current-pin name, docstring or comment in the Pi contract suite or `scripts/stage2.py` identifies the version, it names 1.9.0.
    *Refuted by:* text presenting 1.5.0 as the current pin; dated historical statements are not current-pin text.
12. If 1.9.0 requires another Node major, an existing runtime contract fails, the bundle has no `-free` collision ID, or any other contract fails beyond the permitted updates below, no part of this change ships and the evidence is reported.
    *Refuted by:* shipping any part of the change, closing its bead with a pull request, or failing to report the contract output and versions.
13. When the marked-model guard runs, it detects a shifted date on a remaining or planted marked declaration.
    *Refuted by:* removing the date-shift case or letting a shifted date pass.
14. While the `glm-5.2`, `mimo-v2.5` and `mimo-v2.5-pro` terms records are retained, their preceding 2026-10-30 comments stay byte-identical to main's (kimi-admission Q-3: the ids are kept and marked, which under Q-9 is true); the strike and its answer are stated in each record's `grund` (criterion 6).
    *Refuted by:* a changed comment, or a strike stated only in a comment.

The installed bundle, not the measured live catalog, determines shipped assertions. An asserted ID changes only if absent from the 1.9.0 bundle; if all three old completions IDs remain, the new ID is added as a fourth; the Go completions, Go messages and Zen bundled API/base facts may be updated from that bundle. If no new completions ID exists, the pull request records that fact. The two mimo guards may use remaining or planted declarations, but retain their protection. The five YAML terms entries retain their original citations; their preceding comments are outside the byte-identical entries. A model-list comment records the five removed IDs, Q-1 and Q-6 and their date. A moved bundled-data path may be adjusted only in the read paths of `tests/test_pi_contract.py` and `tests/test_stage2_go_access.py`, and only if the JSON schema is unchanged. A schema change, a Go ID under two wire APIs, a changed `--list-models` header or affected production code stops the build under criterion 12.

## Non-goals

- Changing model selection policy, admitting new paid models, or proving that a model answers live.
- Removing inert exclusions or changing retained historical terms evidence.
- Changing the Node major, Pi runtime architecture, or model registry work owned by other changes; an incompatible Node requirement or broken contract is reported for separate resolution.

## Protected areas

Other provider routes, model declarations outside Q-1 and Q-6, historical evidence, the synthetic installer fixture, and existing run snapshots remain unchanged because this move does not decide them.

## Definition of Done

- The offline contracts and `make verify` pass.
- The Pi manifest and lock, Pi contract tests, model-endpoint tests, `scripts/stage2.py`, and Go model declarations move together in the pull request; no ADR changes.
- The protected areas remain untouched and the non-goals unbuilt, as shown by the pull request's file list.
- The pull request closes bead `coding-harness-r2cn` and its last commit carries `Closes-Bead: coding-harness-r2cn`.
- Special runs: none.

## Open decisions

[DETAIL] O2-1: reading A. The permitted base update covers the test literals only (`GO_SHIPPED`, `GO_SHIPPED_MESSAGES`, `ZEN_SHIPPED`). The `adresse` record in `model-endpoints.yaml` is never changed from a bundle fact: if the 1.9.0 bundle puts a Go wire API on a base other than the record's `basis`, the existing contract that compares the two fails and the build stops under criterion 12, with the two bases reported.

[DETAIL] O2-2: a collision ID is a `-free` id the installed bundle ships. One that neither exclusion list names is preferred. If every bundled `-free` id is named by an exclusion list, the copied declaration drops that id's exclusion entry together with the paid plant — in the copy only, never in `model-endpoints.yaml` — so the contract still proves the paid skip. Criterion 12's stop applies only when the bundle ships no `-free` id at all.

[DETAIL] O2-3: reading B. The words "this contract pins the installed 1.5.0 path" and the assertion message "Pi 1.5.0 must refuse the length finish with exit 1" present the current pin and name 1.9.0 after the move; an assertion message counts as current-pin text. The dated measurement in the same docstring ("Repair measurement — 2026-11-07", what 1.5.0 and 1.2.0 did) stays as history.

[DETAIL] O2-4: one comment for all five ids stands in the `modelle` list where the removed lines stood, naming the five ids, Q-1, Q-6 and 2026-12-10, in the manner of the `longcat-2.0` line. The model-endpoint tests assert that comment; a pull request without it fails them.

[DETAIL] O3-1: reading B. Q-5's intention covers the fifth id: the comment line above the `glm-5.2` terms record keeps its 2026-10-30 observation and cites Q-6, dated 2026-12-10, in place of "kept, marked (kimi-admission Q-3)", as the two mimo comments cite Q-1. The record below it stays byte for byte. The model-endpoint tests assert all three comments; a pull request that leaves the `glm-5.2` comment calling the id "kept" fails them.

[DETAIL] Q-9 (maintainer, 2026-12-10) supersedes O2-4 and O3-1: there is no `modelle` list to carry the one comment, and the three 2026-10-30 comments stay as main has them; the five records are marked `uebersprungen` with the reason (criteria 6, 7, 14).

[DETAIL] A two-hour phase-4 appetite is set as a reversible stop for this bounded move, including repairs; investigation that exceeds it returns evidence to the orchestrator.

[DETAIL] O4-1: **A struck id the 1.9.0 bundle carries again stops the build** (reading B). Q-7 holds the strikes only while the 1.9.0 bundle lacks them; plan step 0 measures that, and a struck id found in the installed 1.9.0 `opencode-go.json` stops the change and goes to the maintainer under AC12. When step 0 confirms all five absent, the orchestrator rewrites the four `grund` texts that name "the Pi 1.8.0 bundle" to name the 1.8.0 and 1.9.0 bundles (plan step 5, the orchestrator's file); an implementation attempt does not edit them.

[DETAIL] O4-2: **Q-7 prevails over the replacement paragraph** (reading B). "Drops" is measured against the Pi 1.8.0 bundle this branch was built on: an id the 1.8.0 bundle carries and that a test asserts or `modelle_terms` declares without an `uebersprungen` mark, absent from the 1.9.0 bundle beyond the five Q-1/Q-6 ids, stops the build and is reported; the paragraph's permission to replace an asserted id covers only an id the 1.8.0 bundle already lacked.

[DETAIL] O4-3: **Q-9 voids the model-list comment sentence** (reading A). There is no `modelle` list since #537; the five records' `uebersprungen` and `grund` lines carry the strike, its answers and its date (AC6), and a pull request without a separate comment naming the five ids is complete.
