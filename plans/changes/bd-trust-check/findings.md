---
title: "Findings — bd-trust-check"
category: findings
status: draft
implementation_status: none
date: 2026-11-27
created: 2026-11-27
last_reviewed: 2026-11-27
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-5ane.2
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-27"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — bd-trust-check

Stage-2 call, 2026-11-27: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1320 files, 6136 commits, 12 rules.

Stage-2 call, 2026-11-27: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1323 files, 6138 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-27

Spec fingerprint: sha256:63d047524dde621f19036cf29fbbc88915ceed740bd47bd4878dfb454fb410fb

Spec review commit: a7413ac9be63b93facf9b2da921156dd3076b71a

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("a usable `bd` on `PATH`") | Reading A: "usable" is any executable `bd` on `PATH`. In an untrusted repository that pins its tracker (this one, before its origin is listed), the status line's `list` and the start hook's `prime` then run whatever `bd` is installed against that store. That bypasses the pin `tools/bd` enforces, and `tools/bd:27-28` says a newer `bd` migrates a store's schema on open, one way. Reading B: "usable" means compatible with the repository's pin (`tools/beads/VERSION`, read as data), otherwise skip. A test with a version-mismatched `bd` on `PATH` passes under one reading and fails under the other. | Opus | in spec — reading B (pin-compatible external bd only) in Terms, AC3 and [DETAIL] S-1..S-8 (bounded standing grant) | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC2; `tools/claude-code/statusline.sh:148` | The status line's beads block runs only when `command -v bd` finds a `bd` on `PATH`. Reading A: that gate stays. A trusted repository with an executable `tools/bd` but no `bd` on `PATH` then shows no beads line and its wrapper gets no `list` call, which AC2 counts as red. Reading B: a trusted executable wrapper is enough, so the gate has to change. The spec does not say whether AC2's precondition includes a `bd` on `PATH`. The handover hook (`handover.sh:152`) checks only the selected executable, so the two installed paths already differ here. | Opus | in spec — reading B (trusted wrapper suffices without bd on PATH) in AC2 and [DETAIL] S-1..S-8 | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, Terms ("Git origin URL"); AC5 | Reading A: the output of `git remote get-url origin` (what `handover.sh:202` uses), which expands `url.<base>.insteadOf` rules from the user's global Git config. Reading B: the raw `remote.origin.url` value. Under an `insteadOf` rule the two strings differ. The same list line then trusts a repository under one reading and not the other, and the README would have to tell users to write a different string. | Opus | in spec — reading A (git remote get-url origin) in Terms and [DETAIL] S-1..S-8 | — |
| S-4 | MAJOR | SPEC | base | spec.md, AC3 ("outside that repository"); AC1 Refuted-by | "Outside that repository" is undefined for: a linked worktree whose tracker root is the main worktree (`statusline.sh:145`); a `bd` symlink that resolves inside the repository; relative or empty `PATH` entries resolved against the working directory; and repository-internal shims such as `tools/beads/bin/bd`. Whoever builds this has to pick a rule. Nothing can go red for this clause either. AC1's marker detects only `tools/bd`, and AC3's refutation names only an unavailable fallback and an available external one. So a repository-internal `bd` on `PATH` that does not pass through `tools/bd` can run without any criterion failing. | Opus | in spec — "outside" defined by resolved real path in Terms; AC3 refutation names symlink and shim cases | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC7 | The spec does not say what happens when the shared trust selection is missing or unreadable: untrusted with the `PATH` fallback, skip, a visible warning, or a non-zero `--check`. It also does not say where installed scripts may load it from. Loading it from the repository being displayed would execute that repository's code, and AC1 would not notice because it is not `tools/bd`. Because the refutation says "silently treated as trust", a missing dependency that grants trust and prints a warning still passes. | Opus | in spec — missing or unreadable selection means untrusted plus a warning; never loaded from the shown repository (AC7) | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC3 ("otherwise the operation is skipped"); decisions DETAIL 3 | The spec does not say what each path reports when the operation is skipped or reconciliation is withheld for trust reasons. Status line: the beads line is hidden, or shows a trust note. Handover: `beads_json` currently leaves `beads_state=unread`, which renders as "keine Antwort in 4 s", a false timeout claim. Start hook: today a missing wrapper exits 1, which is a session-start error. The spec does not say whether an untrusted skip exits 0 or 1. Nor does it say whether the withheld reconciliation is folded into the prime JSON as a note, which the hook's own contract (`beads-start.sh:21-24`) requires for skips. | Opus | in spec — new AC8: plain trust-skip reports per path, start hook exits 0 | — |
| S-7 | MINOR | SPEC | base | spec.md, Terms ("exactly equals a nonblank line"); AC4, AC5 | The spec does not say whether lines are compared verbatim or trimmed (leading or trailing spaces, the CR of a CRLF file), whether a whitespace-only line counts as blank, or whether comment lines exist. Compared verbatim, an entry with trailing whitespace never trusts and nothing says why; trimmed, it matches. AC5 tests come out differently under each choice. | Opus | in spec — entries trimmed (CR included), blank and # lines are no entries (Terms) | — |
| S-8 | MINOR | SPEC | base | spec.md, AC7; Definition of Done | The spec does not say whether `install.sh` creates, seeds or reports the absent tracker trust list (on install or `--check`). Once this ships, this repository is itself untrusted on every machine until a line is added. Its own start hook then stops reconciling and the status line falls back. Whether that default is intended, and how the user learns of it, is left to whoever builds it. | Opus | in spec — install.sh --check reports an absent list with the line to add; no seeding (AC7) | — |

