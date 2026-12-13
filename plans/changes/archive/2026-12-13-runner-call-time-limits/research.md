---
title: "Research — runner-call-time-limits"
status: accepted
implementation_status: done
date: 2026-12-10
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.7
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-10", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# runner call time limits — Research

## Topic (bead coding-harness-yv9i.7)

> Class: bounded. Cut 2 of 4 towards the first usable headless night (maintainer decisions D7 and D9, 2026-12-09, handed over from a read-only Antigravity /grill-me session checked against origin/main e3dcb4a58). The handing session read that on e3dcb4a58 the model calls in scripts/stage2.py run without a timeout: run_codex() for draft, implement, repair and review, and run_work_model() for explore, draft, implement and repair. Scope: every such call gets a finite, configurable limit. Defaults: 30 minutes for explore, draft and review; 60 minutes for implement and repair. A call stopped by its limit is recorded as timed out, not as an ordinary failure. Related: coding-harness-phop (every runner time limit in one checked configuration) takes these limits in; the outer job safety cap of 90 minutes and the 20-minute agent turn belong to the supervisor core, not to this bead.

Stage-2 call, 2026-12-10: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1521 files, 7392 commits, 12 rules.

## Runner exploration — 2026-12-10

The research is complete. Below is the prose for `research.md`. I have not edited any file; the runner writes the artefact.

## What exists today

**The topic and its source.** `research.md` (bead `coding-harness-yv9i.7`, class `bounded`) carries the scope. It comes from maintainer decisions D7 and D9 of 2026-12-09, recorded in `docs/journal/handover/2026-12-09-late-evening-night-supervisor-grill-me.md` under "Settled design decisions". D7 sets the defaults: 30 minutes for explore, draft and review, 60 minutes for implement and repair, both for `run_codex()` and `run_work_model()`. D9 names this as slice 2. The same handover states the decisions are "not yet persisted into Beads or code". The 20-minute supervisor agent turn and the 90-minute outer job cap are assigned to the supervisor core, not to this bead.

**The unbounded calls, in `scripts/stage2.py`.**
- `run_codex()` builds the argv and calls `launch(command, ctx.root, foreign_env({}), secret)` with no timeout argument. The signature has no timeout parameter at all. `launch()` with neither `timeout` nor `deadline` runs `subprocess.run` with no bound.
- `run_work_model()` accepts `timeout: float | None = None` and `limit: str | None = None` and forwards them to `launch()`. Its default is unbounded.
- Call sites of `run_work_model()` that pass no timeout:
  - the explore path (after `begin_work_call(ctx, "explore", …)`; the enclosing function name was not read);
  - the draft attempt loop (`run_work_model(ctx, prompt, endpoint, writable=True, key=key)`; enclosing name not read);
  - the implement/repair attempt (`run_work_model(ctx, prompt, endpoint, writable=True, key=credential)`, inside the attempt code that also calls `run_codex`).
- Call sites of `run_codex()` that pass no timeout:
  - draft (`run_codex(ctx, prompt, writable=True, verb="draft")`, in the draft loop);
  - implement and repair (`run_codex(ctx, prompt, writable=True, verb=verb[, secret=key])`, in the attempt code);
  - review, three resumed calls (`run_codex(…, resume=…, verb="review")`), in review code paths whose enclosing function names were not read.
- The only call that passes a limit is spec review. `run_work_model(ctx, prompt, OPUS, writable=False, timeout=float(config["timeout_seconds"]), limit=limit)` appears twice in the spec-review function, with `config` from `spec_review_call_config(root)`.

**The existing limit mechanism (`scripts/stage2.py`, `launch()`).** With a timeout the program starts in its own session (`start_new_session=True`) and its process group is registered in `_LIVE_GROUPS` and `jobs.register_group`. On `subprocess.TimeoutExpired` the group is killed with SIGKILL, the drain is bounded by `KILL_DRAIN_SECONDS = 5`, and the error is re-raised as `StepTimedOut(f"{command[0]} was stopped by {what}")`, where `what` is `limit` or, if none is passed, `f"the reviewer time limit after {REVIEWER_MINUTES:g} minutes"`. `REVIEWER_MINUTES` is 45 in `scripts/stage2.py`. A `deadline` argument also clamps the timeout; `remaining()` returns `REVIEWER_MINUTES * 60` when no deadline is given.

**What a timed-out call becomes.** `StepTimedOut` is a subclass of `CallFailed` (`scripts/stage2.py`). Callers that catch `CallFailed` therefore also catch timeouts. Code that distinguishes it: `rate_limited()` excludes it; the `make verify` path reports "did not finish"; the gate path maps it to a `cut_off` flag. In `scripts/time_records.py` the only results are `ACCEPTED = "accepted"` and `REJECTED = "rejected"`. No timed-out status exists in that module.

