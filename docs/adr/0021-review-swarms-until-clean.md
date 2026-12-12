---
title: "ADR 0021 — The review loop runs until a clean round: a free swarm first, then the ladder"
category: adr
status: accepted
created: 2026-10-14
last_reviewed: 2026-10-16
updated: 2026-12-10
owner: framework-architect
provenance: human-decided
produced_by: {kind: llm-session, name: codex, version: "2026-10-16"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, stage-2, review-loop, opencode-go, swarm]
---

# ADR 0021 — The review loop runs until a clean round: a free swarm first, then the ladder

* Status: accepted by the merge of the pull request that carries this file.
  Until that merge, the pull request's state is the decision's state: open
  is proposed, closed is rejected. Amends ADR 0011 decisions 3 and 8 and
  ADR 0017 decision 6; supersedes no ADR. Amends no D- or O-number.
* Review: the maintainer chose the direction in Q-1 through Q-8 on
  2026-10-14 and corrected free admission, the Flash round, live refresh and
  configurable selection in Q-9/Q-10 and the addenda of 2026-10-16
  and paid retention, free exclusions and replacement routing in Q-11 to Q-13
  on 2026-10-17 (`plans/changes/loop-until-clean/decisions.md`). Acceptance
  is the merge commit, recorded nowhere else; the header's review remains
  pending · Decider: maintainer · prepared by Codex through stage 2.
* Date: 2026-10-16 · takes effect on merge.

## Context

The loop currently stops at three rounds (ADR 0011 decision 3; ADR 0017
decision 6). It refused a needed fourth round in the first night run
(`docs/journal/handover/2026-10-12-night-run-first-rehearsal.md`, section 4).
A clean first round still admits round 2, and each round calls one model
(`plans/changes/loop-until-clean/research.md`, exploration at `e0cea42`,
2026-10-14). This does not meet the request to review until clean or the
implementation-review swarm decision.

On 2026-10-16 the maintainer clarified that all free Go models found by the
run's check enter automatically, and that the three named Flash models
review together after the free swarm. These answers replace the earlier
draft's undeclared-free-model exclusion and sequential Flash interpretation.
The existing ADR answer names this amendment as 0021.

The repository-pinned Pi and its isolation remain ADR 0019's launch path.
The final decisions addendum of 2026-10-16 (after `a0d5bc8`) records a
corrected Pi 1.2.0 source reading: `core/remote-catalog-provider.js` obtains
models from `pi.dev` and caches them for four hours;
`package-manager-cli.js` forces refresh through `pi update --models` (the
flag spelling the pinned CLI measures in phase 4).
The maintainer requested live retrieval and retained Pi's catalog after
its distinction from Go's own endpoint was explained. They also requested
easy later changes to the free-model rule. Catalog membership still does
not measure whether a model call is actually billed free.

## Decision Drivers

- End on a review with no accepted findings rather than a fixed round count.
- Honor the free-first and parallel-three-Flash order the maintainer stated.
- Bound paid review by declared models without repeating the final rung.
- Admit unread terms only for the diff-confined discovered free class.
- Refresh the catalog live before each fresh run and keep selection editable
  through an ordinary configuration PR.
- Escalate when repairs keep generating findings, and retain the existing
  declaration, leak, row-decision, verification and release guards.

## Considered Options

- **Free swarm, paid Flash swarm, then single paid rungs until clean:** the
  chosen order provides cheap parallel views before successive paid views;
  merging members and retaining stage history add runner state.
- **The three Flash models alongside the free swarm:** would guarantee paid
  Flash review even on a clean free result; Q-10 chose separate rounds.
- **Only manually declared free models:** would require a repository edit
  for each new offer; Q-9 instead chose automatic discovered membership.
- **Higher fixed cap or repeating the last model:** simpler scheduling, but
  either recreates the arbitrary stop or removes the chosen ladder bound.

## Decision

Chosen option: "Free swarm, paid Flash swarm, then single paid rungs until
clean", because it implements the maintainer's recorded answers, including
the corrected order and automatic free admission.

