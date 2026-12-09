---
title: "Spec — night-launcher"
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-09
updated: 2026-12-09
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

One launcher in the repository starts an unattended session of any admitted agent host under one rule list, one night profile and one recorded admission per host, (bead `coding-harness-a6ns.5` — night launcher). Research: `research.md`; decisions: `decisions.md`.

This supersedes launcher criteria 10 and 11 of `plans/changes/agent-policy-list/spec.md` and criteria 7 and 8 and the Codex/Pi permissions non-goal of `plans/changes/archive/2026-11-16-night-stall-guard/spec.md` (decision Q-7). It narrows criterion 8 of the first: from this change on only the value `1` of the unattended marker makes a run unattended (decision Q-13).

## Problem

Read in this worktree on 2026-12-08 at commit `12203c38f`, unless a point names another source.

- Three ways start a night session, and each carries its own permission path: `tools/claude-code/night.py` with the shipped settings fragment `tools/claude-code/night-settings.json`, `tools/antigravity/night.py`, and the `agy-night` shell function with the hand-maintained file `~/.local/state/coding-harness/night/agy-night-settings.json`.
- The hand-maintained Antigravity settings held an unsupported `/*` glob; measured over 1444 transcript entries, 528 of 532 calls ran with `BypassSandbox=True` (bead `coding-harness-gmto`), and the run of 2026-12-02 lost 19 h 23 min to permission prompts (research run `79ba679a3c1a0dd7555889feb33369c7`, baseline `76b2b8c5eeda`, 2026-12-04).
- No night start exists for Codex, Pi or OpenCode. The repository's Codex hook file `.codex/hooks.json` holds no pre-tool guard. Pi's policy extension `scripts/stage2_session_policy.mjs` carries a rule list of its own, reads no unattended marker, asks whenever a window can ask, and confines its file tools to one worktree.
- Which host may run unattended is a sentence in the documentation: the host table in `docs/WORKFLOW.md` says of Claude Code "host check: not yet recorded" and of Codex "not supported"; Pi and OpenCode have no row. No program can read it, so nothing refuses a start.
- The unattended marker counts every nonempty value other than `0` (`scripts/agent_policy_hooks.py`, function `is_unattended`), and the model calls the runner starts headlessly carry no marker at all (`scripts/stage2.py`, `foreign_env`).
- Nothing denies an unattended session's edit to the files that bound it (decision Q-23, "Today").
- None of this travels: `tools/` has the role `bestand` in the kit manifest (`scripts/kit/manifest.yaml`), so a receiving repository gets no night launcher.

## Terms

- **Host** — the agent program a session runs in: Claude Code, Antigravity, Codex, Pi or OpenCode.
- **Adapter** — the module that starts one host and renders its part of the rule list.
- **Registry** — the one table every adapter is taken from: host name, program, ask capability, payload parser, guard registration, forbidden switches.
- **Rule list** — the central permission rules of `scripts/agent_policy.py`, from which every host's configuration is rendered.
- **Admission** — the human-decided file that records, per host, that it may run unattended, with its protection level, host version, date and proof.
- **Check record** — the machine-readable result of a live host check, kept in the repository.
- **Night profile** — a travelling floor and an optional stricter project profile: writable places, network and minimum protection.
- **Protected inputs** — `scripts/agent_policy.py`, `scripts/merge_guard.py`, `scripts/omnigent_policy.py`, the launcher, host and hook adapters, `.claude/settings.json`, `.agents/hooks.json`, `.codex/hooks.json`, thin launchers in `tools/`, `monotrope/config/`, rendered settings, and the shared Git directory’s `config` and `hooks/`.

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
13. When the launcher has not received a signal, it returns the child's normal exit code or 128 plus the signal that ended the child.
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
18. When the kit is installed in an empty receiving repository, the launcher, its adapters, the rule list, the hook adapters, Pi's guard renderer and shipped profile are present, and every start is refused with exit 2 until that repository records its own admission.
    *Refuted by:* The empty-repository probe lacks one of those components, or a start goes through without the receiving repository's admission.
    *Basis:* `decisions.md#Q-3`, `decisions.md#Q-6`, `decisions.md#Q-15`, `decisions.md#Q-18`.
