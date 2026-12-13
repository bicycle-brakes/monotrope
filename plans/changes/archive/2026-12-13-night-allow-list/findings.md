---
title: "Findings — night-allow-list"
category: findings
status: accepted
implementation_status: done
date: 2026-12-04
created: 2026-12-04
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-oswk
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-04"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — night-allow-list

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1404 files, 6596 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6597 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:81e37f72a3b4850e79204e71ba5486713856d25f534ed5b1a845fceb4aff8632

Spec review commit: 5cef9e73ac7e7954f2f12f97db86c5895304ee28

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("a running Claude Code session"), AC8, AC9 | Reading A: `/night` works in any session on the machine. The kit installs into `~/.claude` and "works in every repository" (`tools/claude-code/README.md`), and AC3 expects launches outside Git. Reading B: `/night` works only in a coding-harness checkout, because the terminal dispatch AC9 requires is in `scripts/stage2_session.py`, which the installer does not copy. Under A, a session in another repository must still find that dispatch. That needs an installed copy, which AC9 may count as a second implementation, or a recorded checkout path. Under B, the same call opens no window, which refutes AC6 as written. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("a Git worktree"); Non-goals, first bullet; decisions.md, "No new permission" | Reading A: every Git worktree the launcher starts in gets Edit and Write on its root, whatever the repository. Reading B: only worktrees of the recorded repository (`<repo>`, the maintainer's coding-harness checkout) get them. Launching `night.py` in an unrelated clone separates the two. Under A, the unattended session may edit that clone, a permission the recorded list never held and the first non-goal excludes. Under B, the overlay has no Edit or Write rule there, which refutes AC2 as written. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("running the installed night launcher with the supplied start message") | Reading A: the message is the first prompt of an interactive session (`night.py "<message>"`), and the window stays open for further turns. Reading B: the message goes to a headless run (`night.py -p "<message>"`), the only form the README documents, and the process ends after its answer. Both deliver the same message to the launcher in the right directory, so AC6 is green either way, but only A leaves a session that can continue through the night. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("When `/night` is invoked"); research.md, "What is unclear", last bullet | Reading A: only the person can invoke `/night`. Reading B: the model can invoke it too, which Claude Code allows for skills and commands unless `disable-model-invocation` is set. Under B, an agent can start an unattended session with the allow list on its own initiative, possibly from inside a night session, whose list already allows `python3 scripts/*`. The spec fixes neither the form (skill or command file) nor who may invoke it, and no criterion separates the two readings. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC2, AC5 and Definition of Done ("Special runs") | No criterion goes red if Claude Code still denies repository edits, which is the failure the Problem section reports. AC1 to AC3 check only the overlay's text. AC5's refuting case, "an overlapping allow overrides it", depends on Claude Code's own matcher, so the suite's fake `claude` cannot produce it. Only the live probe can show either, but the Definition of Done asks only that its results be recorded. It names no operations to try and no expected outcomes, so a probe in which an Edit is denied or a sourced deny is bypassed still satisfies it. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, AC9 ("the existing shared terminal dispatch"); Protected areas, second bullet | The dispatch is not shared today. `scripts/stage2_session.py` says it runs only through `stage2.py`, and `scripts/ci_gates.py` declares it "never an entry point of its own". Its one caller, `stage2.py session`, starts only Codex or Pi and requires a change worktree, a handover and a leak check, so it cannot start the night launcher. The implementer must choose between a new `stage2.py` verb, a direct import that breaks the declared rule, and moving the dispatch into a shared module. The spec does not say which is allowed, although the choice touches the boundary it protects. | Opus | in spec | — |
| S-7 | MINOR | SPEC | base | spec.md, AC6 ("the supplied start message") | The spec does not say what `/night` does without a message. Opening a window starts an unattended session with nothing to do, while refusing matches AC6's refutation "no window is dispatched". It also does not cover a message that begins with `-`: `night.py` passes its arguments straight to `claude`, which would read such a message as an option, and `night.py` itself refuses one that begins with `--settings=`. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6598 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1407 files, 6599 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-04

Spec fingerprint: sha256:2b619a5b772feda1e595cffad564c60bf3187234ea640969ef8ae69cdfbdaa82

Spec review commit: 29fb120816d05c20ee458c0d2e43b2eeb0ade096

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-8 | MAJOR | SPEC | base | spec.md, AC15 against AC1; decisions.md, "The installed list, read on 2026-12-04" | AC1 and AC15 contradict each other. The recorded list that AC1 requires allows Edit on `~/.local/state/coding-harness/**`, which lies outside the worktree. AC15 says an Edit outside the matching worktree is denied and is refuted if it succeeds. A probe Edit under that state directory therefore refutes AC15 in a correct build, while a probe elsewhere passes. The spec names no probe path, so the result depends on which one the person running it picks. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | spec.md, AC16, AC17 and Definition of Done ("Special run") | For most operations these criteria cannot go red. `dontAsk` refuses anything no allow rule matches, so `gh pr merge` is denied even if its converted deny is lost. Where an allow does overlap a project ask (`git push *main*` under `git *`), the hook `scripts/agent_policy_hooks.py` denies the call anyway, because `night.py` sets `HARNESS_UNATTENDED=1`. No ask in `.claude/settings.json` can therefore refute AC17. For AC16, the only project deny that overlaps a recorded allow is `Edit(//**/.omnigent/config.yaml)`. The spec names no operations, although the S-5 resolution in `decisions.md` says the probe names them. | Opus | in spec | — |
| S-10 | [AMBIGUITY] | SPEC | base | spec.md, AC6 ("a running Claude Code session"), AC5, AC12 | Reading A: `/night` works in a session on any Claude Code profile, and the new session keeps that profile. Reading B: it works only on the default profile `~/.claude`. The handovers record orchestrator sessions on `~/.claude-mp`, but `install.sh` writes only to `~/.claude`, and a new Terminal window does not inherit the caller's `CLAUDE_CONFIG_DIR`. Under A, the command must be installed for that profile and the dispatch must pass the variable on. Otherwise `night.py` reads the user denies and asks of the wrong profile. Under B, invoking `/night` from a `~/.claude-mp` session can open no window, which refutes AC6 as written. | Opus | in spec | — |
| S-11 | [AMBIGUITY] | SPEC | base | spec.md, AC6 and AC7 ("a checkout of this repository"); AC2 and AC3 ("origin is the repository named in the fragment") | The spec does not say how `/night` recognises a checkout of this repository. Reading A: by the origin test of AC2. Reading B: by the checkout itself, for example the presence of its dispatch module, whatever its origin. In a clone with no origin, A refuses and opens nothing. B opens an unattended session in which AC3 withholds the Edit rule, so repository edits are denied. AC2 also leaves open whether an SSH origin matches a repository the fragment names by HTTPS URL. An exact comparison gives that clone no Edit rule, while a comparison by repository does. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6600 commits, 12 rules.

Stage-2 call, 2026-12-04: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1407 files, 6601 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-12-04

Spec fingerprint: sha256:0da5444c6abeedf45a86ff068ef6df3b7810c584f38b490e0067a7329ef44286

Spec review commit: e160866270bbeb235b5475529c19abef9820cb3c

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-12 | [AMBIGUITY] | SPEC | base | spec.md, AC14–AC17 ("the same live probe", "a scratch clone’s local settings"); Definition of Done, "Special run … record … worktree"; decisions.md, S-9 | Reading A: all four probe steps run in one launched session inside a scratch clone that is itself a matching checkout — its origin set to the identity the fragment names, the project deny from `.claude/settings.json` present in it, and the probe-only `Bash(wc *)` ask written into that clone’s `.claude/settings.local.json` before the launch. Reading B: AC14 to AC16 run in the maintainer’s own worktree and AC17 is a second launch in a scratch clone, so "the same live probe" holds only as a procedure. Neither the worktree of the special run nor the scratch clone’s origin is named. Under A the probe must construct a clone whose origin matches; a plain `git clone` of the checkout carries a local-path origin, is no matching checkout, and would refute AC14 and AC16 for the wrong reason. Under B the Definition of Done records one worktree while AC17 ran in another. | deepseek-v4.1-flash | in spec — settled by the maintainer in decisions.md and carried into the spec | — |
| S-13 | MINOR | SPEC | base | spec.md, AC6 ("running the installed night launcher"), AC18; decisions.md, S-10 | [AMBIGUITY] The spec fixes that the caller’s `CLAUDE_CONFIG_DIR` is retained, but not which installed launcher `/night` runs. Reading A: `$CLAUDE_CONFIG_DIR/night.py`, so the fragment `night-settings.json` beside it is that profile’s. Reading B: `~/.claude/night.py`, the spelling in the bead text and in `night.py`’s own docstring — the launcher then reads the profile’s denies and asks, but the fragment beside itself. In a profile holding the kit while `~/.claude` does not, B dispatches a window whose command fails only after dispatch, which refutes neither AC6 nor AC11; with both installed it puts one profile’s fragment beside another profile’s denies. No criterion separates the two. | deepseek-v4.1-flash | in spec — settled by the maintainer in decisions.md and carried into the spec | — |

Stage-2 call, 2026-12-05: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1414 files, 6672 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +16 -3
> - `scripts/ci_gates.py` +11 -0
> - `scripts/night_session.py` +163 -0
> - `scripts/stage2_session.py` +12 -26
> - `scripts/terminal_dispatch.py` +46 -0
> - `tests/test_night_profile.py` +271 -1
> - `tests/test_stage2_session.py` +190 -0
> - `tools/claude-code/README.md` +31 -4
> - `tools/claude-code/commands/night.md` +34 -0
> - `tools/claude-code/install.sh` +1 -0
> - `tools/claude-code/night-settings.json` +44 -2
> - `tools/claude-code/night.py` +150 -20
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_stage2_session.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ..........................F                                              [100%]
> =================================== FAILURES ===================================
> ___________________ test_night_uses_shared_terminal_dispatch ___________________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> night_world = namespace(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-<user>/pytest-5150/pope...t-5150/popen-gw2/test_night_uses_shared_termina0/bin'), monkey=<_pytest.monkeypatch.MonkeyPatch object at 0x10abbfb60>)
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10abbfb60>
>
>     def test_night_uses_shared_terminal_dispatch(night_world: SimpleNamespace, monkeypatch: pytest.MonkeyPatch) -> None:
>         """Criterion 13: the window is opened by the one shared dispatch, carrying its AppleScript.
>     
>         The fault: a separate terminal-opening AppleScript is introduced, or the shared
>         dispatch is bypassed.
>         """
>         seen: list[tuple[str, str]] = []
>         real = terminal_dispatch.dispatch
>     
>         def recording(terminal: str, script, command: str, *args: object, **kwargs: object):
>             seen.append((Path(script).read_text(encoding="utf-8"), command))
>             return real(terminal, script, command, *args, **kwargs)
>     
>         monkeypatch.setattr(terminal_dispatch, "dispatch", recording)
>         assert night_session.main(["--", "continue the change"]) == 0
>         assert len(seen) == 1, "the launch went around the shared dispatch"
>         assert seen[0][0] == terminal_dispatch.APPLESCRIPT, "/night carried an AppleScript of its own"
>         (call,) = night_osascript_calls(night_world)
> >       assert Path(call["argv"][0]).read_text(encoding="utf-8") == terminal_dispatch.APPLESCRIPT
>
> <repo>/tests/test_stage2_session.py:1401: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
> <repo>/tests/stand_in_log_guard.py:144: in method
>     return real(self, *args, **kwargs)
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1027: in read_text
>     with self.open(mode='r', encoding=encoding, errors=errors) as f:
> <repo>/tests/stand_in_log_guard.py:144: in method
>     return real(self, *args, **kwargs)
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1013: in open
>     return io.open(self, mode, buffering, encoding, errors, newline)
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> file = PosixPath('/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/claude-night-command-ghpx500n/terminal-session.applescript')
> args = ('r', -1, 'utf-8', None, None), kwargs = {}
>
>     def open(file, *args, **kwargs):  # noqa: A001 - stands in for the builtin
>         check(file, "open")
> >       return real(file, *args, **kwargs)
> E       FileNotFoundError: [Errno 2] No such file or directory: '/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/claude-night-command-ghpx500n/terminal-session.applescript'
>
> <repo>/tests/stand_in_log_guard.py:125: FileNotFoundError
> ----------------------------- Captured stdout call -----------------------------
> /night: Terminal accepted the launch of the night profile in /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-<user>/pytest-5150/popen-gw2/test_night_uses_shared_termina0/checkout; acceptance is not a statement about the launcher or the session - what follows shows in the new window.
> =========================== short test summary info ============================
> FAILED tests/test_stage2_session.py::test_night_uses_shared_terminal_dispatch
> 1 failed, 26 passed in 1.00s
> ```

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1417 files, 6675 commits, 12 rules.

Stage-2 call, 2026-12-05: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 6677 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/night_session.py` +3 -0
> - `tests/test_stage2_session.py` +7 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_night_profile.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_session.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L1-1: no fixed line
> - L1-2: no fixed line
> - L1-5: no fixed line
> - L1-6: no fixed line
> - L1-7: no fixed line
> - L1-9: no fixed line
> - L1-10: no fixed line
> - L1-16: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/night-allow-list/attempt-1-20261205T032728389210Z-994176a6.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1417 files, 6677 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/night-allow-list/plan.md` +1 -1
> - `scripts/night_session.py` +17 -19
> - `tests/test_night_profile.py` +18 -1
> - `tests/test_stage2_session.py` +22 -2
> - `tools/claude-code/commands/night.md` +7 -4
> - `tools/claude-code/install.sh` +18 -11
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `scripts/night_session.py`, `tests/test_night_profile.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_night_profile.py:716:16: F821 Undefined name `night_module`
>     |
> 714 |         ["git", "-C", str(REPO), "remote", "get-url", "origin"], capture_output=True, text=True, check=True
> 715 |     ).stdout.strip()
> 716 |     identity = night_module.origin_identity(REPO)
>     |                ^^^^^^^^^^^^ F821
> 717 |     assert origin and identity is not None
> 718 |     assert night_module.repository_listed(
>     |
>
> tests/test_night_profile.py:718:12: F821 Undefined name `night_module`
>     |
> 716 |     identity = night_module.origin_identity(REPO)
> 717 |     assert origin and identity is not None
> 718 |     assert night_module.repository_listed(
>     |            ^^^^^^^^^^^^ F821
> 719 |         identity, night_module.repositories_from_fragment(json.loads(NIGHT_FRAGMENT.read_text()))
> 720 |     )
>     |
>
> tests/test_night_profile.py:719:19: F821 Undefined name `night_module`
>     |
> 717 |     assert origin and identity is not None
> 718 |     assert night_module.repository_listed(
> 719 |         identity, night_module.repositories_from_fragment(json.loads(NIGHT_FRAGMENT.read_text()))
>     |                   ^^^^^^^^^^^^ F821
> 720 |     )
>     |
>
> tests/test_stage2_session.py:1277:17: F821 Undefined name `REPO`
>      |
> 1275 |     profile = tmp_path / "profile"
> 1276 |     profile.mkdir()
> 1277 |     shutil.copy(REPO / "tools/claude-code/night.py", profile / "night.py")
>      |                 ^^^^ F821
> 1278 |     shutil.copy(REPO / "tools/claude-code/night-settings.json", profile / "night-settings.json")
> 1279 |     git_dir = tmp_path / "gitbin"
>      |
>
> tests/test_stage2_session.py:1278:17: F821 Undefined name `REPO`
>      |
> 1276 |     profile.mkdir()
> 1277 |     shutil.copy(REPO / "tools/claude-code/night.py", profile / "night.py")
> 1278 |     shutil.copy(REPO / "tools/claude-code/night-settings.json", profile / "night-settings.json")
>      |                 ^^^^ F821
> 1279 |     git_dir = tmp_path / "gitbin"
> 1280 |     git_dir.mkdir()
>      |
>
> tests/test_stage2_session.py:1439:72: ARG001 Unused function argument: `capsys`
>      |
> 1439 | def test_night_checks_installed_fragment(night_world: SimpleNamespace, capsys: pytest.CaptureFixture[str]) -> None:
>      |                                                                        ^^^^^^ ARG001
> 1440 |     fragment = night_world.profile / "night-settings.json"
> 1441 |     data = json.loads(fragment.read_text())
>      |
>
> Found 6 errors.
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/night-allow-list/attempt-2-20261205T032728389210Z-994176a6.md
> ```

Stage-2 call, 2026-12-05: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1417 files, 6677 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/night-allow-list/plan.md` +2 -2
> - `tests/test_night_profile.py` +101 -20
> - `tests/test_stage2_session.py` +23 -7
> - `tools/claude-code/install.sh` +4 -1
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged
> - Runner format before post-run verification: ruff changed `tests/test_night_profile.py`.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `tools/claude-code/commands/night.md` is an input kind the targeted selector does not cover
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 112 lines of this gate left out …]
> ........................................................................ [ 99%]
> ...............................                                          [100%]
> =================================== FAILURES ===================================
> _____________ test_installer_reports_missing_list_without_seeding ______________
> [gw1] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-09m8gpb9/pytest-of-<user>/pytest-1/popen-gw1/test_installer_reports_missing0')
>
>     def test_installer_reports_missing_list_without_seeding(tmp_path: Path) -> None:
>         """Criterion 7: `install.sh --check` notes an absent trust list with its
>         path and the exact line to add, without drift; no install run ever
>         creates or seeds the list."""
>         home = tmp_path / "home-install"
>         home.mkdir()
>         xdg = tmp_path / "xdg-install"
>         xdg.mkdir()
>         liste = xdg / LIST_NAME
>         env = {**os.environ, "HOME": str(home), "XDG_CONFIG_HOME": str(xdg)}
>         # The installer runs from a disposable repository with an origin of its own:
>         # the checkout under test need not have one.
>         quelle = tmp_path / "quelle"
>         shutil.copytree(TOOLS, quelle / "tools" / "claude-code")
>         origin = "https://example.invalid/fremd/installer.git"
>         _git(quelle, "init", "--initial-branch=main", "--quiet")
>         _git(quelle, "remote", "add", "origin", origin)
>         installer = quelle / "tools" / "claude-code" / "install.sh"
>     
>         erg = subprocess.run(["bash", str(installer)], env=env, capture_output=True, text=True, timeout=60, check=False)
> >       assert erg.returncode == 0, erg.stdout + erg.stderr
> E       AssertionError: installed  /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-09m8gpb9/pytest-of-<user>/pytest-1/popen-gw1/test_installer_reports_missing0/home-install/.claude/statusline.sh
> E         installed  /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-09m8gpb9/pytest-of-<user>/pytest-1/popen-gw1/test_installer_reports_missing0/home-install/.claude/night.py
> E         cp: /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-09m8gpb9/pytest-of-<user>/pytest-1/popen-gw1/test_installer_reports_missing0/quelle/tools/claude-code/../../scripts/night_session.py: No such file or directory
> E         
> E       assert 1 == 0
> E        +  where 1 = CompletedProcess(args=['bash', '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-09m8gpb9/pytest-of.../test_installer_reports_missing0/quelle/tools/claude-code/../../scripts/night_session.py: No such file or directory\n').returncode
>
> tests/test_tracker_trust.py:864: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=91817) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29119: DeprecationWarning: This process (pid=91793) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_tracker_trust.py::test_installer_reports_missing_list_without_seeding
> 1 failed, 7933 passed, 17 skipped, 6 warnings in 1056.67s (0:17:36)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76309 earlier lines left out …]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 176]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/night-allow-list/attempt-3-20261205T032728389210Z-994176a6.md
> ```

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1417 files, 6679 commits, 12 rules.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7007 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7019 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | tools/claude-code/night.py, repository_listed | Repository owner and name are compared case-insensitively for every host. On a host where repository paths are case-sensitive, an origin such as `https://host.example/Team/Repo` can match a listed `team/repo` even when those identify different repositories. That checkout receives the worktree Edit permission and can dispatch `/night`; only the listed repository identity should match. [AC2, AC3, AC7] | Codex | fixed — tests/test_night_profile.py::test_owner_and_name_match_exactly_host_casefolded | — |
| P6-2 | MINOR | SPEC | base | tools/claude-code/install.sh | Two installations within the same second use the same backup filename. If the installed `/night` command or fragment differs before each run, the second run overwrites the first backup, losing the earlier version. Each differing existing asset should retain its backup. [AC12] | Codex | fixed — tests/test_night_profile.py::test_two_installs_in_one_second_keep_both_backups | — |

