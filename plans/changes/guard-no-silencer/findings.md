---
title: "Findings — guard-no-silencer"
category: findings
status: draft
implementation_status: none
date: 2026-11-30
created: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-12-03
supersedes: null
superseded_by: null
bead: coding-harness-5ane.23
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-30"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — guard-no-silencer

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6265 commits, 12 rules.

Stage-2 call, 2026-11-30: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6266 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-30

Spec fingerprint: sha256:ff395a0be156d92873b05816e007be51b3f7d4071de8b69f6d80ce91326902cb

Spec review commit: 367bfed5e0ffe9ee6b4ce5b544ed4eb88fb313a7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | BLOCKER | SPEC | base | spec.md, AC4; Non-goals ("Changing the guard policy or host protocol"); Open decisions ("do not change the rule text") | [AMBIGUITY] AC4 says "fails closed with exit 2 and a reason on standard error", and this reads two ways for the Claude Code guard. Reading A is literal, as RB-H2 is worded: every guard exits 2 with the reason on stderr. Today the Claude Code adapter answers malformed or unreadable input with exit 0, a JSON `permissionDecision: deny` on stdout and empty stderr (scripts/agent_policy_hooks.py:171–183). tests/test_agent_policy.py:794–804 pins `returncode == 0` for the input `{broken`. Under A, AC4 is red today, and making it green changes the host-protocol answer the Non-goals exclude and breaks that pinned test, so the stop clause fires. Reading B takes "fails closed" to mean a deny in the host's own form. Under B the Claude Code guard passes today, but RB-H2's "Exit 2 … stderr" clause stays unmeasured for that host. AC6 counts that as a refutation, and the Open decisions forbid rewording it away. Which reading holds decides whether the change can land at all. | Opus | in spec | — |
| S-2 | BLOCKER | SPEC | base | spec.md, AC4 ("missing interpreter"); Non-goals; Protected areas ("Held paths") | [AMBIGUITY] Neither current guard fails closed when its interpreter is missing. The registrations run `python3 "$CLAUDE_PROJECT_DIR/scripts/agent_policy_hooks.py" claude-code` and `${HARNESS_PYTHON:-…} scripts/agent_policy_hooks.py antigravity` (scripts/agent_policy.py:608–626). With no interpreter the shell exits 127. Claude Code treats that as a non-blocking error and runs the tool. AC4 can only pass if `REGISTRATIONS` gets a different command and the held `.claude/settings.json` and `.agents/hooks.json` are rendered again. Reading A: changing a registration command is neither "guard policy" nor "host protocol", so it is in scope, which contradicts research.md's "no product code under scripts/ needs to change". Reading B: it is a guard change that the Non-goals and the held-path rule exclude, so the stop clause fires. The spec also does not say how the test makes the interpreter missing (a PATH without python3, an HARNESS_PYTHON that does not exist, …), so the case that would refute AC4 is not fixed. | Opus | in spec | — |
| S-3 | MAJOR | SPEC | base | spec.md, Non-goals (stop clause); AC6; Definition of Done | The spec does not say what lands if the stop clause fires for only one of the three rules, which S-1 and S-2 make likely for RB-H2. RB-H1, RB-H2 and RB-H3 share the single valve `hook-behaviour-tests`. It becomes due as soon as `def test_no_guard_is_registered_with_a_silencer(` exists (scripts/ramp_valves.py:177, 272), so RB-H1 cannot be raised alone while RB-H2 and RB-H3 stay behind that valve. The implementer would have to choose an outcome the spec never names: hold back the silencer test and land nothing, split the valve and point RB-H2/H3 at a new valve or enforcer, or something else. AC6 and the Definition of Done have no partial form. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | base | spec.md, AC5 ("its matcher names tools"; "an applicable tool omitted from the registration") | [AMBIGUITY] "Applicable tool" has no reference set. Reading A: every tool the shared check has a rule for. `decide_tool` decides Omnigent tools such as `mcp__omnigent__sys_os_write` and `mcp__omnigent__sys_advise_models` (scripts/agent_policy.py:114–174). The matchers `Bash\|.*merge_pull_request` and `run_command\|.*merge_pull_request` never send those tools to the guard, so AC5 is red today, and fixing it means registering more tools, which is a Non-goal. Reading B: only the shell tool and the merge tools, so AC5 is green today. A second gap: the spec does not say whether a wildcard alternative such as `.*merge_pull_request` "names tools" or whether only literal tool names count. Under the literal reading both current matchers fail. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC3; Open decisions ("check report-hook registration commands separately") | [AMBIGUITY] It is unclear which report-hook registrations count as "registered". Reading A: only those in the same files as a guard registration, i.e. the `SessionStart` entries in `.claude/settings.json` and `coding-harness-start` in `.agents/hooks.json`. Reading B: every tracked report-hook registration, including `tools/claude-code/settings.json`, whose SessionStart, UserPromptSubmit and Stop hooks are installed into ~/.claude. A silencer planted there fails the test only under B. Separately, "suppressing its output or failure" covers more than the two named silencers and is not defined. Whether `>/dev/null 2>&1`, `&>/dev/null`, `\|\| :` or `; exit 0` count is left to the implementer, so the spec gives no input that would refute AC3. The spec also does not say which test carries AC3, or whether the special run plants faults in report-hook registrations. | Opus | in spec | — |
| S-6 | MINOR | SPEC | base | spec.md, AC1, AC2 ("invoked guard script"); Definition of Done ("each planted silencer") | [AMBIGUITY] Reading A: the invoked guard script is only the file the registration command names, `scripts/agent_policy_hooks.py`. Reading B: it also includes the modules that script loads to decide (`scripts/agent_policy.py`, `scripts/merge_guard.py`, `scripts/omnigent_policy.py`). A `2>/dev/null` planted in `scripts/agent_policy.py` fails the test under B and passes under A, so the special run in the Definition of Done needs different plants under each reading. Likewise, "either prohibited silencer" may mean only the two literal strings or also variants such as `2> /dev/null` and `\|\|true`. A plain substring check lets those variants pass. | Opus | in spec | — |
| S-7 | MINOR | SPEC | base | spec.md (whole); research.md, "What is unclear" item 2 | The spec says nothing about the due-check test that the bead topic and scripts/ramp_valves.py:21–22 and :172 name: `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open`. That test does not exist. The implementer must decide whether to write it, correct the script's text, or leave both. The Definition of Done's file-list check then cannot tell whether a change to `tests/test_ramp_valves.py` is in scope. | Opus | in spec | — |
| S-8 | MINOR | SPEC | base | spec.md, Definition of Done ("Special run … at the reviewed commit"); Protected areas ("Held paths are edited only by the orchestrator") | The spec does not decide what form the planted-fault evidence takes (research.md, "What is unclear" item 5). One option is that the named test reads only the live tree. Then the special run has to edit `.claude/settings.json` and `.agents/hooks.json`, which the Protected areas reserve for the orchestrator. The other option is that the test takes a root or fixture, so faults are planted in a copy. The spec also does not say where the result of the run is recorded, or which commit "the reviewed commit" means: the base of this spec review or the head reviewed in phase 6. | Opus | in spec | — |

