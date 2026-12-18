---
title: "ADR 0030 — Focused first reviews calibrate one free second round in shadow"
category: adr
status: accepted
created: 2026-11-10
last_reviewed: 2026-12-04
updated: 2026-12-18
owner: framework-architect
provenance: human-decided
produced_by: {kind: llm-session, name: codex, version: "2026-11-10"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, review-loop, calibration]
---

# ADR 0030 — Focused first reviews calibrate one free second round in shadow

* Status: accepted by the merge of the pull request that carries this file.
  Until that merge, open is proposed and closed is rejected. Amends ADR 0021's
  stage order and clean-round end condition and ADR 0017's review-loop bound;
  supersedes no ADR. Amends no D- or O-number.
* Review: direction stated by the maintainer on 2026-11-07 through 2026-11-24
  (`plans/changes/review-fewer-rounds/decisions.md`, Q-1 through Q-45); later
  answers replace earlier ones (Q-16, Q-19, Q-26, Q-30). This draft adds no answer. Decider:
  maintainer; prepared by Codex. Acceptance is the merge commit, recorded
  nowhere else; the header's review remains pending.
* Date: 2026-11-10; takes effect on merge.

## Context

The current loop sends unfocused reviewers through a free swarm, a Flash
swarm and a paid ladder until clean. Repository observations in this
change's research (2026-11-08: 63 changes, 1,205 rows) show typically 4–8
rounds; successive repairs introduce more defects. Formalities occupied
26% of 296 rows in 14 records measured 2026-11-07 (Q-1).

The public evidence synthesised on 2026-11-09 is mixed on focused reading
and warns that capture-recapture with three correlated reviewers can
underestimate remaining defects. No validated stopping threshold was found.
Q-11 starts with accepted singleton share as the shadow signal and compares
it once with the logged estimators. After ten complete changes the runner
reports the evidence and the maintainer alone ends the shadow period (Q-26).
The winning trigger and threshold are not decided by this draft.

## Decision Drivers

- Find different defect classes in parallel and preserve singleton reports.
- Replace repeated repair/review cycles with a bounded, observable experiment.
- Keep model choice, rounds and limits centrally editable and validated.
- Let the maintainer approve check questions and the later live threshold.
- Retain admission, leak checks, isolation and independent final review.

## Considered Options

- **Continue until clean through the ladder:** preserves current behavior
  but continues successive cycles without measuring missing coverage.
- **Gate immediately on a capture-recapture estimate:** reduces calls but
  treats an uncalibrated, biased estimate as a stopping guarantee.
- **Focused first reviews with a free shadow second round:** increases parallel calls while
  collecting the observations needed before selective re-review is enabled.

## Decision

Chosen option: "Focused first reviews with a free shadow second round", because it follows
the maintainer's answered experiment and avoids inventing its threshold.

1. Five lenses cover spec/scope, hostile input/failure, state/retry/abort,
   tests as evidence and maintainability. Each uses concrete approved check
   questions, not role-play. Formalities become deterministic checks.
2. Each lens has two distinct models, also for a bounded change: the fixed
   `deepseek-v4.1-flash` and one challenger drawn at random, with a recorded
   seed, from the reachable models (Q-30). A text-only change skips the loop
   (Q-19). A sole reviewer of the implementer's family is excluded, and a lens
   seats at most one. A failed seat is retried, then replaced and reported;
   without a candidate the run waits.
3. Merge by union and triage before counting. Preserve raw reports and an
   explicit same-defect grouping; only accepted distinct defects are captures.
   Log singleton share, jackknife and Chao; initially the estimators are
   diagnostic only. A small change has no three-reviewer estimator.
4. In shadow, a full change gets one free second round over the whole diff,
   except when round 1 brought only MINOR findings and all that need a repair
   are repaired (Q-20). Up to three models of distinct families read it
   independently; a shortfall is reported (Q-14, Q-38). A bounded change gets
   none (Q-19). In live mode at least one lens trigger schedules that round,
   never a lens subset. No agent invents a production threshold.
5. The initial central policy has two loop rounds. Round-2 MAJOR/BLOCKERs
   in this change enter one last repair regardless of location; only defects
   in code outside the change may become follow-up work. Tests/security/false
   statements are repaired; clear style fixes accompany a necessary repair
   but never cause one. Matters of taste become named PR limits. The
   orchestrator collects outstanding clear style rows weekly in one clean-up
   bead and its own repair PR.
6. Phase 6 permits the first review and one re-check. At the limit, stop and
   report with a proposal for a named limit, a mechanism repair or stop. Each
   mechanism repair the maintainer then chooses allows one more re-check (Q-31).
   Repeated findings of one mechanism require a mechanism repair. Only at
   night, when all open findings share one mechanism and it was repaired,
   one second re-check is permitted; no further re-check follows.
7. One central validated declaration owns lenses, seating, round order/count,
   trigger/mode/threshold and final-review limit: the `review_loop` section of
   `model-endpoints.yaml`. It can move unchanged into the central configuration
   (`coding-harness-twvx`) later (Q-16). Existing snapshots retain their semantics; fresh runs pin the new
   policy. New/changed files block on new lint/formality checks, stock reports
   only; existing blocking gates retain their contracts. The spec inventories
   every formality and its gate; uncovered ones get follow-up beads.
8. Every reviewer re-checks its rows against the diff before answering. The
   central `finding_cap` (five at the start) limits MINOR rows per answer;
   MAJOR and BLOCKER rows are never dropped. A declaration with one round is
   refused while the mode is shadow, because shadow collects the evidence of
   the second round.