1. **Clean ends the loop at every round number.** A completed round is clean
   once every row is decided and none has Status beginning `taken` or
   `fixed`; no rows or all rejected rows count. A clean free round ends the
   loop before any paid review. This amends ADR 0011 decision 3's compulsory
   second round, three-round cap and special round-3 admission rule.
2. **Round 1 is the discovered free Go swarm.** Before each fresh loop run,
   the runner forces `tools/pi/pi update --models` in its scratch agent
   directory, then reads `tools/pi/pi --list-models` there. Failed/timed-out
   refresh refuses before listing or model calls; no stale-cache fallback.
   The YAML rule holds provider (initially `opencode-go`), id suffix
   (initially `-free`), and include/exclude lists with date and reason per
   entry. Include only ids present under the configured Go provider in that
   catalog; exclusions win. Never admit provider `opencode` (Zen). All
   selected ids enter without individual declarations; no free id/suffix
   literal belongs in runner code. Invalid rules, unreadable/empty selection
   or failed listing refuse the run. Record UTC check time, source `pi.dev`,
   Pi version, rule, catalog and selected ids. Changes apply to fresh runs
   through an ordinary YAML PR. State the live intermediary and unmeasured
   free billing explicitly.
3. **The free class is declared and confined.** The endpoint entry declares
   this class and the accepted unread retention/training terms (Q-8/Q-9).
   Admission requires membership in this run's discovery plus the free-only
   purpose; it does not relax generic paid or interactive model declarations.
   Only implementation source/test diff hunks reach these calls, with no
   repository-reading instructions, tools, context loaders or whole-worktree
   prompt. Existing per-call declaration and leak checks remain mandatory.
4. **Round 2 is the parallel paid Flash swarm; later rounds go cheapest first.**
   The Flash swarm is a hand-kept list (`flash_swarm`) of eligible paid
   models; the runner never changes it, and prints a notice (and writes one
   record line) when it is not the three admitted models with the highest
   `anfragen_5h`. The paid ladder is a set (`modelle`): the runner orders it by
   a declared cost value, `anfragen_5h` in each model's `modelle_terms` record
   (the Go page's "Estimated requests", Go column, requests per 5 hours, with
   its reading date and source), descending, ties by id; a model without the
   value goes last and is named on stderr and in the record (maintainer,
   2026-10-17, Q-13, replacing the hand-ordered list). Later rounds take one
   eligible model at a time in that order, Flash members excluded while they
   are in the swarm. When a Flash member fails (nonzero exit, timeout, empty
   answer), the runner calls the cheapest admitted ladder model that is not in
   the round and not consumed, on the same paid prompt; if that one fails,
   the next, each model at most once, until one answers or the ladder is
   spent. A replacement is consumed: it is no later rung. Each swap is written
   `<model> failed: <reason>; replaced by <model>` in the loop record and
   printed on stderr; the reason carries the last line of Pi's standard
   error. The configuration holds ids and cost values; all paid calls retain
   the existing read tools. Q-10 replaces Q-5's round number without changing
   parallel Flash review. The free stage selects only ids in the freshly
   fetched `opencode-go` overlay of the forced refresh, not ids only Pi's
   shipped list carries.
5. **Paid terms are read before admission.** Record dated retention/training
   readings for paid models. Retention is read and recorded;
   training must be "Not used".
   Skip and name in the handover any whose terms cannot be read or permit
   training. Q-11 admits the 30-day readers by the maintainer's decision of
   2026-10-17; retention alone does not exclude them (amending Q-7).
   No address/model substitution follows
   a refused id. An empty eligible Flash stage is named and skipped without
   completing an empty review round.
6. **Each swarm produces one decided round and one repair batch.** Calls
   run concurrently in separate scratch environments; one parent merges
   rows into unique ids with their actual reviewers and names failures.
   A partially successful swarm stands with that limitation visible; an
   all-failed swarm completes no round. Explicitly rejected duplicates remain
   visible. The orchestrator decides and repairs before another review,
   requiring `make verify` green after repair as today.
7. **The repair brake and ladder bound are distinct escalations.** Two
   consecutive rounds each having accepted findings all caused by repairs
   (Origin `fix-r`) stop and go to the maintainer (Q-3). Exhausting eligible
   stages with accepted findings also stops and reports to the maintainer
   (Q-6); no final-model repeat follows. A fixed row still counts as taken:
   ADR 0017 decision 6 keeps that rule and loses only its three-round limit.