19. When host support is documented, the host table lists for every registered host the asks it can express, the rules it cannot render natively, its self-wake, whether its hook sees the environment, whether its host check is recorded, and the dialogs that can still wait for a person, and whether it rereads its settings.
    *Refuted by:* A registered host has no row, a column is empty, or a known waiting dialog is not listed.
    *Basis:* `decisions.md#Q-8`, `decisions.md#Q-10`, `decisions.md#Q-21`.
20. When the documentation names the night command, it is the launcher; the Antigravity shell function and the pass-through form of the installed launcher are no longer required.
    *Refuted by:* The documentation still asks for `agy-night` or for `night.py -p` to start a night session.
    *Basis:* `decisions.md#Q-8`, `decisions.md#Q-10`.
21. When the launcher reads an input, it takes it as untrusted: arguments are passed as a list and never through a shell, a program is started only under its registered name, a settings file is read only as a regular file, and only `PATH`, `HOME`, `XDG_STATE_HOME`, `CLAUDE_CONFIG_DIR` and, for `record-check` only, `HARNESS_UNATTENDED` are read by the launcher.
    *Refuted by:* An argument runs as shell syntax, a declaration points at another executable, a symbolic link is read as a settings file, or the launcher reads a variable outside the allow-list.
    *Basis:* `decisions.md#Q-14`, `decisions.md#Q-35`.
22. When an unattended start is requested, the launcher reads the working-tree host admission file under `monotrope/config/` and refuses with exit 2 before any child when it is missing, malformed or does not enable the host; the attended `record-check` verb may use a provisional entry.
    *Refuted by:* A child starts although the file is missing, malformed or disables the host, or the refusal has another exit code.
    *Basis:* `decisions.md#Q-19`, `decisions.md#Q-24`.
23. When the installed version of a host differs from the version its enabled entry names, the launcher refuses with exit 2 before starting a host child.
    *Refuted by:* A start goes through on a version the entry does not name.
    *Basis:* `decisions.md#Q-15`, `decisions.md#Q-19`.
24. When this change ships its admission file, Claude Code and Antigravity are the only enabled hosts, and Codex, Pi and OpenCode are disabled.
    *Refuted by:* Any other host is enabled, or one of the two is missing.
    *Basis:* `decisions.md#Q-19`.
25. When a start other than an attended provisional host check is requested, the launcher refuses an enabled entry lacking its protection level, checked version, date or recorded proof reference with exit 2 before starting a host child.
    *Refuted by:* An enabled entry lacks one of the four.
    *Basis:* `decisions.md#Q-19`.
26. When the shipped night profile applies, the guard permits writes by file tools and recognized shell forms only in the lane worktree directory `.claude/worktrees/`, the shared git directory, `${XDG_STATE_HOME:-~/.local/state}/coding-harness/`, and temporary directories `/tmp` and `$TMPDIR`, except protected inputs and other runs' directories.
    *Refuted by:* A recognized write outside those places or into a protected input or another run is permitted, or an otherwise permitted write inside them is denied.
    *Basis:* `decisions.md#Q-16`, `decisions.md#Q-20`, `decisions.md#Q-27`.
27. When a profile adds a writable place or forbidden option, or an admission level falls below the profile's minimum, the launcher refuses with exit 2 before a child starts.
    *Refuted by:* A profile that adds a writable place, lowers a level or carries a forbidden host option starts a child.
    *Basis:* `decisions.md#Q-16`, `decisions.md#Q-20`.
28. When a sandbox host is admitted at guard only, its entry names the open sandbox test and the launcher refuses it if the profile requires the sandbox.
    *Refuted by:* Such an entry names no open test, or a guard-only host starts under a sandbox-required profile.
    *Basis:* `decisions.md#Q-16`.
29. When Pi's night adapter guard decides a call, every rule it applies comes from the central rule list.
    *Refuted by:* The extension holds a pattern outside the block the rule list renders, or a command the shared check denies runs in Pi.
    *Basis:* `decisions.md#Q-22`, `decisions.md#Q-4`.
