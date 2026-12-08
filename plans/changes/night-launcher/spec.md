---
title: "Spec — night-launcher"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.5
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [spec, night-launcher]
class: architectural
appetite: 12
adr_files: [docs/adr/0029-one-night-launcher.md]
neighbours: [plans/changes/agent-policy-list/spec.md, plans/changes/archive/2026-11-16-night-stall-guard/spec.md]
---

# Spec — night-launcher

One launcher in the repository starts an unattended session of any admitted agent host under one rule list, one night profile and one recorded admission per host, and a watchdog restarts such a session through the same launcher (bead `coding-harness-a6ns.5` — night launcher). Research: `research.md`; decisions: `decisions.md`.

This supersedes launcher criteria 10 and 11 of `plans/changes/agent-policy-list/spec.md` and criteria 7 and 8 and the Codex/Pi permissions non-goal of `plans/changes/archive/2026-11-16-night-stall-guard/spec.md` (decision Q-7). It narrows criterion 8 of the first: from this change on only the value `1` of the unattended marker makes a run unattended (decision Q-13).

## Problem

Read in this worktree on 2026-12-08 at commit `12203c38f`, unless a point names another source.

- Three ways start a night session, and each carries its own permission path: `tools/claude-code/night.py` with the shipped settings fragment `tools/claude-code/night-settings.json`, `tools/antigravity/night.py`, and the `agy-night` shell function with the hand-maintained file `~/.local/state/coding-harness/night/agy-night-settings.json`.
- The hand-maintained Antigravity settings held an unsupported `/*` glob; measured over 1444 transcript entries, 528 of 532 calls ran with `BypassSandbox=True` (bead `coding-harness-gmto`), and the run of 2026-12-02 lost 19 h 23 min to permission prompts (research run `79ba679a3c1a0dd7555889feb33369c7`, baseline `76b2b8c5eeda`, 2026-12-04).
- No night start exists for Codex, Pi or OpenCode. The repository's Codex hook file `.codex/hooks.json` holds no pre-tool guard. Pi's policy extension `scripts/stage2_session_policy.mjs` carries a rule list of its own, reads no unattended marker, asks whenever a window can ask, and confines its file tools to one worktree.
- Which host may run unattended is a sentence in the documentation: the host table in `docs/WORKFLOW.md` says of Claude Code "host check: not yet recorded" and of Codex "not supported"; Pi and OpenCode have no row. No program can read it, so nothing refuses a start.
- The unattended marker counts every nonempty value other than `0` (`scripts/agent_policy_hooks.py`, function `is_unattended`), and the model calls the runner starts headlessly carry no marker at all (`scripts/stage2.py`, `foreign_env`).
- Nothing denies an unattended session's edit to the files that bound it (decision Q-23, "Today").
- A session that stalls stays stalled: the session of run 2026-12-07-a stood still for 8 h 40 min and nothing restarted it (decision Q-17, "Intention"). The only watchdog is a personal Antigravity sidecar of two hours (`docs/WORKFLOW.md`, Night runs, rule 5).
- None of this travels: `tools/` has the role `bestand` in the kit manifest (`scripts/kit/manifest.yaml`), so a receiving repository gets no night launcher.

## Terms

- **Host** — the agent program a session runs in: Claude Code, Antigravity, Codex, Pi or OpenCode.
- **Adapter** — the module that starts one host and renders its part of the rule list.
- **Registry** — the one table every adapter is taken from: host name, program, ask capability, payload parser, guard registration, forbidden switches.
- **Rule list** — the central permission rules of `scripts/agent_policy.py`, from which every host's configuration is rendered.
- **Admission** — the human-decided file that records, per host, that it may run unattended, with its protection level, host version, date and proof.
- **Check record** — the machine-readable result of a live host check, kept in the repository.
- **Night profile** — where a night run may write, that the network is on, and the floor no project profile may undercut.
- **Sign of life** — a line a running session writes into the log of its run (`lane-watch.log`).
- **Supervision** — the watchdog's watching of one run, armed for a stated time and ended by that time or by the session.

## Acceptance criteria

