---
title: "Findings — read-only-agents-no-shell"
category: findings
status: draft
implementation_status: none
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-11-28
updated: 2026-12-03
supersedes: null
superseded_by: null
bead: coding-harness-5ane.22
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-28"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — read-only-agents-no-shell

Stage-2 call, 2026-11-28: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1320 files, 6153 commits, 12 rules.

Stage-2 call, 2026-11-28: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1323 files, 6154 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-28

Spec fingerprint: sha256:4611e555a9f25fcf0aeb9ce77db2345ebdf9a3edf328b7bdb89a8eaf13913b41

Spec review commit: 22b3446b990e91dc6457488ff2f0fe68e25e8115

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | Protected areas; Definition of Done; `scripts/ramp_valves.py` `REGEL_VENTILE["agents-tool-scopes"]` | The spec does not say what happens to the valve entry. Once the test exists, `_enforcer_exists` makes the valve due. `python3 scripts/ramp_valves.py` (the `ramp-valves` gate in verify) then exits 1 as long as the entry stays in `REGEL_VENTILE`. If the rule row stops naming `Ramp:agents-tool-scopes` while the entry stays, `tests/test_regelwerk.py::test_every_named_ramp_exists_and_no_valve_is_orphaned` fails. So "make verify green" needs a change to `scripts/ramp_valves.py`: remove the entry, point it at a different enforcer, re-date it, or add a new valve with a name and deadline for the shell-scope and deny clauses. The spec names none of these and does not list the file, so the implementer would pick one silently, including a deadline that only the maintainer has set so far. The research relies on `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open`, which does not exist in the tree. | Opus | in spec | — |
| F-2 | [AMBIGUITY] | SPEC | base | AC 1–3; Terms | "Valid tool list" has two readings. (a) Denylist: any list without the names Bash, Write and Edit passes, as AC 1 is worded. Then `MultiEdit`, `NotebookEdit`, `Task`, an `mcp__*` tool, or a scoped `Bash(git status:*)` under exact-name matching all pass next to Read, Grep and Glob. (b) Allowlist: exactly Read, Grep and Glob, as `_assert_tools` in `tests/test_explorer_reviewer_agents.py` requires and AC 3's fixture suggests. Then any added tool fails, harmless or not. "Malformed" is not defined either (empty value, `[]`, lowercase `bash`, YAML list vs comma string), so AC 2's refutation case cannot be built without choosing one. | Opus | in spec | — |
| F-3 | [AMBIGUITY] | SPEC | base | AC 4; DoD "Special runs"; Protected areas | Where the planted shell lives has two readings. (a) A branch commit adds `Bash` to a real `.claude/agents/<name>.md`, the red run is shown, and a later commit reverts it. "The same enforcer" and "with its commit in the pull request body" point this way. But it edits agent definitions, which Protected areas says are not changed, and that edit stays in the PR history even though the net file list is clean. (b) The mutation is a fixture inside the test, a temporary copy of an identified agent with `Bash` added, run through a helper the named test also calls. No agent file is touched. But then "its commit" is just the test commit, and "the same enforcer" means a shared helper, not `test_read_only_agents_have_no_bash` itself, which reads only the live directory. | Opus | in spec | — |
| F-4 | [AMBIGUITY] | SPEC | base | Open decisions, Option 1; Protected areas ("exact proposed change") | It is unclear what "Teilprüfung ausweisen" changes in the rule row, which has one level and one enforcer cell. (a) RB-A2 goes to level 4, names the test and carries a written "partial" note. The shell-scope and deny clauses then sit at level 4 with no enforcer, which `tests/test_regelwerk.py` cannot detect and which contradicts "ohne mehr Schutz zu behaupten". (b) RB-A2 stays at level 2 and names the test plus a new dated `Ramp:` for the remaining clauses. That needs the new valve from F-1. (c) RB-A2 is split into two rows, with the remaining clauses under a new ID; family numbering must stay gap-free. A maintainer who answers "ok" does not know which of these diffs they are approving. | Opus | in spec | — |
| F-5 | [AMBIGUITY] | SPEC | base | DoD bullets 1, 3 and 4 | Where the maintainer's edit of `docs/governance/regelwerk.md` lands has two readings. (a) In this PR: the file list then contains the protected file, so bullet 3 ("as shown by the pull request file list") cannot show it untouched. The commit carrying `Closes-Bead` must then come after the maintainer's commit, or be that commit. (b) In a separate PR: whichever merges first is red. A rule at level 4 naming a missing test fails `test_rules_at_level_three_or_higher_name_an_existing_enforcer`, and a test landing first turns the ramp-valves gate red. | Opus | in spec | — |
| F-6 | MAJOR | SPEC | base | DoD; Open decisions, Option 2 | Under Option 2 the DoD cannot be met as written. The DoD requires verify green and closing bead `coding-harness-5ane.22` with no condition attached. Option 2 leaves RB-A2 at its current level and says completion is delayed. With the test merged and the rule not raised, the ramp-valves gate stays red (F-1). The spec does not say whether, under Option 2, this PR still ships the test, re-dates or re-points the valve, or leaves the bead open. | Opus | in spec | — |
| F-7 | MAJOR | SPEC | base | AC 5 | AC 5 cannot be checked in the delivered tree. For verify to be green, the `agents-tool-scopes` entry must leave `REGEL_VENTILE` or change (F-1). Once it is removed, there is no valve predicate left to read. If it is pointed at an enforcer for the remaining clauses (F-4 b), the predicate is false while the named test exists, so the refutation case happens by design. The criterion can only go red on an intermediate commit, and the spec does not name that commit. | Opus | in spec | — |
| F-8 | MINOR | SPEC | base | Terms; AC 2 | The spec does not cover a missing or renamed file in the fixed baseline. If `.claude/agents/migration-supervisor.md` is deleted or renamed, the enforcer could fail (file not found), or it could skip the file and pass with only four agents checked. AC 2 covers a missing tool list, not a missing definition, and no refutation case asserts that all five files were found and checked. | Opus | in spec | — |