8. **The call bound replaces ADR 0011 decision 8's three-call assumption.**
   Per completed loop run there is at most one review call per discovered
   free member and one per eligible paid model: with all nine paid models,
   at most eight completed rounds and F + 9 member calls, F being the run's
   free count. Skipped paid members shorten this bound. Failed attempts and
   separate compatibility probes are audited additional calls, not included
   in that completed-run bound; no new money cap is claimed. Prices and
   subscription limits remain sourced in the endpoint entry.
9. **Release preserves admission history.** Snapshot membership/stages and
   completed-round state survive transfer to findings and deletion of the
   external record. Neither release nor edited configuration resets the
   clean stop, repair brake or consumed stages. The phase-6 verdict still
   precedes release; the reviewer's own session never repairs.

## Consequences

- A clean free result may end review without any paid reviewer; this is
  explicitly accepted in Q-10. A partial swarm result can also be clean,
  with failed members named rather than presented as successful coverage.
- New free Go models can receive implementation diffs under unread terms
  immediately. This exception does not authorize broader repository input,
  Zen models or paid models on unread terms. Since the settled-record
  amendment of 2026-12-10 it also covers one bounded extract of the change's
  settled record (criteria, `[DETAIL]` lines, non-goals, slice cuts).
- The loop can cost more than three single calls. Its finite paid membership
  bounds a completed pass, while the changing free catalog determines F;
  failed attempts, probes and subscription consumption remain visible.
- The runner owns free discovery and history; the orchestrator owes paid
  terms readings, row decisions, green repair checks and skipped-model
  handover notes. The live Pi catalog is an intermediary rather than Go's
  own endpoint, and cannot promise actual free billing. Rule changes remain
  configuration edits; in-flight runs retain their original snapshot.
- Live doctrine and tests move together. Older ADR bodies remain historical;
  their round-budget text is read with this amendment.

## Validation

- The change's `plan.md` criterion ledger maps all 16 criteria to tests,
  including concurrency, forced live refresh, configurable Go admission, real pinned-Pi loopback
  confinement, terms exclusion, both swarms, stops and release continuity.
- The verification commands in that plan and `make verify` must pass.
- Phase 4 records terms readings/skips, compatibility-probe evidence and the
  change's own new review-loop result with their commits in the decision PR.
- Merge, not this draft or its pending review header, makes the amendment
  effective; no maintainer answer is written by the drafting agent.

## Q-16 amendment — availability before a fresh run, 2026-10-17

The maintainer answered "ja" to general availability preflight on this
decision PR, deferring the individual MiMo replacement (decisions.md Q-16).
For new runs whose endpoint enables `availability_preflight`, this replaces
decision 4's hand-kept Flash membership and extends decision 9's snapshot.

Before review, the runner refreshes Pi's catalog and makes actual tool-free
probes of admitted candidate models. The orchestrating Claude Code or Codex
session reports the timestamp, failures/skips and selected ladder in its
main conversation before acknowledging the report id to the review command.
The runner checks acknowledgment and input-bound freshness; it cannot verify
the UI display. The selection uses reachable admitted models only: up to
three cheapest paid models form the Flash swarm, then the remaining paid
models review one per round. Unknown terms or costs confer no admission;
the free Go class retains its existing diff-only exception. Provider addresses
and existing wire-API skips remain unchanged.

Preparation has no repository input and no tools, runs the normal per-call
declaration/leak checks, and is audited. Each probe is bounded to 60 seconds;
ordinary call failures are reported without suppressing later checks.
A leak BLOCK stops the preparation. Respect declared temporary exclusions
without probing; GLM stays excluded until 2026-10-21T20:34+08:00.

The external preparation receipt is valid for 900 seconds and bound to the
worktree, configuration and diff. Changed inputs, expiry or a failed new
preparation invalidate it. No reachable candidate means refusal, never a
clean round. Existing or released runs cannot be prepared again: their
snapshot, clean stop, repair brake and consumed stages stay binding.
Declarations without the new rule retain legacy compatibility.

