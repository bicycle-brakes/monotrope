---
title: "Research — stale-claims"
status: draft
implementation_status: none
date: 2026-12-06
last_reviewed: 2026-12-06
updated: 2026-12-06
supersedes: null
superseded_by: null
bead: coding-harness-3npe
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-06", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
neighbours: [plans/changes/drift-lane-branches/spec.md, plans/changes/archive/2026-11-16-night-heartbeat/spec.md]
---

# stale claims — Research

## Topic (bead coding-harness-3npe)

> Found 2026-12-06 (outdated-bead check, maintainer asked how it happens): 29 beads stood in_progress, idle since 2026-11-13..28, most with a branch 1,100-2,100 commits behind main; 5 had no branch at all. Cause: in_progress is set when a lane starts and never reset when a session ends (login expiry, budget, context), many lanes were started in one burst (15 last touched 2026-11-21/22) while a night runs at most 3, and handovers list only running lanes. Build: (1) a check in the session-start hook and the night heartbeat that lists in_progress beads whose branch has no commit for 7 days (or that have no branch), (2) the rule and a runner or tools step: parking a lane sets the bead back to open with a note naming the branch, (3) the handover lists every in_progress bead, not only the running lanes. Related: coding-harness-bxxt.4 (merged worktree cleanup), coding-harness-5q2p (lane watch).

Stage-2 call, 2026-12-06: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1432 files, 6814 commits, 12 rules.

## Runner exploration — 2026-12-06

I did not run the Stage 2 commands (`prepare-explore`, `explore`). As the explorer I have read-only tools and no command access, so the runner has to start them. I wrote nothing. Below is the research to append to `plans/changes/stale-claims/research.md`.

**Blocking gap before the runner can start:** `research.md` has no `neighbours:` header. A missing header refuses the swarm. The neighbours I could confirm exist are listed under "Neighbours" below.

## What exists today

**How a bead gets `in_progress`.** `docs/WORKFLOW.md` §3, item 5 (worktrees) says a non-first writing session claims its bead with `tools/bd update <id> --claim --actor <session>`. `scripts/plans_registry.py` (the reverse-coupling block, comment "`in_progress` is the claim…") names `bd update --status in_progress` as the other writer. `docs/adr/0005-workers-claim-their-own-bead.md` (section "bd itself") records that a claimed bead cannot be closed by another actor or reassigned without `--force`, and that every worker write carries `--if-assignee`.

**Nothing in the repository resets a claim.** I found no script or hook that sets a bead back to `open` when a session ends. The night rules in `docs/WORKFLOW.md`, "Night runs" (the item on parking a lane) say a parked lane "takes the next ready bead" and do not describe a status write for the parked bead.

**The existing check does not cover stale claims.** `scripts/plans_registry.py`, function containing the block "Reverse direction of the coupling: bead -> artefact":
- It reads `in_progress` beads from `_bead_statuses`, which comes from `_bead_records`.
- A running bead without an artefact under `plans/changes/` is a drift finding, with the fix text "set the bead back to 'open' if nobody is working on it".
- Before that, it searches the origin remote-tracking branches for the bead. A bead found on a branch is only an info line ("found only on branches"), never drift.
- It measures no age: no commit date and no idle time. The grandfathered list `BESTAND_OHNE_ARTEFAKT` names five legacy beads from the portfolio repository, not this one.

**Where `in_progress` is read.**
- `tools/claude-code/hooks/handover.sh`, function `beads_json`, runs `bd list --status in_progress --brief --skip-labels --json -q` and uses the status line's cache when it is fresh.
- `tools/claude-code/README.md` describes the status line's `◆` marker: beads in progress, cached 30 s.
- `tools/claude-code/skills/handover/SKILL.md` has a read-only step "Beads in Arbeit". I did not read further into that file to see whether the handover lists only running lanes, as the topic says.

