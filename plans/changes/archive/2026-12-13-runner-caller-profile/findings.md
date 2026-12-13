---
title: "Findings — runner-caller-profile"
category: findings
status: accepted
implementation_status: done
date: 2026-12-05
created: 2026-12-05
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-m77s
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-05"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — runner-caller-profile

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1411 files, 6691 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6692 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:5b68bc6a32018e3d01b70859e317ae388b887973e01b83dad01d6c4e37f85d0f

Spec review commit: 50c5fcc6d4394c88f3ef327be0dcfdb20e8aa1ea

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | MAJOR | SPEC | base | spec.md "Protected areas" and Definition of Done bullet 3; tests/test_stage2.py:335, :358, :794–814 | The protected area says tests do not read a real profile, but the only stated proof is the pull request's file list. A file list cannot show what a test reads at run time. Today the test world sets a synthetic `HOME` but leaves the shell's `CLAUDE_CONFIG_DIR` untouched (tests/test_stage2.py:794–814), and the fake `claude` lists the `$CLAUDE_CONFIG_DIR` directory (tests/test_stage2.py:358). Once the variable passes through, every spec-review test that `make verify` runs from a session that sets it lists the real profile, and the maintainer's session sets it. When the runner starts the check itself, its verification child does not get the variable (criterion 6), so the same suite reads or skips the real profile depending on who starts it. The spec does not say whether every test world must set or clear the variable. No check fails when a test reads the real profile. Refuting case: run `make verify` with `CLAUDE_CONFIG_DIR` set to a real profile, and the recorded `config_listing` holds that profile's entries. | Opus | in spec | — |
| S-2 | MINOR | SPEC | base | spec.md criterion 1, "Refuted by"; scripts/stage2.py:12230, :13738, :13742, :14993, :14996 | The criterion claims each subscription Claude work call, but the refutation names only spec-review and the "Stage-1 fallback". The explicit `--stage2-off` routes (Haiku explore at :12230; Sonnet implement and repair at :13742 and :14996) are declared Stage-1 routes, not fallbacks. Reading A: "Stage-1 fallback" means every route without a key, so the explicit routes are refutation cases. Reading B: it means only the automatic Sonnet route after two failed checks (:13738, :14993). Under reading B, a suite meets the stated refutation without ever running an explicit `--stage2-off` call while the caller sets the variable. | Opus | in spec | — |
| S-3 | MINOR | SPEC | base | spec.md criteria 1–3, "that exact value"; scripts/stage2.py:7722; scripts/stage2_research_run.py:1068; scripts/stage2_availability.py:621–625 | The spec does not cover a relative or empty `CLAUDE_CONFIG_DIR`. Passing the string unchanged meets criteria 1–3, but each child resolves a relative path against its own working directory. That is the worktree for `run_work_model`, the scratch directory for tool-less swarm seats, and a fresh temporary directory for the probe. The probe and the calls would then use three different profiles, and a work call could create a profile directory inside the worktree. Whoever builds this must choose between passing the string unchanged, resolving it against the runner's directory, or refusing. The spec does not say which. | Opus | in spec | — |
| S-4 | MINOR | SPEC | base | spec.md "Open decisions" [DETAIL] and criterion 3; scripts/stage2_availability.py:1317–1334 | The spec says the probe and the calls stay on the same account. But the probe runs in `prepare-explore`, and the swarm's Claude seats run in a later `explore` invocation. The receipt that links the two is bound only to change, class and neighbours (`research_binding`, :1331), not to the profile. It stays valid for up to `max_age_seconds`, which can be as long as 3600 seconds. The spec does not say whether an `explore` may use a receipt made under a different `CLAUDE_CONFIG_DIR` or under none. Criterion 3 checks only the probe's own environment. So a probe that measured profile A, followed by Opus seats running on profile B, passes every criterion. | Opus | in spec | — |

Stage-2 call, 2026-12-05: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 6693 commits, 12 rules.

Stage-2 call, 2026-12-05: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1414 files, 6694 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-05

Spec fingerprint: sha256:c2d4129fabfc5e752bdf884ad9f12832194d2c30a0b3a60302ec222a7ba85d73

Spec review commit: f0fb4458ec9a66643869c1c735b755bc478fd51e

Opus reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.

