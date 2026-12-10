# Claude Code session display

The maintainer's Claude Code setup for working across several repositories and
parallel sessions: a status line that says where a session is and what it is
doing, an entry point at session start, a safety net under the handover, a
warning when two sessions share one checkout, and a night profile that keeps an
unattended session from stalling on a permission question. It is user-level
tooling — it is installed into `$CLAUDE_CONFIG_DIR` (default `~/.claude`) and works in every repository, so it
stays here and does not travel with the kit (`scripts/kit/manifest.yaml`,
catch-all `tools/`).

Provenance: written by Claude Code (Opus 5) at the maintainer's request on
2026-09-18, tested on the maintainer's machine (macOS, bash 3.2, jq 1.7);
not yet reviewed.

## What it shows

```text
example-app ⎇ feat/add-checks ✓ aktuell │ Opus 5 (1M context) │ ctx 259k/600k 43% (max 1M)
⧉ 1 weitere Session: notes-app (wartet) – Erledigt: Commits parat · Nächstes: Vorlagen prüfen…
↻ Recap: Erledigt: Scan, Haiku getestet, Doku geprüft, Tests grün · Nächstes: PR öffnen
```

| Line | Says | Comes from |
|---|---|---|
| 1 | repository (and `[worktree x]` inside a linked worktree), branch, distance to the upstream (`✓ aktuell`, `↓N hinterher`, `↑N nicht gepusht`), model, context used against the auto-compact window | `statusline.sh`; a background `git fetch` at most every five minutes |
| `◆` | beads in progress, always with their title | `bd list --status in_progress`, cached 30 s, refreshed in the background; the repository's `tools/bd` wrapper when it has one — see "Tracker trust" below |
| `⚠` (red) | another session works in **the same checkout** | `hooks/session-scan.sh` over `~/.claude/sessions/` |
| `⧉` | other live sessions, their state and their recap | same |
| `↪ Einstieg` | until this session has a recap: the next step of the handover it started from | `hooks/handover.sh start` |
| `↻ Recap` | one line — done · next — updated after every answer | `hooks/recap.sh stop` (Haiku, async) |
| `▶ Jetzt` | the request being worked on right now | `hooks/recap.sh prompt` |

The colours distinguish the kinds of information; the texts are German because
the maintainer reads them.

## The pieces

| File | Hook event | Does |
|---|---|---|
| `statusline.sh` | status line | everything above |
| `hooks/handover.sh start` | SessionStart | shows the entry (latest handover under `docs/journal/handover/` or `journal/`, its next step, the working tree measured now). The handover's content goes to Claude only for **trusted** repositories — `~/.claude/handover-trust`, one regex per line, matched against origin (bead `hit`: a cloned repo must not pipe its `journal/` into every session). Blank lines in that file match nothing (bead `coding-harness-5ane.2`). Others get metadata and a hint to read the file |
| `hooks/parallel-sessions.sh` | SessionStart, UserPromptSubmit | tells Claude when another session works in the same checkout, so it warns before changing files |
| `hooks/recap.sh` | UserPromptSubmit, Stop | the rolling recap, and the automatic session note (`~/.claude/session-notes/`) |
| `hooks/session-scan.sh` | — | the one session scan both of the above and the status line use |
| `hooks/tracker-trust.sh` | — | the one tracker trust decision the status line, the handover hook and the repository start hook share — see "Tracker trust" below |
| `skills/handover/SKILL.md` | `/handover` | writes the handover as a file in the repository, by that repository's convention, and always opens a pull request for it |
| `commands/night.md` | `/night` | starts the night profile in a new terminal from a running session; only the person can invoke it |
| `night.py` | CLI launcher | wraps `claude --permission-mode dontAsk` with a temporary settings overlay that turns sourced `ask` rules into `deny` rules and carries the fragment's allow rules — the worktree rules only in a matching checkout, scoped to its absolute root |
| `night-settings.json` | night profile | the recorded allow list plus the repositories (`nightRepositories`) whose checkouts receive the worktree-scoped Edit rule |

The handover is the file in the repository, never the chat (`AGENTS.md`). The
automatic note is only a safety net for a session that ended without one: the
next start shows it when the last session kept working after the newest
handover, and says so.