Stage-2 call, 2026-11-27: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1323 files, 6140 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-27

Spec fingerprint: sha256:3b53ca045a612db61094d798d3e2bcd52c945f5e4af0a245b032b22a1259aead

Spec review commit: aec8a3313c178697a0bf6b8460b8fb0adb6814d5

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-9 | [AMBIGUITY] | SPEC | base | spec.md, AC8 ("skipped or a wrapper is withheld for trust reasons"); AC3 | Reading A: the trust notice appears only when the tracker operation is actually skipped. An untrusted repository with an executable `tools/bd` and a working pin-compatible `bd` on `PATH` then shows the fallback's beads line, and the handover hook renders the beads as read. Reading B: every withheld wrapper is reported. The status line then shows `bd: not trusted` instead of the beads line the fallback just produced, and the handover renders "not trusted" although the tracker was read. Test: an untrusted repository with `tools/bd` and a pin-compatible external `bd`. Under A the beads line appears; under B `bd: not trusted` appears. Reading B also turns AC3's refutation "an available pin-compatible external fallback cannot provide the operation" red for the status line. | Opus | in spec — reading A (notice only on a real skip) in AC8 | — |
| S-10 | [AMBIGUITY] | SPEC | base | spec.md, Terms ("Outside the repository", "Pin-compatible"); AC3 | Reading A: only the first `bd` in `PATH` order is a candidate, which is what `command -v` and `tools/bd:35` take. When that one lies inside the repository or reports another version, there is no fallback. Reading B: `PATH` is walked in order and the first `bd` that is both outside and pin-compatible is used. Test: `PATH=<repo>/tools/beads/bin:<dir with a pin-compatible bd>`, or a mismatched `bd` placed before a matching one. Under A the operation is skipped with `bd: not trusted`; under B the second `bd` provides the operation. AC3's last refutation then makes an implementation of A red. | Opus | in spec — reading A (first bd only) in Terms | — |
| S-11 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("available to both installed scripts and the repository start hook"; "Installed scripts load it only from their installed location") | AC7 names a load location only for the installed scripts, not for `beads-start.sh`, which is repository code wired by `.claude/settings.json`. Reading A: the start hook loads the selection from beside itself in the repository, so it works without any install. Reading B: it loads the installed copy under `~/.claude`. Then on a machine or fake HOME where `install.sh` never ran, the selection is missing, and every repository is untrusted and warned about. Test: a fresh HOME, the repository's origin in the trust list, the start hook run. Under A reconciliation and wrapper prime run (AC2 green); under B both are withheld (AC2 red). | Opus | in spec — reading A (start hook loads from beside itself) in AC7 | — |
| S-12 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("`install.sh --check` reports an absent tracker trust list"); `tools/claude-code/install.sh:52-63`; `tests/test_night_profile.py:356-357` | Reading A: an absent list counts as drift, like a missing installed file. `--check` exits 1 and does not print "in sync". Reading B: it is a note only, and the exit status still reflects only file and settings drift. Because `install.sh` never seeds the list, a fresh HOME after an install has no list. `test_install_backup_and_check_cover_night_assets` asserts `--check` exits 0 in exactly that state. It goes red under A and stays green under B, so whether `make verify` stays green depends on the reading. | Opus | in spec — reading B (note, exit unchanged) in AC7 | — |
| S-13 | [AMBIGUITY] | SPEC | base | spec.md, AC8, AC1; `tools/claude-code/statusline.sh:153-193`; `tools/claude-code/hooks/handover.sh:148-150`; research.md "What is unclear" item 6 | Both paths read `$TMPDIR/claude-statusline/beads-<key>.json` before deciding anything. The status line renders it at any age (dimmed when stale), and the handover hook accepts it as `read` when it is younger than 600 s. Such a cache can exist for an untrusted repository: written by the current unguarded version, or by a trusted run before the entry was removed. Reading A: trust is decided before the cache is read. An untrusted repository without a usable fallback then shows `bd: not trusted`, and the handover renders not trusted. Reading B: only the refresh is guarded. The old beads line stays, stale and never refreshed, and the handover injects the cached titles as read. Test: a pre-written cache for an untrusted repository with no fallback. The spec is silent, although research raised the point. | Opus | in spec — reading A (trust before cache read), new AC9 | — |
| S-14 | MAJOR | SPEC | base | spec.md, AC7 Refuted-by | Three clauses of AC7 have no refutation: "one warning names the missing file", "with the line to add for this repository", and "`install.sh` does not create or seed the list". Each of these implementations passes every listed refutation: one that prints no warning; one that prints a warning on every status-line refresh; a `--check` that only says "absent"; an `install.sh` that writes this repository's origin into the list. The last one turns default-untrusted into default-trusted. AC7 also does not say where the warning goes on each path: a status-line row, stderr (which the status line never shows), or the handover's systemMessage. So no test has anything definite to assert. | Opus | in spec — warning texts, places, once per run and seeding refutations in AC7 | — |
| S-15 | MINOR | SPEC | base | spec.md, Terms ("Pin-compatible"); AC3; `tools/bd:23`, `tools/bd:51` | The spec leaves four things open. (1) How "reports the version" is compared: exactly, as `tools/bd:51` does (`bd version <pin>` followed by whitespace or end of line), or as a substring or prefix, so that pin `1.3.4` accepts `1.3.41` or `1.3.4-rc1`. (2) Whether the pin is trimmed as in `tools/bd:23`. (3) What an empty or unreadable `tools/beads/VERSION` means: treated as absent (any external `bd` accepted), or as a pin no `bd` matches (skip). (4) Which top supplies the file when the tracker root is the main worktree. Tests with `bd version 1.3.41` against pin `1.3.4`, or with an empty VERSION file, give different results depending on what the builder picks. | Opus | in spec — exact comparison as tools/bd, empty or unreadable VERSION skips (Terms) | — |