**The session-start hook.** `tools/claude-code/hooks/beads-start.sh` first runs `scripts/close_merged_beads.py --write`, then `tools/bd prime --hook-json`. The README says this hook is the repository's SessionStart hook and is not in the user-level set.

**The night heartbeat.** `grep heartbeat scripts/` finds only `scripts/render_beads_export.py`. No heartbeat script exists under `scripts/`. The night launcher is `tools/claude-code/night.py`. The archived change `plans/changes/archive/2026-11-16-night-heartbeat/` exists; I did not read it.

**Lease fields.** `scripts/render_beads_export.py`, constant `MASCHINENLOKAL`, lists `heartbeat_at` and `lease_expires_at` as machine-local. The comment says bd 1.3.0 writes them into the writer's export and a fresh clone does not render them. These fields are stripped from the committed export.

**Timestamps.** No script under `scripts/` references `updated_at`. `tests/test_tracker_trust.py` has `updated_at` in a sample of bd output, which shows the shape of bd output, not the export.

## Where it lives

- Claim and status writes: `docs/WORKFLOW.md` §3 item 5; `docs/adr/0005-workers-claim-their-own-bead.md`; `scripts/plans_registry.py`.
- Reads: `tools/claude-code/hooks/handover.sh` (`beads_json`); `tools/claude-code/hooks/beads-start.sh`; `tools/claude-code/statusline.sh`, `◆` line; `tools/claude-code/README.md`.
- The export and its stripped fields: `scripts/render_beads_export.py` (`MASCHINENLOKAL`).

## What is unclear

- **Whether the export has a timestamp of the last status change.** `.beads/issues.jsonl` is not in this worktree (house rule 2: no rendered copy is committed), so I could not read its field set. The 7-day rule in the topic needs such a field, or a count of days from `bd` output. Not found, and not verified either way.
- **Whether a bead's branch shows its last commit date.** `_search_branches` in `plans_registry.py` walks origin branches. I did not check whether it records commit dates.
- **Whether a parked night lane writes a status.** The night rules do not say so, and I found no status write in the night code I read. I did not read `tools/claude-code/night.py` past its launcher role.
- **The bead ids named in the topic** (`coding-harness-bxxt.4`, `coding-harness-5q2p`) could not be checked: the tracker is not in this worktree.
- **ADR 0005, layer 3** says the events journal (`events-journal: true`) records every write. I read only the first sentence of that layer. The journal may carry per-bead timestamps; not verified.
- **The 29 beads and their branch distances** (1,100–2,100 commits behind main) come from the topic text. I did not re-measure them.

## Neighbours

Confirmed to exist (the paths are not yet in the header, which still needs them):
- `plans/changes/drift-lane-branches/spec.md`. It matched the claim search. I did not read it.
- `docs/adr/0005-workers-claim-their-own-bead.md` (an ADR, not a spec).
- `plans/changes/archive/2026-11-16-night-heartbeat/spec.md` (archived spec, not read).

## Which files a change would have to touch

From the topic's three build points, and the places above:
- A check of stale `in_progress` beads: `scripts/plans_registry.py` (the reverse-coupling block) or a new script; a hook call in `tools/claude-code/hooks/beads-start.sh`; the night heartbeat (location not found in `scripts/`).
- The parking rule: `docs/WORKFLOW.md`, "Night runs"; `tools/claude-code/night.py`, if a runner step does the status write.
- The handover list: `tools/claude-code/hooks/handover.sh`, `beads_json`; `tools/claude-code/skills/handover/SKILL.md`.
- Tests: `tests/test_beads_start.py`, `tests/test_hook_behaviour.py`, and a test for `plans_registry.py`'s reverse coupling (not located).

## Notes for the orchestrator (not written into the file)

- `research.md` still says `provenance: human-written` and `owner: Data Architect`. The provenance note in the file says a model that fills it sets `ai-drafted-reviewed`, `produced_by:` and `review:`. I did not change these; that is for you to decide.
- The `neighbours:` header must be added before `prepare-explore` can run.
