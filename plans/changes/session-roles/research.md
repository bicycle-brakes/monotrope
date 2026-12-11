---
title: "Research — session-roles"
status: draft
implementation_status: none
date: 2026-12-11
last_reviewed: 2026-12-11
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-bw73.5
class: architectural
neighbours: []
owner: Data Architect
provenance: human-written
tags: [research]
---

# session roles — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

## Topic (bead coding-harness-bw73.5)

> The maintainer, in the watch session's chat on 2026-12-11 (relayed by the watch session at about 00:03Z UTC): 'ich möchte den dialog wach und nachtsession zu einem standard machen, prüfe, inwiefern das sinn ergibt', and after the watch session's assessment: 'ja, lege das bead an und stelle mir 5 fragen dazu'. Title and text by the watch session, not the maintainer; priority P2 until he names one. Assessment the maintainer agreed to with 'ja' (details being asked): (1) a rule with two roles and separate rights - the night session orchestrates and writes the tracker; the watch session talks with the maintainer, enqueues, and objects before anything is decided without him. (2) not solved as chat but as mechanism: slots busy, run stalled, PR re-enqueued -> supervisor (coding-harness-a6ns.10) and the free-slot rule (coding-harness-6b45). (3) maintainer answers travel as a file: question, options and answer verbatim from the dialog, with the log's timestamp, not retold. (4) the channel between sessions exists only in Claude Code; the standard must say how it works in Codex and Pi. Evidence from night run 2026-12-10-a: no job running 22:59Z-23:10Z and only two jobs at 23:35Z, both noticed by the watch session; the npm request declined; H-91/H-92 separated from Q-7; estimated times and self-completed option lists as relay errors (dialog log: ~/.local/state/coding-harness/night/2026-12-10-a/dialogs-2026-12-11.md); a watch-session dialog blocked for about four hours on 2026-12-10. The maintainer's answers to five questions follow.

## The maintainer's words and answers (bead notes, relayed by the watch session on 2026-12-11; dialog log of the run: question, all options and answer verbatim)

- Typed: "ich möchte den dialog wach und nachtsession zu einem standard machen, prüfe, inwiefern das sinn ergibt"; "das soll mit pi, codex, agy und claude funktionieren"; "der dialog und die entscheidungsfidung zwischen diesen beiden sessions ist mir wichtig".
- Chosen: a watch session runs every night run, the whole night; his answers pass on as messages, the watch session marking its own reading; the watch session proposes and objects, the night session decides in its own area, an open objection parks the matter for him; without a channel between sessions (Codex, Pi) both roles use an inbox of files in the run's state folder, the Claude channel only as a wake call; `/night` starts both.
- Dialogue: a disagreement parks for him with both positions; discussed is everything that would go to him plus every choice of a new bead, every order and every hand intervention; at most two rounds; a machine-written conversation file as the source plus a short summary in the handover; harness and model per role chosen in the model registry like the workflow steps.
- Priority P1, research and spec now, building after his confirmation; one tracker writer, the night session; nothing wakes him, parked questions collect in one morning list, most important first, each with both positions.
- Rights, typed: "ich möchte eine klare trennung, die maximal bindet aber gleichzeitig maximale freiheit gibt, dazu müssen wir uns noch grundlegede gedanken machen"; chosen: the research sets two or three separation models side by side, then he decides in conversation with the watch session; rights stay as today until then.

## Questions for phase 1

1. Separation models for the two roles: two or three models side by side (for example by effect — read, write in the lane, act outward; or by reversibility), each with what it binds and what it leaves free, each tested against the cases of night run 2026-12-10-a: the npm request the watch session declined; H-91/H-92 kept out of the maintainer's Q-7 answer; the cut of implement-stop-report (F6-1 moved to a new bead); flaky-popen-signal finished as a fifth stage2 lane; the one AGENTS.md line in model-registry-routes; the hand merges after PR #540; the hour without jobs (22:59Z-23:10Z) that the watch session noticed.
2. The inbox of files: how Pi, Codex, Antigravity (agy) and Claude Code each start a session, wake it every 15 minutes, and let it ask the maintainer; what the repository already has for this (`docs/WORKFLOW.md` "Night runs", `/night`, the run's state folder, `scripts/jobs.py`), with source paths.
3. The conversation record: how a back-and-forth (question, objection, answer, result with reason) is written machine-readably with timestamps from the log, how it reaches the lane's `decisions.md` with both positions, and how the morning list is built.
4. The model registry: how roles (night, watch) become entries beside the workflow steps in `model-registry.yaml`, and what that file and its loader support today.

