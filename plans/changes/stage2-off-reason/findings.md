---
title: "Findings — stage2-off-reason"
category: findings
status: draft
implementation_status: none
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-11-28
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-73gi.6
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — stage2-off-reason

Stage-2 call, 2026-11-28: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6215 commits, 12 rules.

Stage-2 call, 2026-11-28: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6217 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-28

Spec fingerprint: sha256:1bb95c8468c2a4796f80b38506afc90d402777bb01dc1b266665bfad1cf79f51

Spec review commit: 480ec27bbc5462662b6cede8006a4faf9478e9c3

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md criterion 6; scripts/run_report.py:459, :372 | The process report reads `ps -axo pid,etime,command` and splits each command on whitespace (scripts/run_report.py:459), so it cannot tell where one argument ends and the next begins. Criterion 6 can be read two ways. Reading A: "a valid invocation with a supplied reason" means every reason the runner accepts, including the quoted multi-word reasons the instructions show (`"Z.ai unavailable"`), placed before the change. Then `implement --stage2-off "Z.ai unavailable" alpha` must report `alpha`, and `implement --stage2-off "after beta failed" alpha` must not report `beta`. A parser that skips one token after the flag fails both: the first gives an unread change, the second names `beta`. The same happens with `--stage2-off="Z.ai down" alpha`. Reading A needs a different source of the argument list, beyond this bounded fix. Reading B: only single-token reasons are covered. Change-first forms already pass on the current code, and multi-word reasons before the change stay unread or misread. The two readings give a different parser scope and different tests. | Opus | in spec — criterion 6 rewritten (never the reason; unknown for unsplittable multi-word) (bounded standing grant) | — |
| S-2 | MAJOR | SPEC | base | spec.md criterion 4 and Definition of Done; decisions.md "SKIP · interview"; scripts/stage2.py:14744-14752 | decisions.md and the bead say the guard at scripts/stage2.py:14744-14752 and its test `test_a_change_name_after_the_stage2_off_flag_is_named_as_eaten` are removed. The spec never says so. With a mandatory value, `explore --stage2-off demo` still takes `demo` as the value, so the guard still fires on that input. Two builds are possible. Keep the guard: the refusal says "was taken as the --stage2-off reason". Delete it: `folder_of` refuses with "Name the change" (scripts/stage2.py:1926). Both satisfy criterion 4 and every other criterion. The builder has to choose, and no criterion or Definition-of-Done item fails if the guard and its test stay. | Opus | in spec — criterion 4: guard and its test removed, refusal from the missing change | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md criterion 7 and Definition of Done; README.md:250; scripts/stage2.py:46, :14612 | "Current runner instructions" can be read two ways. Reading A: only the four files the Definition of Done names (docs/WORKFLOW.md, prompts/01-explore.md, prompts/04-implement.md, AGENTS.md). Then three places keep the optional form and criterion 7 still passes: README.md:250 (`--stage2-off [REASON]`), the module docstring at scripts/stage2.py:46 (`--stage2-off [REASON]`) and the `--help` text at scripts/stage2.py:14612 ("record the optional reason"). Reading B: every current text that shows the invocation. Then those three must change too, although README.md is not among the files the Definition of Done names. | Opus | in spec — criterion 7 lists the instruction files; AGENTS.md proposed, not edited | — |
| S-4 | MAJOR | SPEC | base | scripts/stage2.py:7536; docs/WORKFLOW.md:1119; spec.md criteria 1 and 7 | When the model process fails, the runner tells the caller to "rerun the verb or add --stage2-off." (scripts/stage2.py:7536). docs/WORKFLOW.md:1119 describes the same next step as `implement <change> --stage2-off`. Once criterion 1 holds, doing exactly what the runner says is refused with exit 2. The spec does not say whether this runtime message counts as a current runner instruction under criterion 7, or whether it changes at all. If WORKFLOW.md:1119 is updated as the Definition of Done requires and the message is not, the documentation and the runner's own output disagree. | Opus | in spec — criterion 7 covers runtime next-step messages | — |

Stage-2 call, 2026-11-28: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6219 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-28

Spec fingerprint: sha256:c215b8027c7e2d100f21a4924b2f93b1a98c23834aac751c264d5df97f58dfc2