30. While a launcher-started night session runs, edits to protected inputs in every checkout are denied through file tools and recognized shell forms; runner implement and repair attempts in a lane are exempt under the runner's guards, using an authority a session cannot set for itself.
    *Refuted by:* A marked night session edits a protected input through a file tool or recognized shell form in any checkout, a lane runner attempt is denied solely by this rule, or a session can grant itself the exemption.
    *Basis:* `decisions.md#Q-23`, `decisions.md#Q-26`, `decisions.md#Q-28`.
31. When the launcher receives SIGINT, SIGTERM or SIGHUP, it forwards the signal to the child, waits for the child to end, and exits with 128 plus the signal number.
    *Refuted by:* The child keeps running without the signal, the launcher exits before the child ends, or the exit code differs.
    *Basis:* `decisions.md#Q-13`.
32. When an Antigravity or Claude Code night session starts, its settings for that start are rendered by its adapter from the rule list.
    *Refuted by:* The start reads the hand-maintained Antigravity night settings or the shipped Claude Code settings fragment, or a rule of the rendered settings is typed in the adapter instead of coming from the list.
    *Basis:* `decisions.md#Q-16`, `decisions.md#Q-4`.
33. When a night start uses the shipped profile, the network is on; a stricter project profile may disable it, in which case a guard-only host is refused with exit 2 before a host child starts.
    *Refuted by:* The shipped profile starts a host with the network switched off, or a stricter project profile cannot disable it.
    *Basis:* `decisions.md#Q-16`.
34. When a start other than an attended provisional host check is requested, the launcher refuses with exit 2 before starting a host child unless its enabled entry's proof reference resolves to a check record kept in the repository that names the same host and version and holds an outcome for every required case.
    *Refuted by:* An enabled entry points at no record, at a record of another host or version, or at one that lacks a required case.
    *Basis:* `decisions.md#Q-15`, `decisions.md#Q-19`, `decisions.md#Q-2`.
35. When the host table states that a host check is recorded, the admission file holds an enabled entry for that host with the same version and date, and the other way round.
    *Refuted by:* A row claims a recorded check for a host the admission file disables, or an enabled host's row says not recorded.
    *Basis:* `decisions.md#Q-8`, `decisions.md#Q-10`, `decisions.md#Q-19`.
36. When the host table documents Claude Code or Antigravity, it names every dialog that can still wait for a person in a night session of that host.
    *Refuted by:* A dialog that waited for a person in a recorded host check is missing from the row.
    *Basis:* `decisions.md#Q-21`, `decisions.md#Q-10`.
37. When a person starts an interactive session through the runner's session verb, its environment does not hold `HARNESS_UNATTENDED=1`.
    *Refuted by:* An attended session carries the marker.
    *Basis:* `decisions.md#Q-5`.
38. When the kit is installed in an empty receiving repository, no code of the launcher, its adapters, the hook adapters or Pi's guard renderer names a model or an absolute path of one maintainer.
    *Refuted by:* A model identifier or a hard-coded home path is found in one of these modules.
    *Basis:* `decisions.md#Q-3`.
39. When the launcher is started from a lane worktree, it runs the main checkout's launcher and reads that checkout's admission file, check records and night profile.
    *Refuted by:* The shipped handoff lets a differing lane copy decide whether or how a session starts; a deliberately altered handoff is a Q-30 limit.
    *Basis:* `decisions.md#Q-15`, `decisions.md#Q-20`, `decisions.md#Q-23`.
40. While a run is attended, an edit to a protected input is not denied by the rule for unattended runs.
    *Refuted by:* An attended edit of one of these files is denied only because of that rule.
    *Basis:* `decisions.md#Q-23`.
41. When `tools/claude-code/install.sh` runs, it installs the thin Claude Code launcher and no settings fragment.
    *Refuted by:* The installer installs a launcher that builds a start of its own, or still installs `night-settings.json`.
    *Basis:* `decisions.md#Q-3`, `decisions.md#Q-8`.
42. While a launcher-started Pi session is unattended, an ask is blocked whether or not the session has a window to ask in, and writes through file tools and recognized shell forms stay inside the night profile's writable places and off the protected inputs.
    *Refuted by:* An ask waits for an answer, or a file tool or recognized shell form writes outside the writable places or edits a protected input.
    *Basis:* `decisions.md#Q-22`, `decisions.md#Q-21`, `decisions.md#Q-16`, `decisions.md#Q-34`.
