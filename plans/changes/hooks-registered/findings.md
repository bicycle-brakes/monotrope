---
title: "Findings — hooks-registered"
category: findings
status: draft
implementation_status: none
date: 2026-11-29
created: 2026-11-29
last_reviewed: 2026-11-29
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-5ane.24
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-29"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — hooks-registered

Stage-2 call, 2026-11-29: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6226 commits, 12 rules.

Stage-2 call, 2026-11-29: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6227 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-29

Spec fingerprint: sha256:6339cb36b8da28f3bb676d27ef9432c58155940150eabab85c76079cea6eec96

Spec review commit: fad9f1ff1dd86315bf8cac45467f9f7ed2e1cea5

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | Terms; acceptance criterion 1 | "Directly invoked hook script" has two readings. Reading A follows Terms ("a repository script directly invoked by a hook registration"): criterion 1 then says every registered script is registered. That is a tautology. The refuting input, an added unregistered script, is by definition not "directly invoked", so the criterion can never go red. Reading B: every script in a hook source location that no other script calls. That produces a real check, and it flags the planted script. One reading gives an empty check and the other a working one. | Opus | in spec — Terms: declared helper; criterion 1 every hook-location file registered or a declared helper (bounded standing grant) | — |
| S-2 | MAJOR | SPEC | base | Acceptance criterion 1, "the repository's hook source locations" | The locations are never listed, so the implementer has to invent them. Today's sources are `.agents/hooks/`, `tools/claude-code/hooks/` and `.beads/hooks/`. There is also `scripts/agent_policy_hooks.py`, which sits in `scripts/` beside many scripts that are not hooks, and `tools/claude-code/statusline.sh`, which the `statusLine` key calls. The spec does not say whether the list is fixed or discovered (for example, any `hooks/` directory). It does not say whether `scripts/` counts as a location (then every unregistered script there fails) or only that one file does. It does not say whether a hook directory added later is covered. Whether criterion 1's planted fault goes red depends on where it is planted. | Opus | in spec — Terms: fixed list of hook locations | — |
| S-3 | MAJOR | SPEC | base | Acceptance criterion 4; second Open decisions [DETAIL] | The spec does not say how the check decides a script is "solely a helper". It could be a declared list, so a new helper fails until it is listed. Or it could detect statically that another script calls it, so any unregistered script some hook script references is exempt. That second way also needs a rule for calls made through installed or computed paths: `"$HOME/.claude/hooks/session-scan.sh"` in parallel-sessions.sh:20, and `"$hook_dir/session-scan.sh"` in beads-start.sh:99. The decision also rests on "both its callers", but session-scan.sh has at least three script callers (beads-start.sh:99, parallel-sessions.sh:20, statusline.sh:205), plus the handover skill and two test files. | Opus | in spec — declared helper list, its name must occur in a registered target (bounded standing grant) | — |
| S-4 | [AMBIGUITY] | SPEC | base | Terms, "configured hook directory"; second Open decisions [DETAIL], "the repository's Git hook directory" | Reading A: the directory `git config core.hooksPath` gives at run time. That is host state, which the Non-goals exclude. The setting is not tracked, and on the maintainer's machine it is an absolute path to the main checkout. In CI it is unset, so the directory is `.git/hooks`. Then the `.beads/hooks/*` files are either all unregistered (red) or out of scope (the Git form checks nothing). Reading B: the tracked `.beads/hooks/` directory, where every file with a conventional name counts as registered whatever Git is configured to use. Neither reading says what a broken Git hook target is, for example a file without the executable bit. | Opus | in spec — reading B: tracked .beads/hooks, core.hooksPath not read (bounded standing grant) | — |
| S-5 | [AMBIGUITY] | SPEC | base | Acceptance criteria 2 and 3, "installed source mappings" | `tools/claude-code/settings.json` points at `~/.claude/hooks/<name>`, but `tools/claude-code/install.sh` copies only its `files` list. beads-start.sh is not in that list; session-scan.sh is. Reading A: map by name (`~/.claude/hooks/X` to `tools/claude-code/hooks/X`). A registered source left out of the installer list then passes, although it is never installed. Reading B: map through the installer's `files` list. That case then fails. But a registration of `~/.claude/hooks/typo.sh` with no listed source is either a broken target (red) or "not a repository target" and skipped (green). The spec does not say which, so under Reading B criterion 2's refuting input may not exist for this form. | Opus | in spec — reading B in criterion 2: installed form through the installer files list (bounded standing grant) | — |
| S-6 | [AMBIGUITY] | SPEC | base | Acceptance criteria 1 and 3, "has a corresponding registration" | `scripts/agent_policy_hooks.py` is registered twice: by `.claude/settings.json` (argument `claude-code`) and by `.agents/hooks.json` (argument `antigravity`). Reading A: at least one registration anywhere is enough. Removing the Claude Code PreToolUse entry then passes, which is exactly what criterion 3's refutation says must not happen. Reading B: one registration for each host the script serves. That needs an expected host set per script, and the spec gives none. | Opus | in spec — pinned registration inventory per host in criterion 3 (bounded standing grant) | — |
| S-7 | MAJOR | SPEC | base | Acceptance criterion 3, refutation "a removed registration … in any one of these forms" | As specified, this cannot go red for the Codex and Git forms. All four Codex events call `tools/bd codex-hook <Event>`. `tools/bd` is a general wrapper, not a hook script in a hook location, and it hands the call to the external `bd` program (`exec "$BD_BIN"`). Removing, say, the PreCompact entry leaves no repository script unregistered and no target broken. In the Git form the file name is the registration, so deleting a hook removes source and registration together, and nothing is left to flag. The refuting input passes by construction unless the check holds a list of expected registrations, and the spec says nothing about one. | Opus | in spec — criterion 3 compares with the pinned inventory, Codex and Git removals go red | — |
| S-8 | MAJOR | SPEC | base | Acceptance criteria 2 and 3; first Open decisions [DETAIL] | There is no rule for reading commands. The current forms are: `bash "$CLAUDE_PROJECT_DIR/…"`; `python3 "$CLAUDE_PROJECT_DIR/…"`; `~/.claude/hooks/x.sh arg`; `"$(git rev-parse --show-toplevel)"/tools/bd …`; `./hooks/session-start.sh`, relative to `.agents/`; and Antigravity's `cd .. && ${HARNESS_PYTHON:-…}`, whose shell expression picks `$HARNESS_PYTHON`, `.venv/bin/python` or `python3`. Three things are left open. (a) A registration that matches no recognised form either fails the check or is skipped; if skipped, a broken target in a new form passes criterion 2. (b) What counts as "the declared interpreter" in the Antigravity expression, and how it is judged "available" without host state such as the venv, the environment variable or PATH. (c) Whether a directly invoked target's shebang interpreter must be available. | Opus | in spec — criterion 2 lists the forms; an unknown form fails | — |
| S-9 | [AMBIGUITY] | SPEC | base | Acceptance criterion 5 | No template or skeleton path holds hooks today, and there is no `skeleton/` directory. `templates/` holds Markdown and YAML, and the kit manifest only names exports. Reading A: the check also walks named real repository paths (`templates/**` and a skeleton location). It finds nothing today but catches hooks added later. Reading B: the check takes a root directory, and criterion 5 is shown only on a planted temporary fixture. The real templates are then never scanned, and a template that later gains hooks goes unchecked. The criterion's condition ("added in a repository template or skeleton") fits A; its refutation ("in such a fixture") fits B. | Opus | in spec — criterion 5: fixture trees plus a templates/ walk (bounded standing grant) | — |
| S-10 | MINOR | SPEC | base | Acceptance criterion 6, "the named test as enforcer" | The valve names one function, `tests/test_hooks_registered.py::test_every_hook_script_here_is_registered`, whose name covers only the script-to-registration direction. The spec does not say whether that function also asserts criteria 2, 3 and 5, or whether the rule row names several functions. If the reverse direction lives in a function the row does not name, `test_rules_at_level_three_or_higher_name_an_existing_enforcer` does not protect it, and the row claims "bidirektional" for an enforcer that checks one direction. The refutation also leaves the level unchecked: a row at level 3 that names the test passes it, although the criterion asks for blocking level. | Opus | in spec — criterion 6: the named test runs the whole check, level 3 | — |