Stage-2 call, 2026-12-03: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1394 files, 6507 commits, 12 rules.

Stage-2 call, 2026-12-03: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1394 files, 6512 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-03

Spec fingerprint: sha256:8a10e5973f070eadb1c306014b19219e5520f6c247fbfd95b7d1729ee43d985c

Spec review commit: 3635c8a45b05f11892a06a71fc4ec4aea3548dff

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-9 | MAJOR | SPEC | base | spec.md, scope paragraph ("Report commands are …"); AC3; AC8 ("unmeasured clause") | The list of report commands leaves out `.codex/hooks.json`. That file is a tracked registration file with four report hooks (SessionStart, UserPromptSubmit, PreCompact and PostCompact, each running `tools/bd codex-hook …`), and `tests/test_hooks_registered.py:52–55,145–148` counts it as one of the four hook hosts. The `statusLine` command in `tools/claude-code/settings.json` also reports session information, which arguably fits the Terms definition of a report hook, and it is not listed either. A silencer planted in either one passes every check the spec names. AC8 then cannot be met: it raises RB-H1, including the clause "Report-Hooks werden nicht stummgeschaltet", to level 4 with no unmeasured clause. The implementer must decide alone whether to widen the report scope, mark that clause as only partly enforced in the proposal, or claim coverage the test does not have. | Opus | in spec | — |
| S-10 | [AMBIGUITY] MAJOR | SPEC | base | spec.md, Terms ("Guard is a registered PreToolUse policy hook"); AC5 ("lacking parser delegation"); scope paragraph | "Guard" reads two ways. Reading A: every PreToolUse registration in `.claude/settings.json` and `.agents/hooks.json` is a guard. Reading B: a registration is a guard only if its command runs `scripts/agent_policy_hooks.py` (the `_is_ours` sense, scripts/agent_policy.py:637). Take a temporary copy with a second PreToolUse group whose command is `grep -q 'rm -rf' && exit 2 \|\| true`. Under A, that group fails the silencer check, the delegation check and the `grep` check. Under B it is not a guard, so it passes all three. AC5's refutation "lacking parser delegation" can only be built under A: under B, a registration without delegation is by definition outside the check, so that half of AC5 cannot go red. Under A, any later PreToolUse hook that is not the policy hook also fails the test. | Opus | in spec | — |
| S-11 | [AMBIGUITY] MAJOR | SPEC | base | spec.md, AC4; scope paragraph ("The applicable tool-name unions are …") | AC4 reads two ways. Reading A: the matcher must equal its host's union string exactly (`Bash\|.*merge_pull_request` or `run_command\|.*merge_pull_request`). Reading B: the matcher must cover the shell and merge tool names and have no argument part, but may otherwise vary. The planted matchers `.*merge_pull_request\|Bash` (reordered), `Bash\|Write\|.*merge_pull_request` (widened) and `.*` (matches every tool) are rejected under A and pass under B. Under B the spec does not define what makes a matcher "argument-dependent". Host matchers are regexes over the tool name only, so the shape that counts (permission-rule syntax such as `Bash(git push*)`, whitespace, parentheses) is left open. It also does not name the concrete merge tool names the wildcard must be tested against. So under B the implementer chooses both the rule and the planted fault that is supposed to refute it. | Opus | in spec | — |
| S-12 | [AMBIGUITY] MAJOR | SPEC | base | spec.md, AC8 and AC9 ("the decision pull request"); Protected areas; Definition of Done ("The pull request …", "as shown by the pull request's file list") | AC8 and AC9 say "the decision pull request", the Definition of Done says "the pull request", and this reads two ways. Reading A: this change's own pull request is the decision pull request, and the maintainer applies the proposed `docs/governance/regelwerk.md` edit on it before merging. Its file list then contains a protected file, so the Definition of Done's file-list check refutes the change's own completion. Reading B: this pull request is an ordinary one, because it changes no human-decided file (docs/WORKFLOW.md:475–486), and the edit comes later in a separate decision pull request. This pull request then closes `coding-harness-5ane.23` while RB-H1 and RB-H3 are still at level 2 and still name `Ramp:hook-behaviour-tests`. That valve now waits only for the RB-H2 test, so no open bead and no valve condition tracks the outstanding RB-H1/RB-H3 raise; only the shared 2026-12-31 deadline remains. The readings differ in the pull request's title, label and template, in who opens which pull request, and in whether the raise is tracked at all. | Opus | in spec | — |
| S-13 | MINOR | SPEC | base | spec.md, AC6 | AC6 fixes the valve's target and deadline but not its description, which today reads "RB-H1/H2/H3: guards fail closed, matchers are tool names, no silencers" (scripts/ramp_valves.py:275). If the text is kept, after the valve is pointed at the deferred test `scripts/ramp_valves.py` reports RB-H1 and RB-H3 as still missing and due once the RB-H2 test exists. If the text is narrowed to RB-H2, it no longer matches the RB-H1 and RB-H3 rows, which keep naming this valve until the maintainer applies the proposal. The implementer has to pick one, and neither choice can turn AC6 red. | Opus | in spec | — |
| S-14 | [AMBIGUITY] MINOR | SPEC | base | spec.md, AC7 ("the stale reference", singular); Open decisions ("stale due-test references", plural) | AC7 reads two ways. Reading A: only the comment at scripts/ramp_valves.py:171–174 that names `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` is removed. Reading B: the module docstring at scripts/ramp_valves.py:21–22 ("`tests/test_ramp_valves.py` fails as soon as a valve is due and still open") is corrected too. That docstring names no test function but makes the same false claim. Under A, AC7's refutation ("the stale test name remaining") is met while the docstring still sends readers to a file that checks nothing of the kind. | Opus | in spec | — |
| S-15 | [AMBIGUITY] MINOR | SPEC | base | spec.md, scope paragraph ("Prohibited forms include …"); AC2 ("a specified spacing or suppression variant") | "Include" reads two ways. Reading A: the eight listed forms plus whitespace variants are a closed list, matched as text. Then `\|\| exit 0`, `2>&-` and `; true` pass, and a mention in a comment or docstring of the Python guard code fails the test. Reading B: "include", together with AC2's "suppression variant", also covers equivalent suppressions, including Python ones in guard code (`subprocess.DEVNULL`, `contextlib.suppress`, `except …: pass`). Under B, AC1 is red today unless an exemption is decided, because `scripts/omnigent_policy.py:475` runs `with contextlib.suppress(OSError):`. Under A that same code passes. | Opus | in spec | — |