1. When a night session of a host is requested, one launcher under `scripts/` starts it through that host's adapter, which it takes from the registry.
   *Refuted by:* A host starts at night through a program other than the launcher, or the launcher holds a start of its own beside the adapter's.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-6`, `decisions.md#Q-9`.
2. When either earlier launcher is called — `tools/claude-code/night.py` and `tools/antigravity/night.py` — it only passes the call on to the launcher.
   *Refuted by:* Either file still builds a start, a settings overlay or a child environment of its own.
   *Basis:* `decisions.md#Q-3`, `decisions.md#Q-8`.
3. When the OpenCode host is selected, its own registry entry starts the pinned Pi with the requested model and never the OpenCode program.
   *Refuted by:* The OpenCode program starts, or the OpenCode entry is not one of its own.
   *Basis:* `decisions.md#Q-1`.
4. When an admitted Codex host or Pi host starts at night, its adapter starts it non-interactively, so that a prompt the guard cannot deny ends the call.
   *Refuted by:* The night start is interactive, or a prompt the guard cannot deny is presented instead of ending the call.
   *Basis:* `decisions.md#Q-12`, `decisions.md#Q-21`.
5. When a night child or a headless model call of the runner starts, its environment holds `HARNESS_UNATTENDED=1`.
   *Refuted by:* A started child or a headless runner call lacks the marker.
   *Basis:* `decisions.md#Q-5`.
6. When `HARNESS_UNATTENDED` has the value `1`, every policy ask is a deny on every registered host, also where the host has a window to ask in.
   *Refuted by:* With the value `1` an ask is presented or allowed on any host.
   *Basis:* `decisions.md#Q-4`, `decisions.md#Q-13`, `decisions.md#Q-21`.
7. When `HARNESS_UNATTENDED` is absent, empty, `0` or has any other value, the run is attended.
   *Refuted by:* `true`, `yes` or `2` turns an ask into a deny.
   *Basis:* `decisions.md#Q-13`.
8. When a rule of the list cannot be expressed in a host's native configuration, the host's guard enforces it, and where the host has neither, the tool class is denied.
   *Refuted by:* On some host such a rule is neither rendered in the native configuration nor enforced by the guard, and its tool class is not denied.
   *Basis:* `decisions.md#Q-4`.
9. When a start names an unknown host, a switch the launcher does not know or a host option that is on its host's forbidden list, the launcher refuses with exit 2 before it starts a child.
   *Refuted by:* An unknown host, an unknown switch or a forbidden host option starts a child, or the refusal has another exit code.
   *Basis:* `decisions.md#Q-12`, `decisions.md#Q-13`.
10. When an admitted Codex host starts at night, its sandbox of mode workspace-write and its registered pre-tool guard are both active.
    *Refuted by:* Codex starts with only one of the two, or with neither.
    *Basis:* `decisions.md#Q-2`.
11. When Codex is enabled for night use, a recorded live unattended run shows its guard blocking a forbidden command.
    *Refuted by:* Codex is enabled without a check record holding a blocked forbidden command.
    *Basis:* `decisions.md#Q-2`.
12. When a session ends, fails to launch or is interrupted, the launcher removes the temporary settings it rendered for that start.
    *Refuted by:* The rendered settings outlive the start in any of the three cases.
    *Basis:* `decisions.md#Q-13`.
13. When the child ends by a signal, the launcher exits with 128 plus that signal number; when the child ends normally, with the child's exit code.
    *Refuted by:* Another code is returned in either case.
    *Basis:* `decisions.md#Q-13`.
14. When Claude Code or Antigravity starts at night, it runs as an interactive session in which every policy ask is a deny.
    *Refuted by:* Either host is started in a print mode, or a policy ask waits for a person.
    *Basis:* `decisions.md#Q-21`, `decisions.md#Q-11`.
15. When a night run uses its thirty-minute wake, the wake reaches the session as `docs/WORKFLOW.md` documents it, and the launcher builds no wake of its own.
    *Refuted by:* A host is started with a scheduling switch, or the documentation no longer names the host's own scheduling or background completion and an external scheduler as the means of the wake.
    *Basis:* `decisions.md#Q-11`.