Stage-2 call, 2026-11-29: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6231 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-29

Spec fingerprint: sha256:597c917c3ba84edcdcb663d3d32b597038c71803ebf0ea148ec8c7f42aeced16

Spec review commit: 94506a5481aaf17f163360a0f4f4b435619d1cd2

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-11 | [AMBIGUITY] | SPEC | base | Acceptance criterion 6, "stands at level 3" | Criterion 6 sets row RB-H4 at "level 3", but its refutation only rejects "standing below level 3". Reading A: exactly level 3. The ladder in `docs/governance/regelwerk.md` §3 defines level 3 as "CI berichtend": the run reports the fault (DRIFT) and carries on. A failing pytest under `make verify` fails the run, though. The valve's target in `scripts/ramp_valves.py` (`_regel_ventil`) is `Level.BLOCK`. The earlier raises of RB-A1 and RB-M6 both went from 2 to 4. Under A the row would say the rule is only reported when the test actually blocks. Reading B: "level 3" is the floor that `test_rules_at_level_three_or_higher_name_an_existing_enforcer` needs, and the row goes to level 4, as `plan.md` step 3 says. The orchestrator writes a different number into the human-decided rule set depending on the reading, and the criterion passes either way. | Opus | in spec — reading B: criterion 6 level 4 (bounded standing grant) | — |
| S-12 | MAJOR | SPEC | base | Terms, "Registration file"; acceptance criteria 2 and 3 | Criterion 2 lists the command forms but not where the entries sit inside a registration file, so the implementer has to invent the walk. `.agents/hooks.json` has two shapes. One is the top-level block `coding-harness-start`, whose `SessionStart` entries carry `command` directly. The other is the `hooks` block, with nested `hooks` arrays. The spec does not say whether the check reads only these two named blocks, every top-level key, or every object anywhere that has a `command`. For `.claude/settings.json` it does not say whether keys other than `hooks` are read: the Terms name `statusLine` only for `tools/claude-code/settings.json`. It also says nothing about an entry that has no `command`. "Never skipped" covers only the entries the walk finds. If the walk reads named keys only, a new top-level block in `.agents/hooks.json`, or a `statusLine` in `.claude/settings.json`, with a missing target is never read. The registrations read then still equal the inventory, and both criterion 2 and criterion 3 pass. | Opus | in spec — Terms: registration entry is every object with a command key at any depth | — |
| S-13 | [AMBIGUITY] | SPEC | base | Terms, "Registration inventory"; acceptance criterion 3 | Criterion 3 compares registrations as triples, and a triple does not include the command's arguments. Reading A: the comparison is a set. A second registration with an existing triple then leaves the set unchanged and passes, although criterion 3 says any added registration fails. Examples: `~/.claude/hooks/recap.sh stop` added under `UserPromptSubmit` beside `recap.sh prompt`, or a copied `SessionStart` entry. Reading B: the comparison counts entries, as a list or multiset, and the same addition fails. Today no two registrations share a triple, so both readings pass on the real repository. They differ only on a planted duplicate. | Opus | in spec — reading B: inventory compared as a multiset (bounded standing grant) | — |
| S-14 | [AMBIGUITY] | SPEC | base | Acceptance criteria 5 and 6; RB-H4 "auch in Vorlage und Skelett" | The rule's text covers both template and skeleton ("Vorlage und Skelett"). Criterion 5 covers `templates/` only, the spec never mentions a skeleton, and criterion 6 removes `Ramp:hooks-registered-tests` from the row. Per regelwerk §2, a `Ramp:` entry is what marks part of a rule as not yet enforced. Reading A: no skeleton exists in this repository, so nothing is left unenforced and removing the ramp is right. Reading B: the skeleton is the kit export defined by `scripts/kit/manifest.yaml`. In that export, `scripts/agent_policy_hooks.py` travels as `mechanismus`, while `.claude/` and `.agents/`, which hold its registrations, stay behind as `bestand`. The export then carries a hook script with no registration beside it. This check never measures the export, so the row would need to keep a valve for that part. Under A criterion 6 is complete; under B the row claims enforcement the test does not provide. | Opus | in spec — reading A: no skeleton here, kit export not a hook location (bounded standing grant) | — |
| S-15 | MINOR | SPEC | base | Acceptance criterion 6; Definition of Done; Protected areas, "prescribed edit" | Criterion 6 and the Definition of Done prescribe the row and the valve. They do not prescribe the rest of the rule-set edit that regelwerk §4 demands: a raised `version:` (7.0.0 today; the earlier level raises were major bumps) and a change-history entry with four lines, one of them `lakeswitch-ai:`. RB-H4 applies in P L I, so that line has to say what LakeSwitch must follow up. Whoever makes the "prescribed edit" has to decide the version and the LakeSwitch consequence. No criterion goes red if they are left out: without a raised version, `test_sync_impact_entry_exists_for_the_current_version` still passes against the existing 7.0.0 entry. | Opus | in spec — criterion 6 prescribes version 8.0.0 and the four-line history entry | — |