Stage-2 call, 2026-11-27: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1323 files, 6142 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-27

Spec fingerprint: sha256:b74523a8a6b1e552df493bf7f16322c2e6a78613ed3b36bbe230fb6b5472f593

Spec review commit: 7d59464754b866868b01bc4e5524253532536a42

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-16 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("untrusted (AC3 then applies)"; "`bd: trust check unavailable` in place of the beads line"); AC3; AC8 | When the shared selection is missing or unreadable, AC7 sends the repository to AC3 and also puts its warning in the beads line's place. Reading A: the pin-compatible external fallback still runs and its beads line is shown. The outside and pin checks then have to work without the missing common selection, so each script needs its own copy of them. The warning also loses its only place to appear. Reading B: the warning takes the line, and the operation is skipped or its result hidden. AC3's last refutation ("an available pin-compatible external fallback cannot provide the operation") then goes red. Without a fallback, AC8 asks for `bd: not trusted` and AC7 for `bd: trust check unavailable` in the same line. Test: remove the selection, put a pin-compatible `bd` outside the repository on `PATH`, then run again without that `bd`. Assert the status-line text and whether the fallback received `list`. The two readings differ in both. | Opus | in spec — resolved by the maintainer's scope narrowing 2026-11-28 (untrusted wrapper repository runs no bd; wrapper-less repositories unchanged); see Terms, AC1, AC3, AC7, AC8 | — |
| S-17 | [AMBIGUITY] | SPEC | base | spec.md, AC8 (start hook); Open decisions, DETAIL 3; `tools/claude-code/hooks/beads-start.sh:21-24`, `:110-113` | For an untrusted repository the reconciliation is always held back, while prime may still run through the fallback. AC8 reports a trust skip only when no fallback "provided it". Reading A: the held-back reconciliation is itself a trust skip. The stderr line appears, and the hook's own contract folds the note into the prime JSON. Reading B: the fallback provided prime, so the hook says nothing about trust and the reconciliation drops out silently. Test: untrusted repository, pin-compatible external `bd`, start hook run. Under A a note appears in stderr and `additionalContext`, and "a successful fallback is reported as not trusted" turns that red. Under B nothing appears, and "hides silently" turns that red. Without a fallback both skips happen, and today's skip hint (`:112`) prints its own stderr line. That hint also claims the first session will reconcile at start, which is false for a trust skip. "One line on stderr" cannot be met until someone decides whether that hint is replaced or kept. | Opus | in spec — resolved by the maintainer's scope narrowing 2026-11-28 (untrusted wrapper repository runs no bd; wrapper-less repositories unchanged); see Terms, AC1, AC3, AC7, AC8 | — |
| S-18 | [AMBIGUITY] | SPEC | base | spec.md, AC2, AC3, AC8; `tools/claude-code/statusline.sh:148`; `tools/claude-code/hooks/handover.sh:151-152` | AC2 covers only a trusted repository with an executable wrapper; AC3 covers every untrusted one. Reading A: the candidate rules (outside, pin-compatible) and the trust notice apply to every repository with `.beads`, with or without a wrapper. An untrusted repository with `.beads`, no `tools/bd` and no `bd` on `PATH` then shows `bd: not trusted`, where today the line is hidden. A `bd` inside the repository on `PATH` is refused, though no wrapper was held back. A trusted repository without a wrapper has its `bd` checked against the pin. Reading B: trust decides only whether a present wrapper runs. Without a wrapper, the first `bd` on `PATH` is used as today, and nothing says "not trusted". Test 1: untrusted repository with `.beads`, no `tools/bd`, no `bd` on `PATH`. A shows `bd: not trusted`; B shows no beads line. Test 2: trusted repository without a wrapper, `bd` on `PATH` at a version other than the pin. A skips; B runs it. | Opus | in spec — resolved by the maintainer's scope narrowing 2026-11-28 (untrusted wrapper repository runs no bd; wrapper-less repositories unchanged); see Terms, AC1, AC3, AC7, AC8 | — |
| S-19 | [AMBIGUITY] | SPEC | base | spec.md, Terms ("Pin-compatible": "empty or unreadable" against "missing") | A `tools/beads/VERSION` that is a dangling symlink is both "missing" and "unreadable". Reading A: `test -e` fails, so the file is missing and any external `bd` is accepted. Reading B: opening it fails, so it is unreadable and the operation is skipped. The choice decides whether an untrusted repository's pin check is bypassed. The spec is also silent when VERSION is a FIFO or a device, both of which the untrusted repository controls. Read as data without a bound, such a file blocks the status line and the handover hook's start before any timeout applies. Test: VERSION as a dangling symlink plus a mismatched `bd` on `PATH`: A runs that `bd`, B skips. VERSION as a FIFO: the handover hook either returns or hangs. | Opus | in spec — resolved by the maintainer's scope narrowing 2026-11-28 (untrusted wrapper repository runs no bd; wrapper-less repositories unchanged); see Terms, AC1, AC3, AC7, AC8 | — |
| S-20 | MINOR | SPEC | base | spec.md, AC8 (handover), AC7 (handover and start-hook warnings); `tools/claude-code/hooks/handover.sh:287-299` | AC8 gives the exact status-line text (`bd: not trusted`) but not what the handover hook renders for a trust skip. It names neither the wording nor the place: the visible facts (`systemMessage`), the measured `additionalContext`, or both, as the `unread` state uses today. The refutations exclude only a timeout, "no answer" and silence. A text like "Beads nicht gelesen" without the 4-second clause could be read as "no answer" or as "not trusted", so a test for this path has nothing positive to assert. The same gap holds for the wording of the handover's AC7 warning line and the start hook's stderr lines, beyond naming the missing file. | Opus | in spec — resolved by the maintainer's scope narrowing 2026-11-28 (untrusted wrapper repository runs no bd; wrapper-less repositories unchanged); see Terms, AC1, AC3, AC7, AC8 | — |
| S-21 | MINOR | SPEC | base | spec.md, Terms ("Pin-compatible"), AC9; `tools/claude-code/statusline.sh:138-141`; `tools/claude-code/hooks/handover.sh:153-156` | Checking pin compatibility means running the external `bd version`, and AC9 puts that decision before the cache read. In the status line that puts a `bd` call on the synchronous path of every render. The beads block's own comment keeps `bd` off that path because Claude Code cancels a slow status line. The spec does not say whether the probe runs on every render or is cached (keyed how, and invalidated how, for example after a `bd` upgrade). It also does not say whether the probe has a time bound. In the handover hook the 4-second budget covers only `list`. The builder has to invent all of this, and the choice decides whether a slow or hanging `bd version` blocks the status line and the handover hook's start. | Opus | in spec — resolved by the maintainer's scope narrowing 2026-11-28 (untrusted wrapper repository runs no bd; wrapper-less repositories unchanged); see Terms, AC1, AC3, AC7, AC8 | — |

