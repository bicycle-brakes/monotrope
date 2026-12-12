---
title: "Research — admit-hy4-flash"
status: draft
implementation_status: none
date: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-3q2e
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-11", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# admit hy4 flash — Research

No research swarm ran: this is a declaration-only decision pull request on a
human-decided file, written by hand like go-terms-renewal (#545). The readings
below are the evidence for the `hy4-flash` record.

## Topic (bead coding-harness-3q2e)

> Maintainer 2026-12-11 (relayed by the watch session, verbatim): 'nutzt hy4 flash für den 3 platz'. mimo-v2.6-pro is switched off in the Go workspace (403 model access disabled, measured 10:20Z and 10:25Z). There is no fixed third seat: flash_swarm is never read (tests/test_model_registry_admission.py:663); the Flash swarm is the three cheapest reachable admitted paid models. Change: model-endpoints.yaml, opencode-go modelle_terms entry for hy4-flash (purposes as mimo-v2.6-flash; retention 0 days from the Go privacy table read 2026-12-11T10:26:55Z; training and anfragen_5h read with curl as in go-terms-renewal), model_families tencent, review_loop challenger_pool, free_pool and lens substitutes. Decision PR (human-decided file); the maintainer enqueues. Risk: Pi's shipped catalog (read 2026-12-11 10:18Z) lists hy4, hy4-flash-free, hy4-preview but not hy4-flash.

## Readings — 2026-12-11

All web readings by the watch session with curl; the Pi and code readings by
the night session.

- **Retention.** Go page https://opencode.ai/docs/go, privacy table, row
  "Hy4 flash | 0 days", read 10:26:55 UTC. No end date is stated, so the record
  is valid for 30 days from the reading (ADR 0022): `valid_until: 2027-01-10`.
- **Training.** The console page https://opencode.ai/console/go loads
  `/console/_build/assets/go-Cunt02iX.js` (sha256
  4507accda12d68a7410baa90e186dd08ba6969c66c614ec00ddc50b41e243b73, 74,396
  bytes), read 10:49:53 UTC. Its catalog entry: id `hy4-flash`, name
  "Hy4 flash", canonical_id `tencent/hy4-flash`, release_date 2026-11-30,
  `training:!1` (false), `zdr:!0` (true), `limited_regions:!1`, input price .07,
  cache read .003, output price .281, base_url
  https://opencode.ai/inference/go/openai/v1.
- **Request allowance.** The estimated-requests table in the same script:
  `hy4-flash` 60700 requests per 5 hours in the Go column (go-plus 121000,
  go-teams 63700); the landing table `landing-go-allowance-C1ZiJMm6.js` gives
  the same Go value. It is the highest `anfragen_5h` in the Go list (next:
  `deepseek-v4.1-flash` 43330), so the runner orders it first among the paid
  models.
- **Pi catalog.** `tools/pi/pi --list-models` in the pi-pin lane
  (`@earendil-works/pi-coding-agent` 1.9.0) lists `opencode-go hy4-flash` and
  `opencode-go muse-ember-1.1-free`. origin/main pins 1.5.0, whose catalog in
  today's runs listed `hy4`, `hy4-flash-free` and `hy4-preview` but not
  `hy4-flash`. The record takes effect once Pi 1.9.0 is pinned
  (coding-harness-r2cn).
- **Workspace.** The maintainer's model-access screenshot of 2026-12-11 shows
  `hy4-flash` switched on and `mimo-v2.6-pro` switched off.