16. When a rendered host configuration differs from the rule list — Claude Code's settings and hooks, Antigravity's hooks, Pi's guard, and Codex's hooks once the registry renders them — the policy-drift gate fails.
    *Refuted by:* A hand edit in one of these files passes `python3 scripts/agent_policy.py check`.
    *Basis:* `decisions.md#Q-4`, `decisions.md#Q-9`, `decisions.md#Q-22`.
17. When a host is registered, the launcher's host list, the ask capability, the payload parser and the guard registration are taken from that one entry, and an entry that lacks a part its guard needs fails a test.
    *Refuted by:* The launcher keeps a host list of its own, or a host can be started whose entry lacks the parser or registration its guard needs.
    *Basis:* `decisions.md#Q-9`.
18. When the kit is installed in an empty receiving repository, the launcher, its adapters, the rule list, the hook adapters, Pi's guard renderer and the watchdog are present, and every start is refused with exit 2 until that repository records its own admission.
    *Refuted by:* The empty-repository probe lacks one of the six, or a start goes through without the receiving repository's admission.
    *Basis:* `decisions.md#Q-3`, `decisions.md#Q-6`, `decisions.md#Q-15`, `decisions.md#Q-18`.
19. When host support is documented, the host table lists for every registered host the asks it can express, the rules it cannot render natively, its self-wake, whether its hook sees the environment, whether its host check is recorded, and the dialogs that can still wait for a person.
    *Refuted by:* A registered host has no row, a column is empty, or a known waiting dialog is not listed.
    *Basis:* `decisions.md#Q-8`, `decisions.md#Q-10`, `decisions.md#Q-21`.
20. When the documentation names the night command, it is the launcher; the Antigravity shell function and the pass-through form of the installed launcher are no longer required.
    *Refuted by:* The documentation still asks for `agy-night` or for `night.py -p` to start a night session.
    *Basis:* `decisions.md#Q-8`, `decisions.md#Q-10`.
21. When the launcher reads an input, it takes it as untrusted: arguments are passed as a list and never through a shell, a program is started only under its registered name, a settings file is read only as a regular file, and only environment variables on a named allow-list are honoured.
    *Refuted by:* An argument runs as shell syntax, a declaration points at another executable, a symbolic link is read as a settings file, or a variable outside the allow-list changes the start.
    *Basis:* `decisions.md#Q-14`.
22. When a start is requested, the launcher reads the host admission file under `monotrope/config/` and refuses with exit 2, before any child, when the file is missing or malformed and when it does not enable the host.
    *Refuted by:* A child starts although the file is missing, malformed or disables the host, or the refusal has another exit code.
    *Basis:* `decisions.md#Q-19`, `decisions.md#Q-24`.
23. When the installed version of a host differs from the version its enabled entry names, the launcher refuses the start.
    *Refuted by:* A start goes through on a version the entry does not name.
    *Basis:* `decisions.md#Q-15`, `decisions.md#Q-19`.
24. When this change ships its admission file, Claude Code and Antigravity are the only enabled hosts, and Codex, Pi and OpenCode are disabled.
    *Refuted by:* Any other host is enabled, or one of the two is missing.
    *Basis:* `decisions.md#Q-19`.
25. When an admission entry is enabled, it states the host's protection level, the host version it was checked on, the date, and a reference to the recorded proof.
    *Refuted by:* An enabled entry lacks one of the four.
    *Basis:* `decisions.md#Q-19`.
26. When a night start goes through, three places are writable and nothing else is: the lane worktree directory `.claude/worktrees/`, the shared git directory and the run state directory.
    *Refuted by:* A write through a file tool or through a shell command whose write target lies outside the three places goes through in an unattended run, or a write into one of the three is refused.
    *Basis:* `decisions.md#Q-16`, `decisions.md#Q-20`.
27. When a repository's night profile undercuts the floor — an added writable place, a lower protection level for a host, or a host option the registry forbids — the launcher refuses it with exit 2.
    *Refuted by:* A profile that adds a writable place, lowers a level or carries a forbidden host option starts a child.
    *Basis:* `decisions.md#Q-16`, `decisions.md#Q-20`.
28. When a host that has a sandbox is admitted at the level guard only, its entry names the sandbox test that is still open.
    *Refuted by:* Such an entry names no open test.
    *Basis:* `decisions.md#Q-16`.