Stage-2 call, 2026-11-30: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1323 files, 6269 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-30

Spec fingerprint: sha256:e9e4b9d957102c82260d308878b9ef9df2db94d7011bdb5b143de1de550a7d87

Spec review commit: 9a7e69f6f8e283a822750d48b2c20717c3c85e12

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-22 | [AMBIGUITY] | SPEC | base | spec.md, AC7 ("a wrapper repository is untrusted (AC1) and the warning appears … in place of the beads line"); AC8 | When the shared selection is missing or unreadable, the wrapper repository is untrusted. That brings in AC8's skip report, and AC7 adds its own warning. The scope narrowing removed the fallback, but the overlap that S-16 named is still there. Reading A: AC7's warning replaces AC8's report. The status line shows only `bd: trust check unavailable`. The handover hook shows the warning line without `nicht vertraut`, and the start hook prints one stderr line. The spec then gives no `additionalContext` text for this case. Reading B: both apply. The status line prints both `bd: trust check unavailable` and `bd: not trusted`. The handover hook shows the warning line and `nicht vertraut`, and it states "repository not trusted" in `additionalContext` although the list was never consulted. The start hook prints two stderr lines, and AC8's "reported more than once" may or may not count that as red. Test: remove the selection and run all three paths against a wrapper repository whose origin is on the list. Count the lines and texts on each path. The two readings give different counts and texts. | Opus | in spec — maintainer 2026-11-30 (decisions.md Q-2): reading A, AC7's warning replaces AC8's skip report | — |
| S-23 | [AMBIGUITY] | SPEC | base | spec.md, AC8 (start hook: "prints one stderr line naming the trust list and exits 0"); `tools/claude-code/hooks/beads-start.sh:21-24`, `:136-137`, `:159-165` | The spec does not say what the start hook writes to stdout on a trust skip. Today each skip note goes to stderr and is also folded into the prime JSON, but a trust skip has no prime JSON. Reading A: stdout stays empty and the note exists only on stderr. For a SessionStart hook that exits 0, Claude Code adds stdout to the context and does not show stderr in a normal session. So neither Claude nor the person learns of the skip. Reading B: the hook writes its own SessionStart JSON with the note in `additionalContext` or `systemMessage`, as its contract does for skips. Under B it is also open whether that JSON and the stderr line count as AC8's "one report". Test: run the start hook in an untrusted wrapper repository and read stdout. Under A it is empty; under B it is JSON carrying the note. Under A, AC8's refutation "hides silently" cannot go red: a test that reads the process's stderr finds the line, although the session shows nothing. | Opus | in spec — maintainer 2026-11-30 (decisions.md Q-3): reading B, own SessionStart JSON with the note in additionalContext | — |
| S-24 | [AMBIGUITY] | SPEC | base | spec.md, AC7 (`bd: trust check unavailable`), AC8 (`bd: not trusted`; "beads not read: repository not trusted"); AGENTS.md house rule 1; `tests/test_handover_entry.py:13-17` | House rule 1 keeps the run-time display texts of `tools/claude-code/` in German, and the tests assert those German texts. AC8 gives the handover state in German (`nicht vertraut`), but the two status-line texts and the `additionalContext` sentence in English. The sentence is also in quotation marks, not in backticks like the other literal texts. Reading A: the English strings are literal. They appear inside a German status line and a German context, which sets aside the house rule for these lines. Reading B: the strings describe the content, and the German display rule decides the wording, for example a German line in place of `bd: not trusted`. A test that asserts `bd: not trusted` or "beads not read: repository not trusted" goes red under B. A reviewer who applies house rule 1 counts reading A as a violation. | Opus | in spec — maintainer 2026-11-30 (decisions.md Q-4): reading B, German run-time texts asserted by the tests | — |
| S-25 | [AMBIGUITY] | SPEC | base | spec.md, Terms ("Trusted repository": `${XDG_CONFIG_HOME:-$HOME/.config}/coding-harness/trusted-repositories`) | The spec does not say what a relative `XDG_CONFIG_HOME` means. Reading A: shell expansion as written. A value such as `.config` then resolves against the process's working directory. For the status line and the handover hook that is normally the repository being shown, and the start hook first changes into its repository. A repository could then ship `.config/coding-harness/trusted-repositories` containing its own origin and authorize its own wrapper. Reading B: the XDG Base Directory rule applies, a relative value is ignored, and the list is read from `$HOME/.config`. Test: set `XDG_CONFIG_HOME=.config` and use an untrusted wrapper repository that contains that file with its own origin. Run the status line and both hooks from inside it. Under A the wrapper writes its marker; under B it does not. | Opus | in spec — maintainer 2026-11-30 (decisions.md Q-5): reading B, a relative XDG_CONFIG_HOME is ignored | — |

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1334 files, 6297 commits, 12 rules.

