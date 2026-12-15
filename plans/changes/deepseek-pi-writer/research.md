---
title: "Research — deepseek-pi-writer"
status: draft
implementation_status: none
date: 2026-12-15
last_reviewed: 2026-12-15
updated: 2026-12-15
supersedes: null
superseded_by: null
bead: coding-harness-363r.9
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "Opus 5.5, 2026-12-15"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research, spike, pi, opencode-go, implement]
class: spike
---

# deepseek pi writer — Research

Class: spike. Phase 1 written by hand by a Claude Code sub-agent (Opus 5.5) on
2026-12-15: the runner's `explore` verb was not started, because the Codex and
GLM subscriptions had ended on that day and the parent session asked for every
owed document by hand (`prompts/02-spec.md`, Stage 2 off). Everything below was
read in the worktree `.claude/worktrees/deepseek-pi-writer` at `origin/main`
`28bcc4735` (2026-12-15) unless another commit is named.

## Topic (bead coding-harness-363r.9)

> Class: spike.
>
> Why: the Codex subscription ended on 2026-12-15; after the change routes-without-codex (bead coding-harness-363r.7) draft, implement, repair and phase 6 all run on the Claude subscription, and a spent budget parks the lane (its decisions.md, Q-5). The maintainer decided on 2026-12-15 that a spike prepares the later switch ("Der Spike baut den schreibenden Pi-Weg und misst DeepSeek 1214 an zwei bis drei gemergten Änderungen. Damit liegt der Wechsel bereit.") and that it runs in parallel in a session of its own (interview answer "Parallel in eigener Session"). The switch itself comes only when the Claude budget really runs out in a night run; then DeepSeek implements and kimi-k3.1-pro takes its seat in phase 4b.
>
> What: measure whether deepseek-v4.1-flash (DeepSeek V4.1 Flash 1214) works as implementer through Pi on opencode-go. On Go the model is served only over OpenAI chat completions with interleaved reasoning_content, which earlier assistant turns must return (else HTTP 400), so Claude Code cannot drive it. Rebuild two or three already merged changes from their spec and plan and compare with the merged state: tests green or not, duration, number of attempts, cost. Result: a measurement report with a recommendation; no route is switched.
>
> Frame: own worktree from fresh origin/main. Source, not starting point: the worktree .claude/worktrees/pi-work-route (bead coding-harness-363r.3, class architectural, last commit 2026-11-26, 1886 commits behind origin/main on 2026-12-15), with the maintainer's answers Q-6 to Q-9 in its decisions.md and its research.md (content not read when this bead was written). Every foreign call goes through scripts/stage2.py or a path with the same leak check. External figures read on 2026-12-15 (Bito, Claude Code harness): implement step 56.0 % for DeepSeek 1214 against 58.0 % for Sonnet 5.5; long-session cost 0.08 USD against 1.28 USD.

## What exists today

1. **The implement verb has no Pi route.** `implement` in `scripts/stage2.py`
   runs Sonnet 5.5 through Claude Code first, then a writable Codex session
   after a failed post-run check (`routes = [(SONNET, …), (CODEX, …)]`). The
   Claude Code work call (`run_work_model`) gets the tools
   `WORK_WRITE_TOOLS = "Read,Grep,Glob,Edit,Write"` — file tools, no shell — and
   the prompt says so: "Implement only the accepted plan with the available file
   tools. You cannot run commands." (`implementation_prompt`). The runner itself
   runs the targeted post-run check and commits.
2. **Every Pi call today is read-only or tool-free.** `run_reviewer` starts the
   pinned wrapper `tools/pi/pi` with `--print`, `--tools read,grep,find,ls`
   (`PI_TOOLS`) or `--no-tools`, every discovery switched off, `--offline`,
   `--thinking max`, in a scratch `HOME` and agent directory with retries and
   compaction off (`PI_AGENT_SETTINGS`). Before the launch it activates the
   run's refreshed catalog through `activate_overlay` (only `OVERLAY_FIELDS`
   cross: id, name, api, baseUrl, reasoning, input, contextWindow, maxTokens,
   cost — `compat` is dropped), validates it offline (`check_overlay`),
   assesses the address (`stage2_go.assess`) and sends through `dispatch_go`,
   the final Go boundary that re-reads the address record and the terms. The
   leak check runs before the call in `checked_prompt`. The research swarm's
   repository seats load one Pi extension, the path lock
   `scripts/stage2_repository_pathlock.mjs`, which blocks every read, grep,
   find and ls call that resolves outside the working directory; it locks only
   those four tools.
3. **The interactive session verb is separate.** `scripts/stage2_session.py`
   opens an attended Pi session with a JavaScript policy extension
   (`stage2_session_policy.mjs`); the maintainer decided on 2026-11-26 to keep
   it apart from unattended work verbs (pi-work-route, decisions.md Q-8).