Stage-2 call, 2026-12-05: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1414 files, 6695 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +18 -0
> - `plans/changes/runner-caller-profile/plan.md` +12 -12
> - `scripts/stage2.py` +37 -2
> - `scripts/stage2_availability.py` +17 -5
> - `scripts/stage2_research_run.py` +3 -2
> - `tests/test_stage2.py` +97 -0
> - `tests/test_stage2_research_availability.py` +88 -0
> - `tests/test_stage2_swarm.py` +41 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>   opencode-go/noterms-model: skipped - the model noterms-model has no dated reading of its data terms (gelesen is not an ISO date YYYY-MM-DD)
>   opencode-go/notool-model: not probed - no-tool-support: not in the substitute pool
>   opencode-go/qwen3.8-flash: skipped - wire-api-not-measured; raw {"api": {"present": true, "value": "anthropic-messages"}, "baseUrl": {"present": true, "value": "https://opencode.ai/zen/go/v1"}, "input": {"present": true, "value": ["text"]}, "provider": {"present": true, "value": "opencode-go"}, "type": {"present": false}}
>   opencode-go/skipped-model: skipped - the model skipped-model was skipped on 2026-10-17: wire API not measured
>   opencode-go/zz-tie-model: not probed
>   claude-code-plan/claude-haiku-5-5: selected - reachable
> Unread (no data-terms record, never used): noterms-model
> Reachability is a point-in-time result, not a billing or research-quality measurement.
> Ask the maintainer in the main conversation which models to use, with this recommendation and its reason (intelligence against cost). To use a different choice, run prepare-explore demo --seats repository=<go models> --seats online=<go models>; to use this one, run explore demo --availability-reported 26015a414f5187e4c0864bd33abe3fcac58d86d0ba8886037077d423cbcf6558
> ----------------------------- Captured stderr call -----------------------------
> refused: run prepare-explore and report its fresh selection in the main conversation; pass its id.
> _______________________ test_glm_keeps_temporary_profile _______________________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5179/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
>
>     def test_glm_keeps_temporary_profile(world: World) -> None:
>         """Criterion 6. Planted fault: a keyed GLM call receives the caller's profile or a nonempty directory."""
>         caller = os.environ["CLAUDE_CONFIG_DIR"]
>         successful_implementation(world)
>         assert world.run("implement") == 0
>         glm = world.calls("claude")[0]["env"]
>         assert glm["ANTHROPIC_BASE_URL"] == stage2.GLM_BASE_URL, "the attempt did not run the keyed GLM route"
>         assert glm["CLAUDE_CONFIG_DIR"] != caller, "the GLM call received the caller's profile"
> >       assert glm["config_listing"] == [], "the GLM configuration directory was not a fresh empty one"
> E       KeyError: 'config_listing'
>
> tests/test_stage2.py:2490: KeyError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> implement: verified and committed · route flash · attempt 1
> ----------------------------- Captured stderr call -----------------------------
> preflight: implement · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> ______________ test_other_children_do_not_inherit_claude_profile _______________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5179/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
>
>     def test_other_children_do_not_inherit_claude_profile(world: World) -> None:
>         """Criterion 7. Planted fault: a Codex, Pi or verification child newly receives the caller's profile.
>     
>         The full flow runs every other child: the loop's Pi members, the phase-6 Codex review and
>         the runner-owned verification gates between them. Only the subscription Claude call itself
>         carries the profile (criterion 1); nothing else in the record does.
>         """
>         full_flow(world)
>         assert world.calls("claude"), "the flow started no subscription call"
>         for call in world.calls():
>             if call["name"] == "claude":
>                 continue
> >           assert "CLAUDE_CONFIG_DIR" not in call["env"], call["name"]
> E           KeyError: 'env'
>
> tests/test_stage2.py:2505: KeyError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> spec-review: 2 rows appended to plans/changes/demo/findings.md
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 1 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-5179/popen-gw0/test_other_children_do_not_inh0/state/coding-harness/stage2/demo@87f7feae/loop.md: 4 rows from 2 of 2 members
> review: full `make verify` green on 69fc06e439e9 before the reviewer starts
> INFO  (1):
>   - leak check clean: 34 files, 4 commits, 1 rules, 1 prompt texts
> review: verdict appended to plans/changes/demo/findings.md; session codex T1
> release-loop: 2 loop rows appended to plans/changes/demo/findings.md
> INFO  (1):
>   - leak check clean: 34 files, 4 commits, 1 rules, 1 prompt texts
> review: 2 of 2 loop rows marked
> ----------------------------- Captured stderr call -----------------------------
> [verify-lock] admitted
> [verify-lock] available memory cannot be measured; proceeding without a reading
> =========================== short test summary info ============================
> FAILED tests/test_stage2_research_availability.py::test_research_receipt_rejects_profile_mismatch
> FAILED tests/test_stage2.py::test_glm_keeps_temporary_profile - KeyError: 'co...
> FAILED tests/test_stage2.py::test_other_children_do_not_inherit_claude_profile
> 3 failed, 9 passed in 18.17s
> ```

Stage-2 call, 2026-12-05: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1414 files, 6695 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1414 files, 6699 commits, 12 rules.

Stage-2 call, 2026-12-05: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1414 files, 6700 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1414 files, 6700 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1414 files, 6700 commits, 12 rules.

Stage-2 call, 2026-12-05: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1414 files, 6700 commits, 12 rules.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 7012 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-caller-profile/plan.md, plans/changes/runner-caller-profile/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-caller-profile/attempt-1-20261208T124115784297Z-d37364b9.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1414 files, 7013 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-caller-profile/plan.md, plans/changes/runner-caller-profile/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-caller-profile/attempt-2-20261208T124115784297Z-d37364b9.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1414 files, 7013 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +11 -2
> - `scripts/stage2.py` +11 -4
> - `scripts/stage2_availability.py` +6 -2
> - `tests/test_stage2.py` +37 -7
> - `tests/test_stage2_research_availability.py` +55 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/runner-caller-profile/plan.md, plans/changes/runner-caller-profile/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/stage2.py:1081:30: PTH111 `os.path.expanduser()` should be replaced by `Path.expanduser()`
>      |
> 1079 |     if not raw:
> 1080 |         return None
> 1081 |     profile = (STARTUP_CWD / os.path.expanduser(raw)).resolve()
>      |                              ^^^^^^^^^^^^^^^^^^ PTH111
> 1082 |     if not profile.is_dir():
> 1083 |         raise Refused(
>      |
>
> Found 1 error.
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-caller-profile/attempt-3-20261208T124115784297Z-d37364b9.md
> ```

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1414 files, 7022 commits, 12 rules.