### The repository's own start hook

`hooks/beads-start.sh` in this directory is not part of the user-level set
`install.sh` copies: `.claude/settings.json` of this repository runs it as its
SessionStart hook, in place of a bare `tools/bd prime --hook-json`. It first
reconciles merged closures (`scripts/close_merged_beads.py --write`, the
`Closes-Bead` trailers on `origin/main`), then runs `tools/bd prime`. It
reconciles only when the session scan shows no other writing session in the
same repository (the conservative writer check of house rule 4); otherwise it
skips and says why. Each step runs under its own time bound
(`BEADS_START_RECONCILE_TIMEOUT`, `BEADS_START_SCAN_TIMEOUT`,
`BEADS_START_PRIME_TIMEOUT`), and the settings timeout lies above their sum. A
failed or skipped reconciliation is reported in the session context, and prime
still runs; `make close-merged ARGS=--write` repeats the reconciliation by hand.

Without `ARGS`, `make close-merged` only reports and never closes or publishes.
Both reporting and writing return nonzero for unknown or newly reported malformed declarations;
report-only describes the absence of writes, not an unconditional success status.
Preflight failures also return nonzero; writing additionally fails on refused
closures or failed publication. A published write run records malformed trailers
by declaring commit and value in `close-merged-malformed.json` in the checkout's
Git directory. Later runs still display them but do not fail for the same
immutable mistake. Reporting never writes these receipts. New malformed trailers
still fail once; unknown beads and refused closures keep failing until resolved.
Deleting the receipt file makes historical malformed trailers fail once again;
no history is skipped, and valid closures always use the current tracker state.

### Tracker trust (bead `coding-harness-5ane.2`)

Opening a repository must not run that repository's tracker code. Three paths
would run a wrapper repository's own `tools/bd` — the status line, the
handover hook and this repository's start hook (`hooks/beads-start.sh`,
including its reconciliation, which reaches `tools/bd` indirectly). All three
decide through `hooks/tracker-trust.sh` **before** they read the beads cache
or select any executable:

- **Wrapper repository** (executable `tools/bd` at the tracker root): runs its
  wrapper only when the origin URL from `git remote get-url origin` is on the
  **tracker trust list**, `coding-harness/trusted-repositories` under
  `$XDG_CONFIG_HOME` (only when set, nonempty and absolute) or
  `$HOME/.config`. Entries are compared **literally**, one origin URL per
  line; leading and trailing whitespace (including a carriage return) is
  trimmed, and blank or `#` lines are ignored. Permission to read handover
  text (`~/.claude/handover-trust`) never authorizes code execution — the two
  lists are kept apart on purpose.
- **Untrusted wrapper repository:** no `bd` runs at all — neither the
  repository's wrapper nor one from the `PATH`, and no cached beads line is
  shown or injected. The status line shows `bd: nicht vertraut`; the handover
  hook reports `Beads nicht gelesen: Repository nicht vertraut`; the start
  hook writes one stderr line naming the trust list and a SessionStart JSON
  with the same text, and exits 0.
- **Missing or unreadable trust list, or the helper itself missing:** fails
  closed — same skips, but the reports say `Vertrauensprüfung nicht
  verfügbar` (`bd: Vertrauensprüfung nicht verfügbar` in the status line).
- **No executable `tools/bd`** (`.beads/` present but no wrapper): exactly
  the behaviour before this change — the `bd` on `PATH` decides, and the
  status line hides the beads line without one.

Installed scripts load the helper from `~/.claude/hooks/`. This repository's
start hook loads the tracked helper beside itself, not a helper from a
repository displayed by an installed script. A missing origin URL
leaves the repository untrusted.

## Install, check, update

```bash
tools/claude-code/install.sh --check   # what differs from the selected profile; changes nothing
tools/claude-code/install.sh           # copy the files, merge settings.json
```

The install copies twelve files into `$CLAUDE_CONFIG_DIR` (default `~/.claude`) and merges `settings.json`:
it sets `statusLine` and adds each hook of `./settings.json` whose command is
not there yet; everything else in the file stays. A replaced file is kept as
`<name>.bak-<timestamp>`. Restart Claude Code afterwards.