Stage-2 call, 2026-12-03: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1394 files, 6506 commits, 12 rules.

Stage-2 call, 2026-12-03: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1394 files, 6509 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-03

Spec fingerprint: sha256:5557a1757f9947cd6a22a3e2f5c207894bf00f3183638827d0e7e12a0f661c81

Spec review commit: b672117dd5cd58c46a308bf53315a976cce403c6

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-9 | [AMBIGUITY] | SPEC | base | AC 8; Protected areas ("its proposed row edit"); `docs/governance/regelwerk.md` RB-A2 row | AC 8 does not say what level the RB-A2 row should have after this change, so either of two rows passes it. (a) Level 4, with the enforcer cell `tests/test_agents.py::test_read_only_agents_have_no_bash · Ramp:agents-tool-scopes`. This is how RB-A4 has stood since 8.0.0: the `Ramp:` entry marks the unenforced part (§2), and the version bump is MAJOR. But the shell-scope and deny clauses then sit at a blocking level that nothing blocks. (b) Level 2, with the same cell or an added written "teilweise" note. This is a PATCH bump ("Testname"). Both pass AC 8's refutation case and every check in `tests/test_regelwerk.py`. The Q-1 answer says "partially enforced" but names no level. The attempt has to write the exact row and version for the maintainer, so it would choose the level and version by itself. | Opus | in spec | — |
| F-10 | [AMBIGUITY] | SPEC | base | AC 4; DoD bullet 5; decisions.md F-3 | The planted-shell demonstration can be read in two ways. (a) An always-on fixture copies a baseline file to a temporary path, adds `Bash`, and asserts that the shared checker reports it. The pull request then reports an ordinary green pytest run, and nothing refers to `STAGE2_PLANT_FAULT`. (b) Decisions F-3 call for an explicit `STAGE2_PLANT_FAULT=1` switch "matching the existing `tests/test_agents.py` precedent". The pull request then reports a red run under that switch, which is what DoD 5's "fails … reports the run" suggests. In that precedent, `_declaration_violations` returns nothing under the switch, so the planted shell passes the checker. That is exactly AC 4's refutation case, so AC 4 is broken on purpose in that run. The spec does not say which run the pull request reports. Nor does it say whether the switch plants `Bash` into the input the test reads or switches the checker off. | Opus | in spec | — |
| F-11 | MAJOR | SPEC | base | AC 8; DoD bullets 1–2 | The spec does not say whether AC 8 is held by a repository test or only by reading. The RB-A4 precedent `tests/test_agents.py::test_rule_names_guard_at_level_four` asserts the rule row in a test. A matching RB-A2 test would be red on every head before the maintainer's commit, because the attempt may not edit the rule set. That blocks the attempt's own verification, the stop hook and `make verify` until the maintainer acts. Without such a test, nothing goes red if a later edit drops the test or the `Ramp:` entry from RB-A2. DoD 1 only requires green "on the final pull request head" and does not say whether intermediate heads may be red. | Opus | in spec | — |
| F-12 | [AMBIGUITY] | SPEC | base | AC 2 ("malformed") | The spec does not define "malformed", and the two readings disagree on concrete inputs. (a) Malformed means a value that is neither a string nor a list, such as `tools: 5` or a mapping. Then `tools: Read, Grep,`, `tools: Read,,Grep` and `tools: [Read, ""]` are valid and pass. (b) Malformed also covers empty comma segments, trailing commas and blank list entries, so these fail. The existing `_tools_of` in `tests/test_agents.py` drops the empty parts and returns a clean allowlisted list. If the enforcer reuses it, it passes these inputs, and that refutes AC 2 under (b) but not under (a). | Opus | in spec | — |
| F-13 | MINOR | SPEC | base | AC 6; `scripts/ramp_valves.py` `REGEL_VENTILE["agents-tool-scopes"]` | AC 6 fixes only the enforcer ref and the deadline of the re-pointed valve. The first element of the tuple still reads "RB-A2: read-only agents carry no shell, executors declare their scope". After this change, that first half is enforced, and the deny clause the valve now waits for is not mentioned. The spec does not say whether that text changes, or whether there is a dated comment naming `coding-harness-5ane.22` and `coding-harness-1ecn`, which decisions F-1 call for. The RB-A4 precedent test asserts the whole tuple, so the implementer would have to invent the text and decide whether to assert it. | Opus | in spec | — |
| F-14 | MINOR | SPEC | base | DoD bullets 1 and 4 | The DoD puts the maintainer's rule-set edit in this pull request and requires `Closes-Bead: coding-harness-5ane.22` on the pull request's last commit. The spec does not say which commit that is. (a) The maintainer's rule-set commit carries the trailer. (b) The attempt adds a commit after the maintainer's. That needs a resumed run after the human edit, and the spec names no such step. | Opus | in spec | — |