Stage-2 call, 2026-11-30: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1334 files, 6300 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/bd-trust-check/plan.md` +12 -12
> - `tests/test_beads_start.py` +11 -1
> - `tests/test_handover_entry.py` +24 -0
> - `tests/test_tracker_trust.py` +836 -0
> - `tools/claude-code/README.md` +45 -3
> - `tools/claude-code/hooks/beads-start.sh` +37 -0
> - `tools/claude-code/hooks/handover.sh` +35 -4
> - `tools/claude-code/hooks/tracker-trust.sh` +87 -0
> - `tools/claude-code/install.sh` +22 -0
> - `tools/claude-code/statusline.sh` +56 -42
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_tracker_trust.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_tracker_trust.py:202:12: RET504 Unnecessary assignment to `env` before `return` statement
>     |
> 200 |         "XDG_CONFIG_HOME": str(xdg) if xdg is not None else str(home / ".config-leer"),
> 201 |     }
> 202 |     return env
>     |            ^^^ RET504
>     |
>     = help: Remove unnecessary assignment
>
> Found 1 error.
> No fixes available (1 hidden fix can be enabled with the `--unsafe-fixes` option).
> ```

Stage-2 call, 2026-11-30: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1336 files, 6304 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/bd-trust-check/plan.md` +12 -12
> - `tests/test_tracker_trust.py` +38 -24
> - `tools/claude-code/hooks/handover.sh` +8 -4
> - `tools/claude-code/hooks/tracker-trust.sh` +20 -19
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_tracker_trust.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>         """Criterion 8: an untrusted skip is reported exactly once per path — not
>         as a timeout, never silently, never repeated, and the start hook exits 0."""
>         ns = _sandbox(tmp_path, name="r1")
>         _vertraue(ns.xdg, "https://github.com/andere/anders.git")
>     
>         erg = _start(ns)
>         assert erg.returncode == 0, erg.stderr
>         assert erg.stderr.strip().count("\n") == 0 and "Repository nicht vertraut" in erg.stderr
>         assert erg.stderr.count("nicht vertraut") == 1, f"repeated: {erg.stderr}"
>         data = json.loads(erg.stdout)
>         kontext = data["hookSpecificOutput"]["additionalContext"]
>         assert kontext.count("Repository nicht vertraut") == 1
>         assert "keine Antwort" not in kontext + erg.stderr, "the skip must not read as a timeout"
>     
>         root = _display_root(tmp_path, name="display-r1")
>         repo = _mini_repo(tmp_path, name="repo-r1")
>         home = tmp_path / "home-r1"
> >       home.mkdir()
>
> tests/test_tracker_trust.py:651: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> self = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4329/popen-gw2/test_trust_skip_reports_once_p0/home-r1')
> mode = 511, parents = False, exist_ok = False
>
>     def mkdir(self, mode=0o777, parents=False, exist_ok=False):
>         """
>         Create a new directory at this given path.
>         """
>         try:
> >           os.mkdir(self, mode)
> E           FileExistsError: [Errno 17] File exists: '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4329/popen-gw2/test_trust_skip_reports_once_p0/home-r1'
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1311: FileExistsError
> ______________ test_untrusted_wrapper_repository_runs_no_path_bd _______________
> [gw1] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/bd-trust-check/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4329/popen-gw1/test_untrusted_wrapper_reposit0')
>
>     def test_untrusted_wrapper_repository_runs_no_path_bd(tmp_path: Path) -> None:
>         """Criterion 1: an untrusted wrapper repository reaches neither its own
>         wrapper nor a recording bd on the PATH — through any of the three paths."""
>         ns = _sandbox(tmp_path, name="u2")
>         _vertraue(ns.xdg, "https://github.com/andere/anders.git")
>         bin_dir, fake_log = _fake_bd_bin(tmp_path, name="bin-u2")
>         extra = {"PATH": str(bin_dir) + os.pathsep + os.environ["PATH"], "FAKE_BD_LOG": str(fake_log)}
>     
>         erg = _start(ns, extra=extra)
>         assert erg.returncode == 0, erg.stderr
>         assert HK_UNTRUSTED in json.loads(erg.stdout)["hookSpecificOutput"]["additionalContext"]
>         assert _ruhe(ns.log) == [] and _ruhe(fake_log) == [], "a bd ran for an untrusted repository"
>     
>         root = _display_root(tmp_path, name="display-u2")
>         repo = _mini_repo(tmp_path, name="repo-u2")
>         home = tmp_path / "home-u2"
> >       home.mkdir()
>
> tests/test_tracker_trust.py:580: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> self = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4329/popen-gw1/test_untrusted_wrapper_reposit0/home-u2')
> mode = 511, parents = False, exist_ok = False
>
>     def mkdir(self, mode=0o777, parents=False, exist_ok=False):
>         """
>         Create a new directory at this given path.
>         """
>         try:
> >           os.mkdir(self, mode)
> E           FileExistsError: [Errno 17] File exists: '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4329/popen-gw1/test_untrusted_wrapper_reposit0/home-u2'
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1311: FileExistsError
> =========================== short test summary info ============================
> FAILED tests/test_tracker_trust.py::test_missing_trust_inputs_fail_closed[no-origin]
> FAILED tests/test_tracker_trust.py::test_trusted_paths_use_local_wrapper - Fi...
> FAILED tests/test_tracker_trust.py::test_wrapperless_repository_keeps_todays_behavior
> FAILED tests/test_tracker_trust.py::test_untrusted_paths_never_run_local_wrapper
> FAILED tests/test_tracker_trust.py::test_trust_skip_reports_once_per_path - F...
> FAILED tests/test_tracker_trust.py::test_untrusted_wrapper_repository_runs_no_path_bd
> 6 failed, 10 passed in 6.09s
> ```

