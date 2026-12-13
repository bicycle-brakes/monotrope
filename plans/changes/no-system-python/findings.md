---
title: "Findings — no-system-python"
category: findings
status: draft
implementation_status: none
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-12
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-nysb
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-12"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — no-system-python

Stage-2 call, 2026-12-12: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1601 files, 7752 commits, 12 rules.

Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1604 files, 7758 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1604 files, 7759 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1604 files, 7760 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1604 files, 7759 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1604 files, 7759 commits, 12 rules.
Stage-2 call, 2026-12-12: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1604 files, 7759 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-12

Flash round record: {"fingerprint": "sha256:348047222a023a43af813bf72ce413bba46e403526f1e5128d52f41520d382f8", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": false, "pass": 2, "reason": "the answer holds a table line that is no six-cell finding row: | S-4 | [AMBIGUITY] | SPEC | base | spec.md AC2 (missing interpreter \"fails the", "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F1-6", "F1-7", "F1-8", "F3-1", "F3-2", "F3-3", "F3-4", "F3-5", "F3-6", "F3-7", "F4-1", "F4-2", "F4-3", "F4-4", "F5-1", "F5-2", "F5-3", "F5-4", "F5-5"]}

- pass 1 (ambiguity): 8 rows
- pass 2 (testability): failed — the answer holds a table line that is no six-cell finding row: | S-4 | [AMBIGUITY] | SPEC | base | spec.md AC2 (missing interpreter "fails the
- pass 3 (contradiction): 7 rows
- pass 4 (gap): 4 rows
- pass 5 (role-free): 5 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md, AC5 and AC9; Non-goals first bullet; Open decisions [DETAIL]; AGENTS.md:29; docs/WORKFLOW.md 1397, 1695, 1742, 1747, 1858, 1870, 1946, 2002, 2295; prompts/01-explore.md:4, 02-spec.md:4, 02a-spec-review.md:5, 02b-design.md:4, 03-plan.md:4, 04-implement.md:4, 04b-review-loop.md:4, 06-review.md:64 | The in-scope instruction files still prescribe `python3 scripts/stage2.py <verb>` in about twenty places, and the spec never says whether those are "Python workflow commands" under AC5. Reading A: they are in scope, so all of them become `.venv/bin/python scripts/stage2.py …` across held paths — while the Non-goals defer "its own usage and hint text" and the bead's scope note calls the runner's texts a follow-up after the runner split. Reading B: only the script's own text is deferred, so the docs change anyway. Reading C: every stage2 command line is exempt, and then AC9's check needs a whitelist the spec does not define — the Open decisions [DETAIL] names the researched instruction files and the generated hook without any exemption, which points back to A. The three readings differ on one input: a stale `python3 scripts/stage2.py draft <change>` line in docs/WORKFLOW.md — A edits it and the check passes, C must keep a file list the spec does not supply. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md, AC1, AC2, AC4 ("that checkout's interpreter", "prepared checkout"), AC5 (".venv/bin/python"); research.md "What is unclear" (whether `.venv/bin/python` exists after `make venv`, whether night worktrees have one) | The spec fixes the spelling `.venv/bin/python` only in AC5 and AC8; AC1/AC2/AC4 say "that checkout's interpreter". Reading A: exactly `$root/.venv/bin/python`, and its absence fails the commit. Then a checkout whose environment carries only `python3` (the name `make venv` certainly creates — the Makefile installs with `.venv/bin/python3`) blocks every commit, and so does a linked worktree without its own `.venv` — the very place the night incident happened, and the question research could not measure. Reading B: prefer `.venv/bin/python`, accept an equivalent checkout interpreter that is not the PATH system one. The two readings differ on one input: a linked worktree whose `.venv` has `python3` but no `python` entry — A blocks every commit with a `make venv` hint, B stamps as before. "Prepared checkout" in AC4 is likewise undefined: has a `.venv`, or a `.venv` whose interpreter can import the gate's modules. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F1-3 | MAJOR | SPEC | base | spec.md, AC2, AC3; archive/2026-12-07-commit-hook-stamp/spec.md AC7 ("currency measurement cannot run … exits zero and reports the reason"); scripts/hooks/stamp_staged.py's guarded import of check_frontmatter_current.py | AC2 covers "missing or not executable" only, so an environment that exists but cannot do the work is undecided. The reported symptom — `stamp_staged` printing "not measured — the currency gate is not importable" and letting the commit through — survives untouched when `.venv` is present but cannot import `check_frontmatter_current` (or lacks PyYAML), and AC3 cannot catch it because the stamp script exits zero in that case under commit-hook-stamp AC7. Whoever builds this must invent either a usability probe (interpreter version, import of the gate module) or a way to treat "not measured" as a failure — and the second choice contradicts the preserved exit-zero contract. Input that separates them: `.venv` built from an older lock, gate module not importable — one reading blocks the commit, the other keeps stamping "not measured". (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F1-4 | MAJOR | SPEC | base | spec.md, AC5 ("non-bootstrap Make targets"); Makefile lines 21–26; tests/test_ci.py:509–534; decisions/gates.yaml lines 82 and 122 | Two recipes in the Makefile are pinned verbatim against `decisions/gates.yaml` by `test_the_makefile_runs_what_the_one_list_runs` (`python3 -m pytest tests/ -q -n auto`, `python3 scripts/plans_registry.py --check`). AC5 requires those same non-bootstrap targets to invoke `.venv/bin/python`, so the implementer must decide something the spec is silent about: change `decisions/gates.yaml` too — a file neither research nor the plan names, whose commands also feed `scripts/ci_gates.py --generate-ci` and the CI workflow, where a `.venv` may not exist before the gates run — or leave those two recipes as `python3` and fail AC5. Input: `make test` after the change — either the pinned test stays red or the CI gate list moves. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F1-5 | [AMBIGUITY] | SPEC | base | spec.md, AC9 ("reintroduces bare `python3`"); Open decisions [DETAIL]; docs/WORKFLOW.md:1213, 3070; Makefile lines 15–35; .beads/hooks/pre-commit versus scripts/hooks/install_stamp_hook.py BLOCK_LINES | "Bare `python3`" has at least three readings, and the check's subject is equally open. Reading A: any `python3` token in the named files, which flags `.venv/bin/python3 -m pytest` (docs/WORKFLOW.md:1213) and the verify-selection sentence the plan says must be preserved (docs/WORKFLOW.md:3070, "the `python3` on `PATH` that imports PyYAML"), forcing rewording of a description this change is told not to alter. Reading B: only a command that starts with `python3`, so `.venv/bin/python3` and prose pass and only line-leading invocations fail. Reading C: `.venv/bin/python3` counts as a violation and every such line in the in-scope files must be respelled `.venv/bin/python`, which also ties AC8 to the scan because `Bash(.venv/bin/python *)` does not match `python3`. Separately, it is undecided whether the check reads the tracked `.beads/hooks/pre-commit`, the installer's `BLOCK_LINES` source, or a freshly installed hook — a hand-fixed tracked hook with a stale installer passes A and fails B. Input: a line reading `.venv/bin/python3 scripts/plans_registry.py --check` — A and C go red, B stays green. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F1-6 | MAJOR | SPEC | base | spec.md, AC1, AC2, AC7; tests/test_commit_hook_stamp.py `_repo`, `_install_hook`, test_tracked_hook_calls_the_stamp (lines 132–167, 846–864); archive/2026-12-07-commit-hook-stamp/spec.md AC11; archive/2026-11-26-venv-guard/spec.md AC4 | Nothing says where the interpreter comes from in a checkout that legitimately has none. The suite's throwaway repositories copy `stamp_staged.py`, the gate and the guard but never build a `.venv`, and `_install_hook` then installs the new block into them, so AC1/AC2 make every one of those commit tests fail unless the fixture fabricates an interpreter or the hook grows an override — neither is specified, and AC2 forbids the silent-skip escape the old block had. The kit case is the same hole: commit-hook-stamp AC11 ships the stamp scripts and leaves hook wiring to the instance, and a kit instance has no `.venv`; venv-guard's spec gave kit instances an explicit fallback criterion, this one gives them a blocked commit. Input: `pytest tests/test_commit_hook_stamp.py` on the unmodified fixture with the new hook — red under the plain reading, green only if an override the spec never mentions exists. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F1-7 | MINOR | SPEC | base | spec.md, AC8; tools/claude-code/night-settings.json line 5 (`Bash(.venv/bin/python *)`); plan.md step 3 ("change it only if necessary") | The criterion is already satisfied at HEAD: the fragment's existing rule matches `.venv/bin/python <anything>`, so a test written for AC8 passes before any implementation and cannot go red for the work this change does. Its only refuting input is a documented command spelled `.venv/bin/python3`, which is S-5's spelling question rather than an independent property, and the refutation "the profile does not match the documented invocation" does not say whether "match" means Claude Code's own prefix semantics or a static string comparison of the rule text — the two disagree on `.venv/bin/python -m pytest tests/` exactly as they disagree today. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F1-8 | MINOR | SPEC | base | spec.md, AC6 ("fails visibly rather than falling back to system Python"); AC2 and AC5; Makefile lines 21–35 | AC6 does not say what "fails visibly" requires, and the same words cover two different builds. Reading A: nothing new is needed — an absolute `.venv/bin/python` path that does not exist already produces the shell's "No such file or directory" and a nonzero exit, so both markdown instructions and Make targets satisfy AC6 by spelling alone. Reading B: like AC2, the failure must also say how to prepare the environment, so every non-bootstrap target and every documented command needs a guard and a `make venv` hint, which is a different and much larger edit than AC5 asks for. Input: `make index` in a checkout without `.venv` — A accepts the bare shell error, B requires a hint line and a specific exit code. (pass: ambiguity) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F3-1 | [AMBIGUITY] | SPEC | phase-2a | spec.md AC 5 and AC 8 | Two readings of the pinned name: (a) AC 5's "selects `.venv/bin/python`" is literal, so the pre-existing `.venv/bin/python3` invocations in `docs/WORKFLOW.md` (targeted check, toolchain table) must also be rewritten; (b) the Refuted-by clause speaks only of "bare `python3`", so `.venv/bin/python3` stays. The two produce different diffs and different results for AC 9's scan. The spec never says which form wins when both names exist, although `research.md` records that the `.venv/bin/python` name after `make venv` was never verified. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F3-2 | MAJOR | SPEC | phase-2a | spec.md AC 2 vs `plans/changes/archive/2026-12-07-commit-hook-stamp/spec.md` AC 7 and `docs/WORKFLOW.md` "What passes with a warning" | Contradiction with an accepted neighbour: that spec and the documented hook behaviour require a missing `python3` or PyYAML, a `python3` too old to load the currency gate, and a missing stamping script to leave the commit unstamped, print a diagnostic and exit zero. AC 2 requires the hook to fail the commit when the interpreter is missing or not executable. The spec records no supersession of that criterion or of the documented paragraph, and its Definition of Done moves `docs/WORKFLOW.md` only for the instruction text, so the two authorities cannot both hold. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F3-3 | [AMBIGUITY] | SPEC | phase-2a | spec.md AC 2 and AC 6 vs the verify non-goal | Two readings of whether verify is in scope: (a) `make verify` is a non-bootstrap Make target and an in-scope command, so without `.venv` it must fail visibly; (b) the non-goal "changing the verify runner's interpreter-selection contract" keeps the documented fallback to a PATH `python3` that imports PyYAML, exiting 2 only when none does. Reading (a) changes the `verify` recipe and the toolchain table; reading (b) leaves a documented command that runs on system Python, which AC 6's words would call a fallback. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F3-4 | [AMBIGUITY] | SPEC | phase-2a | spec.md AC 1, AC 2, AC 5 | The interpreter path is relative and its base is unstated, which matters where the hook also runs: in a linked worktree `.venv` may be absent while the main checkout has one. Reading (a) each worktree needs its own `.venv`, so AC 2 refuses every commit in a lane worktree without one; reading (b) the hook resolves the common checkout root and uses the main checkout's environment. The same silence covers AC 5's `.venv/bin/python` when the caller's directory is not the checkout root — the failure mode the archived `2026-11-06-verify-absolute-python` change measured for a relative `PYTHON=.venv/bin/python3`. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F3-5 | [AMBIGUITY] | SPEC | phase-2a | spec.md AC 2 vs `plans/changes/archive/2026-11-26-venv-guard/spec.md` AC 4 | Silent on non-framework copies. The guard's spec preserves a kit instance's behaviour when it has no `.venv`; AC 2 instead refuses the commit whenever the interpreter is absent, in a kit copy or any checkout without an environment. Reading (a) the fail-closed rule applies everywhere, so every commit in a kit instance is refused; reading (b) it applies only to a framework checkout identified as the guard identifies one. No reading is written down, so the answer will be invented during the build. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F3-6 | MAJOR | SPEC | phase-2a | spec.md AC 6 | Most of its scope cannot go red. The in-scope commands outside the Make targets exist only as prose in `AGENTS.md`, the prompts, the skill and `workflow-start.md`; no input makes one "succeed via PATH Python" or "report success without doing the work", so the only available check is a text assertion, which is AC 5's check again. A refuting run exists only for the Make targets (remove `.venv`, observe a nonzero exit), so the stated refutation covers a fraction of the criterion while the rest states intent. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F3-7 | [AMBIGUITY] | SPEC | phase-2a | spec.md AC 8 vs `plans/changes/night-allow-list/spec.md` AC 1 and non-goals | Silent on whether the profile may be edited. The existing rule `Bash(.venv/bin/python *)` matches only the no-3 form, so if any in-scope command keeps `.venv/bin/python3` the profile needs a new rule — which the neighbour change's recorded-list criterion and its "no additional permissions" non-goal forbid. Reading (a) AC 8 is satisfied by the existing rule and the profile is untouched; reading (b) it authorises one added rule, contradicting that active change. (pass: contradiction) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F4-1 | MAJOR | SPEC | spec-review 2026-12-12 | AC 1–3 (`scripts/hooks/stamp_staged.py:398–400, 414–416`) | The reported symptom survives with every criterion green: when the selected interpreter runs but `check_frontmatter_current` is not importable — a 3.9 `.venv/bin/python`, or a venv built without PyYAML — `stamp_staged.py` returns 0 with "not measured … continuing without stamping". AC1 is satisfied (the checkout interpreter is invoked), AC3 is satisfied (no nonzero result), and the commit lands unstamped. No criterion or decision says whether "the currency gate is not importable under the checkout interpreter" must fail the commit or report preparation, so the 2026-12-10 incident can recur in the fixed tree. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F4-2 | [AMBIGUITY] | SPEC | spec-review 2026-12-12 | AC 2 and 7 (`install_stamp_hook.py:38–44`, `tests/test_commit_hook_stamp.py:486–489`) | The hook has four skip paths, all exiting 0: no `python3`, no repository root, no `stamp_staged.py`, and "not measured". Reading A: AC2 changes only the missing/unusable-interpreter path to a commit failure, so the other three keep "skipped … continuing" and their tests stand. Reading B: AC2 removes the skip failure mode generally, so those notices and `test_commit_hook_stamp.py`'s skip assertions change too. The spec cannot settle it alone: `plans/changes/archive/2026-12-07-commit-hook-stamp/spec.md` AC7 (accepted, implemented) requires exit zero with a reason for "missing Python 3", and nothing here says that criterion is superseded. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F4-3 | [AMBIGUITY] | SPEC | spec-review 2026-12-12 | AC 1, 2, 4 ("that checkout's interpreter") | Commits made in a linked worktree — every night run commits inside `.claude/worktrees/<name>/` — have `.venv/` gitignored, so a fresh worktree has none. Reading A: "the checkout" is the worktree root; the hook then finds no `.venv/bin/python` and AC2 fails every commit of a night run, including the commit that would repair the environment. Reading B: the shared main working tree's environment counts, and those commits proceed. Research records this as unmeasured ("whether `.venv` exists in the night worktrees"), and the spec does not say which reading holds. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F4-4 | [AMBIGUITY] | SPEC | spec-review 2026-12-12 | AC 5, 8, 9 (`tools/claude-code/night-settings.json:5–6`) | The night profile carries `Bash(python3 scripts/*)` beside `Bash(.venv/bin/python *)`. Reading A: a permission entry is not a command prescription, so it stays and a night session may still run system `python3 scripts/...` under an allowed rule, with AC9's check green. Reading B: it is in-scope `python3` text in a researched file and must be changed or removed, which collides with `plans/changes/night-allow-list/spec.md` AC1 ("its allow rules equal the list recorded"). The two readings produce different file lists and different verification behaviour, and AC8 only asks that the documented invocation match a rule, not which rule set the profile carries afterward. (pass: gap) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F5-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("that checkout's interpreter"), AC2, AC4, AC5, AC8 (".venv/bin/python") | Reading A: the checkout interpreter is exactly `.venv/bin/python`, the name all five criteria use, so a `.venv` without that name counts as "missing" and AC2 refuses the commit. Reading B: either name in `.venv/bin` counts, because the environment is built and used under the other spelling — `Makefile:52` installs with `.venv/bin/python3`, `scripts/verify_all.sh:49-50` selects `.venv/bin/python3`, `scripts/venv_guard.py:13` re-executes into `.venv/bin/python3` — and `research.md` records that whether `make venv` creates a `python` name was never verified. The readings differ on a venv built by another tool or repaired by hand that holds only `python3`: under A every commit in that checkout is refused and every rewritten command and Make target fails while a usable interpreter sits beside them, which also makes AC2's "how to prepare the environment" name a preparation the checkout already has; under B it works. The night rule compounds it: `tools/claude-code/night-settings.json` allows `Bash(.venv/bin/python *)` and not the `python3` spelling. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F5-2 | [AMBIGUITY] | SPEC | base | spec.md, AC2, AC3, AC7; scripts/hooks/stamp_staged.py:396-416; docs/WORKFLOW.md:2727-2731 | Reading A: only an absent or non-executable interpreter refuses the commit, and an interpreter that exists but cannot measure keeps today's pass — `stamp_staged.py` returns 0 with "not measured ... continuing without stamping" when the currency gate is not importable (missing PyYAML) or the staged held set is empty, and `docs/WORKFLOW.md` with the archived `commit-hook-stamp` AC7 require a missing PyYAML or a pre-3.11 interpreter to let the commit through. Reading B: "When the stamp script fails" (AC3) covers every non-success state, so a `.venv/bin/python` that is 3.9 or lacks PyYAML refuses the commit. Both satisfy AC1 and AC2 as written, and they differ on the state the bead reports — stamping "not measured" on every commit — so under A the reported failure survives: a checkout whose `.venv` was built but whose requirements were not installed still commits unstamped and no criterion goes red for it (the plan's tests name only invoked, missing, non-executable and nonzero). The spec also does not say that it changes the earlier accepted hook contract, which reading B must. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F5-3 | [AMBIGUITY] | SPEC | base | spec.md, AC5 ("non-bootstrap Make targets"), AC9, Definition of Done ("make verify green"); Makefile:21-33,40; decisions/gates.yaml:82,122; tests/test_ci.py:509-543 | Reading A: every Make recipe that names a repository script or module is rewritten, so `make test` and `make staleness` read `.venv/bin/python -m pytest ...` and `.venv/bin/python scripts/plans_registry.py --check`, which breaks `test_the_makefile_runs_what_the_one_list_runs`: it requires those two strings verbatim in the Makefile and in `decisions/gates.yaml`, and `ci.yml` is generated from that file, so `make verify` stays red until the gate list's commands change too — a decision-record edit no criterion, non-goal or DoD line names. Reading B: those two targets keep the bare spelling because the gate list runs under the interpreter `verify_all.sh` resolves (`$PYTHON`, else `.venv/bin/python3`), so a gate-copied recipe is not "system Python"; AC5 then covers only `change`, `index`, `report`, `findings-per-model`, `leakcheck`, `gates`, `close-merged` and `archive`. Nothing separates the two, and "non-bootstrap" is undefined: `venv`, the `PYTHON ?=` line (Makefile:40, which holds two bare `python3` names an AC9 scan would flag), `lock`, and the two gate-copied recipes can each be read as bootstrap. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F5-4 | [AMBIGUITY] | SPEC | base | spec.md, AC5, AC9, Open decisions; Non-goals first bullet; docs/WORKFLOW.md:1397,1482,2727-2731,2819,3070; README.md:165,211,234-235 | Reading A: "the researched instruction files" is a textual boundary — every `python3` in them is rewritten or named as an exception. Reading B: only lines that start a repository Python are in scope, and prose, descriptions and non-repository launchers stay. The files hold at least four states the spec does not separate: the verify selection description must keep bare `python3` ("the first of the checkout's `.venv/bin/python3` and the `python3` on `PATH` that imports PyYAML", line 3070) and a non-goal asks that contract be preserved; the hook paragraph (2727-2731) calls "a missing `python3` or PyYAML" a pass with a warning, which AC2 reverses; `python3 ~/.claude/night.py` (2819) starts a launcher that ships in `tools/claude-code/` and is therefore arguably a repository script; and some twenty `python3 scripts/stage2.py <verb>` lines are the runner text the non-goal defers, but it defers "its own usage and hint text", not the documentation's copies. AC9's refutation therefore decides itself on carve-outs the spec never makes: under A the check fails on lines that must stay, under B a later genuine regression in the deferred text passes as well. The same boundary is live outside the list: `README.md:211` tells the reader that activation is what makes `make test` and `make change` use `.venv`, which AC5 makes untrue, and lines 165 and 234-235 prescribe bare `python3`, but `README.md` is in no researched list, so neither AC5 nor AC9 reaches it. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |
| F5-5 | [AMBIGUITY] | SPEC | base | spec.md, AC6; AC4 ("a prepared checkout"); plan.md step 3 (thirteen held-path files); AGENTS.md:156 | Reading A: `.venv/bin/python <script>` in the text is enough — the shell's own "No such file or directory" is the visible failure — so AC6 adds nothing to the AC5 rewording and no test can tell a file that gives guidance from one that gives none. Reading B: AC6 requires each command to carry an explicit existence check and a preparation message, like the `make venv` hint AC2 requires of the hook, so every held-path instruction gains a guarded form. AC6's stated refutation ("the command succeeds via PATH Python") cannot separate them, since a documented command whose text names `.venv/bin/python` never reaches PATH, and it goes red only for a fallback construct no step proposes. The readings also decide what an unprepared checkout is owed: AC4 alone says "prepared", while AC6 presumes the unprepared state of a worktree whose `post-checkout --lane-setup` was skipped (`HARNESS_NO_LANE_SETUP=1`, `AGENTS.md:156`) — under A every documented step there fails with a bare shell error and no hint, under B it names `make venv`. (pass: role-free) | deepseek-v4.1-flash | taken — settled in decisions.md, section "Flash spec round — settled by the orchestrator"; the redraft worked the settlement into the spec | — |

Stage-2 call, 2026-12-12: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1604 files, 7762 commits, 12 rules.

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1604 files, 7768 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:57d1f25f8ee9bcb2a16eb8862488605389a9c3e8f754c2c2c83013de192dbc65

Spec review commit: 6c00cd5bd274d3569d8dd23946f3d45ef173a9a9

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | phase-2a | spec.md, Scope (pinned-line exception), AC5, AC6; tests/test_pr_sync.py:414; tests/test_run_report.py:691 | The spec lists `index` and `report` as Make targets that move, and also says a line pinned word for word by a test "remains unchanged". Both recipes are pinned that way: `@python3 scripts/plans_registry.py --index` and `@export CHANGE; python3 scripts/run_report.py`. Reading A: the exception covers Make recipes, since AC5 applies "the stated exceptions" to them. Then both targets keep `python3`, and AC6 goes red for them because they run PATH Python without a `.venv`. Reading B: the exception covers only the instruction files. Then both recipes move and two tests must be edited that neither the spec nor plan.md names. Under A, AC5 and AC6 cannot both hold. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |
| S-2 | [AMBIGUITY] | SPEC | phase-2a | spec.md, Scope (pinned-line exception), AC5, AC9, Definition of Done; tests/test_stage2.py:10232, 26126-26128, 26213, 26667, 27020, 27074, 31080 | "A line pinned word for word by a test" has two readings. The tests pin the command as a substring, not the whole line. Reading A: a pinned substring counts. Then the `stage2.py` commands for `draft`, `spec-review`, `repair`, `triage` and the inventory keep system Python in AGENTS.md:29, docs/WORKFLOW.md, prompts 02, 02b, 03, 04, 04b and the handover skill, so the main entry points stay unfixed while AC5 is green. Reading B: only a whole pinned line counts. Then all of these move, the tests go red, and their needles must change ("tests … move with the code"). The spec neither lists the excepted lines nor says who decides, so the implementer sets the exception list that AC9 is measured against. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |
| S-3 | [AMBIGUITY] | SPEC | phase-2a | spec.md, Scope ("identified as in `scripts/venv_guard.py`"), AC2, AC11; scripts/venv_guard.py:87-88; scripts/kit/manifest.yaml:492; tools/cloud-env/README.md:21 | The guard calls a checkout "framework" when it holds `pyproject.toml` and `requirements-ci.txt`. This repository's own documents describe the kit instance `lakeswitch-ai` as having both: it declares its own project file, and its environment is built from `requirements-ci.txt`. Reading A: the two-file test decides, so a commit there without `.venv` is refused under AC2 and told to run `make venv`, although the Makefile does not travel with the kit. Reading B: AC11's refutation decides ("a kit instance without a virtual environment is newly refused"), so that commit must pass. The same input is required to block and forbidden to block. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | phase-2a | spec.md, AC9 ("The check reads both the installer block and tracked hook"), AC11; scripts/hooks/install_stamp_hook.py:38-40 | AC11 keeps the existing behaviour for non-framework checkouts, so the block must still contain `python3 "$_stamp_root/scripts/hooks/stamp_staged.py"`. AC9 has the check read that same block for commands beginning with `python3`, and no stated exception covers this line. Reading A: the check must tell the framework branch from the kit branch in shell text. Reading B: the kit line is excepted by wording. Then the same line placed in the framework branch, which is exactly the regression this change prevents, passes. Without either, the check is red on the correct hook. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | phase-2a | spec.md, AC9 ("command beginning with the token `python3` in a code span, code block, or Make recipe"); Makefile:65, 76, 84, 110-111, 139-140; prompts/02-spec.md:9, 11; prompts/06-review.md:5; docs/WORKFLOW.md:2031 | Reading A: the recipe line or span must begin with `python3`. Then `change`, `report`, `findings-per-model`, `close-merged` and `archive` are never checked, because their call follows `;`, `then` or a `case` label. That is five of the eight in-scope targets. Reading B: any shell command position counts, which needs command splitting. Input that separates them: `@export CHANGE; python3 scripts/run_report.py` passes A and fails B. The spec is also silent on code spans that wrap after `python3`; a line-based check sees no script name in the four listed places and passes them. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |
| S-6 | MAJOR | SPEC | phase-2a | spec.md, AC6, Definition of Done; .github/workflows/ci.yml:37-39, 82; tests/test_findings_per_model.py:431-453 | The spec does not say how the criteria apply in CI, which is a framework checkout without a `.venv`: the workflow installs into the runner's own Python. `test_make_entry_point_and_revision` runs `make -C <repo root> findings-per-model` there and needs the report printed. Under AC6 that target must fail without `.venv`, so the test goes red in CI while `make verify` on a prepared machine stays green. Someone must decide whether CI builds a `.venv` (the workflow is generated from `decisions/gates.yaml`), the test gets a fixture checkout, or the test skips. The Definition of Done names only `make verify`, so it would not show the failure. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |
| S-7 | MAJOR | SPEC | phase-2a | spec.md, AC5, AC6, Definition of Done ("tests listed in `plan.md`"); tests/test_archive_closed_changes.py:245-285; tests/test_workflow_entry.py:218-250; tests/test_pr_sync.py:424-432; tests/test_close_merged_beads.py:199, 251-260 | Existing Make-target tests get their interpreter, or a recording fake, through `python3` on PATH. The new recipes ignore PATH, and the spec does not say what replaces that seam; decisions.md settles it for the hook only. One case is unsafe as read: the archive test runs `make -f <repo>/Makefile archive ARGS=--write` and relies on the fake `python3` to keep the real script from running. With `.venv/bin/python` in the recipe, the real archiver would start with `--write` in the developer's checkout. plan.md lists none of these four files. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |
| S-8 | MAJOR | SPEC | phase-2a | spec.md, opening sentence, Scope, AC11, Protected areas; scripts/kit/manifest.yaml:56, 62, 85-87 | `prompts/` and `docs/WORKFLOW.md` travel with the kit, and the guard deliberately leaves an instance without a `.venv` working as before. AC5 rewrites every command in those files to `.venv/bin/python`, so in such an instance each documented command fails with "No such file". AC11 protects only the hook. The spec does not say whether an instance must now have a `.venv`, whether the travelling text needs another form, or whether this break is accepted. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |
| S-9 | [AMBIGUITY] | SPEC | phase-2a | spec.md, opening sentence ("The checkout's hooks"), Scope, Non-goals; .claude/settings.json:7; tools/claude-code/hooks/beads-start.sh:162-163; tools/bd:93-95 | Reading A: "hooks" means only the stamp hook, because only it has criteria. Reading B: it means the checkout's hooks generally, as in the maintainer's recorded goal ("hooks and skills call `.venv/bin/python`"). Three more callers start repository scripts with PATH `python3`: the PreToolUse policy hook, the session-start hook that runs `close_merged_beads.py --write`, and the `tools/bd` call that installs the stamp block. They appear in neither the scope nor the non-goals. Under A they keep the system interpreter and no criterion reports it; under B the file list and tests grow. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |
| S-10 | MINOR | SPEC | phase-2a | spec.md, AC8; docs/WORKFLOW.md:1213 | AC8 cannot go red from the final tree. Its own refuting input is a newly written `.venv/bin/python3 scripts/x.py`, but the scope keeps existing `.venv/bin/python3` commands and AC9 says that spelling does not count. A test that reads the files cannot tell a new one from an old one; only a comparison with a base revision can, and the spec names none. Every other refuting input is already AC5's. | Opus | in spec | — |
| S-11 | MINOR | SPEC | phase-2a | spec.md, AC13; scripts/hooks/stamp_staged.py:21-27 | AC13 covers "when the hook behavior is documented", but its refutation names only "the workflow". The module docstring of `stamp_staged.py` also documents the behaviour: it lists a missing `python3` among the cases where the commit may proceed. That becomes false for framework checkouts. The spec does not say whether this text is in scope, and plan.md orders the file left unchanged. | Opus | in spec | — |
| S-12 | MINOR | SPEC | phase-2a | spec.md, Scope (README.md); README.md:211; decisions.md FS-4 | decisions.md puts the README's activation sentence in scope and plan.md updates it "as specified", but the spec says nothing about it. The line says activation makes `make test` and `make change` use `.venv`. After the change that holds for `make test` only, since `test` keeps bare `python3`. No criterion goes red if the line stays wrong, and the implementer must invent the new statement. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |
| S-13 | MINOR | SPEC | phase-2a | spec.md, Scope (handover skill), AC5; tools/claude-code/skills/handover/SKILL.md:135-136 | The skill prescribes `python3 -m pytest tests/test_feedback_channel.py -q` for two repositories, coding-harness and portfolio. The scope rule moves it to `.venv/bin/python`, resolved from the root of the repository where it runs. The spec does not say whether portfolio has that environment or whether the line must be split by repository. If portfolio has none, the handover check there stops working. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |
| S-14 | MINOR | SPEC | phase-2a | spec.md, Scope (named instruction files), Non-goals; .github/pull_request_template.md:14; .github/PULL_REQUEST_TEMPLATE/decision.md:25; docs/orchestration.md:76, 144, 170; templates/handover.md:123; tests/test_pr_templates.py:87 | Live workflow texts outside the named list still prescribe bare `python3`, and the non-goal about "unrelated historical examples" does not describe them. One command ends up in two forms: `touch_map.py origin/main HEAD` moves in prompts/07-commit.md:23 but stays `python3` in both pull-request templates that the same step fills in. The spec does not say whether these files are deferred, excepted or overlooked, and AC9's check will not report them. | Opus | rejected — moved to the second change (bead coding-harness-ug8r) by the narrowing of Q-1 | — |

Stage-2 call, 2026-12-12: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1604 files, 7822 commits, 12 rules.

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1604 files, 7823 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:0965796dad698d0877fa34b96e77a2fdffd86ec52a740f700988538f126e7b50

Spec review commit: 21b5426040d95071a6fb4e14a8ebd2564bb8e721

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-15 | MAJOR | SPEC | base | `spec.md`, criterion 4; Terms, "prepared worktree" | Criterion 4 and its refuter cover only a prepared worktree, so the spec does not say what `/workflow-start` does when `.venv/bin/python` is missing. The maintainer's stated goal (`decisions.md`, SKIP · interview) is that hooks and skills "fail loudly when it is missing", but only the hook gets a criterion for that (criterion 2). Refuting case that no criterion catches: the command text uses `.venv/bin/python` when it is executable and otherwise falls back to `python3`, the form already used in `.agents/hooks.json:16`. In an unprepared worktree this runs the system Python 3.9 again, which is the failure of 2026-12-10, and criteria 1 to 9 all stay green. The implementer must also invent whether the shell's own "not found" message is enough or whether `make venv` must be named. FS-6 settled that for the earlier, wider scope, and the spec does not carry it. | Opus | in spec | — |
| S-16 | [AMBIGUITY] | SPEC | base | `spec.md`, Terms, "a root Makefile with a `venv` target"; criteria 1, 2 and 7 | The spec does not say how the hook decides that the target exists, and this test alone chooses between refusing the commit and the old block. Reading A: the text of the file named `Makefile` has a rule line starting with `venv:`. Reading B: `venv` is a target as make resolves it, including an included file, a `GNUmakefile` or a rule such as `env venv:`. In a worktree without `.venv` whose target comes from an included file, A keeps the PATH `python3` block and lets the commit through, while B refuses it. B also needs `make` on PATH and leaves open what happens when it is absent, although criterion 1 says "regardless of PATH". | Opus | in spec | — |
| S-17 | [AMBIGUITY] | SPEC | base | `spec.md`, criterion 8 against criterion 3; `scripts/hooks/stamp_staged.py:58` | "The currency gate cannot be imported" has two readings. Reading A: only an `ImportError`, such as missing PyYAML, a missing module or an interpreter that is too old; this is what the script catches today. Reading B: any failure while importing the gate. Case: `scripts/check_frontmatter_current.py` in the worktree has a syntax error. Under A the script ends with a traceback and a nonzero exit, so criterion 3 blocks the commit. Under B criterion 8 requires the "not measured" report and a permitted commit, which needs a code change. Criterion 8's refuter ("that state blocks the commit") is already true of today's script in this case, while FS-3 calls the behaviour unchanged. | Opus | in spec | — |
| S-18 | MINOR | SPEC | base | `spec.md`, criterion 5 | The criterion covers a hook that is "installed or repaired", but its refuter names only "a freshly installed block", so the repair half cannot go red. The untested state is the one every existing hook is in: a file that already carries today's `STAMP STAGED v1` block with the PATH `python3` call. The installer finds an old block only by its exact marker line (`scripts/hooks/install_stamp_hook.py:72`). If the new block gets a new marker, the repair adds it beside the old one and the hook still runs PATH Python. The spec does not say that a repair must replace the previous block. | Opus | in spec | — |
| S-19 | MINOR | SPEC | base | `spec.md`, criteria 2 and 9; `AGENTS.md:156`; `docs/WORKFLOW.md:862` | Criterion 2 makes `.venv` a precondition for every commit in a framework worktree, including text-only ones. Lane setup still skips it for a commit that is not on `origin/main` and under `HARNESS_NO_LANE_SETUP=1`, which handover lanes used on 2026-12-09. `AGENTS.md:156` asks for `make venv` only "before `make verify`", and `docs/WORKFLOW.md:862` names the opt-out without a consequence. Criterion 9 covers only the description of the hook's warning behaviour, and the non-goals do not name these two passages. Whether they move with this change would have to be decided while building. | Opus | in spec | — |

Stage-2 call, 2026-12-12: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1604 files, 7825 commits, 12 rules.

Stage-2 call, 2026-12-12: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1604 files, 7829 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-12

Spec fingerprint: sha256:c3e44d9d67ec82e08482344e49f072e84257c411062852a170f5914ed55faaaa

Spec review commit: 6894b619eea7ee8047d3e0a02789fd8042589b68

Opus reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.

Stage-2 call, 2026-12-12: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1604 files, 7830 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +15 -4
> - `scripts/hooks/install_stamp_hook.py` +22 -1
> - `scripts/hooks/stamp_staged.py` +8 -4
> - `tests/test_commit_hook_stamp.py` +292 -6
> - `tests/test_workflow_entry.py` +55 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .............F..F.......                                                 [100%]
> =================================== FAILURES ===================================
> ___________________ test_workflow_start_uses_worktree_python ___________________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6995/popen-gw2/test_workflow_start_uses_workt0')
>
>     @COMMAND_SKIP
>     def test_workflow_start_uses_worktree_python(tmp_path: Path) -> None:
>         """The documented command opens a change with the worktree's interpreter, not PATH's."""
>         text = COMMAND.read_text(encoding="utf-8")
> >       assert "\n.venv/bin/python scripts/new_change.py '<name>' --bead '<id>'\n" in text
> E       assert "\n.venv/bin/python scripts/new_change.py '<name>' --bead '<id>'\n" in '---\ndescription: Open a change folder for one bead through scripts/new_change.py\nargument-hint: <name> --bead <id>\...he folder. Phase 1 (explore) is a separate step that\nthe maintainer or the orchestrating session starts afterwards.\n'
>
> tests/test_workflow_entry.py:468: AssertionError
> __________ test_workflow_start_missing_python_fails_without_fallback ___________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6995/popen-gw3/test_workflow_start_missing_py0')
>
>     @COMMAND_SKIP
>     def test_workflow_start_missing_python_fails_without_fallback(tmp_path: Path) -> None:
>         """Without the worktree interpreter the command fails, and its file says what to run."""
>         text = COMMAND.read_text(encoding="utf-8")
> >       assert "make venv" in text, "the command does not direct the user to make venv"
> E       AssertionError: the command does not direct the user to make venv
> E       assert 'make venv' in '---\ndescription: Open a change folder for one bead through scripts/new_change.py\nargument-hint: <name> --bead <id>\...he folder. Phase 1 (explore) is a separate step that\nthe maintainer or the orchestrating session starts afterwards.\n'
>
> tests/test_workflow_entry.py:489: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_workflow_entry.py::test_workflow_start_uses_worktree_python
> FAILED tests/test_workflow_entry.py::test_workflow_start_missing_python_fails_without_fallback
> 2 failed, 22 passed in 3.92s
> ```

Stage-2 call, 2026-12-12: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1604 files, 7831 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> .............F...F......                                                 [100%]
> =================================== FAILURES ===================================
> ___________________ test_workflow_start_uses_worktree_python ___________________
> [gw2] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6996/popen-gw2/test_workflow_start_uses_workt0')
>
>     @COMMAND_SKIP
>     def test_workflow_start_uses_worktree_python(tmp_path: Path) -> None:
>         """The documented command opens a change with the worktree's interpreter, not PATH's."""
>         text = COMMAND.read_text(encoding="utf-8")
> >       assert "\n.venv/bin/python scripts/new_change.py '<name>' --bead '<id>'\n" in text
> E       assert "\n.venv/bin/python scripts/new_change.py '<name>' --bead '<id>'\n" in '---\ndescription: Open a change folder for one bead through scripts/new_change.py\nargument-hint: <name> --bead <id>\...he folder. Phase 1 (explore) is a separate step that\nthe maintainer or the orchestrating session starts afterwards.\n'
>
> tests/test_workflow_entry.py:468: AssertionError
> __________ test_workflow_start_missing_python_fails_without_fallback ___________
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-6996/popen-gw5/test_workflow_start_missing_py0')
>
>     @COMMAND_SKIP
>     def test_workflow_start_missing_python_fails_without_fallback(tmp_path: Path) -> None:
>         """Without the worktree interpreter the command fails, and its file says what to run."""
>         text = COMMAND.read_text(encoding="utf-8")
> >       assert "make venv" in text, "the command does not direct the user to make venv"
> E       AssertionError: the command does not direct the user to make venv
> E       assert 'make venv' in '---\ndescription: Open a change folder for one bead through scripts/new_change.py\nargument-hint: <name> --bead <id>\...he folder. Phase 1 (explore) is a separate step that\nthe maintainer or the orchestrating session starts afterwards.\n'
>
> tests/test_workflow_entry.py:489: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_workflow_entry.py::test_workflow_start_uses_worktree_python
> FAILED tests/test_workflow_entry.py::test_workflow_start_missing_python_fails_without_fallback
> 2 failed, 22 passed in 5.13s
> ```

Stage-2 call, 2026-12-12: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1632 files, 7852 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +16 -2
> - `scripts/hooks/install_stamp_hook.py` +22 -4
> - `scripts/hooks/stamp_staged.py` +10 -4
> - `tests/test_commit_hook_stamp.py` +253 -5
> - `tests/test_workflow_entry.py` +56 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: red; test files `tests/test_check_criterion_ledger.py`, `tests/test_check_interview_minimums.py`, `tests/test_check_question_context.py`, `tests/test_commit_hook_stamp.py`, `tests/test_enqueue_pr.py`, `tests/test_explorer_reviewer_agents.py`, `tests/test_frontmatter_current.py`, `tests/test_leakcheck.py`, `tests/test_model_endpoints.py`, `tests/test_outcome_test.py`, `tests/test_question_frontier.py`, `tests/test_stage2_fail_fast.py`, `tests/test_stage2_go_access.py`, `tests/test_stage2_preflight_gates.py`, `tests/test_stage2_session.py`, `tests/test_stage2_swarm.py`, `tests/test_templates.py`, `tests/test_workflow_entry.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); a fresh full `make verify` is still required before phase 6
> - Runner targeted checks: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> F....................................................................... [  4%]
> ........................................................................ [  9%]
> ........................................................................ [ 14%]
> ........................................................................ [ 18%]
> ........................................................................ [ 23%]
> ........................................................................ [ 28%]
> ........................................................................ [ 33%]
> ........................................................................ [ 37%]
> ........................................................................ [ 42%]
> ........................................................................ [ 47%]
> ........................................................................ [ 52%]
> ........................................................................ [ 56%]
> ........................................................................ [ 61%]
> ........................................................................ [ 66%]
> ........................................................................ [ 71%]
> ........................................................................ [ 75%]
> ........................................................................ [ 80%]
> ........................................................................ [ 85%]
> ........................................................................ [ 90%]
> ........................................................................ [ 94%]
> ........................................................................ [ 99%]
> ....                                                                     [100%]
> =================================== FAILURES ===================================
> ______________________ test_tracked_hook_calls_the_stamp _______________________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7000/popen-gw4/test_tracked_hook_calls_the_st0')
>
>     def test_tracked_hook_calls_the_stamp(tmp_path):
>         # criterion 14, as behaviour (phase-6 R-2): the repository's own tracked hook, run by a real
>         # commit, stamps a staged stale held document; no reading of shell text can pass this
>         hook = REPO_ROOT / ".beads" / "hooks" / "pre-commit"
>         text = hook.read_text(encoding="utf-8")
> >       assert installer.has_invocation(text), f"{hook} lacks the installer's canonical block before the tracker step"
> E       AssertionError: <repo>/.beads/hooks/pre-commit lacks the installer's canonical block before the tracker step
> E       assert False
> E        +  where False = <function has_invocation at 0x109e51620>('#!/usr/bin/env sh\n# Route the bare `bd` below through the pinned wrapper (tools/bd). Kept outside\n# the managed sec...n    _bd_exit=0\n  fi\n  if [ $_bd_exit -ne 0 ]; then exit $_bd_exit; fi\nfi\n# --- END BEADS INTEGRATION v1.1.2 ---\n')
> E        +    where <function has_invocation at 0x109e51620> = installer.has_invocation
>
> tests/test_commit_hook_stamp.py:893: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_commit_hook_stamp.py::test_tracked_hook_calls_the_stamp - A...
> 1 failed, 1515 passed in 325.42s (0:05:25)
> ```

Stage-2 call, 2026-12-12: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1632 files, 7856 commits, 12 rules.

> Attempt 2 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; make the change the plan names
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ................F.....                                                   [100%]
> =================================== FAILURES ===================================
> ______________________ test_tracked_hook_calls_the_stamp _______________________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7003/popen-gw3/test_tracked_hook_calls_the_st0')
>
>     def test_tracked_hook_calls_the_stamp(tmp_path):
>         # criterion 14, as behaviour (phase-6 R-2): the repository's own tracked hook, run by a real
>         # commit, stamps a staged stale held document; no reading of shell text can pass this
>         hook = REPO_ROOT / ".beads" / "hooks" / "pre-commit"
>         text = hook.read_text(encoding="utf-8")
> >       assert installer.has_invocation(text), f"{hook} lacks the installer's canonical block before the tracker step"
> E       AssertionError: <repo>/.beads/hooks/pre-commit lacks the installer's canonical block before the tracker step
> E       assert False
> E        +  where False = <function has_invocation at 0x10a5b85e0>('#!/usr/bin/env sh\n# Route the bare `bd` below through the pinned wrapper (tools/bd). Kept outside\n# the managed sec...n    _bd_exit=0\n  fi\n  if [ $_bd_exit -ne 0 ]; then exit $_bd_exit; fi\nfi\n# --- END BEADS INTEGRATION v1.1.2 ---\n')
> E        +    where <function has_invocation at 0x10a5b85e0> = installer.has_invocation
>
> tests/test_commit_hook_stamp.py:893: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_commit_hook_stamp.py::test_tracked_hook_calls_the_stamp - A...
> 1 failed, 21 passed in 2.23s
> ```

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7932 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7933 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7933 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7934 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7934 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7934 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7937 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7937 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7937 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7937 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7937 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1632 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1632 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1632 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1632 files, 7940 commits, 12 rules.