Spec review commit: ae7afacfc208270f6a3da24ea1a8237146b09567

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-5 | [AMBIGUITY] | SPEC | base | spec.md criterion 6; scripts/run_report.py:459, :487-490; scripts/jobs.py:127, :365 | The process report reads runner invocations from two sources, and both go through the same `_stage2_row`. The first is the `ps` table, split on whitespace (scripts/run_report.py:459). The second is the detached job records, whose `command` is the original argv array (scripts/jobs.py:127, :365), passed unsplit at scripts/run_report.py:487-490. Criterion 6 says "for a multi-word reason placed before the change, which `ps` output cannot split, it reports the change as unknown", and this can be read two ways. Reading A: the rule covers the whole report. A detached job `implement --stage2-off "Z.ai unavailable" alpha`, which stores the reason as one element, must then also show the change as not read. The builder has to add a whitespace check on the reason element that drops a change the record states exactly, while the current code reports `alpha` for that record. Reading B: the exception covers only `ps` lines, because a job record can always be split. The same record must then report `alpha`, and a reason-skip-then-count parser gives that by itself. The two readings expect opposite values for the same job record and need different parser logic. | Opus | in spec — criterion 6: job records identified exactly from argv (bounded standing grant) | — |
| S-6 | MAJOR | SPEC | base | spec.md criterion 7 and Definition of Done; tests/test_stage2.py:24968-24975, :24996-25008; AGENTS.md:30 | `flash_runner_doctrine_problems` requires the one literal `--stage2-off [REASON]` in docs/WORKFLOW.md, AGENTS.md, prompts/01-explore.md and prompts/04-implement.md (tests/test_stage2.py:24968-24975), and `make verify` runs it (test at :24995). The Definition of Done changes WORKFLOW.md and the two prompts but leaves AGENTS.md:30 at `--stage2-off [REASON]` until the maintainer adopts the proposed wording. The spec does not say what this check must require of AGENTS.md afterwards. Build A: it keeps requiring `[REASON]` in AGENTS.md and the new form elsewhere. `make verify` is green now, and the maintainer's later adoption of the proposal turns it red. Build B: it requires the new form in all four files, so `make verify` is red at the pull request. Build C: it drops AGENTS.md from the literal check or accepts either form there, so AGENTS.md's fallback wording loses its guard. Only "make verify green" rules out B. Nothing chooses between A and C, and the builder has to invent the answer. | Opus | in spec — Definition of Done: doctrine test needs the new literal in WORKFLOW and prompts, accepts either in AGENTS.md | — |
| S-7 | MINOR | SPEC | base | spec.md criterion 6 | The third clause of criterion 6 ("reports the change as unknown") has no matching refutation. Input: the `ps` line `123 00:10 python3 scripts/stage2.py implement --stage2-off Z.ai down alpha`, with known changes {alpha}. A parser that reports `alpha`, for example by taking the last known change token, breaks the clause. But it neither names the reason as the change nor misses one of the two identifiable cases, so it passes the Refuted-by line as written. With `implement --stage2-off after beta failed alpha` and known changes {alpha, beta}, reporting `beta` is refuted only if one word of a multi-word reason counts as "the reason". As written, the unknown clause cannot go red. | Opus | in spec — criterion 6 refutation: any change instead of unknown | — |

Stage-2 call, 2026-11-28: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1328 files, 6221 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-28

Spec fingerprint: sha256:71997b75ba3b82382892fc961838db262dc9fd95b0697d0948913e5882eb0351