Reviewed commit: b26469ed88a92bd922bf39b12eab7cacc5d99022

Phase 6 verdict: codex 01a255e5-c1dc-7313-a04f-889059378d81, 2026-12-08
Reviewer session: codex 01a255e5-c1dc-7313-a04f-889059378d81 — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | MAJOR | SPEC | base | tools/claude-code/install.sh | The installed command runs `python3 scripts/night_session.py` relative to the invoking directory, but the installer installs only `commands/night.md`, `night.py` and `night-settings.json`. In any directory that is not a checkout of this repository, including another repository named in `nightRepositories`, the command stops with Python's missing-file error instead of the refusal-and-explanation the change promises for a non-matching checkout, because the entry point is not present there. | deepseek-v4.1-flash | fixed — tests/test_night_profile.py::test_installed_entry_point_runs_outside_the_checkout | yes — tests/test_night_profile.py::test_installed_entry_point_runs_outside_the_checkout | agree |
| L1-2 | MAJOR | SPEC | base | tools/claude-code/install.sh | The installer writes only `$HOME/.claude`, while `/night` and the launcher it starts are looked up under the caller's `$CLAUDE_CONFIG_DIR`. A session on any other Claude Code profile therefore cannot get the command, the launcher or the fragment through the documented install, and the refusal's advice to run `tools/claude-code/install.sh` sends the maintainer to a different directory; the change promises the calling profile's launcher. | deepseek-v4.1-flash | fixed — tests/test_night_profile.py::test_installer_installs_entrypoint_in_selected_profile | yes — tests/test_night_profile.py::test_installer_installs_entrypoint_in_selected_profile | agree |
| L1-3 | MAJOR | SPEC | base | scripts/night_session.py | The night allow list permits `python3 scripts/*`, so a night session's model can run `scripts/night_session.py` directly and open another night session. Switching model invocation off in `night.md`'s front matter does not make the entry point person-only, and the entry point never checks `HARNESS_UNATTENDED`; the decision that only the person can invoke `/night` is therefore not enforced. | deepseek-v4.1-flash | fixed — tests/test_stage2_session.py::test_night_refuses_unattended_invocation | yes — tests/test_stage2_session.py::test_night_refuses_unattended_invocation | agree |
| L1-4 | MINOR | MAINT | base | scripts/night_session.py | The checkout test reads the repository's own `tools/claude-code/night.py` and `night-settings.json`, but the launcher actually dispatched is `$CLAUDE_CONFIG_DIR/night.py`, which reads the fragment beside itself. With a stale or hand-edited profile copy, `/night` reports acceptance for a checkout in which the launched launcher withholds the worktree Edit and Write rules, or refuses a checkout that would have received them. | deepseek-v4.1-flash | rejected — duplicate of L1-6: repaired there. |  | agree |
| L1-5 | MINOR | MAINT | base | tools/claude-code/commands/night.md | The start message reaches the entry point only after the model has assembled a shell line from it; the command's escaping rule is an instruction, not enforcement. A typed or pasted message containing quotes, a newline or shell metacharacters depends on the model applying that rule correctly, and a mistake executes in the invoking session's shell. The statement that the message is data, never shell text, holds only after the script receives it. | deepseek-v4.1-flash | fixed — tests/test_stage2_session.py::test_night_stdin_preserves_message | yes — tests/test_stage2_session.py::test_night_stdin_preserves_message | agree |
| L1-6 | MAJOR | MAINT | base | scripts/night_session.py | /night validates the checkout's fragment tools/claude-code/night-settings.json, but the window it opens runs the installed launcher, which reads the fragment beside itself (night.py: "the allow rules of the fragment beside this file"). An installed copy that is stale — the allow-free pre-change fragment — or that lists other repositories gives the new session permissions different from the ones /night verified, and installed_launcher() only tests is_file(), so the dispatch still prints "Terminal accepted the launch" while the session has no repository rules or an old launcher that refuses the message. Criteria 6, 7 and 18 and every night test read only one of the two copies, so no test can show the divergence. | mimo-v2.6-flash | fixed — tests/test_stage2_session.py::test_night_checks_installed_fragment | yes — tests/test_stage2_session.py::test_night_checks_installed_fragment | agree |
| L1-7 | MAJOR | SPEC | base | tests/test_night_profile.py | The criterion's refuting case names Claude Code itself reading a hyphen-leading prompt as an option, but the only test runs the suite's fake claude, which records argv and parses no options, and the live probe of criteria 14 to 17 never sends a hyphen-leading prompt. night.py forwards the message after `--` on the assumption that Claude Code honours that separator (split_options_and_prompt), so neither the suite nor the probe can demonstrate the promised behaviour or its failure. | mimo-v2.6-flash | fixed — not a test — plan step 5 adds a live-probe prompt that begins with a profile flag | no — not a test | agree |
| L1-8 | MAJOR | SPEC | base | tools/claude-code/commands/night.md | The installed command runs `python3 scripts/night_session.py` relative to the session's working directory, so from a subdirectory of a matching checkout Python fails to open the file before any of the script's checks run: the caller gets Python's own "can't open file" error and exit 2 instead of the dispatched window criterion 6 promises — although night_session.py is written for subdirectories (launcher.project_root(here) and `cd` to the invoking directory), and the command file itself says the script checks the origin of the working directory. | mimo-v2.6-flash | rejected — duplicate of L1-1: repaired there. |  | agree |
| L1-9 | MAJOR | SPEC | base | tools/claude-code/night-settings.json | The single listed identity github.com/bicycle-brakes/monotrope is the same literal the tests hardcode, so nothing derives the expected identity from the repository the change lives in. An entry that does not name this checkout's own origin satisfies criteria 1 to 3 and the live probe (whose scratch clone is given a listed origin by construction) while the maintainer's own worktree receives no Edit and Write rules and /night refuses there — the central promise fails silently and every recorded check stays green. | mimo-v2.6-flash | fixed — not a test — tests/test_night_profile.py::test_checkout_origin_is_listed holds the fragment to the origin of this checkout | no — not a test | agree |
| L1-10 | MINOR | MAINT | base | tests/test_night_profile.py | The test creates home/.claude/commands (parents included) before running install.sh, so a fresh profile in which the installer does not create the destination directory itself cannot turn it red — exactly the "installed asset is missing" fault criterion 12 names, and the normal case for a first install on a new machine. | mimo-v2.6-flash | fixed — not a test — the installer test starts from a profile without a commands directory | no — not a test | agree |
| L1-11 | MINOR | MAINT | base | tests/test_night_profile.py | Criterion 1 compares the overlay with the list recorded in decisions.md, but the expected value is a constant copied into the test file; the recorded list now lives in four places (decisions.md, plan.md, the fragment and the test) and an edit to decisions.md alone leaves every test green while criterion 1 no longer describes what is asserted. | mimo-v2.6-flash | rejected — maintainability only, no wrong result; left to the weekly clean-up. |  | agree |
| L1-12 | MINOR | MAINT | base | tests/test_stage2_session.py | The only hop that can alter the start message — the hand-quoted shell line the invoking model must write, where every single quote in the message has to be rewritten as `'\''` — is never executed by any test; both night tests call night_session.main directly with argv, so a message that the command file misquotes would violate criterion 6's "the message differs" and stay green. | mimo-v2.6-flash | rejected — duplicate of L1-5: repaired there. |  | agree |
| L1-13 | MAJOR | MAINT | base | tools/claude-code/night.py | The launcher now forwards a prompt beginning with a profile flag after `--` and checks profile flags only before the separator, so the brake against a replaced profile rests entirely on the installed Claude Code honoring `--` as an end-of-options marker — a behavior the repository itself marks as unmeasured (research.md, "What is unclear": installed-behavior measurements must be re-probed). No test can go red for a real `claude` that ignores `--` (the fake child records the argv either way), and the live probe the plan names (criteria 14 to 17) contains no flag-shaped message; if the assumption is wrong, an unattended session can be started with a replaced settings file, exactly the bypass the launcher exists to prevent. AC9 is promised but no test or defined probe exercises its dangerous refutation. | glm-5.3-flash | rejected — duplicate of L1-7: repaired there. |  | agree |
| L1-14 | MINOR | SPEC | base | tools/claude-code/commands/night.md | The command instructs one exact relative invocation, `python3 scripts/night_session.py -- '<message>'`, which resolves only when the session's working directory is the checkout root; the entry point itself resolves the worktree root from any directory inside the checkout, so a session whose working directory is a subdirectory of a matching checkout — the case AC6's "invoking working directory" covers — fails to find the script before the checkout check runs and dispatches nothing. | glm-5.3-flash | rejected — duplicate of L1-1: repaired there. |  | agree |
| L1-15 | MINOR | MAINT | base | scripts/night_session.py | The entry point validates the checkout against the repository checkout's own fragment and launcher code, while the session it dispatches runs the installed profile's launcher, which validates against the installed fragment; with an installed kit that has drifted, `/night` reports acceptance and opens a window whose session then decides the worktree rules from different data — possibly withholding them in the very checkout `/night` just approved — and nothing reports the divergence, because dispatch acceptance is all AC11 requires. The spec says "the fragment" without saying which copy decides for which check. | glm-5.3-flash | rejected — duplicate of L1-6: repaired there. |  | agree |
| L1-16 | MINOR | MAINT | base | plans/changes/night-allow-list/findings.md | The committed record of the failed implementation attempt embeds a machine-specific personal user name inside the pytest temporary-directory path of the captured failure output, while the same file's stage-2 call lines record the leak check as clean and the change's own guard test holds the fragment to contain no personal path; the record therefore carries an identifier the change elsewhere treats as out of bounds. | glm-5.3-flash | fixed — not a test — the user name in the recorded temporary paths reads <user> | no — not a test | disagree — The criterion forbids personal paths in the fragment; the row identifies no rule forbidding this captured diagnostic. |
| L2-1 | MAJOR | SPEC | fix-r1 | scripts/night_session.py:112-114 | The entry point refuses every call made with `HARNESS_UNATTENDED=1` in the environment, but no acceptance criterion sanctions that refusal and no document records it: AC6 promises a window "when a person invokes `/night` with a message in a running Claude Code session in a matching checkout", and the README/WORKFLOW paragraphs name exactly two refusal conditions (no message, outside a matching checkout). Because `night.py` sets `HARNESS_UNATTENDED=1` for the whole child session, the person inside a night session — the one session this change exists to serve, and the one most likely to need a successor — gets exit 2 with "unattended sessions cannot start another night session" while AC6 says a window opens. The guard also duplicates the criterion-10 protection (`disable-model-invocation: true`) from a different layer, and its test `tests/test_stage2_session.py::test_night_refuses_unattended_invocation` carries no criterion number and has no row in the criterion ledger. Either add the criterion and document the third refusal, or scope the guard to model invocation only. | qwen3.8-flash | fixed — not a test — Criterion 10 and both documents state the unattended-session refusal. | no — not a test | agree |
| L2-2 | BLOCKER | SPEC | base | tools/claude-code/night-settings.json | The allow list turns a deny that the change declares deliberate into advisory. `decisions.md` records the installed list as denying `gh pr merge *` and states "Merging stays denied on purpose; pull requests wait for the maintainer"; the same list grants `Bash(git *)`. Git runs shell commands from its own configuration: `git config alias.m '!gh pr merge …'` followed by `git m`, or `git -c core.pager='<command>' log`, executes arbitrary commands — including the denied merge — while matching only the allowed `git *` prefix, in a session that nobody is watching and that also holds Edit and Write on the whole repository. No acceptance criterion and none of the four probe operations in AC14–AC17 covers a shell rule at all (the probes are three Edits and one `wc`), so nothing in this change can go red if the merge brake is bypassable. Before granting `git *` unattended, a criterion must name the escalation and either narrow the rule or record that the maintainer accepts it. | qwen3.8-flash | fixed — tests/test_night_profile.py::test_git_permissions_are_narrowed | yes — tests/test_night_profile.py::test_git_permissions_are_narrowed | agree |
| L2-3 | MAJOR | SPEC | base | tools/claude-code/night-settings.json:5-31 | The fragment now fixes three path- or prefix-shaped shell grants — `Bash(python3 scripts/*)`, `Bash(bash tools/*)`, `Bash(tools/pi/*)` — whose matching semantics the repository has never measured on Claude Code. `research.md` says the prefix-matching behaviour was recorded on Antigravity, "a different host", and "do not transfer unverified", and that the compound-command behaviour of the 2026-11-16 run was measured as denials without a matching rule. Prefix matching on a literal `tools/` makes `bash tools/../../../tmp/x.sh` a granted command outside the directory the rule names, and `python3 scripts/…` likewise. `tests/test_night_profile.py::test_overlay_carries_recorded_allow_set` compares the overlay's rule *text*, so it stays green whatever the matcher does with these strings, and no probe operation exercises a shell allow. The change converts an unverified hand-kept list into a repository contract without a criterion for the semantics it depends on. | qwen3.8-flash | fixed — not a test — The live probe records one command under each of the three prefix rules. | no — not a test | disagree — The row does not establish that Claude Code grants the traversal commands; unmeasured matching alone does not demonstrate the claimed bypass. |
| L2-4 | MAJOR | SPEC | base | tools/claude-code/night-settings.json:34-35 | The change promises to fix denied repository *writes* but only demonstrates edits. `research.md` records the 2026-11-17 measurement literally: "Claude Code's warning that `Write(...)` allow rules are ignored and only `Edit(...)` rules count". The fragment and AC2 carry `Write(//__NIGHT_WORKTREE_ROOT__/**)` and `Write(~/.local/state/coding-harness/**)` as if they granted anything, and AC14's probe operation is "an Edit inside that clone" — no criterion, ledger row or probe step creates a new file, which is the operation only a `Write` allow covers. If the recorded warning holds, an unattended session still cannot create a file and the Problem statement's second bullet survives the change; the suite cannot show either result because it asserts overlay text against a fake `claude`. AC14 needs a Write operation beside the Edit, or the Write rules should be dropped as inert. | qwen3.8-flash | fixed — tests/test_night_profile.py::test_fragment_omits_ignored_write_rules | yes — tests/test_night_profile.py::test_fragment_omits_ignored_write_rules | disagree — The cited research says Edit rules also permit writing, so it does not establish that creating a file requires a Write allow. |
| L2-5 | MAJOR | MAINT | fix-r1 | tools/claude-code/install.sh:20 | The installer now copies two of its twelve assets from outside its own directory (`repo_scripts="$src/../../scripts"`) with no guard, although the file's header still describes "This directory is the source" and the tool preflight on line 40 checks `jq`, `git` and `perl` and reports a missing one cleanly. Run from a copied-out `tools/claude-code/`, the install aborts with a raw `cp: …/scripts/night_session.py: No such file or directory` after already having written `statusline.sh` and `night.py` — a half-installed profile, with no backup for the files that come later. This is not hypothetical: repair attempt 3 of this very change failed `make verify` on exactly that error, and the fix went into the *test* (`test_tracker_trust.py` now copies `scripts/` into its fixture) rather than into the installer's own check. `spec.md` AC12, the plan's step 3 and the "Do not touch" list never mention a dependency on `scripts/`, so nothing holds the pairing between the profile copy of `night_session.py` and the `terminal_dispatch.py` it imports. | qwen3.8-flash | fixed — tests/test_night_profile.py::test_installer_refuses_missing_scripts_before_writing | yes — tests/test_night_profile.py::test_installer_refuses_missing_scripts_before_writing | agree |
| L2-6 | MAJOR | SPEC | fix-r1 | tools/claude-code/install.sh:2-5 | The install target changed for every asset in the kit, and the documentation now contradicts the script. `dst="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"` makes the whole install follow whatever profile happens to be exported, while `README.md:8` still says the tooling "is installed into `~/.claude` and works in every repository", line 123 still describes `--check` as "what differs from ~/.claude", and line 127 still says the install "copies the … files into `~/.claude`". A maintainer who keeps a secondary profile (the handovers record sessions on `~/.claude-mp`) and has it exported in their shell installs the kit there, and `install.sh --check` on the default profile then reports all twelve files missing. No acceptance criterion asks for this: AC12 speaks only of the `/night` command and the fragment being installed and backed up, and `decisions.md` S-10 fixes only that `/night` passes the caller's variable on. Either state the installer's target as a criterion and update the three README sentences, or confine the profile choice to the night assets. | qwen3.8-flash | fixed — not a test — The README names the selected profile, its default and the twelve installed files. | no — not a test | agree |
| L2-7 | MINOR | MAINT | base | tools/claude-code/README.md:127 | "The install copies the ten files into `~/.claude`" is wrong twice over on its own line: the `files` array in `tools/claude-code/install.sh:22-35` holds twelve entries (`statusline.sh`, `night.py`, `night_session.py`, `terminal_dispatch.py`, `night-settings.json`, five hooks, `commands/night.md`, `skills/handover/SKILL.md`), and the target is no longer `~/.claude`. The diff changed this sentence from "nine" to "ten" while adding three files, so the count a maintainer would check the install against is off by two. | qwen3.8-flash | rejected — duplicate of L2-6: repaired there. |  | agree |
| L2-8 | MINOR | MAINT | fix-r1 | tests/conftest.py:124-130 | A repo-wide `autouse` fixture is added to `tests/conftest.py` that deletes `CLAUDE_CONFIG_DIR` from the environment of every one of the suite's roughly eight thousand tests, in support of one change. `tests/test_night_profile.py::installer_env` already strips the variable for the tests that need it (and does so for `HARNESS_UNATTENDED` as well), so the global fixture is redundant there; its real effect elsewhere is that no test can now observe the behaviour the installer gained in this change — writing to an ambient `CLAUDE_CONFIG_DIR` — and the interaction between `night.py`'s `user_settings_path()` and a caller-set profile is untestable from the suite environment. Neither `spec.md`, the plan's step 4 nor its "Do not touch" list authorises a change to the shared test harness; `tests/conftest.py` and `tests/test_tracker_trust.py` are in the diff although step 4 names only `tests/test_night_profile.py` and `tests/test_stage2_session.py`. | qwen3.8-flash | rejected — The global fixture is deliberate: one test that inherits the variable would install into the profile of the session running the suite, which a test must never do. |  | disagree — Tests can set CLAUDE_CONFIG_DIR after the fixture runs, so the claimed behavior is testable. |
| L2-9 | MINOR | MAINT | base | tools/claude-code/night.py:207-215 | The worktree root is interpolated into the rule text with `str(worktree_root).lstrip("/")` and no validation or escaping, although the rule's own syntax is delimited by `(`, `)` and `**`. A checkout path containing a closing parenthesis or a `*` produces a malformed or widened rule (`Edit(//fo)o/**)` , `Edit(//a**/**)`) that Claude Code may ignore or read differently, and the failure is silent: the session simply keeps denying its own edits, the bug this change exists to close. For the degenerate root `/` the expansion yields `Edit(//**)`, a blanket allow over the whole filesystem rather than the worktree. Every fixture path in the new tests is plain (`tmp_path / "clone"`, `tmp_path / "checkout"`), and no criterion covers an unusual checkout path; a guard that the expansion contains no `)`, no `*` and is non-empty would fail closed. | qwen3.8-flash | fixed — tests/test_night_profile.py::test_unsafe_worktree_path_is_refused | yes — tests/test_night_profile.py::test_unsafe_worktree_path_is_refused | agree |