Stage-2 call, 2026-11-30: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1336 files, 6304 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1336 files, 6307 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1336 files, 6308 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1336 files, 6309 commits, 12 rules.

Stage-2 call, 2026-11-30: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1336 files, 6315 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/bd-trust-check/research.md` +0 -9
> - `tests/test_tracker_trust.py` +93 -2
> - `tools/claude-code/hooks/beads-start.sh` +7 -1
> - `tools/claude-code/hooks/handover.sh` +7 -7
> - `tools/claude-code/install.sh` +3 -3
> - `tools/claude-code/statusline.sh` +4 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/bd-trust-check/plan.md, plans/changes/bd-trust-check/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `tools/claude-code/hooks/beads-start.sh` is an input kind the targeted selector does not cover
> - L1-6: no fixed line
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/bd-trust-check/stage2/attempts/bd-trust-check/attempt-1-20261130T211154562878Z-fc5096fb.md
> ```

Stage-2 call, 2026-11-30: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1336 files, 6322 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_tracker_trust.py` +11 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/bd-trust-check/plan.md, plans/changes/bd-trust-check/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `tools/claude-code/hooks/beads-start.sh` is an input kind the targeted selector does not cover
> - L1-6: no fixed line
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/bd-trust-check/stage2/attempts/bd-trust-check/attempt-2-20261130T211154562878Z-fc5096fb.md
> ```

