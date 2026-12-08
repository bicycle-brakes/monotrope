---
title: "Design — night-launcher"
category: design
created: 2026-12-08
updated: 2026-12-08
status: draft
implementation_status: none
date: 2026-12-08
last_reviewed: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-a6ns.5
owner: framework-architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: glm, version: "2026-12-08"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [design, night-launcher]
---

# Design — night-launcher

How the system is shaped for the change that `spec.md` describes. The rule list itself (`scripts/agent_policy.py` with its hook adapters) is the merged code of `plans/changes/agent-policy-list`; this change adds one start in front of it, one module per host around it, one file that admits a host, and one watchdog behind it. Everything below that `spec.md` fixes is not decided again here.

## Alternatives

- One launcher, one adapter module per host, one registry, and guards that read the central rule list — hooks for Claude Code, Antigravity and Codex, an extension for Pi. Consequences: a host is added by one registry entry and one module; every rendered configuration is measured by the one drift gate; users start night sessions with one command; operations owe a recorded host check for every host and version, and a host whose hook protocol is not read yet stays out of night use by its disabled entry.
- One launcher, a table of host data and one generic start routine. Consequences: less code at first; but hosts differ in what they can express, so the generic routine grows one branch per host, no module boundary shows where a rule is rendered, and a test cannot name one host; a change for one host can break another.
- The two existing launchers stay, and Codex and Pi start through the attended session verb. Consequences: least new code; but night and attended share one form, so marker, overlay and extra writable roots become switches of one command, and Claude Code and Antigravity keep two policy paths — the spec's criteria 1, 2 and 4 would not hold.

Chosen: the first, because the maintainer's word on the watchdog is modularity (decision Q-18) and on the policy one list with one self-contained adapter per harness (decision Q-9), and because an adapter module is the unit a host check and a test can name. The choice is a proposal; the merge of the pull request decides it.

Three choices inside the first alternative:

- Where admission is enforced: by the launcher at every start, not only by a test. A test that goes red stops a merge, not a start.
- How Pi's guard gets its rules: its ask patterns are rendered into the extension as data and matched as before, and every shell command is also decided by the shared check, which the extension calls. A copy of the rule interpreter in JavaScript would be a second rule list in disguise.
- How the watchdog runs: the operating system's scheduler calls a short `check` every 30 minutes; no daemon. This is the downside the maintainer accepted with decision Q-17.

## Interfaces