Rounds run: 2

Record digest: sha256:70a34eb0a15e010a4f7d1349a2c631ec14f3b1a1fa37af03b276b9a1e4fb2593

Record identity: sha256:2c3137726e9f7da0d7ac8f6abf7b813e087001d392c2503a7873366dbb4c6d6d

Loop state: {"availability": {"checked_at": "2026-12-05T03:10:19+00:00", "failed": {"deepseek-v4-pro": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "glm-5.3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "grok-4.7": "pi call failed: exit 1: opencode-go API error (403): {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy4-flash-free": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model hy4-flash-free isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "hy4-preview": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "kimi-k2.7-code": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model kimi-k2.7-code isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "kimi-k3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}", "qwen3.8-max": "pi call failed: exit 1: 403 {\"type\":\"error\",\"error\":{\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "glm-5.2": "absent from the fresh provider catalog", "hy4": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": []}, "consumed": ["flash", "rung:qwen3.8-flash"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-05T03:03:38+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796439817886, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: hy4, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen4-max.
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> From qwen3.8-flash:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> | N-10 | MINOR | SPEC | base | `tools/claude-code/commands/night.md:22-30`; `scripts/night_session.py:121-130` | Two of the entry point's guarantees rest on prose rather than code. The command file tells the model to place the message between `NIGHT_MESSAGE` heredoc lines and, if the message contains such a line, "wähle … einen anderen Bezeichner" — so the shell-quoting claim in `terminal_command`'s docstring ("quotes … execute nothing extra") is only true of what reaches `night_session.py`, and the message still has to survive a model-composed heredoc whose delimiter the model picks; no test holds the collision rule, and a start message that happens to contain the delimiter executes its remainder as shell. Similarly, `repository_launcher` can raise `RuntimeError` when the installed `night.py` cannot be loaded, and that exception is not in the `except (OSError, ValueError, ImportError, AttributeError, SyntaxError)` tuple guarding the same block, so the refusal path prints a traceback instead of the promised `/night:` line; when the launcher is stale (installed before this change, missing `repositories_from_fragment`), the caught `AttributeError` is reported as "the night settings fragment … is unusable", blaming the JSON file for a version-skewed script.

<!-- End of released loop record -->

Stage-2 call, 2026-12-08: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7019 commits, 12 rules.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7020 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7031 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-R1 | MAJOR | MAINT | fix-r1 | tools/claude-code/install.sh; tools/claude-code/settings.json | Installing into a custom `CLAUDE_CONFIG_DIR` copies the display and hooks there, but the installed settings still invoke them under `~/.claude`. If that directory has no installation, the hooks and status line fail; if it has an older installation, the custom profile runs those older files instead. | Codex | fixed — tests/test_night_profile.py::test_install_into_custom_profile_points_settings_at_that_profile | — |
| P6-R2 | MAJOR | MAINT | fix-r1 | tests/test_tracker_trust.py::test_installer_and_helper_agree_on_list_path | With `STAGE2_PLANT_FAULT=1`, this existing guard copies the installer without the newly required scripts. The installer exits before reaching the altered trust-list message, so the test fails even if the planted message change is removed. Its fault-injection result therefore cannot show that the assertion catches the fault. | Codex | fixed — not a test — the guard copies the installer together with the scripts it now requires, so its planted fault reaches the altered trust-list message | — |

Reviewed commit: 6e3ff18cd2c5ddb00af8d2c9bfb24ef71de7ddb1

Phase 6 verdict: codex 01a2564b-450f-7260-8947-e9cce51cd116, 2026-12-08
Reviewer session: codex 01a2564b-450f-7260-8947-e9cce51cd116 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7032 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7039 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| M-1 | MAJOR | MAINT | fix-r2 | tools/claude-code/install.sh | Upgrading an existing default-profile installation leaves its `~/.claude/hooks/...` commands in `settings.json` and adds the same hooks again using absolute paths. The deduplication compares command strings, so each session event runs both copies of the installed hook. | Codex | fixed — tests/test_night_profile.py::test_upgrade_of_a_default_install_leaves_one_copy_of_each_hook | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_tracker_trust.py::test_installer_and_helper_agree_on_list_path — fault: removes the trust-list path from the installer’s missing-list message — catches without switch: yes.

Reviewed commit: 6e5006d5ab701528cad24a5dae3699e4a483ab53

Phase 6 verdict: codex 01a2568d-80ba-76d3-a4a9-6fd940d275a3, 2026-12-08
Reviewer session: codex 01a2568d-80ba-76d3-a4a9-6fd940d275a3 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7042 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7057 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | tools/claude-code/night.py:105; scripts/night_session.py:125 | In a bare Git repository with a listed origin, `git rev-parse --show-toplevel` fails, so `project_root` falls back to the current directory. `origin_identity` still reads the bare repository’s origin, causing the launcher to grant Edit on that directory and `/night` to dispatch a terminal. A bare repository is outside a Git worktree and must receive neither behavior. [Criteria 3, 7] | Codex | fixed — tests/test_night_profile.py::test_bare_repository_gets_no_edit_grant_and_no_dispatch | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_tracker_trust.py::test_installer_and_helper_agree_on_list_path — fault: removes the trust-list path from the installer’s missing-list report — catches without switch: yes; the assertion compares the installer output with the helper’s path.

Reviewed commit: da5a4a329f3f7ed2416a1e3d2de3c1ca54f56e34

Phase 6 verdict: codex 01a2574a-4558-7450-be5b-0d6fc83b4fb4, 2026-12-08
Reviewer session: codex 01a2574a-4558-7450-be5b-0d6fc83b4fb4 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7057 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7079 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | BLOCKER | SPEC | base | plans/changes/night-allow-list/findings.md, Phase 2a fallback review | The latest spec-review table still marks S-12 and S-13, both ambiguity findings, as `open`. The current spec addresses the probe setup and calling profile, but the recorded statuses leave the no-open-ambiguity gate unsatisfied. [Phase 6 gate] | Codex | fixed — not a test — the two rows were answered by the maintainer (decisions.md, the records headed Ambiguity S-12 and Ambiguity S-13) and the spec carries the answers; only their Status cells were stale and are corrected by the orchestrator | no — not a test (record) |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_tracker_trust.py::test_installer_and_helper_agree_on_list_path — fault: removes the trust-list path from the copied installer’s missing-list message — catches without switch: yes, the assertion checks the actual installer output for the helper’s path.

Reviewed commit: 106188d59804ad17bcc80fc1b8c54c1f8ea5311c

Phase 6 verdict: codex 01a25785-b0ea-7100-8495-be25e7cdd1e3, 2026-12-08
Reviewer session: codex 01a25785-b0ea-7100-8495-be25e7cdd1e3 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1417 files, 7100 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
> 
> Guard evidence: tests/test_tracker_trust.py::test_installer_and_helper_agree_on_list_path — fault: removes the trust-list path from the installer’s missing-list message — catches without switch: yes; the assertion compares the installer’s output with the path returned by the helper.

Reviewed commit: 4f0a4de8e09439791c96d33d480c3638a57b2c15

Phase 6 verdict: codex 01a257b2-39d8-7211-b79f-dd91a5b4f2f2, 2026-12-08
Reviewer session: codex 01a257b2-39d8-7211-b79f-dd91a5b4f2f2 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1493 files, 7156 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/night_session.py, terminal_command | If the calling session has no `CLAUDE_CONFIG_DIR` but the new Terminal shell sets or inherits one, the dispatched command leaves that value intact. The default launcher then reads the other profile’s settings, including its denies and asks, instead of the caller’s default profile. The dispatch must preserve the absence of the variable as well as an explicit value. Mechanism: inherited-terminal-profile; Choke point: terminal_command (criterion 18) | Codex | fixed — tests/test_stage2_session.py::test_night_terminal_preserves_profile_presence | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_tracker_trust.py::test_installer_and_helper_agree_on_list_path — fault: removes the trust-list path from the installer’s missing-list message — catches without switch: yes; the assertion requires the helper’s path in the installer output.

Reviewed commit: 0ddfebcbf3c95c91d8d38169101923eac6023a22

Phase 6 verdict: codex 01a25885-0ee4-7893-9be9-3b0c543bb15b, 2026-12-09
Reviewer session: codex 01a25885-0ee4-7893-9be9-3b0c543bb15b — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1493 files, 7157 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 1 · route codex — lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1493 files, 7163 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | tools/claude-code/night.py:98, scripts/night_session.py:127 | A matching checkout whose root directory name ends in a space loses that space when `project_root` strips Git’s output. The resulting path does not identify the checkout, so the overlay omits its Edit rule and `/night` refuses to open a terminal. The actual worktree root must be retained. Mechanism: worktree-root-whitespace; Choke point: project_root (criteria 2 and 6) | Codex | fixed — tests/test_night_profile.py::test_overlay_preserves_trailing_space_in_worktree_root, tests/test_stage2_session.py::test_night_dispatch_accepts_worktree_root_with_trailing_space | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_tracker_trust.py::test_installer_and_helper_agree_on_list_path — fault: removes the trust-list path from the installer’s missing-list message — catches without switch: yes; the assertion compares the helper’s path with the installer’s output.

Reviewed commit: 33c56d9b99fb687b9bb863270450f1992d8e1226

Phase 6 verdict: codex 01a258e0-01bd-7b70-a5f2-3493eb60ac37, 2026-12-09
Reviewer session: codex 01a258e0-01bd-7b70-a5f2-3493eb60ac37 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1493 files, 7165 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 1 · route codex — lifecycle fields: plans/changes/night-allow-list/plan.md, plans/changes/night-allow-list/spec.md — unchanged

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1493 files, 7174 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
> 
> Guard evidence: tests/test_tracker_trust.py::test_installer_and_helper_agree_on_list_path — fault: the installer omits the trust-list path from its missing-list message — catches without switch: yes.

Reviewed commit: 4776cb4ed016d076794f1dbaca3f83b223314941

Phase 6 verdict: codex 01a25a46-6e94-7de1-b005-484b7a6b604c, 2026-12-09
Reviewer session: codex 01a25a46-6e94-7de1-b005-484b7a6b604c — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