## Orchestrator hand acceptance after repair attempt 3 — 2026-12-08

The runner rejected repair attempt 3 (route stage-1, model claude-sonnet-5-5) for one ruff finding, `scripts/stage2.py:1081:30: PTH111 os.path.expanduser() should be replaced by Path.expanduser()`. The orchestrator (Claude Code, Fable 5.2, session `session_01Jh36RFqaSx8CqRLqJT11p3`) replaced that call with `Path(raw).expanduser()` and changed nothing else of the attempt; no model was called for this edit, so no leak check applies. Commit `84c24bd03`; ruff clean and 42 tests around the profile green at that commit. The full `make verify` ran on `84c24bd03` as job `20261208T125554Z-684875` (2026-12-08 12:55–13:23 UTC) and was green: "VERIFY GREEN — every local gate of the 'verify' job passed". The `docs-links` and `markdownlint` exits named in the attempt lines are reported gates, not blocking ones, on this branch as on the others.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 7028 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +18 -11
> - `plans/changes/runner-caller-profile/plan.md` +3 -0
> - `plans/changes/runner-caller-profile/research.md` +0 -2
> - `scripts/stage2.py` +1 -0
> - `scripts/stage2_availability.py` +2 -1
> - `scripts/stage2_research_run.py` +8 -1
> - `tests/test_stage2.py` +33 -0
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/runner-caller-profile/plan.md, plans/changes/runner-caller-profile/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [criterion-ledger] $ python3 scripts/check_criterion_ledger.py
> plans/changes/runner-caller-profile/plan.md:52: the line is in none of the three entry forms — write one of "- <n>: tests/<file>::<function>" or "- <n>: not yet written tests/<file>::<function>" or "- <n>: not a test — <what holds it>"
> plans/changes/runner-caller-profile/plan.md:53: the line is in none of the three entry forms — write one of "- <n>: tests/<file>::<function>" or "- <n>: not yet written tests/<file>::<function>" or "- <n>: not a test — <what holds it>"
> ── [criterion-ledger] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76275 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-caller-profile/attempt-1-20261208T151155368103Z-3f03d9e5.md
> ````

Stage-2 call, 2026-12-08: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1414 files, 7028 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/runner-caller-profile/plan.md, plans/changes/runner-caller-profile/spec.md — unchanged

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1414 files, 7039 commits, 12 rules.

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 7045 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | BLOCKER | MAINT | fix-r1 | tests/test_stage2_research_availability.py:769 | With `STAGE2_PLANT_FAULT=1`, the test removes `--safe-mode` only from a copied list used for its assertion. The commands passed to the launch stub and returned by the research-seat builder remain unchanged. The guard therefore fails without planting a fault in the behavior it exercises. | Codex | fixed — not a test — Der Fehler wird in den tatsächlich übergebenen Befehlslisten und im Ergebnis des Research-Builders eingepflanzt. Die Ruff-Prüfungen und alle 16 Tests sind grün; mit eingepflanztem Fehler schlägt der Isolationstest erwartungsgemäß fehl. | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_stage2.py::test_other_children_do_not_inherit_claude_profile — fault: adds `CLAUDE_CONFIG_DIR` to the runner’s environment allow-list, exposing the caller’s profile to non-Claude children — catches without switch: yes, if that allow-list fault is present in the implementation.
> Guard evidence: tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags — fault: no command fault is planted; the switch removes `--safe-mode` only from the test’s recorded copy — catches without switch: yes, if an implementation actually omits the flag from one of the three commands.

Reviewed commit: e102f1564b89a2c7b25a4e63a90244ddd2922f8c