4. **No `implement` purpose exists in the Go declaration.** `model_admission`
   knows the purposes `research`, `review_ladder`, `flash`,
   `spec_review_fallback` (`PURPOSES`); `decide(…, purpose="any")` admits a
   member of any subgroup and still checks terms, exclusion, clearance and
   residency. `deepseek-v4.1-flash` carries all four purposes; its data terms
   are read 2026-11-30 and valid until 2026-12-31 (0 days retention, training
   not used) in `model-endpoints.yaml`. `model-registry.yaml` routes
   `implement` to Sonnet, then Codex; no Go row.
5. **Pinned Pi.** The worktree's lane setup installed Pi 1.9.0 against the
   pin 1.9.0 (lane-setup log, 2026-12-15). `require_pi()` checks it before
   each call.
6. **How Pi 1.9.0 speaks to DeepSeek on Go** (read in
   `tools/pi/node_modules/@earendil-works/pi-ai/dist/api/openai-completions.js`):
   the compatibility profile is detected from provider and base URL; for
   `opencode.ai` it is not the DeepSeek profile, so
   `requiresReasoningContentOnAssistantMessages` is false and the thinking
   format is `openai`. Reasoning that the stream returned in
   `reasoning_content` is replayed on the earlier assistant message under the
   field it came in (and `reasoning` is renamed `reasoning_content` for the
   `opencode-go` provider). An assistant turn that streamed no reasoning is sent
   back without the field. Whether Go then answers HTTP 400 is measured, not
   read; the catalog's own `compat` block (which, in the earlier research,
   carried `interleaved: {field: reasoning_content}`) is dropped by the overlay.

## The earlier change pi-work-route (bead coding-harness-363r.3)

Read in `.claude/worktrees/pi-work-route` at `4e4daa92a` (2026-11-26), not
modified. Its `decisions.md` holds nine maintainer answers of 2026-11-25 and
2026-11-26. What still holds for a writing Pi route, as input to this spike:

- Q-5: an unattended writing Pi run gets **no shell and no built-in write
  tools, but our own read/edit/write tools that refuse every path outside the
  lane worktree (symbolic links resolved)**, on macOS, Linux and Windows;
  containers later (bead coding-harness-363r.6).
- Q-8: unattended work verbs use the shell-free path-checked tools; the
  interactive session keeps its own extension.
- Q-3, Q-6: DeepSeek V4.1 Flash as the default Go implementer, with a GLM
  fallback when DeepSeek's `valid_until` lapses. The GLM half no longer holds
  as written: the GLM (Z.ai) subscription ended on 2026-12-15.
- Q-2, Q-7, Q-9: the order Go → Codex → Claude and a Codex implement effort.
  The Codex half no longer holds: the Codex subscription ended on 2026-12-15.

Its `research.md` (115,258 lines, four research-swarm runs of 2026-11-24 and
2026-11-26) was read only by search, not in full: the audit lines of the last
run (43fdfb08…) show DeepSeek V4.1 Flash completing read-only repository seats
through Pi on Go with the overlay that drops `compat`; one claim states the
parity tool set a Pi work route has to mirror (`Read,Grep,Glob,Edit,Write`, no
shell). Its findings.md was not read.

## The changes to rebuild

Chosen from `plans/changes/archive/` by three rules: class `bounded`, a small
code diff with its own tests, and a recorded Sonnet implement attempt in
`plan.md` "Time used". Each case starts at the parent of its
`feat(<change>): implement accepted plan` commit — the tree and the
spec/plan the first implement attempt saw.

| Case | Change (bead) | Baseline | Sonnet attempt | Merged branch head | Code under change | Sonnet's recorded attempt |
|---|---|---|---|---|---|---|
| A | supersedes-guard (coding-harness-ets4) | `c62e83fc3` | `fc42be09e` | `d06fd5f83` | `scripts/plans_registry.py`, `tests/test_plans_registry_branches.py` | 2026-12-13, 858 s, attempt 1 accepted; one Codex repair (410 s) after the review loop |
| B | census-producer-kind (coding-harness-4bhp) | `1dcab471c` | `7ee706394` | `3c7c4aa4a` | `scripts/research_census.py`, `tests/test_explore_provenance.py` | 2026-12-12, 254 s, attempt 1 accepted; no code repair |
| C | phase6-guard-evidence (coding-harness-mwzv.6) | `98c55bd41` | `448828bbc` | `2a212d469` | `scripts/stage2.py`, `tests/test_stage2.py` | 2026-11-27, 1390 s, attempt 1 (stage-1 route) accepted |

Case C exercises the runner's largest file (`scripts/stage2.py`, over 19,000
lines on 2026-12-15), which a real switch would meet first.

## Open questions for the spike

- Does Pi 1.9.0 with the filtered overlay carry DeepSeek through a multi-turn
  tool session with writes, without an HTTP 400 on replayed reasoning?
- Does the model stay inside the working directory when edit and write are
  path-locked, and does it finish (a final answer, not a stalled or truncated
  turn)?
- Against the merged tests: how close does one DeepSeek attempt come to the
  merged code and to Sonnet's first attempt; how long does it take and what
  does it cost?