Cost consequence: preparation adds one actual request per tested candidate,
even when the first review round will be clean. A successful probe proves
point-in-time reachability only; it does not prove review quality, free
billing or later availability. Selection and failed/skipped probes are
preserved in the run snapshot. This expansion requires renewed validation
and independent review; the earlier phase-6 verdict covers the old scope.

## Restart amendment — the maintainer restarts a completed loop, 2026-10-21

The maintainer decided on 2026-10-21, in the conversation of the night run,
that the review loop of the change `research-swarm` is to be restarted
explicitly. That loop ended on 2026-10-15 with a clean round 2; sixteen
phase-6 rounds have changed the code since, and its free stage refused at
the time. Decision 9 left no way to run the swarm again on that change.

Decision 9 holds for every reset an agent, a release or an edited
configuration could cause. In addition, the maintainer — and only the
maintainer — may restart a completed or stopped loop of a change with an
explicit runner command that names a non-empty reason. The command writes
the restart, its date and the reason as a runner line into `findings.md`;
every earlier round, row, snapshot and release stays there unchanged. The
next `review-loop` after it is a fresh run: availability preparation where
the endpoint enables it, the free swarm, the Flash swarm, then the ladder.
Its round numbers continue after the previous run's last round, so no loop
row id repeats; the clean stop, the repair brake and the consumed stages are
read from the rounds after the restart only.

An agent never issues the restart on its own judgment; it runs it only when
the maintainer asked for it in the conversation, and names that request in
the reason. A restart does not remove the phase-6 order: the new run's rows
are released after a new phase-6 verdict, as before.

Cost consequence: a restart pays for a second full run, including the
availability probes. The command and its tests are their own change (bead
coding-harness-0xjr); until it exists, no loop is restarted by hand.

## Consumed-ladder amendment — the next step after the last stage, 2026-11-20

The maintainer decided on 2026-11-20, in the conversation of that day's run,
that a consumed ladder no longer stops the lane for a question. Decision 7
said that exhausting the eligible stages with accepted findings stops and
reports to the maintainer. In the night runs of 2026-11-19 and 2026-11-20
that stop held two lanes (slip-counter, findings-per-model) until the
orchestrator applied the maintainer's answer by hand; a run's history cannot
be reset, so a new loop run was never an option.

Decision 7 now reads, for this case: when every eligible stage of a run is
consumed, at least one review round completed in that run, and the last
round was not clean, the loop ends without a further round and names the
next step. While a taken row of that round is open, the next step is the
repair of those rows; once every taken row is fixed, the next step is the
phase-6 review, which checks that last repair through its full `make verify`
and the reviewer's read of the whole diff. This holds also when the loop's
diff was cut at the line bound, because phase 6 reads the complete diff in
the worktree (`decisions.md` Q-5). Amended 2026-12-09 (change
`review-scoped-recheck`; in force with the merge of the pull request that
carries this amendment): the first phase-6 review after a consumed ladder reads the
whole change; a later re-check follows the scope rule of ADR 0017 decision 5
(the whole change unless every row of the preceding block is exactly `MINOR`
and the repair range can be established), and the fresh full `make verify`
precedes every phase-6 call. The next-step instruction does not change. When zero review rounds completed in the
run (total stage outage), the loop still stops and reports to the maintainer
instead of skipping phase 4b (`decisions.md` Q-4). No final-model repeat
follows, as before.

Unchanged: the repair brake of decision 7 (two consecutive rounds each with
accepted findings all caused by repairs, Origin `fix-r`, stop and go to the
maintainer) and every other stop of this ADR. The amendment changes where a
consumed ladder leads, not when the loop stops.

The runner carries the rule (house rule 9): `review-loop` ends such a run
with exit 0 and one line on standard output, `next: repair <change>` or
`next: review <change>`, and does not start either verb itself (bead
coding-harness-hwll, change `ladder-next-step`, its `decisions.md` Q-2).
Until that change merges, the orchestrator applies this amendment by hand,
as `AGENTS.md` states.

## Lane-driver amendment — a local driver starts the named next step, 2026-11-24