Phase 6 verdict: codex 01a256fb-0ec3-76a1-a291-5c0d82ce2d5b, 2026-12-08
Reviewer session: codex 01a256fb-0ec3-76a1-a291-5c0d82ce2d5b — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | MINOR | MAINT | base | scripts/stage2.py:1067–1081; tests/test_stage2_research_availability.py:713–727; docs/WORKFLOW.md:1532–1538 | A relative `CLAUDE_CONFIG_DIR`, and a literal `~/.claude-mp` (Python expands neither), resolve under the runner's startup directory, which is normally the worktree. The subscription calls then receive a profile inside the repository: they run on a fresh, unauthenticated profile instead of the caller's account — the silent fallback this change exists to end — and whatever Claude stores in that configuration directory lands in the tree the leak check, the changed-file list and the restore steps work over. The criterion-4 test asserts only the resolved string, so nothing pins or refuses that location, and the docs do not warn about it. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_subscription_claude_expands_a_leading_tilde (a leading ~ is expanded; a relative value stays resolved against the startup directory as the spec says, tests/test_stage2_research_availability.py::test_relative_profile_resolves_at_runner_start, and the existence check of L1-2 covers the hazard — not refused) | yes — red on ae4972ff8 with the repair tests, green on 84c24bd03 (orchestrator, 2026-12-08) | disagree — Relative paths are deliberately resolved against the startup directory, a leading tilde is expanded, and nonexistent directories are refused. |
| L1-2 | MINOR | MAINT | base | scripts/stage2.py:1067–1091; scripts/stage2_availability.py:739–752 | Nothing checks that the resolved profile exists or is a directory: any nonempty value is passed on (`resolve()` does not require the path), so a typo, a moved profile or a stale value silently selects an empty profile. The work calls and the probe then fail or fall back without any diagnostic naming the profile path the runner chose; only the availability receipt binds it, and only after preparation succeeded. | deepseek-v4.1-flash | fixed — tests/test_stage2.py::test_subscription_claude_refuses_a_profile_that_is_no_directory | yes — red on ae4972ff8 with the repair tests, green on 84c24bd03 (orchestrator, 2026-12-08) | disagree — The runner now refuses a profile path that is not an existing directory and names it. |
| L1-3 | MINOR | SPEC | base | docs/WORKFLOW.md:1478–1480; docs/WORKFLOW.md:1532–1548; scripts/stage2.py:102–108 | The change adds the exception to the parallel sentence in `stage2.py`'s module documentation but leaves the user-facing contract at line 1480 stating that every call carries "an environment built from an allow-list, not the caller's". Within one section the document now asserts the old rule and then the deliberate pass-through, so a maintainer reading top-down is told the rule this change removed and must reach the later paragraph to learn otherwise. | deepseek-v4.1-flash | fixed — not a test — docs/WORKFLOW.md names the one deliberate pass-through (84c24bd03, accepted by hand) | no — not a test (docs) | disagree — The workflow now states the profile exception beside the allow-list rule. |
| L1-4 | MINOR | MAINT | fix-r1 | tests/test_stage2.py — test_other_children_do_not_inherit_claude_profile | The criterion-7 guard skips every recorded child that carries no "env" key, so its guarantee is only as strong as an undocumented split of records; the filter was added by a repair after a KeyError on a non-Claude record instead of identifying which child lacked the environment, and nothing pins the runner-owned verification child to the checked side — if its record is among the skipped ones, the criterion's refutation case (a verification child newly receiving the caller's profile) is never demonstrated. | mimo-v2.6-flash | fixed — tests/test_stage2.py::test_other_children_do_not_inherit_claude_profile | no — the guard test is green before the repair too; it tightens the exemption to named children | disagree — The guard now exempts only the named Pi catalog records and requires environment records for verification children. |
| L1-5 | MINOR | MAINT | fix-r1 | plans/changes/runner-caller-profile/spec.md criterion 4 and decisions.md S-3; scripts/stage2.py — caller_claude_profile | A relative CLAUDE_CONFIG_DIR is resolved against the runner's startup working directory, which in normal use is the repository the runner works in, so the selected profile lands inside a git repository — the hazard S-3 named (a call creating a profile directory inside the worktree), relocated rather than removed. The spec says nothing about a resolved profile directory that does not exist yet, and no test materializes the path: the fake claude only lists it, so nothing shows what the calls do when they must create it there. | mimo-v2.6-flash | rejected — duplicate of L1-1 |  | disagree — The specified relative-path behavior is implemented, and nonexistent directories are refused before a call starts. |
| L1-6 | MINOR | MAINT | fix-r1 | docs/WORKFLOW.md ~1478 allow-list doctrine sentence vs the new pass-through paragraph (~1531) | The doctrine sentence "an environment built from an allow-list, not the caller's" still stands unqualified about fifty lines above the paragraph added in this change that calls the profile "the one deliberate pass-through", while the matching sentence in the scripts/stage2.py module docstring was amended with the exception; a maintainer who reads the doctrine line and stops models every runner child as profile-free. | mimo-v2.6-flash | rejected — duplicate of L1-3 |  | disagree — The workflow’s earlier rule now states the profile exception. |
| L1-7 | MINOR | MAINT | fix-r1 | docs/WORKFLOW.md — the new pass-through paragraph; plans/changes/runner-caller-profile/research.md and spec.md non-goals | The added paragraph tells the maintainer only that the calls share the session's account and usage limit, while this change's own research records that what a passed-through profile loads into a claude -p call — settings, instructions and hooks — under the runner's argv has never been measured; those now apply to runner-initiated Claude calls where the default profile's did before, and the paragraph leaves the configuration consequence to be discovered in a failed run. | mimo-v2.6-flash | fixed — not a test — docs/WORKFLOW.md states the 2026-12-08 measurement (84c24bd03, accepted by hand) | no — not a test (docs) | disagree — The workflow now reports the observed configuration effects and identifies what remains unmeasured. |
| L1-8 | MAJOR | MAINT | base | scripts/stage2.py `caller_claude_profile` / `subscription_claude_env`; scripts/stage2_research_run.py `claude_command` | Passing the caller's selected profile into runner Claude calls does more than move them to the caller's account: it also loads that profile's global instructions, settings and hooks into every such child. An earlier change introduced an empty configuration directory specifically to keep the user's instructions and hooks out of runner calls, and this change reverses that without saying so — the new documentation mentions only the shared usage limit, the research flags what the profile loads as unmeasured, and no test shows what a seat or work call actually loads. This matters most for the research swarm's Claude seats, including the judge seat that digests model-written and web-written text: hooks configured in the caller's profile now execute inside those children, and the caller's global instructions now silently shape runner reviews. The shared limit was a recorded, accepted decision; the instructions-and-hooks exposure was decided nowhere. | glm-5.3-flash | fixed — tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags | no — measured: the flags were already present; the test pins them | disagree — The stated loading and execution of instructions and hooks is not established by the measurements; the workflow now describes their limits. |
| L1-9 | MINOR | MAINT | base | scripts/stage2.py `caller_claude_profile` | A nonempty profile value that names a nonexistent or unreadable directory is passed through without any check; the failure surfaces later as an opaque call or probe failure during review, explore or research — the same unnoticed-failure mode this change exists to prevent. A startup-time check (or refusal) that the resolved path is an existing directory would catch a mistyped value immediately; nothing in the change or its tests covers a dangling profile path. | glm-5.3-flash | rejected — duplicate of L1-2 |  | disagree — Missing paths are now refused and named; a separate unreadable-directory case is not demonstrated. |
| L1-10 | MINOR | MAINT | base | scripts/stage2_availability.py `research_binding` / `prepare_research` / `consume_research` | The receipt binding gains a required key while the receipt's version stays unchanged, so receipts of that version now exist in two shapes: with and without the profile binding. Old receipts are refused by the binding-equality check — intended — but any consumer that reads receipts by version alone, or that compares bindings field by field, cannot tell an intentionally old receipt from a tampered or half-written one; a version bump would make the schema change visible instead of silent. | glm-5.3-flash | fixed — tests/test_stage2_research_availability.py::test_research_receipt_version_names_the_profile_binding | yes — red on ae4972ff8 with the repair tests, green on 84c24bd03 (orchestrator, 2026-12-08) | disagree — The receipt version is now 2 and older receipts are refused. |
| L1-11 | MINOR | MAINT | base | docs/WORKFLOW.md, the earlier foreign-environment rule section | The same governance document still carries the blanket rule that every foreign call gets an environment built from the allow-list and never the caller's, while the new paragraph a page later declares the caller's selected profile the one deliberate pass-through. Only the runner's own header docstring was amended with the exception; the older absolute sentence in the workflow document was left standing, so a maintainer reading that section is told the opposite of what the code now does. | glm-5.3-flash | rejected — duplicate of L1-3 |  | disagree — The earlier workflow sentence now includes the exception. |
| L1-12 | MINOR | MAINT | base | tests/test_stage2_research_availability.py `test_relative_profile_resolves_at_runner_start`; tests/test_stage2.py `selected_profile` helper | The expected profile path is computed from the test process's import-time working directory (the captured startup constant imported in the test process), so the assertions hold only while the code under test and the test suite share one startup directory. Run from a different directory, the test either fails or passes for the wrong reason, and it never exercises the runner's own startup-directory semantics as a separate process would see them; the outcome depends on where the suite is invoked from, not on the child's behavior. | glm-5.3-flash | fixed — tests/test_stage2_research_availability.py::test_relative_profile_resolves_at_runner_start | no — the test now takes the path from the start directory; green before and after | disagree — The relative-path test explicitly sets the startup directory and checks the value received by the probe; the claimed different-directory failure is not demonstrated. |
| L2-1 | MAJOR | MAINT | fix-r1 | scripts/stage2.py:1090-1098 | A `CLAUDE_CONFIG_DIR` that names no existing directory is discovered only when the call's environment is built — after the runner has already written the call's audit line (`Stage-2 call, …: implement · attempt 1 · route … · leak check clean over N files, …`) into `findings.md` or `research.md`. The verb then exits 2 and the durable artefact keeps a line claiming a call that never started; the availability probe leaves the same stale line in its audit list. Validate the selected profile once before any call is recorded (at preflight), so no attempt line can name a call that did not start. | qwen3.8-flash | fixed — tests/test_stage2.py::test_missing_profile_refused_before_the_call_line | yes — tests/test_stage2.py::test_missing_profile_refused_before_the_call_line | disagree — Preflight now validates the profile, and the test checks that neither a work-call line nor a probe audit entry is recorded for a missing profile. |
| L2-2 | MAJOR | SPEC | fix-r1 | docs/WORKFLOW.md:1544-1551 | The safety claim the pass-through rests on is contradicted by the measurement it cites. Row A2 of that table shows the caller's logged-in profile **does** hold a reachable instruction file ("yes — the model quoted the first heading of the maintainer's personal instructions"), while the same file's `Not measured` line states "neither profile used here has one in a logged-in state". And with the runner's flags the profile still changes the start state — 18 skills / **5** agents with the caller's profile (B2) against 18 / **4** with an empty directory (B) — so "only the built-in skills and agents remained" does not follow from the table; the only pair that would isolate the profile's contribution (B2 vs B) also differs in authentication state, so no pair is controlled. Re-measure with a logged-in profile that has an instruction file, or replace the sentence with what was actually seen. | qwen3.8-flash | fixed — not a test — The workflow records the observed profile differences and the measurement limits. | no — not a test | disagree — The workflow now states the measured results and the uncontrolled difference between the compared profiles. |
| L2-3 | MAJOR | SPEC | fix-r1 | plans/changes/runner-caller-profile/findings.md | The run's final recorded attempt is `rejected`, and its recorded cause is the ruff error `scripts/stage2.py:1081:30: PTH111 os.path.expanduser() should be replaced by Path.expanduser()`. The delivered tree has `Path(raw).expanduser()` at that exact line, so a change was made after the last recorded attempt — and neither `findings.md` nor `plan.md` names it, its route, its model or its leak check, and no check is recorded green on the resulting head. Every recorded attempt also says `docs-links` exited 1 and `markdownlint` exited 1. As it stands the audit trail and the code disagree: no accepted attempt produced this tree, and the Definition of Done's `make verify` green is recorded only for the 2026-12-05 implement, not for anything after the review loop. | qwen3.8-flash | fixed — not a test — findings.md and plan.md record the hand change and the green make verify 684875 (88b967f9a, by the orchestrator) | no — not a test (docs) | disagree — The plan now records the hand repair and its verification, followed by a later accepted repair with full verification. |
| L2-4 | MAJOR | MAINT | fix-r1 | docs/WORKFLOW.md:1534-1543 | The decision and the new paragraph accept exactly one consequence of the pass-through — the shared usage limit. What the change also does is hand headless `claude -p` calls the configuration directory of the session that is **still running interactively**: Claude Code keeps account state, caches and history under its config directory, and `--no-session-persistence` bounds the session file only, not what the client otherwise writes there. Nothing in `spec.md`, in the 2026-12-08 measurement or in the tests states or checks what a runner call writes into the caller's live profile, or that concurrent use was observed to be harmless. Name the shared state in the paragraph (or record it as measured), because a maintainer who hits a corrupted or hijacked profile after a night run has nothing to trace. | qwen3.8-flash | fixed — not a test — The workflow names the shared profile state and its unmeasured concurrent use. | no — not a test | disagree — The workflow now names possible shared state and says concurrent reads and writes were not measured. |
| L2-5 | MINOR | SPEC | fix-r1 | plans/changes/runner-caller-profile/plan.md | Two user-visible behaviours the implementation and `docs/WORKFLOW.md:1543-1544` promise are in no acceptance criterion: a leading `~` is expanded, and a value naming no existing directory stops every Claude verb with a refusal naming the path. Neither test appears in `plan.md`'s criterion ledger, so the ledger maps ten criteria to tests while the shipped refusal maps to nothing. A reader of `spec.md` alone cannot learn that a stale or unexpanded `CLAUDE_CONFIG_DIR` now ends a run instead of being passed through; state it as a criterion or drop the behaviour. | qwen3.8-flash | fixed — not a test — The criterion ledger names both decision guards. | no — not a test | disagree — The refusal and tilde expansion are additional behavior, but the row does not establish a violated criterion or a concrete correctness fault. |
| L2-6 | MINOR | MAINT | base | scripts/stage2_research_run.py:1806 | The finder-structure version check starts `claude --version` through a bare `subprocess.run` with no `env`, so that one Claude process inherits the caller's entire environment with `CLAUDE_CONFIG_DIR` unresolved — a relative value or a literal `~/…` reaches it verbatim, and no profile-directory check applies to it. `docs/WORKFLOW.md` calls the profile "the one deliberate pass-through" of an allow-listed environment and `scripts/stage2.py`'s module docstring repeats it, while the new guard test exempts only Pi's catalog refresh and listing, so the only Claude child outside `subscription_claude_env()` is the one no assertion looks at. Either build its environment the same way or name it as a second exception. | qwen3.8-flash | fixed — tests/test_stage2.py::test_finder_version_check_gets_the_resolved_profile | yes — tests/test_stage2.py::test_finder_version_check_gets_the_resolved_profile | disagree — The version check now uses the subscription Claude environment builder. |
| L2-7 | MINOR | MAINT | fix-r1 | docs/WORKFLOW.md:1550-1551 | The new paragraph breaks its own rule mid-sentence: the closing citation of one sentence and the first words of the next share a line — ``(`plans/changes/runner-caller-profile/research.md`). The explore availability receipt binds that resolved profile beside`` — so the receipt binding, a distinct promise, reads as the tail of the measurement citation in a document whose paragraphs otherwise wrap at a fixed width. | qwen3.8-flash | fixed — not a test — The receipt sentence starts on its own line. | no — not a test | disagree — The receipt sentence is now in a separate paragraph; the reported wrapping was also a style issue. |
| L2-8 | MINOR | MAINT | base | plans/changes/runner-caller-profile/research.md | Both artefacts paste model output verbatim where they should carry its content: `research.md` keeps the explorer's cover letter to the orchestrator, including a path inside the change folder, as a heading-level sentence of the record; `findings.md` keeps captured pytest output with this machine's absolute temporary paths and account name (`/private/var/folders/44/…/pytest-of-mikypiky/…`) and an unrelated demo table row inside the captured string. A maintainer reading these files cannot reproduce them and gets no signal about what actually failed; trim the paste to the failing assertions. | qwen3.8-flash | fixed — not a test — The explorer cover letter was removed from the research record. | no — not a test | disagree — The row identifies presentation and reproducibility concerns, not a concrete correctness fault or a failed gate. |
| L3-1 | MINOR | SPEC | fix-r2 | docs/WORKFLOW.md:1537 | The prose states runner calls "share its usage limit, account state, caches and history with the live interactive profile" as a fact, but the measurement recorded at lines 1541–1544 only confirmed that login works and that one profile-sourced agent appeared under the flags; caches and history were never probed. The same paragraph concedes "its concurrent use and writes were not measured," so the preceding claim is stated stronger than the evidence supports. A maintainer reading the rule would believe the profile's caches and session history flow into every runner call. | qwen3.7-plus | fixed — not a test — the sentence states the shared usage limit as fact and the rest as not measured (e102f1564, by the orchestrator) | no — not a test (docs) | disagree — The workflow now describes shared state as possible and unmeasured. |
| L3-2 | MINOR | MAINT | repair | scripts/stage2_research_run.py:1810 | `check_claude_finder_version` now passes `env=self.runner.subscription_claude_env()` to the `claude --version` subprocess, replacing the previous behaviour of inheriting the parent's full environment. The version check is neither a subscription work call (criterion 1), a swarm call (criterion 2), nor the availability probe (criterion 3); it is a prerequisite gate that only needs `claude` on PATH. The change is not required by any acceptance criterion and narrows the version check's environment to the allow-list. If a host installation of Claude Code relies on an env var the allow-list does not carry, the version gate fails before any finder runs. | qwen3.7-plus | rejected — Deliberate: loop row L2-6 asked that the one Claude child outside subscription_claude_env get the same environment; the allow-list carries PATH, which is all the version gate needs. An installation that needs another variable is a change of the allow-list, not of this call. |  | disagree — No specific required environment variable or failing host installation is identified. |

