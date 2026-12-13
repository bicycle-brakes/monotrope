---
title: "Decisions — research-dispatch-exit-race"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-9yjt
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — research-dispatch-exit-race

## SKIP · interview

status: skipped
reason: bounded test bug with a fixed scope in the bead — `tests/test_stage2_research_dispatch.py::test_security_exit_overrides_incomplete_exit` failed once on 2026-11-25 inside a full `make verify` under machine load and passed three direct reruns; the bead asks for the timing assumption to be fixed at its root. The maintainer made the timing-dependent tests rank 10 of night run 2026-12-11-a on 2026-12-11 ("Wackelige Tests reparieren"); no choice is left for an interview. If the exploration finds the cause in production code and not in the test, the lane parks and the question goes to the maintainer.

## Scope after the exploration — settled by the orchestrator (2026-12-12)

The exploration (job 20261212T005749Z-e2c37a, read only, nothing run) names the likely cause in the test: the gate of slot `bad` waits 0.2 seconds of wall-clock time and then stops the stage; when the child of slot `fails` has not exited by then, the dispatcher records it as `cancelled` and the test's assertion `outcome == "failed"` fails.

- **This change is the test only.** The gate of `bad` waits for the slot `fails` to reach its terminal state instead of for a fixed time. `scripts/stage2_research_dispatch.py` is not touched.
- **The failure rate under load is not measured in this change.** The bead asks for it; one observation from 2026-11-25 is all there is, and three test jobs under load beside a night run would disturb the other lanes. The pull request says so.
- **Not decided, for the maintainer:** the dispatcher records a child that exited by itself shortly before a stop as `cancelled`. Whether such a child should keep its own outcome is a question about production behaviour; it goes into the handover and the bead, not into this change.

## Flash spec round — settled by the orchestrator (2026-12-12)

Nineteen rows of the cheap first round (deepseek-v4.1-flash, five passes), all taken; they fall into five groups. Each settlement stays inside the bead's text and the scope settled above; the Opus round reviews the result. Nothing here was run.

- **FS-1 · what the test waits for (F1-1, F2-1, F3-1, F4-2, F5-1):** the dispatcher's recorded outcome, not the child's exit. The test passes `on_terminal` to `dispatch()`; when it is called for the slot `fails`, it sets an event, and the gate of `bad` waits for that event before it returns its blocked verdict. The spec says "the dispatcher has recorded the outcome of `fails`" in place of "reaches a terminal outcome".
- **FS-2 · the shape of the test stays (F1-2, F2-3, F4-3):** both slots stay on the same provider, the dispatch call keeps its arguments apart from the added `on_terminal`, the gate of `bad` still runs while `fails` is in flight, and the fixed `time.sleep(0.2)` is removed. The evidence for these four points is the diff; the spec says so.
- **FS-3 · the bound (F1-4, F2-6, F3-2, F4-1, F5-2):** the gate waits at most 30 seconds, far above a child's start-up and exit under load, and records whether the event arrived. It returns the blocked verdict in both cases, so `dispatch()` always ends. The first assertion after `dispatch()` is that the event arrived; an expired wait therefore fails the test with that assertion's message and cannot pass. The change adds no test of the expiry itself; the evidence is the diff.
- **FS-4 · what the criteria are evidence for (F1-3, F2-2, F2-4, F2-5, F4-4):** the order "recorded, then refused" holds by the structure of FS-1 and is shown by the diff; no assertion observes the moment of refusal. The assertions `outcome == "failed"` for `fails` and `exit_code == 2` are kept unchanged; their criteria say "kept" and are refuted by a diff that removes or weakens either.
- **Superseded in part on 2026-12-12 by Q-1 below:** "This change is the test only", the third point of the scope above.
- **FS-5 · ADR 0020 (F5-3):** the spec lists `docs/adr/0020-phase-1-research-swarm.md` as read, not changed. Row F5-3 cites its decision 9: a security refusal stops and reaps active children and retains their evidence as cancelled, and exit 2 takes precedence. This narrows the question for the maintainer noted above: a child that is still running at the stop is `cancelled` by that decision; open is only the child that had already exited by itself when the stop was seen. The ADR's text was not re-read by the orchestrator; the wording is the row's.

## Q-1 · What the dispatcher records for a child that had already ended when a stop is seen

asked: 2026-12-12
answer: '"Zählung korrigieren"'
answered_by: maintainer
status: answered
context: |
  Topic: the research dispatcher records a child that exited by itself shortly before a stage stop as `cancelled` (bead coding-harness-xynp; review row L3-2).
  Intention: the recorded outcome of a slot says what the child did.
  Today: `supervise` in `scripts/stage2_research_dispatch.py` signals and records `cancelled` whenever the stop flag is set after its last wait, also when the child has ended meanwhile; this change had kept production code untouched.
  Repository change: a child that had already ended by itself before the stop keeps its own outcome; the change now covers `scripts/stage2_research_dispatch.py` and a test of that case, gets a new spec and a new spec review, and closes coding-harness-xynp too. A child still running at the stop stays `cancelled` (ADR 0020, decision 9).
  Architecture change: none.

Answered on 2026-12-12 in the window of the watch session claude-mp and relayed by it; the night session had received it by 12:49 UTC and did not hear it itself. The answer goes against the recommendation the night session had given, as the watch session stated.

In the context of a slot outcome that could say `cancelled` for a child that had finished, facing a choice between leaving production code alone and correcting the record, we decided to let an already ended child keep its own outcome (maintainer, relayed by the watch session, against the night session's recommendation), so that the record shows what happened, accepting a wider change with a new spec and spec review. — 2026-12-12

## Opus round of the widened spec — settled by the orchestrator (2026-12-12)

Three rows (SR-1 to SR-3), all taken, within the maintainer's answer Q-1 and by the narrower reading where it left room. Nothing here was run.

- **FS-6 · when a child has "already ended" (SR-1):** its process has exited and its output closes within one further tick of the dispatcher's wait. A leader that has exited while something in its group still holds the output open counts as still running and is stopped and recorded `cancelled`, as today and as ADR 0020, decision 9, asks.
- **FS-7 · cleanup and output (SR-2):** nothing new is built. The `cancelled` path stops, reaps and collects output as today; the path that records the child's own exit is the existing normal-exit path, which signals nothing.
- **FS-8 · the test (SR-3):** a required criterion. A stand-in process whose first wait times out after it has exited, with the stop set, is recorded `ok` or `failed` with its return code and output; the counterpart whose output does not close is recorded `cancelled`. Both fail on the current dispatcher or on a build that ignores FS-6.