The maintainer decided on 2026-11-24, in the interview of change
`advance-verb` (bead coding-harness-z40g, its `decisions.md` Q-1, Q-4, Q-10,
Q-15, Q-20, Q-22 and Q-26; Q-27 of 2026-12-03 for the launcher), that the next step the runner names no longer
waits for a hand start. In the night run of 2026-11-24 lanes waited between
03:20 and 08:00 for a person to start a step the runner had already named.

The consumed-ladder amendment above said that the runner names the next step
and "does not start either verb itself". That stays true of the runner. What
changes: a separate local driver, `python3 scripts/lanes.py advance`, reads
the runner's next-step instruction (`next.json` beside the loop record,
written by change `ladder-next-step`, bead coding-harness-hwll) and starts
the named step through `scripts/jobs.py start` (ADR 0026) and waits for it, so
every step keeps its own leak check, verify admission, locks and stops. The
driver never decides the next step; the runner stays the one decider.

The driver may start only these six verbs: `repair`, `review`,
`review-loop`, `release-loop`, `prepare-loop` and `implement`. Adding a verb
needs a further amendment of this ADR. The lists of allowed and
verify-bearing verbs and the two step limits (verify-bearing steps per lane,
initially 2; all steps per lane and call, initially 6) stand in one central
setting, `lane-driver.yaml`. The lanes it works on stand in one
machine-local, schema-validated `lanes.json`, written only by `lanes.py`. No
external input (webhook, label, comment, branch name) ever starts a step.

Unchanged: every stop of this ADR, the repair brake of decision 7, the
restart authority and the total-outage stop. A failed or killed step, a hand
step and an invalid instruction or worktree stop the lane with a park mark
the orchestrator clears; a runner refusal (exit 2) stops the lane for that
call without one.

Status: proposed until the pull request of change `advance-verb` merges; it
takes effect with that merge, and no part of it applies before
`ladder-next-step` has merged.

## Settled-record amendment — a free round may read what is already decided, 2026-12-10

The maintainer decided on 2026-12-10, in an interview in the watch session's
window of night run 2026-12-09-a, that a free review round may carry the full
extract of the change's settled record, the same as a paid round (bead
coding-harness-hf4f, its notes of 2026-12-10). Decision 3 confined a free call
to the implementation diff alone, with nothing else in its prompt
(`prompts/04b-review-loop.md`).

The reason is measured, not assumed. Over the `findings.md` of eight lanes
read on 2026-12-10 (297 loop rows), 59 rows were rejected; by a keyword
grouping of their reasons, not read row by row, 32 of them reported a point
the spec, a decision or an ADR already settles. A reviewer who never sees the
settled points reports them again, and each such row costs a hand rejection.

Decision 3 now reads, for the prompt of a free call: besides the bounded
implementation diff, the prompt may carry one bounded extract of the change's
settled record — its acceptance criteria, its `[DETAIL]` lines, its non-goals
and its named slice cuts — ahead of the diff, as a paid round's prompt carries
it. Unchanged: no tools, no repository-reading instructions, no context
loaders, no whole-worktree prompt, and the per-call declaration and leak
checks. The extract is text the runner assembles from the change folder; the
free model never reads a file itself. The same holds for the free second round
of ADR 0030 decision 4, once that ADR is merged.

The extract holds at most 300 lines. Above that, the runner cuts it at whole
items, in the order acceptance criteria, `[DETAIL]` lines, non-goals and slice
cuts, and says in the prompt that it was cut. Every free model the loop already
admits receives it; there is no second admission list. Both rules are the
maintainer's answers Q-4 and Q-5 of 2026-12-10
(`plans/changes/adr-0021-free-round-record/decisions.md`).

Consequence named to the maintainer and accepted: spec and decision text of a
change now goes to free models whose retention and training terms are unread
(the exception of decision 3 and of the Consequences below widens from code
hunks to that text). The leak check still runs over every prompt before the
call, and a `BLOCK` stops it.

This amendment decides only what a free prompt may hold. Building the extract
and putting it into both prompts is its own change (bead coding-harness-hf4f,
part 1), started after this amendment is merged; until then a free round keeps
reading the diff alone. Counting rejections by cause (part 2 of that bead)
follows the ten shadow changes of bead coding-harness-3rtn (maintainer,
2026-12-10).