Spec review commit: 941fd21cc40e4cd373f0d1aca151512749533640

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-8 | MAJOR | SPEC | base | spec.md criterion 7 and Definition of Done; tests/test_stage2.py:24878, :24901, :25000, :25046 | The Definition of Done names one test as changing (`flash_runner_doctrine_problems`, new literal `--stage2-off <REASON>`), but four further assertions pin the old `--stage2-off [REASON]` literal and go red the moment criterion 7 is met: `implement_line_problems` (:24878, used by `test_the_implement_prompt_names_flash_and_keeps_sonnet_5_5_at_medium`), `test_the_explore_prompt_names_the_live_flash_command_and_haiku_fallback` (:24901), `test_the_doctrine_and_prompts_say_the_flash_verbs_are_live` (:25000, asserts the needle is present in docs/WORKFLOW.md before planting its absence), and `test_the_flash_rows_say_they_are_live_through_the_runner` (:25046). `make verify` green forces them to change, but no criterion or DoD item says what those four must require afterwards — whether each becomes `<REASON>`, is dropped, or keeps `[REASON]` against a second rendering in the same file — and the DoD's enumeration of the doctrine test alone reads as exhaustive. The builder invents that answer silently, and AC4's precise naming of one deleted test shows the spec does name test changes when it means them. | deepseek-v4.1-flash | in spec — Definition of Done names the four assertions and their new literal (fourth round, maintainer 2026-11-29) | — |
| S-9 | [AMBIGUITY] | SPEC | base | spec.md criterion 6 and Open decisions; scripts/run_report.py:371-383; tests/test_run_report.py:940-952 | Criterion 6 constrains only "a valid invocation with a supplied reason", and criterion 4 makes two forms invalid that `test_stage2_off_without_reason_preserves_change` still asserts: `implement --stage2-off alpha` (reason `alpha`, no positional change) and `implement --stage2-off --class bounded alpha`. Two readings. Reading A: the report assumes a value follows the flag, so it consumes whatever token comes next — that test's first two rows become "change not read" and its assertions must be rewritten or removed, and an old still-running bare-flag process now shows an unread change. Reading B: the report keeps its refusal to take a following `-`-prefixed token as the reason (scripts/run_report.py:377), so those two rows keep `alpha` and the test survives whole, while the token-absent case (`--stage2-off` last) stays a third, undecided one. The Open decisions' "old bare-flag invocations are ambiguous and are outside this bounded fix" supports both: A reads it as "the parser is new-syntax only, old forms misread", B as "their handling is untouched". Nothing names that test or the invalid forms, so the builder picks the parser shape and the test's fate without a criterion going red. | deepseek-v4.1-flash | in spec — reading B in criterion 6: token rule unchanged, the run-report test stays whole (bounded standing grant) | — |

Stage-2 call, 2026-11-29: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6227 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-29

Spec fingerprint: sha256:2f19e08ab4877b96983aa3b2f271c80a5de0d7986a133fb2e1f9a3316a6626be

Spec review commit: 5e01924bfb794472d31975b775e27caaddf46d5d

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-10 | MAJOR | SPEC | base | spec.md criteria 1 and 5, Definition of Done; scripts/stage2.py:14606-14613, :14681; tests/test_stage2.py:7630-7634; tests/test_stage2_session.py:150-155, :1144 | Once the value is mandatory, argparse refuses a bare `--stage2-off` inside `parser.parse_args(argv)` (scripts/stage2.py:14681). It does that by raising SystemExit(2), and `main` neither catches it nor returns 2. Two existing tests call `stage2.main` in-process with a bare flag followed by `--root` and assert a returned 2. The first is every parametrization of `test_stage2_off_is_only_for_work_verbs` (tests/test_stage2.py:7633). The second is `test_the_session_switches_belong_to_no_other_verb` (tests/test_stage2_session.py:1144, argv `session demo --stage2-off --root …`). Both fail on the uncaught exit, so `make verify` green forces a choice the spec does not make. Build A: `main` keeps argparse's raised exit, and the builder rewrites both tests to expect SystemExit or to pass a reason. research.md calls the session test "not expected to change". Build B: `main` turns the parse error into a returned 2, which also changes every other argparse refusal, such as an invalid `--class` choice. Both tests then stay unchanged and green. But `test_stage2_off_is_only_for_work_verbs` then passes on argparse's refusal alone. Its planted fault ("`draft` joins the verbs that accept `--stage2-off`") no longer goes red, and nothing tests the verb check of criterion 5 any more. The Definition of Done names each test it changes and says no other test is changed for the literal, but neither of these two tests is named and the change they need is not about the literal. | Opus | in spec — criteria 1 and 5 and Definition of Done: parser exit retained; both tests pass a reason (decisions.md Q-3) | — |
| S-11 | [AMBIGUITY] | SPEC | base | spec.md criterion 6; scripts/run_report.py:372-380, :487-490 | Criterion 6 freezes the token rule: a token after `--stage2-off` that is a known change name is not taken as the reason. It also requires three things: the report never names the reason as the change, it finds the positional change when the reason is one whitespace-free argument, and it identifies a job record's change "exactly, whatever the reason". These requirements collide when the reason is itself a known change name. Once the guard is gone, the runner accepts that as a valid invocation. Input: `python3 scripts/stage2.py implement --stage2-off alpha beta` with known changes {alpha, beta}. argparse gives reason `alpha` and change `beta`. The unchanged rule (scripts/run_report.py:378-380) reads `alpha` as the change. It does so for the `ps` line and for the job record `[…, "implement", "--stage2-off", "alpha", "beta"]` alike, since both go through the same `_stage2_row` (:490). Reading A: "never" and "exactly" win. The builder adds an exception to the frozen rule, for example "a known change after the flag is the reason when another known change follows it", or "job records always consume the value". Both sources then report `beta`, and the five rows of `test_stage2_off_without_reason_preserves_change` still pass. Reading B: the frozen rule wins. A reason that is a known change name falls outside the "never" and "whitespace-free" clauses, both sources report `alpha`, and the refutation "the report names the reason as the change" is met by this input by construction. The two readings report different changes for the same `ps` line and job record and need different parser code. | Opus | in spec — criteria 6 and 7: job records consume the value; ps lines retain the token rule, with the limit in plan.md (decisions.md Q-2) | — |

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1334 files, 6294 commits, 12 rules.

