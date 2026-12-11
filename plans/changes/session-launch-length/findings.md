---
title: "Findings — session-launch-length"
category: findings
status: draft
implementation_status: none
date: 2026-11-07
created: 2026-11-07
last_reviewed: 2026-11-07
updated: 2026-12-11
supersedes: null
superseded_by: null
bead: coding-harness-rm8
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — session-launch-length

Stage-2 call, 2026-11-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-sol · leak check clean over 923 files, 3590 commits, 12 rules.

Stage-2 call, 2026-11-21: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1170 files, 5291 commits, 12 rules.

Stage-2 call, 2026-11-22: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1170 files, 5300 commits, 12 rules.

## Phase 2a — Opus 5.5, 2026-11-22

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | spec.md criterion 1 and criterion 3; Open decisions, second [DETAIL]; decisions.md Q-1 | [AMBIGUITY] "At most 1,024 UTF-8 bytes" can be read two ways. (a) The limit applies to the string handed to osascript. A command of exactly 1,024 bytes is then dispatched, and Terminal puts 1,025 bytes on the input line once it adds the Return that `do script` appends. (b) The limit applies to everything that reaches the input line, the line terminator included, so the longest accepted command is 1,023 bytes. decisions.md Q-1 names MAX_CANON as the cause, and on macOS MAX_CANON (and MAX_INPUT) is 1,024 bytes. Under (a), a command at the limit is exactly the failure this change is meant to remove: the terminator no longer fits, the command sits unexecuted, and criterion 3 refuses nothing. The [DETAIL] calls the limit "conservative", which reading (a) contradicts. The boundary tests for criteria 1 and 3 pin opposite sides of 1,024 depending on the reading. | Opus | in spec — [DETAIL] decided by the orchestrator: the limit is on the line Terminal types, including the newline it adds: the command string handed to osascript is at most 1,023 bytes; a test pins 1,023 dispatched and 1,024 refused. Reason: the tty limit applies to the typed line | — |
| F-2 | MAJOR | SPEC | base | spec.md Protected areas, third bullet ("their 64 KiB command ceiling still holds"); criteria 2, 3, 8; `scripts/stage2_session.py:62` | [AMBIGUITY] The spec does not say what happens to `COMMAND_LIMIT`. (a) The check is retired. The 1,024-byte dispatch limit trivially satisfies the neighbour's 64 KiB ceiling, and the full CLI line in the launch file has no limit beyond the 32 KiB prompt. (b) The check stays and now measures the quoted CLI line written into the launch file. Under (b), a valid prompt of at most 32 KiB that contains many single quotes is refused: `shlex.quote` turns each `'` into five bytes, so roughly 8,000 quotes push the line past 64 KiB. Criterion 2 lists that outcome as a refutation ("refused solely for its length"), and criterion 3 names no such refusal ground. The reading also decides which byte limits criterion 8 documents, and whether `docs/WORKFLOW.md:1625` ("the whole command at 64 KiB") stays. | Opus | in spec — [DETAIL] decided by the orchestrator: COMMAND_LIMIT stays and now applies to the launch file's content, where the long command lives; the 1,023-byte limit applies to the typed short command. Reason: both limits keep a meaning | — |
| F-3 | MINOR | SPEC | base | spec.md criteria 1, 3, 4 | Not decided: what happens when a path contains a line break. The new window starts in the user's home directory, so the short command has to name the launch file by its absolute path, and that path contains the worktree root. Criterion 4 requires paths with shell syntax, newlines included, to stay data. Criterion 1 forbids embedded line breaks in the dispatched command. Criterion 3 refuses only for NUL, an oversized prompt or the byte limit. For a main-checkout or worktree path containing a line break or another control character, the spec chooses neither of the two options. One is to refuse, but no criterion and no reason text cover that. The other is to encode the path without a literal newline, which depends on the shell that reads the dispatched line, and that shell is unspecified. Terminal runs the user's login shell; the stand-in runs `/bin/sh`. The implementer would have to invent this behaviour. | Opus | in spec — [DETAIL] decided by the orchestrator: a launch-file path containing a line break, carriage return or NUL is refused before dispatch with the reason. Reason: such a path cannot be typed as one line | — |
| F-4 | MINOR | SPEC | base | spec.md criterion 8 | Criterion 8 requires the docs to "accurately describe" the short command, the prompt-bearing file, the byte limits, the retained-file lifecycle and dispatch-only acceptance. Its refutation catches only two false claims: that launch files hold no prompt, and that CLI startup is promised. A documentation change that never mentions the 1,024-byte limit or the retained prompt files still passes. So does one that leaves `docs/WORKFLOW.md:1625` ("the whole command at 64 KiB") untouched. The "accurately describe" half has no case that would make it fail. | Opus | in spec — [DETAIL] decided by the orchestrator: criterion 8 gains a positive refutation — the docs must name the short command form, that the launch file carries the prompt, the two byte limits, when the file is removed, and that acceptance means dispatch only. Reason: both halves refutable | — |

Stage-2 call, 2026-11-22: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1170 files, 5302 commits, 12 rules.

Stage-2 call, 2026-11-22: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1170 files, 5307 commits, 12 rules.

## Phase 2a — Opus 5.5, 2026-11-22

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-5 | MAJOR | SPEC | base | spec.md criterion 5 and criterion 6; Open decisions, fourth [DETAIL]; `scripts/stage2_session.py:442`, `scripts/stage2_session_policy.mjs:41` | Not decided: whether the launcher must reach Terminal's shell unchanged between the runner writing it and that shell running it. The shell runs it asynchronously, after osascript has returned. Criterion 5 pins the file under the worktree's `.stage2-sessions/`, and owner-only modes keep out other users only, not processes of the same user. A session still open in the same worktree can therefore rewrite the next attempt's launcher. Codex runs there with `--sandbox workspace-write`, and Pi's policy keeps only its edit/write tools out of `.stage2-sessions/`, not `bash`. The rewritten file then runs in Terminal outside Codex's sandbox and can hand the CLI a prompt that neither leak scan of criterion 6 saw. Today Terminal receives the scanned command itself, from memory. The same exposure exists today only for a Pi attempt's policy copy, which Pi loads after dispatch; this change extends it to every attempt and to the prompt. The [DETAIL] "owner-only permissions bound the new local persistence" covers who can read the file, not who can change it. Because criterion 5 fixes the location, a build cannot move the file out of the writable worktree without a spec decision. An implementation that ignores integrity and one that adds a check both pass criteria 1–8, so the implementer alone would decide whether this is in scope or an accepted residual risk. | Opus | in spec — [DETAIL] decided by the orchestrator: the launch file is written with mode 0700 in a directory only the user can write, its SHA-256 is recorded, and the short command verifies the digest before it executes the file; a changed file refuses to run. Reason: the file must reach the shell unchanged between write and run | — |
| F-6 | MINOR | SPEC | base | spec.md criterion 3 and criterion 4; Open decisions, second [DETAIL] | Not decided: a launch-file path that holds a byte other than newline, CR or NUL which Terminal's input line does not take as data. In canonical mode, and in zsh's line editor, ^U discards what has been typed so far, DEL and ^W erase, ^C, ^Z and ^\ send signals, ^D ends input, and ^V quotes the next byte. If the main checkout's directory name contains ^U, the shell parses only the rest of the quoted path, with its quote parity flipped, so a crafted name runs a command of its own. Criterion 3 refuses only newline, CR and NUL, so such a path is eligible, and criterion 4 then requires it to stay data. Criterion 4 is refuted only "in a stand-in", and a stand-in runs the dispatched string without a terminal, so the test stays green. The [DETAIL]'s reason, that such paths "cannot be sent as the required single line", applies to these bytes too. The implementer has to choose: refuse them (a reason criterion 3 does not name), encode them for a login shell the spec does not specify, or let them through. | Opus | in spec — [DETAIL] decided by the orchestrator: a launch-file path with any control character (bytes below 0x20 or 0x7F) is refused before dispatch, not only newline, CR and NUL. Reason: the tty line editor interprets control bytes; the runner chooses the path, so a plain path is always possible | — |

Stage-2 call, 2026-11-22: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1170 files, 5315 commits, 12 rules.

Stage-2 call, 2026-12-10: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1568 files, 7540 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-10

Spec fingerprint: sha256:a021d2cd01447207e85da2842246eedaf1dbe55f2118853d22c35e77eefa3185

Spec review commit: 2f3c3d83f878ec8cb476a45a0d88199fe1dbecd6

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-7 | MAJOR | SPEC | base | spec.md criterion 9; Open decisions, fifth [DETAIL]; criterion 1 | [AMBIGUITY] Criterion 9 says the dispatched command verifies "the launch file's SHA-256 digest recorded at preparation", but it does not say where that digest is recorded, and the two readings protect against different things. (a) The digest is a literal inside the dispatched command, which Terminal holds in memory. A process that rewrites the launcher cannot change it, and its 64 hex bytes count against the 1,023-byte budget of criterion 1. (b) Preparation writes the digest to a file and the short command reads it back from there, for example a sidecar in the same attempt directory or the findings.md audit line. A session in the worktree can write both places. Under (b), the same-user process the [DETAIL] gives as the reason for the check rewrites the launcher and the recorded digest together, and the check then passes the changed file. Both readings satisfy criterion 9 as written: its refutation changes only the launcher ("a modified or unreadable launcher starting the CLI") and never the record, so no test tells them apart. The [DETAIL]'s claim that "changes made after preparation are detected at the check" holds only under (a). | Opus | taken — answered by the orchestrator as [DETAIL] F-7 in spec.md, Open decisions | — |
| F-8 | MAJOR | SPEC | base | spec.md criteria 1, 4 and 9; Definition of Done, "Special runs"; `tests/test_stage2_session.py:62` and `:103` | [AMBIGUITY] The spec does not say which shell grammar the dispatched command must satisfy, and criterion 9 now puts a digest comparison into that command, not just a quoted path. (a) The grammar is that of the user's interactive login shell as Terminal starts it: zsh by default, possibly bash or fish. The stand-in harness runs the command through non-interactive `/bin/sh -c`, so no criterion can go red for a command that only that shell accepts. For example, `[ "$d" == "<digest>" ]` passes under macOS `/bin/sh` but stops in interactive zsh with `= not found`. `!` inside double quotes (history expansion) and `#` without `interactive_comments` also behave differently in an interactive shell than in the stand-in. (b) `/bin/sh` grammar is enough, because that is what the tests run. Under (b) every criterion can be green while the real window refuses or misparses the line before the launcher runs. That gives an accepted dispatch with no CLI, the same failure class as this bead, and with "Special runs: none" nothing in the Definition of Done runs the command in a login shell. Also undecided: which program computes the digest and how the short command finds it. The command may carry no environment assignments (criterion 1), so it runs with the user's rc-modified PATH. | Opus | taken — answered by the orchestrator as [DETAIL] F-8 in spec.md, Open decisions | — |