Stage-2 call, 2026-11-29: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6233 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-29

Spec fingerprint: sha256:691ac0b377612435fb694f35cc54a86af8a704fc58c988cbbeb1a479dd428df7

Spec review commit: 517572caead3b1ea8d81855689a8bcfa006a8d50

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-16 | MAJOR | SPEC | base | Terms, "Registration inventory" and "Declared helper"; acceptance criteria 1, 2 and 5 | The registration inventory and the helper list are lists in the test, pinned to the real repository. Criterion 5 runs the planted-fault tests on temporary fixture trees and names the repository root as the check's only parameter. The spec does not say which inventory and which helper list the check compares a fixture with. If the pinned real ones apply, any fixture that does not reproduce all 19 registrations fails criterion 3, whatever was planted in it. Criterion 1 does not require the failure to name the unregistered file, and criterion 2 requires a name only for an unknown form. So a planted-fault test for criteria 1, 2 or 5 can assert only that the check fails. A check that has no hook-location test and no target test still fails such a fixture, and those refutations go red by construction. Avoiding this takes either fixtures that copy every real registration file and hook location, or a check that takes its inventory (and helper list) as a parameter beside the root. The spec names neither, so the implementer has to invent one. | Opus | in spec — criterion 5: inventory and helper list are parameters, failures are named (final draft after round 3) | — |
| S-17 | MINOR | SPEC | base | Acceptance criterion 2, the command forms | Each form is written without arguments, except the Codex form with its `<Event>`. Seven real commands carry trailing text, though: `claude-code`, `antigravity`, two `start`, two `prompt` and `stop`. The spec does not say what may follow the target and still match a form. If only the exact form matches, the real repository fails at those seven commands. If any trailing text matches, `bash "$CLAUDE_PROJECT_DIR/a.sh" && ~/.claude/hooks/gone.sh` matches the first form. Its second target is never resolved and it passes, although criterion 2 says no registration is skipped. If only plain argument words may follow, the same command is an unknown form and fails. The implementer has to invent the argument grammar, and that choice decides whether a chained second program is ever checked. | Opus | in spec — criterion 2: only plain argument words may follow the target (final draft after round 3) | — |
| S-18 | MINOR | SPEC | base | Terms, "Declared helper"; acceptance criteria 1 and 4 | A declared helper is defined as a hook-location file listed in the test. The spec does not say what happens when a listed helper is no longer there. Criterion 1 measures only the files that exist, and the helper condition asks only that some registered target names the file. If `tools/claude-code/hooks/session-scan.sh` is deleted, `beads-start.sh`, `parallel-sessions.sh` and `statusline.sh` still contain its name, so the check passes. Yet two registered hooks and the registered status line now call a missing file, and `parallel-sessions.sh` and `statusline.sh` run it directly. The implementer has to decide whether a listed helper that is missing, untracked or not mode 100755 fails the check or is ignored, and no refutation covers this case. | Opus | in spec — Terms: a missing or non-executable listed helper fails (final draft after round 3) | — |

