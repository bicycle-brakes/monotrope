---
title: "ADR 0029 — Night sessions start through one launcher, and a host runs unattended only on recorded proof"
category: adr
status: accepted
created: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
owner: framework-architect
provenance: human-decided
produced_by: {kind: llm-session, name: glm, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [adr, night-launcher]
---

# ADR 0029 — Night sessions start through one launcher, and a host runs unattended only on recorded proof

* Status: accepted by the merge of the pull request that carries this file. Until that merge, the pull request's state is the decision's state: open is proposed, closed is rejected. Amends ADR 0012 (decision 3: where Pi's session policy takes its rules, and what it does with an ask in an unattended session); amends no numbered D- or O-decision and supersedes no ADR.
* Review: the maintainer chose the direction between 2026-12-04 and 2026-12-08, recorded as Q-1 to Q-30 in `plans/changes/night-launcher/decisions.md` · the acceptance is the merge commit and is written nowhere else, so the header's `review` stays empty: no agent writes an approval for a merge that has not happened · Decider: maintainer · prepared by `glm`
* Date: 2026-12-08 · takes effect on merge

## Context

* Three ways started a night session, each with its own permission path: two launchers under `tools/` and a shell function with a hand-maintained settings file outside the repository (research run `79ba679a3c1a0dd7555889feb33369c7`, baseline `76b2b8c5eeda`, 2026-12-04, in `plans/changes/night-launcher/research.md`).
* Antigravity's hand-maintained night settings held an unsupported glob: over 1444 transcript entries, 528 of 532 calls ran with the sandbox bypassed (same run, bead `coding-harness-gmto`); the run of 2026-12-02 lost 19 h 23 min to permission prompts.
* Which host may run unattended was prose: the host table of `docs/WORKFLOW.md` at commit `12203c38f` (2026-12-08) records Claude Code's host check as not yet recorded; no program could read it, so nothing refused a start.
* The kit manifest gives `tools/` the role `bestand` (`scripts/kit/manifest.yaml`, read 2026-12-08), so no night launcher reached a receiving repository, although the maintainer asked on 2026-12-04 that it carry over.
* Measured on codex-cli 0.171.0 on 2026-12-04: hooks are stable and switched on, and the binary knows a pre-tool event (`plans/changes/night-launcher/decisions.md`, Q-2).

## Decision Drivers

* One rule list and one gate for every harness, and one self-contained adapter per harness.
* A host runs unattended only on a proof that is recorded and bound to its version.
* The launcher and its adapters carry over to other repositories with the kit.
* The thirty-minute wake stays outside the harness.

## Considered Options

* One launcher with one adapter module per host, one registry, and guards that read the rule list: one entry point and one gate; owed is a recorded host check for every host and version, and one adapter to maintain per host.
* One launcher with a table of host data and one generic start routine: less code at first; the differences of the hosts collect in branches of one routine, and neither a test nor a host check can name one host.
* The two launchers stay, and Codex and Pi start through the session verb: the least new code; two policy paths remain, and night and attended runs share one form.

## Decision

Chosen option: "One launcher with one adapter module per host, one registry and guards that read the rule list", because it makes one rule list and one entry point authoritative while keeping each host in a module of its own, and because it is the only option in which a program, not a sentence, refuses an unproven host.

1. `python3 scripts/night.py <host>` is the one start of an unattended session. The two earlier launchers pass the call on; the Antigravity shell function is no longer required.
2. One registry holds every host: its program, whether it can be asked, how its guard reads a call, how its guard is registered and which switches are forbidden. The launcher's host list and the hook adapters are read from it.
3. Every rendered configuration of a host comes from the rule list, and the policy-drift gate fails when a rendered file differs from it. Pi's night adapter guard takes its rules from the rule list; the attended session retains its existing policy.
4. A host runs unattended only when the human-decided admission file under `monotrope/config/` enables it with its protection level, the host version, the date and a proof recorded in the repository. A host update voids the admission until the proof is repeated.
5. A night run writes in four places — the lane worktree directory, the shared git directory, the run state directory and temporary directories — with the network on in the shipped profile. The first step admits proven guard-only hosts against oversight; Codex requires sandbox and guard. The target is an operating-system sandbox inherited by the process tree, with an external broker for signing and push; hooks are a readable first refusal, not the boundary. Follow-up bead `coding-harness-a6ns.9` builds that boundary and makes the sandbox mandatory.
6. Only the value `1` of `HARNESS_UNATTENDED` makes a run unattended; in such a run every policy ask is a deny, and a launcher-started session cannot edit the bounding inputs in any checkout; runner implement and repair attempts in a lane are exempt under the runner's guards, using authority the session cannot set for itself.
7. Codex needs its sandbox and its guard both and is enabled only on a recorded live test of the guard. OpenCode models run on the pinned Pi, as ADR 0012 decides; the OpenCode program is not started.
8. Every model call a session makes still goes through `scripts/stage2.py`, as ADR 0007 as amended by ADR 0011 and ADR 0016 decides; the launcher starts sessions, not stage-2 calls.

## Consequences

* A host that updates itself, as Claude Code does, can lose its night start without a change in the repository; the proof must be repeated.
* As of 2026-12-08 guard-only protection does not stop a child dropping the marker, another host started without it, or an unrecognized shell write; the sandbox follow-up closes this gap (Q-30).
* Attended Pi sessions keep their existing guard; only the night adapter guard is rendered from the central list.
* Work on the main checkout itself cannot happen at night.
* Night sessions cannot change the files that bound a run; runner attempts in a lane have the stated guarded exemption.
* Two more night forms are to be maintained, for Codex and for Pi; Codex, Pi and OpenCode stay disabled until their proof is recorded.
* The kit grows by the launcher, its adapters and Pi's guard. The roles of the host folders and of the pinned Pi stay as the kit change sets them, and `monotrope/config/` is partly filled until that change has merged.

## Validation

* The tests of the criterion ledger in `plans/changes/night-launcher/plan.md` and `make verify` before phase 6; the kit's empty-repository probe shows that the launcher, its adapters and Pi's guard travel.
* The Claude Code and Antigravity host checks, taken through the new launcher and recorded in the repository: a forbidden command denied without a prompt, an edit of a protected input denied, a hook that does not answer in time blocked, and a hook that ends abnormally blocked.
* Codex is not enabled by this record; its live guard test is owed before its entry is written.

The watchdog and automatic restart are left to their own change (decision Q-25); this record makes no scheduler decision.