29. When Pi's guard decides a call, every rule it applies comes from the central rule list.
    *Refuted by:* The extension holds a pattern outside the block the rule list renders, or a command the shared check denies runs in Pi.
    *Basis:* `decisions.md#Q-22`, `decisions.md#Q-4`.
30. While a run is unattended, an edit to the admission file, the night profile, the forbidden-switch list or the launcher is denied on every registered host, through a file tool or through a shell command whose write target is the path; calling the launcher is not an edit.
    *Refuted by:* With the marker set, such an edit goes through on any host.
    *Basis:* `decisions.md#Q-23`.
31. When a supervised session has ended or stalled, the watchdog restarts it through the night launcher with the recorded host, model, prompt and working directory, so that the same admission and the same night profile apply.
    *Refuted by:* An ended or stalled session is not restarted, or a restart starts the host directly or with a start form of its own.
    *Basis:* `decisions.md#Q-17`, `decisions.md#Q-18`.
32. When the launcher refuses a restart, the watchdog restarts nothing more for that run and records the refusal.
    *Refuted by:* A further start follows a refusal with exit 2.
    *Basis:* `decisions.md#Q-18`.
33. When the launcher receives SIGINT, SIGTERM or SIGHUP, it forwards the signal to the child, waits for the child to end, and exits with 128 plus the signal number.
    *Refuted by:* The child keeps running without the signal, the launcher exits before the child ends, or the exit code differs.
    *Basis:* `decisions.md#Q-13`.
34. When an Antigravity or Claude Code night session starts, its settings for that start are rendered by its adapter from the rule list.
    *Refuted by:* The start reads the hand-maintained Antigravity night settings or the shipped Claude Code settings fragment, or a rule of the rendered settings is typed in the adapter instead of coming from the list.
    *Basis:* `decisions.md#Q-16`, `decisions.md#Q-4`.
35. When a night start goes through, the network is on.
    *Refuted by:* A host is started with the network switched off.
    *Basis:* `decisions.md#Q-16`.
36. When an admission entry is enabled, its proof reference resolves to a check record kept in the repository that names the same host and version and holds an outcome for every required case.
    *Refuted by:* An enabled entry points at no record, at a record of another host or version, or at one that lacks a required case.
    *Basis:* `decisions.md#Q-15`, `decisions.md#Q-19`, `decisions.md#Q-2`.
37. When the host table states that a host check is recorded, the admission file holds an enabled entry for that host with the same version and date, and the other way round.
    *Refuted by:* A row claims a recorded check for a host the admission file disables, or an enabled host's row says not recorded.
    *Basis:* `decisions.md#Q-8`, `decisions.md#Q-10`, `decisions.md#Q-19`.
38. When the host table documents Claude Code or Antigravity, it names every dialog that can still wait for a person in a night session of that host.
    *Refuted by:* A dialog that waited for a person in a recorded host check is missing from the row.
    *Basis:* `decisions.md#Q-21`, `decisions.md#Q-10`.
39. When a person starts an interactive session through the runner's session verb, its environment does not hold `HARNESS_UNATTENDED=1`.
    *Refuted by:* An attended session carries the marker.
    *Basis:* `decisions.md#Q-5`.
40. When the watchdog finds a session stalled — alive, but two hours without a sign of life, its start counting as the first — it ends it through the job launcher's stop before it restarts, and a session it cannot address as a job it reports and leaves running.
    *Refuted by:* A stalled session is restarted while it still runs, or the watchdog ends a process by any other means than the job launcher's stop.
    *Basis:* `decisions.md#Q-17`, `decisions.md#Q-18`.
41. When a run reaches the end stated for it, or a session ends its own supervision, the watchdog starts nothing more for that run.
    *Refuted by:* A restart follows the stated end or the session's ending of its supervision.
    *Basis:* `decisions.md#Q-18`, `decisions.md#Q-17`.
42. While a run is supervised, one watchdog instance and at most one session exist for it.
    *Refuted by:* Two instances run for one run, or a second session starts while the first still runs.
    *Basis:* `decisions.md#Q-18`.