Stage-2 call, 2026-12-03: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1394 files, 6514 commits, 12 rules.

Stage-2 call, 2026-12-03: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1394 files, 6518 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-03

Spec fingerprint: sha256:f55b3f6095219966e8522f4f1e4f60198fd810cb43fd2da731770c963e1e8fff

Spec review commit: ab932682b659f328b9af4f4e10751fb2e6d8f3ad

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-16 | [AMBIGUITY] MAJOR | SPEC | base | spec.md, criterion 2 and the guard-surfaces paragraph ("shell or subprocess invocations in" the four modules) | Two readings of which Python text is scanned. Reading A: only the arguments of subprocess or `os.system`-style calls. None of the four modules contains such a call today, so the live code half of the check examines an empty set, and a silencer in a command string bound to a variable or held in a table (the `REGISTRATIONS` commands at `scripts/agent_policy.py:613` and `:623`) passes. Reading B: every string literal except docstrings. That catches those strings, but it also rejects policy data that only names `\|\| true` as text to recognise. A fault planted in `REGISTRATIONS` fails the check under B and passes under A. `decisions.md` supports both: S-6 says "shell strings/subprocesses", S-15 says "shell/subprocess invocations". | Opus | open | — |
| S-17 | MINOR | SPEC | base | spec.md, criteria 6, 8 and 9; Protected areas; Definition of Done | The spec does not say what holds if the pull request merges without the maintainer's rule-set edit. Criteria 8 and 9 test only that the proposal is presented, and the Definition of Done does not require the edit. In that state every criterion passes and the bead closes, while RB-H1 and RB-H3 stay at level 2 behind a valve whose description calls them enforced. Nothing asks for the raise until that valve falls due for RB-H2, at the latest 2026-12-31. The two previous raises had a test on the rule row (`tests/test_agents.py:374`, `tests/test_hooks_registered.py:1061`). The same test here would be red on every automated head, so the builder must choose without guidance from the spec. | Opus | open | — |
| S-18 | MINOR | SPEC | base | spec.md, Definition of Done, last item, against Protected areas | The last commit must carry `Closes-Bead: coding-harness-5ane.23`, but the maintainer applies the rule-set edit on the same pull request after the automated commits, so the maintainer's commit becomes the last one. The spec does not say whether that commit must carry the trailer or whether the last automated commit is meant. If only the automated commit carries it, the item fails as written, although the bead still closes on merge. | Opus | open | — |

Stage-2 call, 2026-12-03: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1400 files, 6527 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1401 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1401 files, 6531 commits, 12 rules.

Runner restoration, 2026-12-03: repair · attempt 1 · route codex — lifecycle fields: plans/changes/guard-no-silencer/plan.md, plans/changes/guard-no-silencer/spec.md — unchanged

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1401 files, 6540 commits, 12 rules.

Stage-2 call, 2026-12-03: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1401 files, 6547 commits, 12 rules.

Runner restoration, 2026-12-03: repair · attempt 1 · route codex — lifecycle fields: plans/changes/guard-no-silencer/plan.md, plans/changes/guard-no-silencer/spec.md — unchanged