Stage-2 call, 2026-11-30: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1336 files, 6326 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_tracker_trust.py` +27 -8
> - `tools/claude-code/hooks/handover.sh` +10 -3
> - `tools/claude-code/statusline.sh` +10 -4
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/bd-trust-check/plan.md, plans/changes/bd-trust-check/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .................F........                                               [100%]
> =================================== FAILURES ===================================
> ________________ test_unavailable_report_names_the_list_in_use _________________
> [gw2] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/bd-trust-check/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4390/popen-gw2/test_unavailable_report_names_0')
>
>     def test_unavailable_report_names_the_list_in_use(tmp_path: Path) -> None:
>         """Criteria 7 and 8: the start hook's single stderr line names the trust
>         list in use, and the handover hook carries the unavailable text in its
>         systemMessage as well as in its additionalContext."""
>         ns = _sandbox(tmp_path, name="named-list", with_helper=False)
>         erg = _start(ns)
>         assert erg.returncode == 0, erg.stderr
>         zeilen = erg.stderr.strip().splitlines()
>         assert len(zeilen) == 1, f"not exactly one report line: {erg.stderr}"
>         assert str(ns.xdg / LIST_NAME) in zeilen[0], f"the report does not name the list in use: {erg.stderr}"
>     
>         root = _display_root(tmp_path, name="display-named-list", with_helper=False)
>         repo = _mini_repo(tmp_path, name="repo-named-list")
>         home = tmp_path / "home-named-list"
> >       home.mkdir()
>
> tests/test_tracker_trust.py:1013: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> self = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4390/popen-gw2/test_unavailable_report_names_0/home-named-list')
> mode = 511, parents = False, exist_ok = False
>
>     def mkdir(self, mode=0o777, parents=False, exist_ok=False):
>         """
>         Create a new directory at this given path.
>         """
>         try:
> >           os.mkdir(self, mode)
> E           FileExistsError: [Errno 17] File exists: '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4390/popen-gw2/test_unavailable_report_names_0/home-named-list'
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1311: FileExistsError
> =========================== short test summary info ============================
> FAILED tests/test_tracker_trust.py::test_unavailable_report_names_the_list_in_use
> 1 failed, 25 passed in 9.14s
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/bd-trust-check/stage2/attempts/bd-trust-check/attempt-3-20261130T211154562878Z-fc5096fb.md
> ```