Stage-2 call, 2026-11-30: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1334 files, 6295 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/run_report.py` +13 -4
> - `scripts/stage2.py` +5 -14
> - `tests/test_run_report.py` +50 -0
> - `tests/test_stage2.py` +45 -5
> - `tests/test_stage2_session.py` +1 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: the criterion ledger names tests that do not stand, and this attempt owes them: `tests/test_stage2.py::test_stage2_off_current_instructions_require_reason` (not yet written)
> ```

Stage-2 call, 2026-11-30: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1334 files, 6302 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +7 -7
> - `tests/test_stage2.py` +60 -7
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> ..............F...FF..                                                   [100%]
> =================================== FAILURES ===================================
> _____________ test_stage2_off_current_instructions_require_reason ______________
> [gw1] darwin -- Python 3.12.15 .venv/bin/python3
>
> capsys = <_pytest.capture.CaptureFixture object at 0x10ac94b00>
>
>     def test_stage2_off_current_instructions_require_reason(capsys: pytest.CaptureFixture[str]) -> None:
>         """Criterion 8. Planted fault: a current instruction presents the reason as optional or the
>         flag as bare, so an invocation a caller copies from it is refused with exit 2."""
>         with pytest.raises(SystemExit):
>             stage2.main(["--help"])
>         usage = capsys.readouterr().out
>         texts = {
>             "docs/WORKFLOW.md": WORKFLOW.read_text(encoding="utf-8"),
>             "prompts/01-explore.md": (PROMPTS / "01-explore.md").read_text(encoding="utf-8"),
>             "prompts/04-implement.md": (PROMPTS / "04-implement.md").read_text(encoding="utf-8"),
>             "README.md": (REPO_ROOT / "README.md").read_text(encoding="utf-8"),
>             "scripts/stage2.py module docstring": stage2.__doc__ or "",
>             "scripts/stage2.py --help": usage,
>             "scripts/stage2.py next-step message": (REPO_ROOT / "scripts" / "stage2.py").read_text(encoding="utf-8"),
>         }
> >       assert stage2_off_instruction_problems(texts) == []
> E       AssertionError: assert ['prompts/01-...reason value'] == []
> E         
> E         Left contains 6 more items, first extra item: 'prompts/01-explore.md presents the reason as optional'
> E         Use -v to get more diff
>
> tests/test_stage2.py:7920: AssertionError
> ___ test_the_explore_prompt_names_the_live_flash_command_and_haiku_fallback ____
> [gw2] darwin -- Python 3.12.15 .venv/bin/python3
>
>     def test_the_explore_prompt_names_the_live_flash_command_and_haiku_fallback() -> None:
>         line = model_line((PROMPTS / "01-explore.md").read_text(encoding="utf-8").replace("**Result:**", "**Input:**", 1))
>         assert line.startswith("GLM 5.3 Flash —")
>         for required in (
>             "stage2.py explore <change>",
>             "--stage2-off <REASON>",
>             "Haiku 5.5 explores",
>             "leak-check BLOCK stops",
>             "never falls back",
>         ):
> >           assert required in line
> E           AssertionError: assert '--stage2-off <REASON>' in 'GLM 5.3 Flash — much input, little output, no deep reasoning needed; through `python3 scripts/stage2.py explore <chan... --stage2-off [REASON]`; Haiku 5.5 explores and the reason is recorded. A leak-check BLOCK stops; it never falls back.'
>
> tests/test_stage2.py:25202: AssertionError
> __________ test_the_doctrine_and_prompts_say_the_flash_verbs_are_live __________
> [gw0] darwin -- Python 3.12.15 .venv/bin/python3
>
>     def test_the_doctrine_and_prompts_say_the_flash_verbs_are_live() -> None:
>         paths = ["docs/WORKFLOW.md", "AGENTS.md", "prompts/01-explore.md", "prompts/03-plan.md", "prompts/04-implement.md"]
>         texts = {name: (REPO_ROOT / name).read_text(encoding="utf-8") for name in paths}
> >       assert flash_runner_doctrine_problems(texts) == []
> E       AssertionError: assert ['explore pro...tage-1 route'] == []
> E         
> E         Left contains 2 more items, first extra item: 'explore prompt does not name the explicit Stage-1 route'
> E         Use -v to get more diff
>
> tests/test_stage2.py:25301: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_stage2_off_current_instructions_require_reason
> FAILED tests/test_stage2.py::test_the_explore_prompt_names_the_live_flash_command_and_haiku_fallback
> FAILED tests/test_stage2.py::test_the_doctrine_and_prompts_say_the_flash_verbs_are_live
> 3 failed, 19 passed in 5.93s
> ```

Stage-2 call, 2026-11-30: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1334 files, 6304 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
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
> ..............F...FF..                                                   [100%]
> =================================== FAILURES ===================================
> _____________ test_stage2_off_current_instructions_require_reason ______________
> [gw1] darwin -- Python 3.12.15 .venv/bin/python3
>
> capsys = <_pytest.capture.CaptureFixture object at 0x10695fb90>
>
>     def test_stage2_off_current_instructions_require_reason(capsys: pytest.CaptureFixture[str]) -> None:
>         """Criterion 8. Planted fault: a current instruction presents the reason as optional or the
>         flag as bare, so an invocation a caller copies from it is refused with exit 2."""
>         with pytest.raises(SystemExit):
>             stage2.main(["--help"])
>         usage = capsys.readouterr().out
>         texts = {
>             "docs/WORKFLOW.md": WORKFLOW.read_text(encoding="utf-8"),
>             "prompts/01-explore.md": (PROMPTS / "01-explore.md").read_text(encoding="utf-8"),
>             "prompts/04-implement.md": (PROMPTS / "04-implement.md").read_text(encoding="utf-8"),
>             "README.md": (REPO_ROOT / "README.md").read_text(encoding="utf-8"),
>             "scripts/stage2.py module docstring": stage2.__doc__ or "",
>             "scripts/stage2.py --help": usage,
>             "scripts/stage2.py next-step message": (REPO_ROOT / "scripts" / "stage2.py").read_text(encoding="utf-8"),
>         }
> >       assert stage2_off_instruction_problems(texts) == []
> E       AssertionError: assert ['prompts/01-...reason value'] == []
> E         
> E         Left contains 6 more items, first extra item: 'prompts/01-explore.md presents the reason as optional'
> E         Use -v to get more diff
>
> tests/test_stage2.py:7920: AssertionError
> __________ test_the_doctrine_and_prompts_say_the_flash_verbs_are_live __________
> [gw4] darwin -- Python 3.12.15 .venv/bin/python3
>
>     def test_the_doctrine_and_prompts_say_the_flash_verbs_are_live() -> None:
>         paths = ["docs/WORKFLOW.md", "AGENTS.md", "prompts/01-explore.md", "prompts/03-plan.md", "prompts/04-implement.md"]
>         texts = {name: (REPO_ROOT / name).read_text(encoding="utf-8") for name in paths}
> >       assert flash_runner_doctrine_problems(texts) == []
> E       AssertionError: assert ['explore pro...tage-1 route'] == []
> E         
> E         Left contains 2 more items, first extra item: 'explore prompt does not name the explicit Stage-1 route'
> E         Use -v to get more diff
>
> tests/test_stage2.py:25301: AssertionError
> ___ test_the_explore_prompt_names_the_live_flash_command_and_haiku_fallback ____
> [gw3] darwin -- Python 3.12.15 .venv/bin/python3
>
>     def test_the_explore_prompt_names_the_live_flash_command_and_haiku_fallback() -> None:
>         line = model_line((PROMPTS / "01-explore.md").read_text(encoding="utf-8").replace("**Result:**", "**Input:**", 1))
>         assert line.startswith("GLM 5.3 Flash —")
>         for required in (
>             "stage2.py explore <change>",
>             "--stage2-off <REASON>",
>             "Haiku 5.5 explores",
>             "leak-check BLOCK stops",
>             "never falls back",
>         ):
> >           assert required in line
> E           AssertionError: assert '--stage2-off <REASON>' in 'GLM 5.3 Flash — much input, little output, no deep reasoning needed; through `python3 scripts/stage2.py explore <chan... --stage2-off [REASON]`; Haiku 5.5 explores and the reason is recorded. A leak-check BLOCK stops; it never falls back.'
>
> tests/test_stage2.py:25202: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_stage2_off_current_instructions_require_reason
> FAILED tests/test_stage2.py::test_the_doctrine_and_prompts_say_the_flash_verbs_are_live
> FAILED tests/test_stage2.py::test_the_explore_prompt_names_the_live_flash_command_and_haiku_fallback
> 3 failed, 19 passed in 5.87s
> ```

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1334 files, 6306 commits, 12 rules.

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1334 files, 6307 commits, 12 rules.