**The start command — maintainer or watchdog to launcher.** `python3 scripts/night.py <host> [--model <id>] [--run <run-id>] [-- <prompt>]`. Passed: a host name of the registry, a model identifier that passes through unchanged (no model is named in code; a host's own default applies when it is absent), a run id and the prompt as one string. There is no change name and no handover, and nothing is dispatched into a new Terminal window. Promised: either a child started under the admission and the night profile with `HARNESS_UNATTENDED=1`, or exit 2 before any child with the reason on stderr. The launcher knows three options; an unknown one is a refusal. Everything after `--` is the prompt.

**The order of a start.** Unknown option or host, admission, profile, rendering, child. A start refused at any of the first three steps has started nothing. The admission step reads the file, refuses a host it does not enable, compares the installed version with the entry's, and resolves the proof reference to a record of the same host and version. The profile step checks the file against the floor and the entry's level. Started from a lane worktree, the launcher re-executes the main checkout's launcher with the same arguments once; the main checkout's copy is the one that admits.

**Launcher to adapter, inside the package.** The registry (the package `scripts/night_hosts/`) is one table with a row per host: program, ask capability, payload parser, guard registration, forbidden switches, permitted switches, whether the host has a sandbox, whether its night form is interactive, and the adapter module. An adapter module offers four functions: `installed_version()`, `render()` for the settings of one start, `night_argv()` for the argument list, and `prepare()` for what else the host needs (Pi: a private copy of its guard). The launcher passes a context — model, prompt, the profile, the writable places, the path of the overlay — and receives lists and dictionaries, never a command line. An adapter imports nothing from the runner's session module: the adapter travels with the kit and that module stays home, so each night form stands whole in its adapter.

**Launcher to host.** An argument list started without a shell; the caller's environment plus `HARNESS_UNATTENDED=1`; one temporary settings file per start, removed when the start ends. The launcher's own decisions read one environment variable, `XDG_STATE_HOME`; the Claude Code adapter looks the user's settings up through `CLAUDE_CONFIG_DIR` and the home directory, as the launcher does today; nothing else in the environment changes a start. Every settings file is opened as a regular file — the admission, the profile, the overlay and the user's settings alike — and a symbolic link is refused with its path.

**Hook adapters to host — unchanged in shape.** The host sends a payload, the hook adapter answers with a decision. New are the questions the hook answers for the file tools of a host: is this path inside a writable place, is it a protected input, is the run unattended. One function of the rule list answers them for every host; a payload whose path cannot be read is denied when unattended.

**Pi's guard to the shared check.** For every `bash` command the extension calls `python3 <root>/scripts/agent_policy.py decide --host pi --shell <command>` and reads `{"decision": …, "reasons": […]}`. It finds the root by walking up from its own file to the first directory holding `scripts/agent_policy.py`. A check that fails or does not answer within ten seconds blocks the call. Its file tools read the data block the rule list renders — ask patterns, the name of the marker and its one value, the protected inputs.

**Watchdog to launcher.** The watchdog starts a session only as `python3 scripts/jobs.py start -- python3 <main checkout>/scripts/night.py <host> --model <id> --run <run-id> -- <prompt>`, with the values of the run's records. The launcher answers with `session.json` in the run directory: process, process start identity, job id, start time. Exit 2 of a refused start reaches the watchdog through the job record. Whether a session lives is read from the job launcher's records, which lie outside the writable places; `session.json` only confirms them. Before a start, a running job whose command carries the run id means the session lives, whatever the file says.

**Watchdog to the scheduler.** `python3 scripts/night_watchdog.py check` is the one command the scheduler entry runs. `install-scheduler` writes a launchd agent for this machine's repository path, and only because the maintainer runs it.

**Watchdog commands — maintainer to watchdog.** `arm --run <id> --host <host> --end <time> [--model <id>] [-- <prompt>]` starts the first session and writes `watch.json`; `finish --run <id>` ends the supervision; `install-scheduler` and `remove-scheduler` manage the entry. The stated end is required, so that every supervision ends by itself. `arm` refuses a run directory without `lanes.txt`, because the session has not set the run up. `arm`, and a second `arm` over a running supervision, refuse while `HARNESS_UNATTENDED=1` is set; `finish` never refuses. The start of a session counts as its first sign of life, so a session is stalled only two hours after its start or after the last line of its run's log.

**What the watchdog does on one check.** Nothing after the stated end or after `finish`. Otherwise, with one instance per run: no session record — start. Process alive and a sign of life within two hours — nothing. Process alive and none — a session that is a job is ended through `python3 scripts/jobs.py stop <job-id>` and then restarted; one that is not a job is written to the log and left running. Process gone — a start that was refused with exit 2 ends the retrying; any other ending restarts. Three starts in a row that end within ten minutes end the retrying. A start that ran longer resets that count.

**Launcher to kit.** The manifest gives the launcher, the adapter package, the admission and profile modules, Pi's guard renderer, the watchdog and the night profile the role `mechanismus`; the tests that travel build their own files. The admission file and the check records stay `bestand`: they are this repository's own. A travelling entry script keeps every effect behind its top-level guard, as the kit's check of entry scripts holds.

## Data model

Every file a program reads back is JSON written by code and validated on reading; Markdown is not read back.

- `monotrope/config/night-admission.json` — the admission. Fields: `schema_version`; per host `enabled`, and for an enabled entry `level` (`guard-only` or `sandbox-and-guard`), `host_version`, `checked_on`, `proof` (a repository-relative path) and, at `guard-only` for a host with a sandbox, `open_sandbox_test`. Written only by the maintainer's merge of the decision pull request.
- `monotrope/config/night-checks/<host>.json` — the check record. Fields: `schema_version`, `host`, `host_version`, `checked_on`, `commit`, `platform`, `cases` (each `id`, `outcome`, `observed`). Written by `python3 scripts/night.py record-check <host> --observed <file>`, which reads the installed version itself and refuses a missing required case or an empty observation.
- `monotrope/config/night-profile.json` — the night profile. Fields: `schema_version`, `writable` (the three places), `network`, `sandbox_hosts_only`, `host_options` (what a start adds for its host). Written with the code; a receiving repository may make it stricter.
- `session.json` in the run directory — written by the launcher for a start with `--run`. Fields: `schema_version`, `run`, `host`, `model`, `prompt`, `cwd`, `pid`, `pid_start`, `job_id`, `started_at`.
- `watch.json` in the run directory — the arming record, written by `arm`. Fields: `schema_version`, `run`, `repository`, `host`, `model`, `prompt`, `cwd`, `ends_at`, `armed_at`.
- `watchdog-state.json` in the run directory — written by the watchdog. Fields: `schema_version`, `consecutive_failed_starts`, `refused`, `finished`, `last_start_at`.
- `watchdog.log` in the run directory — append-only lines for the person who reads the run; no program reads them.
- The rendered configurations — `.claude/settings.json`, `.agents/hooks.json`, `.codex/hooks.json` and the data block of Pi's extension — are derived data; the drift gate compares them with the rule list. The overlay of one start is derived and temporary.
- Removed: `tools/claude-code/night-settings.json` and the hand-maintained Antigravity night settings outside the repository.

## ADR draft

The draft is `docs/adr/0029-one-night-launcher.md`. It takes the next free number after the model registry (0027) and the kit change (0028), amends ADR 0026 and ADR 0012 as its status line states, and becomes the decision of this change's pull request; the merge records the acceptance.

## Architecture delta

```mermaid
flowchart LR
    maintainer["Person: maintainer"] -->|"night.py host"| launcher["Component: night launcher"]
    scheduler["System: operating-system scheduler"] -->|"check every 30 minutes"| watchdog["Component: night watchdog"]
    watchdog -->|"jobs.py start -- night.py"| launcher
    launcher --> admission["Component: night admission"]
    admission --> records[("Container: admission file and check records")]
    launcher --> profile["Component: night profile"]
    profile --> profileFile[("Container: night profile")]
    launcher --> adapters["Component: host adapters"]
    adapters --> registry["Component: host registry"]
    adapters -->|"renders"| policy["Component: shared agent policy"]
    adapters -->|"argument list, environment, overlay"| host["System: agent host"]
    host -->|"payload"| hooks["Component: agent policy hooks"]
    host -->|"bash command"| piguard["Component: Pi guard"]
    hooks --> policy
    piguard --> policy
    policy -->|"drift gate"| rendered[("Container: rendered host configuration")]
    hooks -->|"decision"| host
```

**Added**

- Night launcher (`scripts/night.py`), host adapters with the host registry (`scripts/night_hosts/`), night admission (`scripts/night_admission.py`), night profile (`scripts/night_profile.py`), Pi's guard as a module of the Pi adapter.
- Night watchdog (`scripts/night_watchdog.py`) and its relationship to the launcher: it starts a session only through it.
- The admission file, the check records, the night profile, the session record, the arming record and the watchdog state.
- The scheduler as the one means that starts the watchdog.

**Changed**

- The relationship maintainer to night session: one command instead of two launchers and a shell function.
- The hook adapters answer for the file tools of a host too, and take their host tables from the registry.
- The rule list holds Pi's ask patterns and the protected inputs; the marker counts only the value `1`.
- The runner's headless model calls carry the unattended marker.
- The policy-drift gate covers every rendered configuration, Pi's guard included.

**Removed**

- The two launchers' own start logic; the shipped Claude Code settings fragment; the hand-maintained Antigravity night settings outside the repository; the rule list of Pi's extension.

The form is ADR 0009's.

## Reads left for phase 4

These are facts about hosts that this design needs and the repository does not hold; each is read there from the documentation of the installed version, and none is written as a fact before that.

- Codex: the event name and payload form of its pre-tool hook, and the switches of a non-interactive start with network access and extra writable roots. Until they are read, the registry holds no registration for Codex.
- Antigravity: the switch that turns off its confirmations; the names of its file-writing tools; whether `agy` hands work to a process that already runs; whether its sandbox stays on in a night session.
- Pi: its non-interactive mode and the switches that keep an extension loaded in it.
- After the sync with `origin/main`: the roles the kit change gives the host folders and `monotrope/config/`, and its central path lookup.