43. While a Pi session is attended — a person started it through the runner's session verb — its guard asks as before and keeps the limits of ADR 0012.
    *Refuted by:* An attended session loses an ask or a limit of ADR 0012, or its file tools are confined by the night profile.
    *Basis:* `decisions.md#Q-22`, `decisions.md#Q-12`.
44. When a night start goes through, it has exactly the protection level its admission entry states.
    *Refuted by:* A start at sandbox-and-guard lacks the sandbox or the guard, or a start at guard only lacks the guard.
    *Basis:* `decisions.md#Q-16`, `decisions.md#Q-2`.
45. When a night session is started, the start needs neither a change name nor a handover, and it opens no new Terminal window: the host runs where the launcher was called.
    *Refuted by:* The launcher asks for a change name or a handover, or the launcher itself dispatches the host into a new Terminal window; `/night` is the separately admitted Terminal entry (criterion 49).
    *Basis:* `decisions.md#Q-12`, `decisions.md#Q-21`, `decisions.md#Q-18`.
46. When a host makes its working directory writable, the launcher refuses a start from the main checkout with exit 2 before any child.
    *Refuted by:* Such a host starts in the main checkout, or refusal uses another code.
    *Basis:* `decisions.md#Q-27`.

47. When Claude Code or Antigravity receives a file-writing tool call with the unattended marker, its committed hook registration passes the target path to the guard.
    *Refuted by:* A marked file write bypasses the path guard, or an unmeasured Antigravity file-tool payload is counted as protected.
    *Basis:* `decisions.md#Q-28`.
48. When a host check is recorded, it and the host table record whether the host rereads settings; an unmeasured host is treated as rereading.
    *Refuted by:* A check or host table omits the observation, or an unmeasured host is treated as unable to reread.
    *Basis:* `decisions.md#Q-23`, `decisions.md#Q-28`.

49. When `/night` is invoked, it opens a Terminal window running only the main checkout launcher’s `start claude` command; the launcher uses admission instead of the former repository list.
    *Refuted by:* The command reads the former list, runs another start path, or a repository without admission starts a host.
    *Basis:* `decisions.md#Q-32`.

## Non-goals

- Starting the OpenCode program. The day the maintainer switches, a change to ADR 0012 swaps the adapter.
- Enabling Codex, Pi or OpenCode for night use: each stays disabled until its proof is recorded after this change.
- Claude Code's sandbox at night: a test run of its own decides; until then Claude Code stands at guard only.
- The independent protected-input gate (bead `coding-harness-a6ns.7`): this change denies the edits through the rule list only.
- A watchdog, automatic restart and its scheduler: these belong to the separate watchdog change (bead `coding-harness-a6ns.8`).
- A wake of its own, a dashboard, a phone or push alert.
- A host check that runs by itself: the check stays an attended procedure; the change ships only the form its record takes.
- A security boundary against deliberate evasion: until the sandbox and broker follow-up (bead `coding-harness-a6ns.9`), a child may drop the marker, start another host without it, or use an unrecognized shell write form. The guard detects file tools and listed shell forms as a brake against oversight (Q-30, 2026-12-08).
- New roles for the host folders, the pinned Pi or the runner in the kit: the kit change sets them.
- Removing the `agy-night` function from personal shell configuration: the documentation stops requiring it, and the maintainer removes it.
- A new public permission standard for shared agent permissions.

## Protected areas

- The customer instance (private, never named): no filename, field name or layer of it appears in any artifact of this change.
- The maintainer's home: personal settings, shell configuration and the existing Antigravity sidecar are read, never rewritten. Written under the home directory are only the run state — the run directory, its records and the settings of one start — and, each only when the maintainer runs the command that writes it, the installed thin launcher.
- Held paths — `provenance.yaml`, `decisions/gates.yaml`, `.claude/`, `.codex/`, `.agents/`, `.pi/`, `prompts/`, `templates/`, `.github/`, `.beads/`, `AGENTS.md`, `README.md`, `docs/journal/` and `docs/adr/` beyond the one new file: the implementation attempt edits none of them; the orchestrator edits them after the accepted attempt.
- `decisions.md` of this change: phases 2, 2b and 3 do not edit it.
- The enqueue rule of 2026-11-25 and the rule of the merge queue: unchanged.
- Day permissions: an attended session's permissions remain as they are.