## Orchestrator hand finish — 2026-11-30

No implement attempt was accepted: attempts 1 and 2 failed their post-run checks on three tests, attempt 3 did no work. The work of the last failing attempt was left in the worktree; the orchestrator completed it by hand in `3e8c9497` (the step plan.md reserves for the orchestrator: `prompts/01-explore.md`, `prompts/04-implement.md` and `README.md` show `--stage2-off <REASON>`; the criterion ledger drops `not yet written` for the tests that now exist) and committed it after a green `make verify`. This entry answers review-loop row L1-7.

Stage-2 call, 2026-11-30: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1334 files, 6311 commits, 12 rules.

Runner restoration, 2026-11-30: repair · attempt 1 · route codex — lifecycle fields: plans/changes/stage2-off-reason/plan.md, plans/changes/stage2-off-reason/spec.md — unchanged

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1334 files, 6315 commits, 12 rules.

## Hand steps for the orchestrator — 2026-11-30

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L2-3 — `AGENTS.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L2-3 in the loop record `~/.local/state/coding-harness/stage2/stage2-off-reason@336db02d/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-11-30: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1334 files, 6318 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +1 -1
> - `scripts/stage2.py` +8 -6
> - `tests/test_run_report.py` +7 -12
> - `tests/test_stage2.py` +16 -14
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/stage2-off-reason/plan.md, plans/changes/stage2-off-reason/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L2-5: no fixed line
> - L2-6: no fixed line
> - L2-8: no fixed line
> - L2-9: no fixed line
> - the attempt's protected answer is saved at <git-common-dir>/worktrees/stage2-off-reason/stage2/attempts/stage2-off-reason/attempt-1-20261130T211855225793Z-4c70a11c.md
> ```

Stage-2 call, 2026-11-30: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1334 files, 6322 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_run_report.py` +22 -0
> - `tests/test_stage2.py` +18 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/stage2-off-reason/plan.md, plans/changes/stage2-off-reason/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L2-9: no fixed line
> - the attempt's protected answer is saved at <git-common-dir>/worktrees/stage2-off-reason/stage2/attempts/stage2-off-reason/attempt-2-20261130T211855225793Z-4c70a11c.md
> ```

Stage-2 call, 2026-11-30: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1334 files, 6326 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +1 -1
> - `tests/test_stage2.py` +2 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/stage2-off-reason/plan.md, plans/changes/stage2-off-reason/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L2-9: no fixed line
> - the attempt's protected answer is saved at <git-common-dir>/worktrees/stage2-off-reason/stage2/attempts/stage2-off-reason/attempt-3-20261130T211855225793Z-4c70a11c.md
> ```

Stage-2 call, 2026-11-30: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1334 files, 6338 commits, 12 rules.