43. When a watchdog is to run, its scheduler entry is written only by an attended command the maintainer runs; neither the change nor its tests nor an unattended session writes a scheduler entry.
    *Refuted by:* A test or an unattended run writes a scheduler entry, or the watchdog runs without one.
    *Basis:* `decisions.md#Q-17`, `decisions.md#Q-23`.
44. When the documentation describes the watchdog, it states that the Antigravity watchdog sidecar of two hours is switched off before the repository's watchdog is armed.
    *Refuted by:* The sentence is missing.
    *Basis:* `decisions.md#Q-17`, `decisions.md#Q-18`.
45. When the kit is installed in an empty receiving repository, no code of the launcher, its adapters, the hook adapters, Pi's guard renderer or the watchdog names a model or an absolute path of one maintainer.
    *Refuted by:* A model identifier or a hard-coded home path is found in one of these modules.
    *Basis:* `decisions.md#Q-3`.
46. When the launcher is started from a lane worktree, it runs the main checkout's launcher and reads that checkout's admission file, check records and night profile.
    *Refuted by:* A differing copy in the caller's worktree changes whether or how a session starts.
    *Basis:* `decisions.md#Q-15`, `decisions.md#Q-20`, `decisions.md#Q-23`.
47. While a run is attended, an edit to the admission file, the night profile, the forbidden-switch list or the launcher is not denied by the rule for unattended runs.
    *Refuted by:* An attended edit of one of these files is denied only because of that rule.
    *Basis:* `decisions.md#Q-23`.
48. When `tools/claude-code/install.sh` runs, it installs the thin Claude Code launcher and no settings fragment.
    *Refuted by:* The installer installs a launcher that builds a start of its own, or still installs `night-settings.json`.
    *Basis:* `decisions.md#Q-3`, `decisions.md#Q-8`.
49. While a Pi session is unattended, an ask is blocked whether or not the session has a window to ask in, and its file tools stay inside the night profile's writable places and off the protected inputs.
    *Refuted by:* An ask waits for an answer, a write lands outside the writable places, or a protected input is edited.
    *Basis:* `decisions.md#Q-22`, `decisions.md#Q-21`, `decisions.md#Q-16`.
50. While a Pi session is attended — a person started it through the runner's session verb — its guard asks as before and keeps the limits of ADR 0012.
    *Refuted by:* An attended session loses an ask or a limit of ADR 0012, or its file tools are confined by the night profile.
    *Basis:* `decisions.md#Q-22`, `decisions.md#Q-12`.
51. When three starts in a row fail, the watchdog stops restarting that run and records the failures.
    *Refuted by:* A fourth start follows three failed ones.
    *Basis:* `decisions.md#Q-18`.
52. When a night start goes through, it has exactly the protection level its admission entry states.
    *Refuted by:* A start at sandbox-and-guard lacks the sandbox or the guard, or a start at guard only lacks the guard.
    *Basis:* `decisions.md#Q-16`, `decisions.md#Q-2`.
53. While the watchdog runs, it writes no line into the log of life of a run, and its own writing never counts as a sign of life.
    *Refuted by:* The watchdog appends to the run's log of life, or the stall measure takes the watchdog's own writing for a sign of life.
    *Basis:* `decisions.md#Q-17`, `decisions.md#Q-18`.
54. While a session runs unattended, it cannot arm a supervision or move the end of one; it can only end one.
    *Refuted by:* Arming, or moving the stated end, succeeds with the marker set.
    *Basis:* `decisions.md#Q-18`, `decisions.md#Q-17`.
55. When a night session is started, the start needs neither a change name nor a handover, and it opens no new Terminal window: the host runs where the launcher was called, or in the job's tmux window when the watchdog started it.
    *Refuted by:* The launcher asks for a change name or a handover, or dispatches the host into a new Terminal window.
    *Basis:* `decisions.md#Q-12`, `decisions.md#Q-21`, `decisions.md#Q-18`.
56. While a run is unattended, a direct write to the supervision record of a run — `watch.json` and `watchdog-state.json` — is denied on every registered host, through a file tool or through a shell command whose write target is the path; the watchdog's own `finish` stays allowed.
    *Refuted by:* With the marker set, such a write goes through on any host, or `finish` refuses.
    *Basis:* `decisions.md#Q-23`, `decisions.md#Q-18`.

## Non-goals