The install never creates or seeds the tracker trust list. `install.sh
--check` reports an absent list as a note, with its path and the exact line to
add for this repository (its origin URL); until a line is added, wrapper
repositories stay untrusted.

Change a file here and reinstall — a change made only in `~/.claude` is
overwritten by the next install, which `--check` shows first.

Needs `jq`, `git`, `perl` and Python 3 (`python3`, for the night launcher).
Without `claude` on the PATH the recap and the note stay empty; without `bd`
the beads line stays hidden.

## Night runs (unattended)

For an unattended session the same install provides the night profile:
`night.py` and its settings fragment `night-settings.json`. It starts Claude
Code so that a permission question cannot hold the run
(plans/changes/night-stall-guard, bead `coding-harness-ibde`):

```bash
python3 ~/.claude/night.py -p "continue the change"   # any normal claude arguments
```

The launcher reads the explicit ask and deny rules of the supported settings
scopes — the user settings under `$CLAUDE_CONFIG_DIR` (else `~/.claude`), the
current Git worktree's `.claude/settings.json` and the optional
`.claude/settings.local.json` beside it; outside Git the working directory is
the project root — and writes a private overlay that repeats the denies and
turns every sourced ask rule into a deny. It then runs
`claude --settings <overlay> --permission-mode dontAsk` for this invocation
only. Inherited settings stay in their native layers and are never rewritten;
the overlay lives in a temporary directory exactly as long as the child, and
the child's exit status is forwarded.

The launch is refused — before `claude` starts — when a present settings file
cannot be read or parsed, when the fragment itself is malformed, or when an
argument would replace the profile
(`--settings`, `--permission-mode`, `--dangerously-skip-permissions`, in
`--flag value` or `--flag=value` form). When an action is denied at night, the
session continues with an authorised alternative or parks the denied step and
records it; it does not disable the brake to get through.

The fragment carries the recorded allow list, read from the maintainer's
installed list on 2026-12-04, with Git limited to the named subcommands and `git config` and `git -c` denied: the shell commands an unattended session may run,
`Read` and `Edit` under `~/.local/state/coding-harness/`, and `Read`
under `~/.claude/`. It also names the repositories it covers under
`nightRepositories`, by host, owner and repository name. In a Git worktree
whose origin matches one of them (SSH and HTTPS spellings are the same
identity), the overlay carries the worktree's `Edit` rule scoped
to that worktree's absolute root in Claude Code's absolute `//` form — a single
leading slash would be read relative to the overlay file and never match.
Outside such a checkout no repository rule is written, and no path from the
repository is stored: the fragment names the worktree only by a placeholder.
Sourced denies and asks-as-denies stay in force beside the allows.

From a running Claude Code session, `/night <message>` (installed as
`commands/night.md`) starts the same profile in a new terminal: it opens in
the invoking working directory, runs the launcher installed in the calling
profile (`$CLAUDE_CONFIG_DIR/night.py`) with that directory kept and the
profile's `CLAUDE_CONFIG_DIR` carried over, and takes the message as the first
prompt of an interactive session — never as an option. The window is opened by
the same terminal dispatch the Stage-2 session uses
(`scripts/terminal_dispatch.py` in the repository; one AppleScript for both
paths). Only the person can invoke the command; without a message or outside a
matching checkout, or within an unattended night session, it refuses and opens no window, and a dispatch Terminal does
not accept is reported as a failure.

There is no phone alert and no independent heartbeat yet: that returns as its
own change once the maintainer chooses a push service.

## State it keeps

| Where | What | Kept |
|---|---|---|
| `~/.claude/recaps/<session>.*` | recap, current request, entry line, which note a session continues | 7 days |
| `~/.claude/session-notes/<session>.*` | the automatic note and its metadata | 90 days |
| `$TMPDIR/claude-statusline/` | beads cache, fetch lock | until the machine clears it |

After merging this change, add this repository’s origin as a line in the tracker
trust list before relying on its tracker hooks:

```text
https://github.com/bicycle-brakes/monotrope.git
```