Rounds run: 3

Record digest: sha256:42027eafff3734dbf6937cd5a7142944716b6723812da5b6ebc0cd505b2b7b32

Record identity: sha256:ca118905ae5568d407d0ff39ea7b39f0cca0012ef94a7d8d2a16dce85dec7f82

Loop state: {"availability": {"checked_at": "2026-12-05T06:22:12+00:00", "failed": {"deepseek-v4-pro": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "glm-5.3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "grok-4.7": "pi call failed: exit 1: opencode-go API error (403): {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy4-flash-free": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model hy4-flash-free isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "hy4-preview": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "kimi-k2.7-code": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model kimi-k2.7-code isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "kimi-k3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}", "qwen3.8-max": "pi call failed: exit 1: 403 {\"type\":\"error\",\"error\":{\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "glm-5.2": "absent from the fresh provider catalog", "hy4": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": []}, "consumed": ["flash", "rung:qwen3.8-flash", "rung:qwen3.7-plus"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-05T06:16:51+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796451410687, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: hy4, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen4-max.
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> Notice: the data terms of glm-5.3-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.8-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of gpt-6-luna expire on 2026-12-14 (6 days left).
> Notice: the data terms of claude-haiku-5-5 expire on 2026-12-14 (6 days left).
> Notice: the data terms of minimax-m3 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (6 days left).
> Notice: the data terms of glm-5.3 expire on 2026-12-14 (6 days left).
> Notice: the data terms of hy3 expire on 2026-12-14 (6 days left).
> Notice: the data terms of hy4-preview expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.8-max expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k3 expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k2.7-code expire on 2026-12-14 (6 days left).
> Notice: the data terms of grok-4.7 expire on 2026-12-14 (6 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (6 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (6 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (6 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> Notice: the data terms of glm-5.3-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.8-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of gpt-6-luna expire on 2026-12-14 (6 days left).
> Notice: the data terms of claude-haiku-5-5 expire on 2026-12-14 (6 days left).
> Notice: the data terms of minimax-m3 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (6 days left).
> Notice: the data terms of glm-5.3 expire on 2026-12-14 (6 days left).
> Notice: the data terms of hy3 expire on 2026-12-14 (6 days left).
> Notice: the data terms of hy4-preview expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.8-max expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k3 expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k2.7-code expire on 2026-12-14 (6 days left).
> Notice: the data terms of grok-4.7 expire on 2026-12-14 (6 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (6 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (6 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (6 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

<!-- End of released loop record -->

Stage-2 call, 2026-12-08: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 7045 commits, 12 rules.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 7046 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/runner-caller-profile/plan.md, plans/changes/runner-caller-profile/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 7055 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | MAINT | fix-r2 | scripts/stage2.py:2011 | A nonexistent `CLAUDE_CONFIG_DIR` stops every operation that uses preflight, including a Codex phase-6 review and a Pi review loop. Those operations do not need a subscription Claude profile, so a stale profile path now blocks unrelated work. | Codex | fixed — tests/test_stage2.py::test_missing_profile_directory_stops_only_claude_calls | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_stage2.py::test_other_children_do_not_inherit_claude_profile — fault: adds `CLAUDE_CONFIG_DIR` to the shared environment allow-list, exposing it to non-Claude children — catches without switch: yes; the recorded child environments are checked for the variable.
> Guard evidence: tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags — fault: removes `--safe-mode` from Claude work, probe and research-seat commands — catches without switch: yes; the test checks each constructed command for the flag.

Reviewed commit: b2be94407c99688d2db61cda344ad5969f283552

Phase 6 verdict: codex 01a25732-6c6d-7e72-8649-4df462732d8b, 2026-12-08
Reviewer session: codex 01a25732-6c6d-7e72-8649-4df462732d8b — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 7057 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +0 -1
> - `tests/test_stage2.py` +16 -0
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/runner-caller-profile/plan.md, plans/changes/runner-caller-profile/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 107 lines of this gate left out …]
> ........................................................................ [ 95%]
> ........................................................................ [ 96%]
> ........................................................................ [ 97%]
> ........................................................................ [ 97%]
> ........................................................................ [ 98%]
> ........................................................................ [ 99%]
> .....................                                                    [100%]
> =================================== FAILURES ===================================
> ______________ test_missing_profile_refused_before_the_call_line _______________
> [gw5] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-_i9n1uud/pytest-of-mikypiky/...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10d0bfdd0>
>
>     def test_missing_profile_refused_before_the_call_line(world: World, monkeypatch: pytest.MonkeyPatch) -> None:
>         from scripts import stage2_availability
>     
>         monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(world.root / "missing-profile"))
>         successful_implementation(world)
>         before = world.text()
>         assert world.run("implement", "demo", "--stage2-off", "unavailable") == 2
> >       assert world.text() == before, "a call was recorded before profile validation"
> E       AssertionError: a call was recorded before profile validation
> E       assert '---\ntitle: ...s, 1 rules.\n' == '---\ntitle: ... open | — |\n'
> E         
> E         Skipping 617 identical leading characters in diff, use -v to show
> E           open | — |
> E         + 
> E         + Stage-2 call, 2026-12-08: implement · attempt 1 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason unavailable · leak check clean over 34 files, 3 commits, 1 rules.
>
> tests/test_stage2.py:2531: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 34 files, 3 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> preflight: implement · document gates over the starting tree, before any model call; result: green; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report)
> refused: CLAUDE_CONFIG_DIR selects the Claude profile /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/verify-run-_i9n1uud/pytest-of-mikypiky/pytest-1/popen-gw5/test_missing_profile_refused_b0/repo/missing-profile, which is not an existing directory; no subscription Claude call starts on it. Name an existing profile directory or unset the variable.
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=57857) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:29297: DeprecationWarning: This process (pid=57861) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_missing_profile_refused_before_the_call_line
> 1 failed, 7923 passed, 17 skipped, 6 warnings in 1182.95s (0:19:42)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 76445 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/runner-caller-profile/attempt-1-20261208T195138514406Z-a150b8f4.md
> ````

Stage-2 call, 2026-12-08: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1414 files, 7061 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/runner-caller-profile/plan.md, plans/changes/runner-caller-profile/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1414 files, 7107 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
> 
> Guard evidence: tests/test_stage2.py::test_other_children_do_not_inherit_claude_profile — fault: adding `CLAUDE_CONFIG_DIR` to the shared environment allow-list exposes the caller’s profile to non-Claude children — catches without switch: yes.
> 
> Guard evidence: tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags — fault: removing `--safe-mode` from Claude work, probe and research-seat commands — catches without switch: yes.

Reviewed commit: 35afde46e83240747ede6836cc431dc8eb9d8c83

Phase 6 verdict: codex 01a257d9-c741-7330-9ce2-82b61679ec66, 2026-12-08
Reviewer session: codex 01a257d9-c741-7330-9ce2-82b61679ec66 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1490 files, 7157 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.
> 
> Guard evidence: tests/test_stage2.py::test_other_children_do_not_inherit_claude_profile — fault: adding `CLAUDE_CONFIG_DIR` to the shared environment allow-list exposes the caller’s profile to non-Claude children — catches without switch: yes; the test checks their recorded environments.
> 
> Guard evidence: tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags — fault: removing `--safe-mode` from Claude work, probe and research-seat commands — catches without switch: yes; the test checks each command for the flag.

Reviewed commit: 62d8e35e424688fba6b90672ea62f5bc87ccdb53

Phase 6 verdict: codex 01a25895-2e28-7233-932e-ab102d3a0860, 2026-12-09
Reviewer session: codex 01a25895-2e28-7233-932e-ab102d3a0860 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1490 files, 7167 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| R1 | MAJOR | SPEC | criterion 1, 2, 3 | scripts/stage2.py:1092; scripts/stage2_availability.py:601, :744; scripts/stage2_research_run.py:1516 | When `CLAUDE_CONFIG_DIR` names a nonempty path whose directory does not yet exist, the runner refuses subscription work calls, research seats and availability preparation instead of passing the selected absolute path. The specification requires these calls to receive every nonempty selected path and does not require the directory to exist. Mechanism: nonexistent-profile-refusal; Choke point: caller_claude_profile (criteria 1–3) | Codex | rejected — deliberate: the refusal of a profile path that is no existing directory was taken from the review loop (rows L1-2 and L1-9) so that a mistyped path cannot silently start a fresh, logged-out profile; the refusal names the path. The spec did not ask for it; the deviation is reported to the maintainer in the handover of 2026-12-09 | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_stage2.py::test_other_children_do_not_inherit_claude_profile — fault: adds `CLAUDE_CONFIG_DIR` to the foreign environment allow-list, exposing the caller’s profile to other children — catches without switch: yes.
> Guard evidence: tests/test_stage2_research_availability.py::test_every_claude_call_carries_the_isolation_flags — fault: removes `--safe-mode` from the constructed work call, probe and research-seat commands — catches without switch: yes.

Reviewed commit: dfc5682523b0a0a01e5156314360076e4e849814

Phase 6 verdict: codex 01a25a27-1453-7113-abd1-358e9fe55613, 2026-12-09
Reviewer session: codex 01a25a27-1453-7113-abd1-358e9fe55613 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