Stage-2 call, 2026-11-30: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1336 files, 6329 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/bd-trust-check/research.md` +0 -9
> - `tests/test_tracker_trust.py` +115 -2
> - `tools/claude-code/hooks/beads-start.sh` +6 -1
> - `tools/claude-code/hooks/handover.sh` +8 -7
> - `tools/claude-code/install.sh` +3 -3
> - `tools/claude-code/statusline.sh` +6 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/bd-trust-check/plan.md, plans/changes/bd-trust-check/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `tools/claude-code/hooks/beads-start.sh` is an input kind the targeted selector does not cover
> - L1-6: tests/test_tracker_trust.py::test_trust_report_details_guard: planted guard proof: tests/test_tracker_trust.py::test_trust_report_details_guard names STAGE2_PLANT_FAULT nowhere in `test_trust_report_details_guard`; a guard proof plants nothing there
> - L1-12: tests/test_tracker_trust.py::test_installer_reports_missing_list_without_seeding: fixed-code proof: pytest ended 1 on the fixed code; the session ended 1, not as a passing run
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/bd-trust-check/stage2/attempts/bd-trust-check/attempt-1-20261130T221713979105Z-4611ab0e.md
> ```

Stage-2 call, 2026-12-01: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1336 files, 6338 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_tracker_trust.py` +19 -9
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/bd-trust-check/plan.md, plans/changes/bd-trust-check/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `tools/claude-code/hooks/beads-start.sh` is an input kind the targeted selector does not cover
> - L1-12: tests/test_tracker_trust.py::test_installer_reports_missing_list_without_seeding: fixed-code proof: pytest ended 1 on the fixed code; the session ended 1, not as a passing run
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/bd-trust-check/stage2/attempts/bd-trust-check/attempt-2-20261130T221713979105Z-4611ab0e.md
> ```

Stage-2 call, 2026-12-01: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1336 files, 6347 commits, 12 rules.

Runner restoration, 2026-12-01: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/bd-trust-check/plan.md, plans/changes/bd-trust-check/spec.md — unchanged

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1336 files, 6350 commits, 12 rules.

Stage-2 call, 2026-12-01: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1336 files, 6351 commits, 12 rules.

Runner restoration, 2026-12-01: repair · attempt 1 · route codex — lifecycle fields: plans/changes/bd-trust-check/plan.md, plans/changes/bd-trust-check/spec.md — unchanged