9. The maintainer approved the first scenario-question list unchanged on
   2026-11-10 (Q-13). Only a phase-6 finding not covered by that list warrants an addition; it applies from the merge on
   and is shown with its evidence in the pull request.

## Consequences

- Ten calls in round 1 replace the current first swarm. The free second round
  costs up to three more, giving thirteen calls for a full shadow change and
  ten for a bounded one, before failed-call retries. Quota and wall time must be measured; this ADR
  claims no measured cost saving.
- Missing reviewers cannot silently turn the two-seat experiment into a
  one-seat one. Incomplete/cut input pauses completion with its evidence kept.
- Calibration owes accepted-defect identities, overlap, unique yield, call
  tokens/time and verification/lock-wait evidence; unavailable values say so.
- Check questions, free-round count/diversity and the small-change rule are
  answered; the live winner and threshold belong to the later calibration
  decision, with no automatic promotion from shadow.
- Current doctrine and prompts change together; historical ADRs remain intact.

## Validation

- The change's criterion ledger names fault-sensitive tests for configuration,
  seating, triage, shadow selection, persistence, gates and review limits.
- `make verify` and the decision PR's review hold implementation and current
  documentation to `plans/changes/review-fewer-rounds/spec.md`.
- Subsequent calibration reports compare candidate stopping signals with
  actual round-2 accepted MAJOR/BLOCKER yield at ten completed changes,
  separating small/full changes and reporting unclear evidence honestly.

## Fixed-challenger amendment — Muse Ember 1.1 holds seat 2, 2026-12-18

The maintainer decided on 2026-12-16, in a dialog of the orchestrating
session, that the paid OpenCode Go model `muse-ember-1.1` ("Ember") holds
seat 2 of every lens ("Fester Prüfsitz 2 (Empfohlen)"; the other options shown
were "Nur im Topf für Sitz 2" and "Vorerst gar nicht"). On 2026-12-18, in a
second dialog, he decided that 30 days of retention without training is
enough for that seat and asked for this amendment as a decision pull request
("Ja, vorbereiten"); Ember reviews nothing until this pull request is merged
(`plans/changes/ember-lens-seat/decisions.md`, Q-6 and Q-8; bead
coding-harness-mwzv.10). Ember replaced the free id `muse-ember-1.1-free` in
the Go catalog on 2026-12-16; the free id is gone.

The terms behind it. The Go documentation page
`https://opencode.ai/docs/console/go/`, fetched on 2026-12-17 by a web-fetch
sub-agent and relayed to the orchestrating session, which did not read the page
itself: the privacy table row "| Muse Ember 1.1 | 30 days |" (column "Data
retention") and the note "**Muse Ember 1.1:** No data training: your prompts
and completions are not used to train models. Data is retained for 30 days.
Availability is limited to regions permitted by Meta's Geographic Use Policy"
(`https://ai.developer.meta.com/legal/geographic-use-policy`). The same page
on workspace defaults: "By default, paid endpoints that train on request data
are blocked, and allowed regions are Europe & United States." Not confirmed by
the page: who hosts the model (the page names no hosting provider) and its
request allowance (the page names no per-model request count; the value in
`model-endpoints.yaml`, 165,000 requests per five hours, is the maintainer's
reading of the Go console on 2026-12-16).

Decision 2 now reads: each lens has two distinct models, also for a bounded
change: the fixed `seat1_model` and one challenger drawn with a recorded seed
from the reachable members of the declared `challenger_pool`. A pool of one
model fixes the challenger; while that model is not reachable or not admitted,
the lens's substitutes take seat 2 in their declared order, and the seating is
reported as before. The challenger is `muse-ember-1.1` from the pull request
that seats it on. Unchanged: a sole reviewer of the implementer's family is
excluded, a lens seats at most one, a failed seat is retried, then replaced
and reported, and without a candidate the run waits. Decision 7 is unchanged:
the declaration owns the seating, so a later swap of seat 2 is one line of
`review_loop.challenger_pool`.

Consequences named to the maintainer and accepted:

- Ember reads the worktree with the read tools, as every paid seat does (ADR
  0021, decision 4); its data are kept for 30 days by the provider, and it is
  not used for training. ADR 0021 needs no amendment for this: Ember is a paid
  model with a dated terms reading and a cost value.
- Availability is limited to the regions Meta's Geographic Use Policy permits;
  a call outside them fails like any unreachable seat, and the substitutes
  take over.
- The shadow calibration compares the fixed seat 1 with one fixed challenger
  instead of a random challenger among many; its per-model shares say so.
- Ember's noise is measured before anything is tuned: after five changes its
  accepted and rejected rows are counted, and `finding_cap` stays 5 until then
  (`plans/changes/ember-lens-seat/decisions.md`, Q-3).

This amendment decides the seat and accepts the model's terms; its record in
`model-endpoints.yaml` stays marked skipped until the seat is built. Seating
it is its own step, after this amendment is merged: the review policy
validator accepts lens substitutes outside a one-member pool; the Pi contract
admits a rung that the pinned Pi does not ship under `opencode-go` (Pi 1.9.0
ships `muse-ember-1.1` only under the provider `meta`), or the pin moves to a
Pi that ships it; the skip mark is lifted; and `challenger_pool` then names
`muse-ember-1.1` (`plans/changes/ember-lens-seat/spec.md`). Until that step
merges, seat 2 keeps its random draw and Ember sits on no seat.

Status: proposed until the pull request of change `ember-lens-seat` that
carries this section merges; it takes effect with that merge.