- Starting the OpenCode program. The day the maintainer switches, a change to ADR 0012 swaps the adapter.
- Enabling Codex, Pi or OpenCode for night use: each stays disabled until its proof is recorded after this change.
- Claude Code's sandbox at night: a test run of its own decides; until then Claude Code stands at guard only.
- The independent protected-input gate (bead `coding-harness-a6ns.7`): this change denies the edits through the rule list only.
- A wake of its own, a dashboard or a service that shows the watchdog's log, a phone or push alert.
- An operating-system scheduler other than macOS launchd, and supervising more than one session per run.
- A host check that runs by itself: the check stays an attended procedure; the change ships only the form its record takes.
- Seeing a write that names no path, as a script does that rewrites a file from inside: the rules are a brake, not a wall, as the rule list says today.
- New roles for the host folders, the pinned Pi or the runner in the kit: the kit change sets them.
- Removing the `agy-night` function from personal shell configuration: the documentation stops requiring it, and the maintainer removes it.
- A new public permission standard for shared agent permissions.

## Protected areas

- The customer instance (private, never named): no filename, field name or layer of it appears in any artifact of this change.
- The maintainer's home: personal settings, shell configuration and the existing Antigravity sidecar are read, never rewritten. Written under the home directory are only the run state — the run directory, its records and the settings of one start — and, each only when the maintainer runs the command that writes it, the installed thin launcher and the scheduler entry.
- Held paths — `provenance.yaml`, `decisions/gates.yaml`, `.claude/`, `.codex/`, `.agents/`, `.pi/`, `prompts/`, `templates/`, `.github/`, `.beads/`, `AGENTS.md`, `README.md`, `docs/journal/` and `docs/adr/` beyond the one new file: the implementation attempt edits none of them; the orchestrator edits them after the accepted attempt.
- `decisions.md` of this change: phases 2, 2b and 3 do not edit it.
- The enqueue rule of 2026-11-25 and the rule of the merge queue: unchanged.
- Day permissions: an attended session's permissions remain as they are.

## Definition of Done

- `make verify` green; the kit's empty-repository probe green.
- Moved in the same pull request: `docs/WORKFLOW.md`, `docs/orchestration.md`, `tools/claude-code/README.md` and `docs/adr/0029-one-night-launcher.md`. The `AGENTS.md` sentence and its template are proposed in the pull request, not edited by the attempt.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- Bead: the pull request closes `coding-harness-a6ns.5`, and its last commit carries `Closes-Bead: coding-harness-a6ns.5`.
- Special runs, each with its commit in the pull request body: the Claude Code and Antigravity host checks taken through the new launcher, each recording the host version, a forbidden command denied without a prompt, a blocked hook timeout and a blocked abnormal hook exit. A host without its recorded check is not enabled.
- The pull request names the accepted limits: guard-only hosts are a brake and not a wall; a write that names no path is not seen; the scheduler entry exists for macOS only; a host update voids its admission until the proof is repeated.

## Open decisions

None open for the maintainer. What follows are the details this spec settles itself; each is freely revisable and says why.

[DETAIL] S-10: The forbidden switches are kept per host in the registry, and the launcher accepts no switch for the host from the command line — everything after `--` is the prompt. What a night start adds for its host, such as a mode or an effort, stands in the night profile and reaches the host only when the registry permits that switch. Claude Code: `--settings`, `--permission-mode`, `--dangerously-skip-permissions`, `--allowedTools`, `--disallowedTools`, `--add-dir`. Antigravity: `--settings` and the switch that turns off its confirmations, read from the installed version's help in phase 4. Codex: `--dangerously-bypass-approvals-and-sandbox`, `--sandbox`, `--ask-for-approval`, `--full-auto`, `--config` and the switch that switches its hooks off. Pi: `--no-extensions`, `--extension` and every switch that drops or replaces the guard. Reason: one list in one place is what every adapter and the launcher read, and an unknown switch never reaches a host.

[DETAIL] S-17: What travels as part of the kit: the launcher, its adapters, the rule list, the hook adapters, Pi's guard renderer and the watchdog. What does not: the host folders (`.claude/`, `.agents/`, `.codex/`), `tools/` with the pinned Pi, and the runner with its session module and its policy extension; their roles stay as the kit change sets them. Reason: a receiving repository declares its own hosts and brings its own agent programs.