Stage-2 call, 2026-11-29: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1328 files, 6237 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/ramp_valves.py` +5 -7
> - `tests/test_hooks_registered.py` +846 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_hooks_registered.py:267:17: SIM102 Use a single `if` statement instead of nested `if` statements
>     |
> 265 |               parent = path[-1] if path else None
> 266 |               for item in node:
> 267 | /                 if isinstance(item, dict) and (parent == "hooks" or parent in HOOK_EVENTS):
> 268 | |                     if "command" not in item and not isinstance(item.get("hooks"), list):
>     | |_________________________________________________________________________________________^ SIM102
> 269 |                           faults.append(f"{file}: hook entry without a command: {json.dumps(item, sort_keys=True)}")
> 270 |                   walk(item, file, path)
>     |
>     = help: Combine `if` statements using `and`
>
> Found 1 error.
> ```

Stage-2 call, 2026-11-29: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1329 files, 6245 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/hooks-registered/plan.md` +7 -7
> - `tests/test_hooks_registered.py` +60 -26
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>     root.mkdir()
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> self = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4252/popen-gw4/test_helper_needs_no_registrat0/good/repo')
> mode = 511, parents = False, exist_ok = False
>
>     def mkdir(self, mode=0o777, parents=False, exist_ok=False):
>         """
>         Create a new directory at this given path.
>         """
>         try:
> >           os.mkdir(self, mode)
> E           FileNotFoundError: [Errno 2] No such file or directory: '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4252/popen-gw4/test_helper_needs_no_registrat0/good/repo'
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1311: FileNotFoundError
> ___________________________ test_broken_target_fails ___________________________
> [gw2] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4252/popen-gw2/test_broken_target_fails0')
>
>     def test_broken_target_fails(tmp_path: Path) -> None:
>         """Missing, unreadable and non-runnable targets fail in every form."""
> >       _fixture(tmp_path, "good")
>
> tests/test_hooks_registered.py:662: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
> tests/test_hooks_registered.py:645: in _fixture
>     root = _make_repo(tmp_path / name, GOOD_FILES, GOOD_TEXTS)
> tests/test_hooks_registered.py:627: in _make_repo
>     root.mkdir()
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> self = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4252/popen-gw2/test_broken_target_fails0/good/repo')
> mode = 511, parents = False, exist_ok = False
>
>     def mkdir(self, mode=0o777, parents=False, exist_ok=False):
>         """
>         Create a new directory at this given path.
>         """
>         try:
> >           os.mkdir(self, mode)
> E           FileNotFoundError: [Errno 2] No such file or directory: '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4252/popen-gw2/test_broken_target_fails0/good/repo'
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1311: FileNotFoundError
> ____________________ test_template_and_skeleton_faults_fail ____________________
> [gw5] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4252/popen-gw5/test_template_and_skeleton_fau0')
>
>     def test_template_and_skeleton_faults_fail(tmp_path: Path) -> None:
>         """Templates ship no hooks: a planted one fails as an unchecked location."""
> >       _fixture(tmp_path, "good")
>
> tests/test_hooks_registered.py:762: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
> tests/test_hooks_registered.py:645: in _fixture
>     root = _make_repo(tmp_path / name, GOOD_FILES, GOOD_TEXTS)
> tests/test_hooks_registered.py:627: in _make_repo
>     root.mkdir()
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> self = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4252/popen-gw5/test_template_and_skeleton_fau0/good/repo')
> mode = 511, parents = False, exist_ok = False
>
>     def mkdir(self, mode=0o777, parents=False, exist_ok=False):
>         """
>         Create a new directory at this given path.
>         """
>         try:
> >           os.mkdir(self, mode)
> E           FileNotFoundError: [Errno 2] No such file or directory: '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4252/popen-gw5/test_template_and_skeleton_fau0/good/repo'
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/pathlib.py:1311: FileNotFoundError
> =========================== short test summary info ============================
> FAILED tests/test_hooks_registered.py::test_unregistered_hook_fails - FileNot...
> FAILED tests/test_hooks_registered.py::test_registration_forms_are_checked - ...
> FAILED tests/test_hooks_registered.py::test_helper_needs_no_registration - Fi...
> FAILED tests/test_hooks_registered.py::test_broken_target_fails - FileNotFoun...
> FAILED tests/test_hooks_registered.py::test_template_and_skeleton_faults_fail
> 5 failed, 1 passed, 2 skipped in 0.36s
>
> Standard error, last lines:
> Exception ignored in atexit callback: <function cleanup_numbered_dir at 0x105b69f80>
> Traceback (most recent call last):
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 372, in cleanup_numbered_dir
>     try_cleanup(path, consider_lock_dead_if_created_before)
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 341, in try_cleanup
>     maybe_delete_a_numbered_dir(path)
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 293, in maybe_delete_a_numbered_dir
>     rm_rf(garbage)
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 168, in rm_rf
>     shutil.rmtree(str(path), onexc=onerror)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 759, in rmtree
>     _rmtree_safe_fd(stack, onexc)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 674, in _rmtree_safe_fd
>     topfd = os.open(name, os.O_RDONLY | os.O_NONBLOCK, dir_fd=dirfd)
>             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/tests/stand_in_log_guard.py", line 134, in os_open
>     check(path, "os.open")
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/tests/stand_in_log_guard.py", line 119, in check
>     raise RawStandInLogAccess(message)
> stand_in_log_guard.RawStandInLogAccess: raw os.open of the declared stand-in counter calls.jsonl.counts.json at /Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py:168: use atomic_test_log.append_counted
> ```