**The one configured limit.** `model-endpoints.yaml`, block `spec_review:`, has `call_limit_minutes: 30`, `pause_seconds: 30`, `fallback_endpoint`, `fallback_model`. `spec_review_call_config(root)` in `scripts/stage2.py` reads it at call time and defaults to 30 × 60 seconds. Other timeout-like constants in `scripts/stage2.py` are hard-coded (`TOOL_SECONDS`, `VERIFY_SECONDS`, `GIT_SECONDS`, `PI_VERSION_SECONDS`, `PI_DISCOVERY_SECONDS`, `TARGETED_PYTEST_SECONDS`, `RED_FIRST_MINUTES = 10`). I read only `RED_FIRST_MINUTES` and `REVIEWER_MINUTES`; the other values were not read.

**Tests.** A grep for `run_codex|run_work_model|was stopped by|StepTimedOut|call_limit_minutes|timeout_seconds` finds 126 occurrences across 8 files under `tests/`, 113 of them in `tests/test_stage2.py`. The test files were not read.

**Living specs.** `plans/specs/` contains only `.gitkeep`. A search of `plans/specs/` for time-limit, timeout, `phop` or `yv9i` found nothing. No living spec covers stage-2 call limits.

**Neighbours.**
- `plans/changes/archive/2026-11-06-swarm-time-limits/spec.md`: a `bounded` change, status accepted, implementation done. It sets role and run limits for the research swarm (`scripts/stage2_research_run.py`: `MINUTES`, `RUN_MINUTES`). Its spec says "Other runner limits are separate work." I read only its header and first criteria.
- `model-endpoints.yaml`, block `spec_review:`. Its comment cites `plans/changes/mandatory-spec-review` (decisions Q-6, S-23). A glob found the archived form, `plans/changes/archive/2026-11-26-mandatory-spec-review/spec.md`; I did not read it.
- Bead `coding-harness-phop` (every runner time limit in one checked configuration) is named in the topic. I could not read its text: the tracker is Dolt under `.beads/` and not readable with these tools.

**Supervisor.** A glob for `tools/supervisor/**` finds nothing. The Rust supervisor core named in D9 slice 3 does not exist in this worktree.

## What is unclear

1. **Timed-out status.** The topic requires a timed-out call to be "recorded as timed out, not as an ordinary failure". Nothing in `scripts/time_records.py` expresses that, and the attempt-loop comment in `scripts/stage2.py` says a failed call "never gets" a measured entry, while the completion boundary persists one `rejected` entry for an attempt. I did not trace which of these applies to a timed-out call. Open.
2. **Message text.** For any caller that passes no `limit`, the timeout message says "after 45 minutes" (`REVIEWER_MINUTES`). A new 30- or 60-minute default would be reported with the wrong figure unless each call passes its own `limit`. Whether the message is part of the change is open.
3. **Where the configurable values live.** Only `spec_review` has a configuration block. Whether the new defaults go in `model-endpoints.yaml`, in code, or with `coding-harness-phop` is not decided in any artefact I read.
4. **Research swarm seats.** `scripts/research_capture.py` has its own `--timeout` (default 300 seconds per seat process), and `scripts/stage2_research_dispatch.py` owns deadlines. The topic names only `run_codex()` and `run_work_model()`. Whether the swarm seats are in scope is not stated.
5. **Test coverage of the timeout path.** I did not read the 126 test references, so I cannot say what the existing tests assert about timeouts.
6. **Enclosing functions.** Several call sites above are described by their argument pattern only; the names of the enclosing functions were not read.
7. **`docs/WORKFLOW.md`.** A search matched it for time-limit wording; I did not read it.
8. **Frontmatter.** `research.md` carries `provenance: human-written` and no `neighbours:` key. The skeleton's own notice says the provenance must become `ai-drafted-reviewed` with `produced_by:` and `review:` once a model fills it. The `neighbours:` key is required only for the research swarm route, so this phase does not need it; it is recorded here so the appended file is consistent.

## Which files a change would have to touch

- `scripts/stage2.py`: `run_codex()` (no timeout parameter today); `run_work_model()` callers in explore, draft, implement/repair and the review attempt code; the `run_codex()` callers for draft, implement, repair and the three review calls; `launch()` (its fallback message); and `spec_review_call_config()` as the existing pattern for reading a configured limit.
- `model-endpoints.yaml`: only if the values are configured in the `spec_review:` style. Where they go is open (question 3).
- `scripts/time_records.py`: only if a timed-out status is added (question 1).
- `tests/test_stage2.py` and the other seven test files that match the grep (126 references in total), which assert the current calls and messages.
- `plans/changes/runner-call-time-limits/`: `spec.md`, `decisions.md`, `plan.md` once the phases run.