[DETAIL] S-20: One registry, the package `scripts/night_hosts/`, is the only place a host is named: program, ask capability, payload parser, guard registration, forbidden switches, sandbox, night form and adapter module. The launcher's host list, the ask capabilities, the parsers and the registrations are read from it, and a test refuses an entry that lacks a part its guard needs. `opencode` is an entry of its own whose adapter delegates to the Pi adapter. Pi's guard is an extension, so its entry carries no hook parser and no hook registration, and Pi cannot ask at night. Reason: one inventory cannot disagree with itself.

[DETAIL] S-23: The launcher's inputs and how each is read: arguments as a list, with the prompt being everything after `--`, never through a shell; environment variables only from a named allow-list, and `HARNESS_UNATTENDED` is not among them because the launcher sets it itself; settings files only as regular files, a symbolic link refused — this holds for the user's own settings too, and the refusal names the file; a declaration that names a program is accepted only for the registered host programs, which the adapter resolves itself. Reason: the launcher runs before any guard exists, so it must trust nothing it reads.

[DETAIL] S-3: The installed copy `~/.claude/night.py` is the thin Claude Code file. It finds the repository's launcher through the current Git root and refuses with exit 2 where the repository holds none; no path is fixed at install time. Reason: reading B of the row is the only one in which no fixed home path is written and no second start path survives.

[DETAIL] S-32: The admission file the pull request ships enables Claude Code and Antigravity only. Both checks are recorded through the new launcher; the Antigravity check of 2026-11-25 was taken on the old launch path and does not count. The implementation attempt writes no admission file and no check record. The orchestrator takes each check in an attended session after the accepted attempt: it admits the host provisionally without committing, starts the check session through the launcher, records what it observed, and commits entry and record together. The maintainer's merge of the decision pull request is the maintainer's write. Reason: a start through the launcher needs an enabled entry, so only a person who is present can take a check.

[DETAIL] S-33: The night profile (`monotrope/config/night-profile.json`) names the three writable places — `.claude/worktrees/`, the shared git directory and the run state directory — and that the network is on. Its floor is written in code: no added writable place, no lower protection level for a host, no host option the registry forbids; a project may be stricter. Where a host has a sandbox the sandbox is mandatory, a host without one needs its proven guard, and a host with a sandbox admitted at guard only names its open sandbox test. Reason: these are the three places of decision Q-20 and the two downsides the maintainer accepted with decision Q-16.

[DETAIL] S-36: Claude Code and Antigravity start at night as interactive sessions with every ask a deny (decision Q-21); only Codex and Pi get a non-interactive night form. The dialogs that can still wait for a person are listed in the host table: the host's external policy dialogs, its authentication dialogs, and a stopped or usage-limited session. Whether `agy` hands work to a process that already runs is read at the Antigravity host check; if it does, the watchdog takes "ended" from the job record instead of from the launcher's process. Reason: a print-mode session cannot receive the wake, and an unread host fact is not written as a fact.

[DETAIL] S-37: The watchdog's criteria are 31, 32, 40, 41, 42, 43, 44, 51, 53, 54 and 56. Its defaults: it checks every 30 minutes; two hours without a sign of life make a session stalled; three failed starts in a row end the retrying; it is installed on macOS through launchd, and other systems follow when needed; the scheduler entry is written only by `python3 scripts/night_watchdog.py install-scheduler`, which the maintainer runs attended. A supervision always states its end; arming and moving that end refuse with the marker set, ending a supervision never refuses, and a session may end its supervision and never extend it. Reason: the maintainer accepted that the watchdog may restart a session but never loosen its rules (decision Q-17), and asked for a guard against restart loops (decision Q-18).

[DETAIL] S-39: Pi's guard is a module of the Pi adapter. It renders the extension's data block from the rule list — Pi's ask patterns, the name of the marker and its one value, the protected inputs — and the extension asks the shared check (`python3 scripts/agent_policy.py decide --host pi …`) for every shell command; a check that fails or does not answer in time blocks the call. At night an ask is a block whether or not a window can ask; an attended session keeps the behaviour of ADR 0012. Reason: a copy of the rule interpreter in JavaScript would be a second rule list in disguise.