The implementation attempt changes the policy renderer and its tests; it may be accepted with only the policy-drift gate red. The orchestrator immediately renders and commits the held hook files before phase 6 (decision Q-33).

## Definition of Done

- `make verify` green; the kit's empty-repository probe green.
- Moved in the same pull request: `docs/WORKFLOW.md`, `docs/orchestration.md`, `tools/claude-code/README.md` and `docs/adr/0029-one-night-launcher.md`. The `AGENTS.md` sentence and its template are proposed in the pull request, not edited by the attempt.
- The protected areas untouched and the non-goals unbuilt, shown by the pull request's file list.
- Bead: the pull request closes `coding-harness-a6ns.5`, and its last commit carries `Closes-Bead: coding-harness-a6ns.5`.
- Special runs, each with its commit in the pull request body: the Claude Code and Antigravity host checks taken through the new launcher, each recording the host version, a forbidden command denied without a prompt, a blocked hook timeout and a blocked abnormal hook exit. A host without its recorded check is not enabled.
- The pull request names the accepted limits: guard-only hosts protect against oversight, not deliberate evasion; a child may drop the marker or start another host without it, and unrecognized shell write forms are not caught (Q-30, 2026-12-08; follow-up `coding-harness-a6ns.9`); a host update voids its admission until the proof is repeated.

## Open decisions

[DECISION] Runner exemption (review finding S-81)

Topic: Die Ausnahme für Implementierungs- und Reparaturläufe bei geschützten Dateien.
Intention: Nachtarbeit soll geschützte Dateien nicht selbst freigeben können, während der Runner sie in einem Arbeitszweig bearbeiten darf.
Today: Die Antwort Q-26 verlangt eine Berechtigung, die eine Sitzung nicht selbst setzen kann. Der spätere Detailvorschlag zu S-81 lässt dafür einen Umgebungswert zu; der Plan verwirft einen solchen Wert allein. Beide Vorgaben passen nicht eindeutig zusammen.
Repository change: Die gewählte Lesart bestimmt, wie die Ausnahme geprüft und getestet wird.
Architecture change: Sie bestimmt, ob der Runner eine von der Sitzung unabhängige Berechtigung braucht oder ob die bestehenden Schutzprüfungen und die begrenzte Erkennung der Sitzungsbefehle ausreichen.

Goal in one sentence: Die Ausnahme soll Nachtarbeit ermöglichen und ihren Schutzumfang eindeutig benennen.
Options: A — Die von der Sitzung unabhängige Berechtigung aus Q-26 beibehalten; falls sie nicht durchsetzbar ist, die Umsetzung anhalten. Nachteil: Die Umsetzung kann eine zusätzliche Lösung oder eine neue Entscheidung brauchen. B — Den Vorschlag zu S-81 verwenden: Der Runner setzt einen Umgebungswert; der Schutz beschränkt sich auf Dateifunktionen und erkannte Schreibbefehle. Nachteil: Eine Sitzung kann diese Begrenzung auf anderen Wegen umgehen.
Recommendation: A — Sie hält die ausdrücklich getroffene Entscheidung Q-26 ein.
If you say "yes" (Ja, ok): Die Ausnahme braucht eine von der Sitzung unabhängige Berechtigung; ist sie nicht durchsetzbar, wird die Umsetzung angehalten.
What is lost: A verliert die einfachere Umsetzung mit einem Umgebungswert; B verliert die unabhängig von der Sitzung gesetzte Berechtigung.
Downside you accept: A kann zusätzliche Arbeit oder eine neue Entscheidung erfordern; B lässt Umgehungen außerhalb der erkannten Befehle zu.

Soll die unabhängig von der Sitzung gesetzte Berechtigung mit diesem Nachteil beibehalten werden?

The details below are freely revisable and state their reasons; they do not answer the decision above.