Stage-2 call, 2026-12-03: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1394 files, 6515 commits, 12 rules.

Stage-2 call, 2026-12-03: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1394 files, 6518 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-03

Spec fingerprint: sha256:93587bbac95f82814ffcf3b124e2c034a928390f29bf05398b372f0d57ef4d0c

Spec review commit: ced2ae94878527a027e002a68ffb6498dff11c66

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-15 | MAJOR | SPEC | base | AC 8; Protected areas ("its proposed row edit"); DoD bullet 1; `tests/test_regelwerk.py:236-257` | The spec gives the maintainer only a row edit and a patch version increment. Applied as written, that turns `make verify` red on the final head. `test_version_is_semver_and_history_is_monotone` requires the top change-history entry to equal the new version, and `test_sync_impact_entry_exists_for_the_current_version` requires that entry to carry four mandatory lines (`Geändert:`, `Tests:`, `Agents/Hooks/Templates:`, `lakeswitch-ai:`). The spec never mentions this entry or says who drafts it. Its `lakeswitch-ai:` line also needs a decision the spec does not make: what LakeSwitch has to follow up. | Opus | in spec | — |
| F-16 | MINOR | SPEC | base | AC 8; DoD bullet 1 ("Existing rule-set tests check valid references"); `tests/test_regelwerk.py:158-187` | The DoD claim does not hold for the test reference in this row. The check that a named enforcer exists returns early for rules below level 3, and the level-2 check looks only at `Ramp:` entries. Refuting case: RB-A2 stays at level 2 and its row names a misspelled or nonexistent test beside `Ramp:agents-tool-scopes`; every rule-set test stays green. The part of AC 8 that names the test can therefore go red only through a human reading the row, and the spec relies on a machine check that does not cover it. | Opus | in spec | — |
| F-17 | MINOR | SPEC | base | Terms; AC 6; AC 8; Non-goals ("The remaining obligations are tracked separately") | The first clause of RB-A2 applies to every read-only agent, but the enforcer covers five named files. A new agent described as read-only that carries `Bash` passes it. Non-goals lists future roles next to the shell-scope and deny clauses and then says the remaining obligations are tracked in `coding-harness-1ecn`. `decisions.md` (Q-1, F-13) limits that bead and the valve to shell scopes and the four deny entries. The spec does not say where the uncovered part of the first clause is tracked, so closing the valve could raise RB-A2 to level 4 with that gap still open. | Opus | in spec | — |

Stage-2 call, 2026-12-03: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1394 files, 6520 commits, 12 rules.

