---
title: "Spec — terms-date-in-tests"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-r5nb
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, tests]
class: bounded
appetite: 2
adr_files: []
---

# Spec — terms-date-in-tests

Tests that need model admission do not age into failure when real data terms expire (bead coding-harness-r5nb). Research: `research.md`. Decisions: `decisions.md`.

## Problem

The research records a measurement on 2026-12-14: three swarm tests failed with the terms date set to 2026-12-15 after a real model's terms expired; the explorer did not reproduce it. The swarm fixture replaces terms for its usual seats, but three tests select another model after that replacement, leaving its real expiry in use. The research did not establish whether other tests share this dependency.

## Acceptance criteria

1. When a test needs a model admitted, its result does not depend on a real expiry date in `model-endpoints.yaml`.
   *Refuted by:* Moving a real expiry earlier changes that test's admission result while its controlled test date and other inputs stay fixed.
2. When a swarm test selects a model whose terms still come from the real declaration, a guard test fails.
   *Refuted by:* Restoring the real terms of a selected model in the test fixture leaves the guard green.
3. When the tests that read the real declaration run with the terms date after every real expiry, they pass without weakening tests that deliberately check expiry boundaries.
   *Refuted by:* An applicable test fails because real terms expired, or an expiry-boundary test loses its before, on, or after expiry assertion.
4. When a test checks the real declaration itself, its checks remain independent of today's date.
   *Refuted by:* Advancing only today's date changes the result of a declaration-content check.

## Non-goals

- Renew real model terms, alter admission or change production clocks.
- Remove or weaken expiry-boundary coverage, or replace checks of the real declaration with synthetic data.
- Change test purposes unrelated to terms expiry.

## Protected areas

Production scripts, `model-endpoints.yaml`, and the admission rule in `docs/adr/0022-paid-model-terms-expire.md` remain untouched: the fault is in test dependencies, not the rule.

## Definition of Done

- `make verify` green, and the controlled future-date run in `plan.md` passes.
- This spec, `plan.md` and the changed tests move in the same pull request; no ADR.
- The pull request's file list shows protected areas untouched and non-goals unbuilt.
- The pull request closes bead `coding-harness-r5nb` and its last commit carries `Closes-Bead: coding-harness-r5nb`.
- Special run: record the future-date run and its commit in the pull request.

## Open decisions

[DETAIL] The phase 4 appetite is two hours including repairs: this bounded test-only investigation needs time to check the unclosed set of readers, and the limit is reversible.

[DETAIL] Use a controlled terms date after the latest real expiry but before the synthetic baseline expires, computed from the declaration at verification time: this exposes real-date dependencies without aging the synthetic fixture.