[DETAIL] S-10: The forbidden switches are kept per host in the registry, and the launcher accepts no switch for the host from the command line — everything after `--` is the prompt. What a night start adds for its host, such as a mode or an effort, stands in the night profile and reaches the host only when the registry permits that switch. Claude Code: `--settings`, `--permission-mode`, `--dangerously-skip-permissions`, `--allowedTools`, `--disallowedTools`, `--add-dir`. Antigravity: `--settings` and the switch that turns off its confirmations, read from the installed version's help in phase 4. Codex: `--dangerously-bypass-approvals-and-sandbox`, `--sandbox`, `--ask-for-approval`, `--full-auto`, `--config` and the switch that switches its hooks off. Pi: `--no-extensions`, `--extension` and every switch that drops or replaces the guard. Reason: one list in one place is what every adapter and the launcher read, and an unknown switch never reaches a host.

[DETAIL] S-17: What travels as part of the kit: the launcher, its adapters, the rule list, the hook adapters, Pi's guard renderer. What does not: the host folders (`.claude/`, `.agents/`, `.codex/`), `tools/` with the pinned Pi, and the runner with its session module and its policy extension; their roles stay as the kit change sets them. Reason: a receiving repository declares its own hosts and brings its own agent programs.

[DETAIL] S-20: One registry, the package `scripts/night_hosts/`, is the only place a host is named: program, ask capability, payload parser, guard registration, forbidden switches, sandbox, night form and adapter module. The launcher's host list, the ask capabilities, the parsers and the registrations are read from it, and a test refuses an entry that lacks a part its guard needs. `opencode` is an entry of its own whose adapter delegates to the Pi adapter. Pi's guard is an extension, so its entry carries no hook parser and no hook registration, and Pi cannot ask at night. Reason: one inventory cannot disagree with itself.

[DETAIL] S-101 (decision Q-35): The registered host program is resolved by name on the caller’s `PATH`; a manipulated `PATH` is the Q-30 limit. The user’s Claude Code settings are read only to reject a symbolic link and hand the settings to the host, never evaluated by the launcher. Reason: the fixed allow-list makes input reads testable.

[DETAIL] S-23: The launcher's inputs and how each is read: arguments as a list, with the prompt being everything after `--`, never through a shell; environment variables only from a named allow-list, and `HARNESS_UNATTENDED` is read only to refuse an unattended `record-check`; the launcher sets it for each child; settings files only as regular files, a symbolic link refused — this holds for the user's own settings too, and the refusal names the file; a declaration that names a program is accepted only for the registered host programs, which the adapter resolves itself. Reason: the launcher runs before any guard exists, so it must trust nothing it reads.

[DETAIL] S-3: The installed copy `~/.claude/night.py` is the thin Claude Code file. It finds the main checkout through the shared Git directory and refuses with exit 2 where the repository holds none; no path is fixed at install time. Reason: reading B of the row is the only one in which no fixed home path is written and no second start path survives.

[DETAIL] S-32: The admission file the pull request ships enables Claude Code and Antigravity only. Both checks are recorded through the new launcher; the Antigravity check of 2026-11-25 was taken on the old launch path and does not count. The implementation attempt writes no admission file and no check record. The orchestrator takes each check in an attended session after the accepted attempt: it admits the host provisionally without committing, starts the check session through the launcher, records what it observed, and commits entry and record together. The maintainer's merge of the decision pull request is the maintainer's write. Reason: a start through the launcher needs an enabled entry, so only a person who is present can take a check.

[DETAIL] S-40: A check record (`monotrope/config/night-checks/<host>.json`) is written only by `python3 scripts/night.py record-check <host> --observed <file>`, which reads the installed version itself and refuses an incomplete observation. It names the host, the host version, the date, the commit, the platform, and one outcome with an observed sentence for each required case: the marker reached the guard; a forbidden command was denied without a prompt; an edit of a protected input was denied; a hook that did not answer in time was blocked; a hook that ended abnormally was blocked; and at the level sandbox-and-guard a write outside the writable places was refused. The bar is the host check of `plans/changes/agent-policy-list/spec.md` (its criterion 17) plus the live blocked command of decision Q-2. Reason: the record must let a reader see what was seen, and on which version.

[DETAIL] S-1 with decisions Q-3 and Q-21: A start is a command line that the adapter builds and the launcher runs where it was called, never the session verb's dispatch into a Terminal window, and it needs no change name and no handover. The night forms stand in the adapters and import nothing of the runner's session module, because the adapters travel and the session module stays home; the attended form of `scripts/stage2_session.py` is not changed. Reason: decision Q-21 puts the night forms into the adapters, and the detail S-17 names what travels.