Stage-2 call, 2026-11-29: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1329 files, 6250 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/hooks-registered/plan.md` +7 -7
> - `scripts/ramp_valves.py` +0 -2
> - `tests/test_hooks_registered.py` +58 -50
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_hooks_registered.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .F......                                                                 [100%]
> =================================== FAILURES ===================================
> _____________________ test_rule_is_raised_and_valve_closed _____________________
> [gw0] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/bin/python3
>
>     def test_rule_is_raised_and_valve_closed() -> None:
>         """RB-H4 is held by a machine: level 4, this test named, the valve closed."""
>         valve_faults = _valve_close_faults(VALVE_SCRIPT.read_text(encoding="utf-8"))
>         assert not valve_faults, "the valve close is incomplete:\n  " + "\n  ".join(valve_faults)
>         faults = _regelwerk_raise_faults(REGELWERK.read_text(encoding="utf-8"))
> >       assert not faults, "the rule raise is incomplete:\n  " + "\n  ".join(faults)
> E       AssertionError: the rule raise is incomplete:
> E           rule set version is '7.0.0', not 8.0.0
> E           RB-H4 does not stand at level 4
> E           no 8.0.0 entry in the change history
> E       assert not ["rule set version is '7.0.0', not 8.0.0", 'RB-H4 does not stand at level 4', 'no 8.0.0 entry in the change history']
>
> tests/test_hooks_registered.py:865: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_hooks_registered.py::test_rule_is_raised_and_valve_closed
> 1 failed, 7 passed in 0.76s
>
> Standard error, last lines:
> Exception ignored in atexit callback: <function cleanup_numbered_dir at 0x10a375f80>
> Traceback (most recent call last):
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 372, in cleanup_numbered_dir
>     try_cleanup(path, consider_lock_dead_if_created_before)
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 341, in try_cleanup
>     maybe_delete_a_numbered_dir(path)
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 293, in maybe_delete_a_numbered_dir
>     rm_rf(garbage)
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py", line 168, in rm_rf
>     shutil.rmtree(str(path), onexc=onerror)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 759, in rmtree
>     _rmtree_safe_fd(stack, onexc)
>   File "/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/shutil.py", line 674, in _rmtree_safe_fd
>     topfd = os.open(name, os.O_RDONLY | os.O_NONBLOCK, dir_fd=dirfd)
>             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/tests/stand_in_log_guard.py", line 134, in os_open
>     check(path, "os.open")
>   File "/Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/tests/stand_in_log_guard.py", line 119, in check
>     raise RawStandInLogAccess(message)
> stand_in_log_guard.RawStandInLogAccess: raw os.open of the declared stand-in counter calls.jsonl.counts.json at /Users/mikypiky/coding-harness/.claude/worktrees/hooks-registered/.venv/lib/python3.12/site-packages/_pytest/pathlib.py:168: use atomic_test_log.append_counted
> ```

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1329 files, 6255 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1329 files, 6279 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1329 files, 6279 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1329 files, 6279 commits, 12 rules.

## Hand steps for the orchestrator — 2026-11-30

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L2-2 — `docs/governance/regelwerk.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L2-2 in the loop record `/Users/mikypiky/.local/state/coding-harness/stage2/hooks-registered@4d293ec0/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-11-30: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1329 files, 6292 commits, 12 rules.

Runner restoration, 2026-11-30: repair · attempt 1 · route codex — lifecycle fields: plans/changes/hooks-registered/plan.md, plans/changes/hooks-registered/spec.md — unchanged

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1329 files, 6300 commits, 12 rules.

Stage-2 call, 2026-11-30: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1329 files, 6302 commits, 12 rules.

Runner restoration, 2026-11-30: repair · attempt 1 · route codex — lifecycle fields: plans/changes/hooks-registered/plan.md, plans/changes/hooks-registered/spec.md — unchanged

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1329 files, 6303 commits, 12 rules.