[DETAIL] S-40: A check record (`monotrope/config/night-checks/<host>.json`) is written only by `python3 scripts/night.py record-check <host> --observed <file>`, which reads the installed version itself and refuses an incomplete observation. It names the host, the host version, the date, the commit, the platform, and one outcome with an observed sentence for each required case: the marker reached the guard; a forbidden command was denied without a prompt; an edit of a protected input was denied; a hook that did not answer in time was blocked; a hook that ended abnormally was blocked; and at the level sandbox-and-guard a write outside the writable places was refused. The bar is the host check of `plans/changes/agent-policy-list/spec.md` (its criterion 17) plus the live blocked command of decision Q-2. Reason: the record must let a reader see what was seen, and on which version.

[DETAIL] S-42: In an unattended run the rule list denies the four inputs on every host: the admission file with its check records, the night profile, the rule list that holds the forbidden switches, and the launcher with its adapters. The list also holds the files that apply the rules — the hook adapters and the watchdog — and the supervision record of a run, `watch.json` and `watchdog-state.json` in the run state directory, which only the watchdog's commands write; both are stricter than the four. An attended session may edit them. The launcher reads the main checkout's copies. Reason: a session that can rewrite its own limits has none, the main checkout is read-only at night (decision Q-20), and a session that could write its own supervision record would arm its own restart (decision Q-18).

[DETAIL] S-43: `monotrope/config/` does not exist yet; this change creates it with the night profile, the admission file and the check records. The profile travels with the kit; the admission file and the check records are this repository's own, as its adoption days are (ADR 0014). Reason: decision Q-24 puts them there now; the kit change's central path lookup replaces the lookup this change writes once that change has merged.

[DETAIL] S-1 with decisions Q-3 and Q-21: A start is a command line that the adapter builds and the launcher runs where it was called, never the session verb's dispatch into a Terminal window, and it needs no change name and no handover. The night forms stand in the adapters and import nothing of the runner's session module, because the adapters travel and the session module stays home; the attended form of `scripts/stage2_session.py` is not changed. Reason: decision Q-21 puts the night forms into the adapters, and the detail S-17 names what travels.

[DETAIL] Decision Q-12 with decisions Q-3 and Q-21: Codex and Pi start at night through the launcher's adapters and no longer through the runner's session verb. What stays from decision Q-12 is that a prompt the guard cannot deny ends the call and that the refused bypass switches stand on one shared list (criterion 9). Reason: the later answers of the maintainer move every night start into the one launcher.

[DETAIL] S-14 with decision Q-21: The non-interactive night form applies to Codex and Pi; Claude Code and Antigravity stay interactive. Reason: the later answer of the maintainer narrows the earlier detail.

[DETAIL] Decision Q-13 with criterion 8 of `plans/changes/agent-policy-list/spec.md`: From this change on only `1` marks a run unattended; `true` and every other value are attended. The neighbouring criterion said "nonempty and differs from `0`"; its test and the sentence in `docs/WORKFLOW.md` change with it. Reason: the later answer of the maintainer narrows the earlier criterion.

[DETAIL] The exit codes of the launcher: 2 for every refusal before a child starts, 127 when the registered program is missing, the child's own code when it ends normally, and 128 plus the signal number for a signal. Reason: the watchdog must tell a refusal, which it does not retry, from a crash, which it may.

[DETAIL] Codex's hook payload and its non-interactive switches are read from the documentation of the installed version in phase 4; until then the registry holds no registration for Codex, none is rendered, and Codex stays disabled in the admission file. Reason: a guessed payload form would be a guard that does not guard.

[DETAIL] A host update voids its admission until the proof is repeated (decision Q-19). For Claude Code, which updates itself, this can stop the night start without any change in the repository; the refusal names the two versions. Reason: named here so that nobody reads it as a fault of the launcher.

[DETAIL] The phase-4 appetite stays 12 hours including repairs, although decisions Q-18 and Q-22 moved the watchdog and Pi's guard into this change: it is a stop, not an estimate, and the night-run rule lets the lane go on with a doubled appetite. The plan therefore orders the work in slices that are each usable on their own.