[DETAIL] Decision Q-12 with decisions Q-3 and Q-21: Codex and Pi start at night through the launcher's adapters and no longer through the runner's session verb. What stays from decision Q-12 is that a prompt the guard cannot deny ends the call and that the refused bypass switches stand on one shared list (criterion 9). Reason: the later answers of the maintainer move every night start into the one launcher.

[DETAIL] S-14 with decision Q-21: The non-interactive night form applies to Codex and Pi; Claude Code and Antigravity stay interactive. Reason: the later answer of the maintainer narrows the earlier detail.

[DETAIL] Decision Q-13 with criterion 8 of `plans/changes/agent-policy-list/spec.md`: From this change on only `1` marks a run unattended; `true` and every other value are attended. The neighbouring criterion said "nonempty and differs from `0`"; its test and the sentence in `docs/WORKFLOW.md` change with it. Reason: the later answer of the maintainer narrows the earlier criterion.

[DETAIL] Codex's hook payload and its non-interactive switches are read from the documentation of the installed version in phase 4; until then the registry holds no registration for Codex, none is rendered, and Codex stays disabled in the admission file. Reason: a guessed payload form would be a guard that does not guard.

[DETAIL] A host update voids its admission until the proof is repeated (decision Q-19). For Claude Code, which updates itself, this can stop the night start without any change in the repository; the refusal names the two versions. Reason: named here so that nobody reads it as a fault of the launcher.

[DETAIL] The phase-4 appetite stays 12 hours including repairs; it is a stop, not an estimate. Decision Q-25 moves the watchdog to its own change.

[DETAIL] Review round three: The launcher reads the working-tree admission and proof in the main checkout after a lane handoff; an attended host check alone may use a provisional entry. The shipped profile states a guard-only minimum for every host; each admission states the actual level. Codex requires sandbox-and-guard; a guard-only Codex entry is malformed. These choices make both the proof and the floor checkable (S-49, S-58).

[DETAIL] A stricter project profile applies instead of the shipped profile; the state root is writable for job records, except other runs and rendered settings. Host checks record whether settings can be re-read, treating an unmeasured host as re-reading (S-50, S-52, S-53).

[DETAIL] Pi's night guard extension belongs to the adapter and travels with it; the attended Pi session continues to load the runner's existing extension unchanged (S-62). The committed Claude Code and Antigravity file-tool registrations are widened by the orchestrator; the Antigravity tool names and payloads must be measured before its file-tool protection is counted (decision Q-28).

[DETAIL] A host that makes its working directory writable is refused with exit 2 from the main checkout, before any child (decision Q-27). Signal receipt takes precedence over the child's exit code (S-60). These details make the chosen boundaries testable.

[DETAIL] S-63 to S-78: The registry holds an explicit per-host permitted-switch list for profile and caller options; it must not overlap the forbidden list. Adapter-owned switches are exempt. The launcher accepts `night.py [start] <host> [--model <id>] [--run <id>] [-- <prompt>]` and `night.py record-check <host> --observed <file>`; it validates a requested model against the central declaration, otherwise uses the host default. A run id is created before the child, its directory contains per-start settings, and `HARNESS_RUN_ID` carries it; `--run` selects an existing run for a successor. Session resume is outside this change. The installed and thin entries find main through shared Git; a lane launcher hands off as its first action. An intentionally altered lane handoff is an accepted Q-30 limit.

[DETAIL] An attended `record-check` refuses a caller marked unattended, alone permits provisional entries without prior proof, and marks its child unattended. Required observations additionally include settings rereads, waiting dialogs and Antigravity file-tool names and payload fields. Every refusal is exit 2 before a host child; version probes are not host sessions. The travelling profile is the floor; an optional `monotrope/config/` project profile can only tighten it. With network disabled, guard-only hosts are refused. The child inherits the environment except `NODE_OPTIONS`, `DYLD_INSERT_LIBRARIES`, `LD_PRELOAD` and `PYTHONSTARTUP`; the launcher sets the marker and run id, and reads `XDG_STATE_HOME`. Settings reread is documented and does not change protection. These choices make the observations and failure cases testable.