Stage-2 call, 2026-12-10: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1568 files, 7555 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +13 -4
> - `plans/changes/session-launch-length/plan.md` +8 -8
> - `scripts/stage2_session.py` +84 -14
> - `tests/test_stage2_session.py` +343 -6
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>   - leak check clean: 29 files, 1 commits, 1 rules, 1 prompt texts
> session: Terminal accepted the launch of opencode-go/mimo-v2.6-flash in /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6767/popen-gw2/test_boundary_prompts_reach_bo1/repo/.claude/worktrees/demo (attempt 3ec68921adb9); acceptance is not a statement about the CLI, the login or the model - what follows shows in the new window.
> _ test_boundary_prompts_reach_both_interactive_clis_intact[quotes-and-newlines-pi] _
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6767/popen-gw...age2-session-policy.mjs'), 'bare': 'mimo-v2.6-flash'}], real_confirm_binding=<function confirm_binding at 0x10ab5ac00>)
> transport = 'pi', size = 12000, unit = "it's $(y) `z`; x\n"
>
>     @pytest.mark.parametrize("transport", ["codex", "pi"])
>     @pytest.mark.parametrize(
>         ("size", "unit"),
>         [(32768, "abcdefghij"), (32768, "é世𝄞\n"), (12000, "it's $(y) `z`; x\n")],
>         ids=["plain-32k", "multibyte-32k", "quotes-and-newlines"],
>     )
>     def test_boundary_prompts_reach_both_interactive_clis_intact(
>         world: World, transport: str, size: int, unit: str
>     ) -> None:
>         """Criterion 2: executing the typed line delivers the exact prompt, one argument, tail included."""
>         text = exact_handover(world, size, unit)
>         prompt = expected_prompt(world, text)
>         assert len(prompt.encode("utf-8")) == size
>         world.handover.write_text(text, encoding="utf-8")
>         assert start_one(world, transport, exec_command=True) == 0
>         argv = world.cli_argv() if transport == "codex" else world.calls("pi")[-1]["argv"]
>         assert argv[-2:] == ["--", prompt], "the prompt lost bytes, was split or changed"
> >       assert argv[-1].endswith(TAIL)
> E       assert False
> E        +  where False = <built-in method endswith of str object at 0x7b8af40000>('TAIL-END-SENTINEL')
> E        +    where <built-in method endswith of str object at 0x7b8af40000> = "it's $(y) `z`; x\nit's $(y) `z`; x\nit's $(y) `z`; x\nit's $(y) `z`; x\nit's $(y) `z`; x\nit's $(y) `z`; x\nit's $(y)... question, can read\nwhat the user can read.\n\nRead nothing outside this worktree and the repository's git directory.".endswith
>
> <repo>/tests/test_stage2_session.py:1112: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 25 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 29 files, 1 commits, 1 rules, 1 prompt texts
> session: Terminal accepted the launch of opencode-go/mimo-v2.6-flash in /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6767/popen-gw4/test_boundary_prompts_reach_bo1/repo/.claude/worktrees/demo (attempt d7bc30eda706); acceptance is not a statement about the CLI, the login or the model - what follows shows in the new window.
> __ test_boundary_prompts_reach_both_interactive_clis_intact[multibyte-32k-pi] __
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6767/popen-gw...age2-session-policy.mjs'), 'bare': 'mimo-v2.6-flash'}], real_confirm_binding=<function confirm_binding at 0x10b07ac00>)
> transport = 'pi', size = 32768, unit = 'é世𝄞\n'
>
>     @pytest.mark.parametrize("transport", ["codex", "pi"])
>     @pytest.mark.parametrize(
>         ("size", "unit"),
>         [(32768, "abcdefghij"), (32768, "é世𝄞\n"), (12000, "it's $(y) `z`; x\n")],
>         ids=["plain-32k", "multibyte-32k", "quotes-and-newlines"],
>     )
>     def test_boundary_prompts_reach_both_interactive_clis_intact(
>         world: World, transport: str, size: int, unit: str
>     ) -> None:
>         """Criterion 2: executing the typed line delivers the exact prompt, one argument, tail included."""
>         text = exact_handover(world, size, unit)
>         prompt = expected_prompt(world, text)
>         assert len(prompt.encode("utf-8")) == size
>         world.handover.write_text(text, encoding="utf-8")
>         assert start_one(world, transport, exec_command=True) == 0
>         argv = world.cli_argv() if transport == "codex" else world.calls("pi")[-1]["argv"]
>         assert argv[-2:] == ["--", prompt], "the prompt lost bytes, was split or changed"
> >       assert argv[-1].endswith(TAIL)
> E       assert False
> E        +  where False = <built-in method endswith of str object at 0x7a02bec000>('TAIL-END-SENTINEL')
> E        +    where <built-in method endswith of str object at 0x7a02bec000> = "é世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世𝄞\né世... question, can read\nwhat the user can read.\n\nRead nothing outside this worktree and the repository's git directory.".endswith
>
> <repo>/tests/test_stage2_session.py:1112: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 25 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 29 files, 1 commits, 1 rules, 1 prompt texts
> session: Terminal accepted the launch of opencode-go/mimo-v2.6-flash in /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6767/popen-gw3/test_boundary_prompts_reach_bo1/repo/.claude/worktrees/demo (attempt 27295e379275); acceptance is not a statement about the CLI, the login or the model - what follows shows in the new window.
> =========================== short test summary info ============================
> FAILED tests/test_stage2_session.py::test_boundary_prompts_reach_both_interactive_clis_intact[multibyte-32k-codex]
> FAILED tests/test_stage2_session.py::test_boundary_prompts_reach_both_interactive_clis_intact[plain-32k-codex]
> FAILED tests/test_stage2_session.py::test_boundary_prompts_reach_both_interactive_clis_intact[quotes-and-newlines-codex]
> FAILED tests/test_stage2_session.py::test_boundary_prompts_reach_both_interactive_clis_intact[plain-32k-pi]
> FAILED tests/test_stage2_session.py::test_boundary_prompts_reach_both_interactive_clis_intact[quotes-and-newlines-pi]
> FAILED tests/test_stage2_session.py::test_boundary_prompts_reach_both_interactive_clis_intact[multibyte-32k-pi]
> 6 failed, 19 passed in 9.26s
> ```

Stage-2 call, 2026-12-10: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1568 files, 7556 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/session-launch-length/plan.md` +8 -8
> - `tests/test_stage2_session.py` +1 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_enqueue_pr.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_model_registry_admission.py`, `tests/test_outcome_test.py`, `tests/test_question_frontier.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ........................................................................ [  4%]
> ........................................................................ [  9%]
> ........................................................................ [ 13%]
> ........................................................................ [ 18%]
> ........................................................................ [ 23%]
> ........................................................................ [ 27%]
> ........................................................................ [ 32%]
> ........................................................................ [ 37%]
> ........................................................................ [ 41%]
> ........................................................................ [ 46%]
> ........................................................................ [ 51%]
> ........................................................................ [ 55%]
> ........................................................................ [ 60%]
> .......................................................F.....F.......... [ 65%]
> ........................................................................ [ 69%]
> ........................................................................ [ 74%]
> ........................................................................ [ 79%]
> ........................................................................ [ 83%]
> ........................................................................ [ 88%]
> ........................................................................ [ 93%]
> ........................................................................ [ 97%]
> ...................................                                      [100%]
> =================================== FAILURES ===================================
> _____________ test_a_plain_codex_model_selects_the_codex_transport _____________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6770/popen-gw...ypatch.MonkeyPatch object at 0x107617b00>, bindings=[], real_confirm_binding=<function confirm_binding at 0x10777d120>)
>
>     def test_a_plain_codex_model_selects_the_codex_transport(world: World) -> None:
>         assert world.run() == 0
>         assert "endpoint openai-codex" in world.text()
> >       assert "--sandbox workspace-write" in world.command()
> E       assert '--sandbox workspace-write' in '/bin/sh -c \'[ "$(/bin/cat "$1" | /usr/bin/shasum -a 256 | /usr/bin/cut -c1-64)" = 5fee2fca1ad9d3b19657a242a8e2035efb...w3/test_a_plain_codex_model_selec0/repo/.claude/worktrees/demo/.stage2-sessions/codex-0f82e33857b8/terminal-session.sh'
> E        +  where '/bin/sh -c \'[ "$(/bin/cat "$1" | /usr/bin/shasum -a 256 | /usr/bin/cut -c1-64)" = 5fee2fca1ad9d3b19657a242a8e2035efb...w3/test_a_plain_codex_model_selec0/repo/.claude/worktrees/demo/.stage2-sessions/codex-0f82e33857b8/terminal-session.sh' = command()
> E        +    where command = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6770/popen-gw...ypatch.MonkeyPatch object at 0x107617b00>, bindings=[], real_confirm_binding=<function confirm_binding at 0x10777d120>).command
>
> <repo>/tests/test_stage2_session.py:448: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 25 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 27 files, 1 commits, 1 rules, 1 prompt texts
> session: Terminal accepted the launch of gpt-6.1-terra in /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6770/popen-gw3/test_a_plain_codex_model_selec0/repo/.claude/worktrees/demo (attempt 330bdc6d9f62); acceptance is not a statement about the CLI, the login or the model - what follows shows in the new window.
> ______________ test_a_declared_go_model_selects_the_pi_transport _______________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6770/popen-gw...age2-session-policy.mjs'), 'bare': 'mimo-v2.6-flash'}], real_confirm_binding=<function confirm_binding at 0x10777d120>)
>
>     def test_a_declared_go_model_selects_the_pi_transport(world: World) -> None:
>         world.declare_go()
>         world.script(pi=pi_steps())
>         assert world.run(model=GO_MODEL) == 0
>         assert "endpoint opencode-go" in world.text()
> >       assert f"--model {GO_MODEL}" in world.command()
> E       assert '--model opencode-go/mimo-v2.6-flash' in '/bin/sh -c \'[ "$(/bin/cat "$1" | /usr/bin/shasum -a 256 | /usr/bin/cut -c1-64)" = a69f297bde2fcc9fea8eebf1de35678a88...n-gw3/test_a_declared_go_model_selec0/repo/.claude/worktrees/demo/.stage2-sessions/pi-cd76e9f8f1be/terminal-session.sh'
> E        +  where '/bin/sh -c \'[ "$(/bin/cat "$1" | /usr/bin/shasum -a 256 | /usr/bin/cut -c1-64)" = a69f297bde2fcc9fea8eebf1de35678a88...n-gw3/test_a_declared_go_model_selec0/repo/.claude/worktrees/demo/.stage2-sessions/pi-cd76e9f8f1be/terminal-session.sh' = command()
> E        +    where command = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6770/popen-gw...age2-session-policy.mjs'), 'bare': 'mimo-v2.6-flash'}], real_confirm_binding=<function confirm_binding at 0x10777d120>).command
>
> <repo>/tests/test_stage2_session.py:468: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 25 files, 1 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 29 files, 1 commits, 1 rules, 1 prompt texts
> session: Terminal accepted the launch of opencode-go/mimo-v2.6-flash in /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6770/popen-gw3/test_a_declared_go_model_selec0/repo/.claude/worktrees/demo (attempt 3e9714aea025); acceptance is not a statement about the CLI, the login or the model - what follows shows in the new window.
> =========================== short test summary info ============================
> FAILED tests/test_stage2_session.py::test_a_plain_codex_model_selects_the_codex_transport
> FAILED tests/test_stage2_session.py::test_a_declared_go_model_selects_the_pi_transport
> 2 failed, 1545 passed in 316.75s (0:05:16)
> ```

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1584 files, 7568 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1584 files, 7569 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1584 files, 7570 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1597 files, 7645 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1597 files, 7645 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1597 files, 7648 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1597 files, 7648 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1597 files, 7662 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1597 files, 7667 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1597 files, 7667 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1597 files, 7669 commits, 12 rules.

Stage-2 call, 2026-12-11: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1597 files, 7669 commits, 12 rules.