Stage-2 call, 2026-12-03: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1394 files, 6523 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/read-only-agents-no-shell/plan.md` +7 -7
> - `scripts/ramp_valves.py` +10 -2
> - `tests/test_agents.py` +244 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>                 handle, suffix = tag
>                 if handle is not None:
>                     if handle not in self.tag_handles:
>                         raise ParserError("while parsing a node", start_mark,
>                                 "found undefined tag handle %r" % handle,
>                                 tag_mark)
>                     tag = self.tag_handles[handle]+suffix
>                 else:
>                     tag = suffix
>             #if tag == '!':
>             #    raise ParserError("while parsing a node", start_mark,
>             #            "found non-specific tag '!'", tag_mark,
>             #            "Please check 'http://pyyaml.org/wiki/YAMLNonSpecificTag' and share your opinion.")
>             if start_mark is None:
>                 start_mark = end_mark = self.peek_token().start_mark
>             event = None
>             implicit = (tag is None or tag == '!')
>             if indentless_sequence and self.check_token(BlockEntryToken):
>                 end_mark = self.peek_token().end_mark
>                 event = SequenceStartEvent(anchor, tag, implicit,
>                         start_mark, end_mark)
>                 self.state = self.parse_indentless_sequence_entry
>             else:
>                 if self.check_token(ScalarToken):
>                     token = self.get_token()
>                     end_mark = token.end_mark
>                     if (token.plain and tag is None) or tag == '!':
>                         implicit = (True, False)
>                     elif tag is None:
>                         implicit = (False, True)
>                     else:
>                         implicit = (False, False)
>                     event = ScalarEvent(anchor, tag, implicit, token.value,
>                             start_mark, end_mark, style=token.style)
>                     self.state = self.states.pop()
>                 elif self.check_token(FlowSequenceStartToken):
>                     end_mark = self.peek_token().end_mark
>                     event = SequenceStartEvent(anchor, tag, implicit,
>                             start_mark, end_mark, flow_style=True)
>                     self.state = self.parse_flow_sequence_first_entry
>                 elif self.check_token(FlowMappingStartToken):
>                     end_mark = self.peek_token().end_mark
>                     event = MappingStartEvent(anchor, tag, implicit,
>                             start_mark, end_mark, flow_style=True)
>                     self.state = self.parse_flow_mapping_first_key
>                 elif block and self.check_token(BlockSequenceStartToken):
>                     end_mark = self.peek_token().start_mark
>                     event = SequenceStartEvent(anchor, tag, implicit,
>                             start_mark, end_mark, flow_style=False)
>                     self.state = self.parse_block_sequence_first_entry
>                 elif block and self.check_token(BlockMappingStartToken):
>                     end_mark = self.peek_token().start_mark
>                     event = MappingStartEvent(anchor, tag, implicit,
>                             start_mark, end_mark, flow_style=False)
>                     self.state = self.parse_block_mapping_first_key
>                 elif anchor is not None or tag is not None:
>                     # Empty scalars are allowed even if a tag or an anchor is
>                     # specified.
>                     event = ScalarEvent(anchor, tag, (implicit, False), '',
>                             start_mark, end_mark)
>                     self.state = self.states.pop()
>                 else:
>                     if block:
>                         node = 'block'
>                     else:
>                         node = 'flow'
>                     token = self.peek_token()
> >                   raise ParserError("while parsing a %s node" % node, start_mark,
>                             "expected the node content, but found %r" % token.id,
>                             token.start_mark)
> E                   yaml.parser.ParserError: while parsing a block node
> E                   expected the node content, but found ','
> E                     in "<unicode string>", line 2, column 8:
> E                       tools: ,Read
> E                              ^
>
> .venv/lib/python3.12/site-packages/yaml/parser.py:369: ParserError
> =========================== short test summary info ============================
> FAILED tests/test_agents.py::test_read_only_invalid_tools_are_rejected - yaml...
> 1 failed, 6 passed in 0.52s
> ```

Stage-2 call, 2026-12-03: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1394 files, 6527 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1400 files, 6529 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1400 files, 6530 commits, 12 rules.

Stage-2 call, 2026-12-03: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1400 files, 6530 commits, 12 rules.

Runner restoration, 2026-12-03: repair · attempt 1 · route codex — lifecycle fields: plans/changes/read-only-agents-no-shell/plan.md, plans/changes/read-only-agents-no-shell/spec.md — unchanged

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1400 files, 6531 commits, 12 rules.

Stage-2 call, 2026-12-03: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1400 files, 6531 commits, 12 rules.

Runner restoration, 2026-12-03: repair · attempt 1 · route codex — lifecycle fields: plans/changes/read-only-agents-no-shell/plan.md, plans/changes/read-only-agents-no-shell/spec.md — unchanged