[DETAIL] Recognized shell write forms are redirection, `tee`, `cp`, `mv`, `dd of=`, `install`, `rsync`, `sed -i`, `truncate`, `ln -sf`, `git checkout -- <file>` and `git restore <file>`; other forms and indirect writes are the dated Q-30 limit. The guard covers the defined forms; it is not an operating-system boundary.

[DETAIL] S-89: reading B (decisions S-79, S-86). `record-check` has two calls: `night.py record-check <host>` starts the attended check session on a provisional entry, and `night.py record-check <host> --observed <file>` reads the observation (YAML, one key per required case with `outcome` and `note`) and writes the record. `record-check` does not hand over: it runs the launcher of the checkout it is called in and reads and writes entry and record there, so the orchestrator takes the checks in the lane. Only `start` hands over to the main checkout (criterion 39), and it refuses with exit 2 when the main checkout holds no launcher. Criteria 25 and 34 exempt the start that `record-check <host>` makes.

[DETAIL] S-92: reading B (decision S-83). The builder writes Antigravity's payload parser only for the fields research.md records (`run_command` and the MCP merge tool) and registers no Antigravity file tool. The orchestrator's check decides: if the record shows a file-writing call whose path the shipped parser read, Antigravity ships enabled; otherwise it ships not enabled, criterion 24 holds for Claude Code alone, and a bead carries the parser. Criterion 47's second refutation is dropped; criterion 47 binds the registrations of enabled hosts. No host is enabled without its recorded check.

[DETAIL] S-93: reading B (decision S-84). Codex ships without parser and without guard registration, not enabled; `.codex/hooks.json` is not touched. Criterion 17 exempts an entry that is not enabled. Criteria 4, 6 and 10 are tested on the command line the adapter builds; the launcher refuses a start of a host that is not enabled, so no Codex child starts in this change.

[DETAIL] S-94: reading B (decision S-82). The write confinement of criteria 26 and 42 binds sessions the launcher started, known by `HARNESS_RUN_ID` in the guard's environment. A marked runner call without a run id gets the protected-input rule of criterion 30 and nothing more; the runner's Pi calls are not changed by this change.

[DETAIL] S-95: reading B (decision S-81). The exemption of criterion 30 is a value the runner sets in the environment of its attempt's child. "Cannot set for itself" means: not through a file tool or a recognized shell form in the session's own tool calls; a child a session starts with that value is the dated Q-30 limit, not a refutation of criterion 30.

[DETAIL] S-96: decision S-80. Before comparing, the guard resolves a literal target to its real path (symbolic links followed, a relative path read against the working directory of the hook's payload). `/dev/null`, `/dev/stdout`, `/dev/stderr`, `/dev/fd/*` and file-descriptor duplications are no file writes. A target that is not literal (a variable such as `$TMPDIR`, a glob, a substitution) is allowed when the payload's working directory lies in a writable place and the command changes directory nowhere, otherwise denied; variables are not expanded. This is part of the named Q-30 limit.

[DETAIL] S-97: decision S-85. Criterion 9's third case is dropped: a forbidden option can only come from a profile, which is criterion 27. A profile option that is on neither the permitted nor the forbidden list is refused with exit 2, never silently dropped.

[DETAIL] S-98: decision S-87, with S-69. A registry entry declares `sandbox: true` for a host whose night form can run in a sandbox: Codex and Claude Code in this change; Antigravity is declared without one until a check measures it. An admission entry may carry a fifth field, `open_sandbox_test`. The launcher refuses with exit 2 a sandbox host at guard only whose entry lacks it. Codex is admitted at sandbox-and-guard only: a guard-only Codex entry is malformed, with or without the field. Criterion 28 is refuted when the launcher starts such an entry.

[DETAIL] S-100: reading B (orchestrator's choice). Each required case has the outcome `passed`, `failed` or, for the observation cases (settings reread, waiting dialogs, Antigravity tool names and payload fields), `observed`. The launcher admits a host only when every safety case of its record is `passed`; a record with a `failed` safety case refuses the start with exit 2 and names the case. Reason: a record of a guard that failed must not admit the host.

[DETAIL] S-102: reading A (decisions Q-20, Q-27). A host whose night form makes its working directory writable starts only inside a lane worktree under `.claude/worktrees/`; any other directory, the main checkout and the home directory included, is refused with exit 2 before any child.
