---
title: "Research — guard-no-silencer"
status: accepted
implementation_status: done
date: 2026-11-30
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-5ane.23
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-30", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: bounded
---

# guard no silencer — Research

## Topic (bead coding-harness-5ane.23)

Class: bounded. Ramp valve 'hook-behaviour-tests' (scripts/ramp_valves.py), rule RB-H1/H2/H3 in docs/governance/regelwerk.md; maintainer 2026-11-25 (bead coding-harness-5ane.1): build the enforcer in the 72-hour run; the valve was re-dated to 2026-12-31 meanwhile. Write tests/test_hook_behaviour.py::test_no_guard_is_registered_with_a_silencer so that it holds today and fails on a planted fault; then the valve is due and the rule is raised in the rule set (tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open).

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

Stage-2 call, 2026-11-30: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1325 files, 6264 commits, 12 rules.

## Runner exploration — 2026-11-30

Phase-1 research for `guard-no-silencer` (bead `coding-harness-5ane.23`, class `bounded`). Prose below is ready to append to `plans/changes/guard-no-silencer/research.md` under its "what exists today · where it lives · what is unclear · which files a change would touch" structure.

## What exists today

**The valve.** `scripts/ramp_valves.py` defines the rule valve `hook-behaviour-tests` in `REGEL_VENTILE` (scripts/ramp_valves.py:272–276): what is missing is "RB-H1/H2/H3: guards fail closed, matchers are tool names, no silencers"; the enforcer is `tests/test_hook_behaviour.py::test_no_guard_is_registered_with_a_silencer`; deadline `2026-12-31`, with a comment recording "Re-dated 2026-11-30 -> 2026-12-31 (maintainer, 2026-11-25, bead coding-harness-5ane.1): the enforcer is not written yet; it is built as its own bounded bead in the 72-hour run of 2026-11-25". `_regel_ventil` (scripts/ramp_valves.py:330–339) builds a `Ramp` whose predicate is `_enforcer_exists(ref)`.

**What "due" means, mechanically.** `Ramp.due` is true when the deadline has passed *or* the predicate holds (scripts/_verdict.py:90–95). `_enforcer_exists` (scripts/ramp_valves.py:177–189) is a text search, deliberately not an import: it checks that `tests/test_hook_behaviour.py` is a file and contains a line matching `^def test_no_guard_is_registered_with_a_silencer(` (regex, `re.MULTILINE`) — so the enforcer must be a top-level function with exactly that name; a method or an indented definition does not satisfy it. The moment that function exists, `scripts/ramp_valves.py` exits 1 ("at least one valve is due", scripts/ramp_valves.py:382–388), and `tests/test_gate_machinery.py::test_the_ramp_valve_check_runs_green_here` (tests/test_gate_machinery.py:342–349) fails on that exit code. Consequence for sequencing: enforcer and rule raise must land in the same change — writing only the test leaves `make verify` red.

**The mutation precedent for the valve gate.** `tests/test_gate_machinery.py::test_the_ramp_valve_gate_goes_red_when_a_valve_is_due` (tests/test_gate_machinery.py:352–369) seeds a due valve through `monkeypatch.setattr(ramp_valves, "valves", …)` and asserts exit 1; its docstring records that until 2026-10-25 the gate counted as covered without any seeded fault (bead coding-harness-a05).

**The named due-check test is not there.** The topic line in `research.md` and two comments in `scripts/ramp_valves.py` (the module docstring, scripts/ramp_valves.py:21–22, and the rule-valve comment, scripts/ramp_valves.py:171–174) name `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open`. That test does not exist: `tests/test_ramp_valves.py` contains only `test_the_valve_list_is_not_empty` (tests/test_ramp_valves.py:20–26, asserting the valve list is non-empty and has ≥ 10 entries). The only "due" test in the tree is the gate-machinery one named above. So the script's own prose currently names an enforcer that is absent — "not there", verified by grep across `tests/` for `no_valve_is_due|valve_is_due|due_and_still`.

**The rules.** `docs/governance/regelwerk.md` carries the H family at lines 123–126, all at Stufe 2 (review), all applicable in P L I: RB-H1 — no `\|\| true` and no `2>/dev/null` on a guard registration or its script, and report hooks are not silenced; RB-H2 — a guard fails closed: missing interpreter or unreadable input → exit 2 with the reason on stderr; RB-H3 — the matcher is a tool name, arguments are filtered by a parser, never `grep` in the shell; RB-H4 (separate valve `hooks-registered-tests`, not this bead) — every hook script is registered and every registration runs. All three RB-H1/H2/H3 rows name exactly one enforcer: `Ramp:hook-behaviour-tests`. The Stufe ladder and what a raise means are in §3 (docs/governance/regelwerk.md:60–77): Stufe 4 is CI blocking, Stufe 5 the hook lock.

**The raise machinery.** `tests/test_regelwerk.py` parses the rule tables (`_regeln`, tests/test_regelwerk.py:46–72) and holds the contract: from level 3 on a rule must name an existing non-`Ramp:` enforcer (`test_rules_at_level_three_or_higher_name_an_existing_enforcer`, tests/test_regelwerk.py:157–169, existence checked by `_enforcer_da` with the same top-level-`def` regex at tests/test_regelwerk.py:81–94); rules without a real enforcer stay at most level 2 and their valve must exist with a deadline (tests/test_regelwerk.py:172–187); valve membership is checked in both directions — a valve left in `ramp_valves` whose rule row dropped the `Ramp:` ref is an orphaned valve (tests/test_regelwerk.py:190–201). The parser splits rows on unescaped pipes and carries an explicit comment that RB-H1's text names `` \|\| true `` with escaped pipes (tests/test_regelwerk.py:53–54) — a rewritten row must keep that escaping. Frontmatter `version:` must match the top changelog entry (tests/test_regelwerk.py:236–243) and the current-version changelog entry must carry the four mandatory lines `Geändert:` / `Tests:` / `Agents/Hooks/Templates:` / `lakeswitch-ai:` (§4 SYNC IMPACT, docs/governance/regelwerk.md:84–104; enforced by `test_sync_impact_entry_exists_for_the_current_version`, tests/test_regelwerk.py:248–257).

**Raise precedents.** Closed valves were recorded as MAJOR version bumps with the valve removed from `REGEL_VENTILE`, "geschlossen, nicht still gestrichen": RB-M6 2 → 4 in rule set 4.0.0 (docs/governance/regelwerk.md:251–268), RB-G7 in 5.0.0 (docs/governance/regelwerk.md:232–249), RB-A1 in 7.0.0 (the current version; docs/governance/regelwerk.md:6, and the comment at scripts/ramp_valves.py:254–257). `REGEL_VENTILE` today no longer contains `agents-evidence-contract`, `merge-freshness` or `ruleset-assert` — removal is the established form.

**The guard registrations (the surface the rule speaks about).** Two rendered by the policy choke point `scripts/agent_policy.py`:
- `.claude/settings.json` — `hooks.PreToolUse` with matcher `"Bash|.*merge_pull_request"` running `python3 "$CLAUDE_PROJECT_DIR/scripts/agent_policy_hooks.py" claude-code`, plus a `SessionStart` report hook running `bash "$CLAUDE_PROJECT_DIR/tools/claude-code/hooks/beads-start.sh"` (.claude/settings.json:3–26). `render_settings` (scripts/agent_policy.py:698–707) re-renders this file; `_with_registration`/`registration` (scripts/agent_policy.py:691–695) hold the registration template; `_registration_drift` (scripts/agent_policy.py:764+) already fails verification when the held registration's command, matcher or timeout drifts from the policy-module source — the drift check the `agent-policy-list` spec states as criterion 13 (plans/changes/agent-policy-list/spec.md:56–57).
- `.agents/hooks.json` — the Antigravity host: `hooks.PreToolUse` with matcher `"run_command|.*merge_pull_request"` running `scripts/agent_policy_hooks.py antigravity` (with `cd ..` because the hook starts in `.agents/`), plus a separate `coding-harness-start` SessionStart running `./hooks/session-start.sh` (.agents/hooks.json:1–25). Rendered by `render_agents_hooks` (scripts/agent_policy.py:710–712); "other hooks kept".

Further hook registrations outside the policy renderer: `tools/claude-code/settings.json` (installed into the maintainer's `~/.claude` by `tools/claude-code/install.sh`; statusLine plus SessionStart/UserPromptSubmit/Stop report hooks: handover.sh, parallel-sessions.sh, recap.sh — tools/claude-code/settings.json:7–19) and the git hook `.beads/hooks/post-checkout` (nothing in tracked files sets `core.hooksPath` to `.beads/hooks`; that was left open in plans/changes/worktree-setup-hook/research.md:58).

**The guard script.** `scripts/agent_policy_hooks.py` is the script both guard registrations point at. Its docstring states the fail-closed doctrine — a fault (unreadable policy, malformed input, an exception) becomes a deny that names the fault (scripts/agent_policy_hooks.py:11–15) — and it is free of `|| true` and `2>/dev/null` (grep: only `sys.stderr.write` and named `except` blocks, scripts/agent_policy_hooks.py:155–216). The decisions live in `scripts/agent_policy.py` (`decide_shell`/`decide_tool`, per the adapter docstring, scripts/agent_policy_hooks.py:7–9).

**Silencer stock today, by surface.** Clean — no `|| true`, no `2>/dev/null`: `.claude/settings.json`, `.agents/hooks.json`, `scripts/agent_policy_hooks.py`, `scripts/agent_policy.py`, and `.agents/hooks/session-start.sh` (a Python program with a `.sh` suffix; its subprocesses use `capture_output`, .agents/hooks/session-start.sh:17–67). Carrying `2>/dev/null` today: the registered report hook `tools/claude-code/hooks/beads-start.sh` (lines 72, 102, 129), the installed report hooks `tools/claude-code/hooks/handover.sh` (lines 40, 46, 127, 134, 154–157, 202–203, 293, 296, 334) and `tools/claude-code/hooks/recap.sh` (line 38), and the git hook `.beads/hooks/post-checkout` (lines 20, 67–85, 112, 119–128, 159). Carrying `|| true` outside any hook: `.github/workflows/ci.yml:53,199` (auth-header probe, pinned verbatim by scripts/ci_gates.py:726 and commented in tests/test_ci.py:858), plus shell plumbing in `Makefile:44`, `scripts/verify_all.sh:56,116,299–300`, `scripts/check_worktree_state.sh:50,78`, `tools/bd:35,48`, `tools/beads/install.sh:45` — none of these is a hook registration or hook script.

**Existing adjacent tests** (conventions to sit beside, all currently passing): `tests/test_agent_policy.py` (reads the held `.claude/settings.json` and the night fragment; tests/test_agent_policy.py:33–37), `tests/test_merge_guard.py` (asserts `.claude/settings.json` asks before a listed set, tests/test_merge_guard.py:56), `tests/test_omnigent_deny_layers.py` (asserts the exact SessionStart registration command string, tests/test_omnigent_deny_layers.py:40, and reads beads-start.sh content, line 467), and behaviour tests per hook: `tests/test_beads_start.py`, `tests/test_handover_entry.py`, `tests/test_recap_lock.py`, `tests/test_worktree_setup_hook.py`. None scans any script for silencers — that check is nowhere in the tree today.

**History note.** The 2ee-triage research that created these valves planned `tests/test_hook_behaviour.py` for RB-H1–H3 and stated "Hooks liegen hier (`.claude/hooks`, `.codex/hooks.json`)" (plans/changes/archive/2026-09-20-2ee-triage/research.md:50–52) — both paths are stale; the registration files are `.claude/settings.json` and `.agents/hooks.json` today.

**Runner mechanics.** `make test` runs `python3 -m pytest tests/ -q -n auto` (Makefile:21–22) — pytest auto-discovers a new `tests/test_hook_behaviour.py`; no gate list, workflow or Makefile entry needs the file's name.

## Where it lives

Valve and deadline: `scripts/ramp_valves.py` (`REGEL_VENTILE["hook-behaviour-tests"]`, lines 272–276; `_enforcer_exists`, 177–189; `_regel_ventil`, 330–339). Due semantics: `scripts/_verdict.py` (`Ramp.due`, 90–95). Gate that turns red: `tests/test_gate_machinery.py` (342–369). Rule rows: `docs/governance/regelwerk.md` (123–125); raise contract: `tests/test_regelwerk.py` (53–54, 81–94, 157–201, 236–257); raise precedents: regelwerk §7 entries 4.0.0/5.0.0/7.0.0. Guard registrations: `.claude/settings.json`, `.agents/hooks.json`, rendered by `scripts/agent_policy.py` (691–712, drift at 764+). Guard script: `scripts/agent_policy_hooks.py`. Report/setup hook scripts with existing `2>/dev/null`: `tools/claude-code/hooks/beads-start.sh`, `handover.sh`, `recap.sh`, `.beads/hooks/post-checkout`. Valve-list non-empty guard: `tests/test_ramp_valves.py:20`.

## What is unclear

1. **Scope of "a guard registration and its script" — the one genuine tension.** Under the narrow reading (the PreToolUse guard entries and the script they point at: the two registration files plus `scripts/agent_policy_hooks.py`), the future test holds today — those four files are clean. Under the broad reading (every script referenced from any registration, SessionStart report hooks included), the test is red today: `beads-start.sh`, `handover.sh`, `recap.sh` and `.beads/hooks/post-checkout` carry `2>/dev/null` in quantity. RB-H1's sentence puts the `\|\| true`/`2>/dev/null` clause and the "Report-Hooks werden nicht stummgeschaltet" clause in one breath without defining where the first ends; the bead topic's demand that the test "holds today" implies the narrower line, but that is an inference — the spec must draw it, and decide whether the defensive redirects inside report-hook scripts (optional-file probes such as `tools/claude-code/hooks/handover.sh:46`) are in scope at all.
2. **The missing due-check test named by the topic.** `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` is named by the research topic and twice by `scripts/ramp_valves.py` prose (21–22, 171–174) and does not exist; the due-check that actually runs is the gate-machinery pair. Whether this change also writes that test (making the script's prose true) or the topic sentence is stale is open for the spec.
3. **Enforcer coverage across three rules.** The valve names one enforcer for the RB-H1/H2/H3 cluster — the silencer test. `tests/test_regelwerk.py` only checks that a raised rule's refs exist, so one ref satisfies the machinery; whether that single test honestly measures RB-H2 (fail closed) and RB-H3 (matcher = tool name) too, or whether the rows name it as a partial enforcer (the precedent: RB-P3 with `ci.yml#export-identity` as Teil-Erwinger, regelwerk changelog 2.0.0 entry, docs/governance/regelwerk.md:297) is a spec question.
4. **Version class of the raise.** Every recorded raise so far went out as MAJOR ("die Regel fordert anderes als vorher", docs/governance/regelwerk.md:263); current version is 7.0.0, so the precedent points at 8.0.0 — for the spec to confirm against §4's semver line ("MINOR = neue Regel · PATCH = Wortlaut oder Testname"; a Stufe raise is neither, literally).

   **Correction, 2026-12-03:** The rule set is now at 9.0.0, so a major raise from that version would be 10.0.0. Check the version current when preparing the edit.
5. **What "fails on a planted fault" must look like as evidence.** A correct guard test over correct code cannot fail on baseline — the situation ADR 0023 regulates for stage-2 repairs (docs/adr/0023-guard-proof-for-test-only-repairs.md:29–36); it governs repair-phase proof, not phase-4 test authorship, and nothing in `tests/` prescribes a form for a planted fault inside a new pytest file. Existing forms in the tree: seeded valves via monkeypatch (tests/test_gate_machinery.py:352) and a silencer-pattern list asserted against a fixture (tests/test_repo_settings.py:1284). The spec decides the form; not found is any harness-enforced requirement beyond the bead topic's sentence.
6. **Whether `.beads/hooks/post-checkout` runs at all in a given checkout** — nothing tracked sets `core.hooksPath` (plans/changes/worktree-setup-hook/research.md:58); it stays open and is untouched by this change, but bounds any claim that the git hook is "registered" in RB-H4's sense.

## Which files a change would have to touch

- `tests/test_hook_behaviour.py` — new; must define a top-level `def test_no_guard_is_registered_with_a_silencer(` (the exact string both `_enforcer_exists` and `_enforcer_da` regex for), must hold on today's tree, and must be English per house rule 1.
- `docs/governance/regelwerk.md` — rows RB-H1/H2/H3 (lines 123–125) raised with the enforcer ref replacing `Ramp:hook-behaviour-tests`, keeping the escaped-pipe spelling RB-H1's row needs (tests/test_regelwerk.py:53); frontmatter `version:` and `updated:`; a §7 changelog entry with the four mandatory lines.
- `scripts/ramp_valves.py` — remove `hook-behaviour-tests` from `REGEL_VENTILE` (with its re-dating comment) in the same change, else the orphaned-valve check (tests/test_regelwerk.py:190–201) and the now-permanently-due valve fail the tree.
- Possibly `tests/test_ramp_valves.py` — only if open question 2 resolves to writing the named due-check test.
- `plans/INDEX.md` — refreshed via `make index` after the research header changes (the row already exists, plans/INDEX.md:708).

No product code under `scripts/` needs to change for the silencer fact itself: the guard surfaces are clean today; what changes is enforcement level, not behaviour.

## Neighbours known to this exploration

`plans/changes/agent-policy-list/spec.md` (declares and drift-checks both guard registrations, criterion 13) · `plans/changes/worktree-setup-hook/spec.md` and `plans/changes/worktree-setup-hook-race/spec.md` (the `.beads/hooks/post-checkout` line of work) · `plans/specs/implementation-verification/spec.md` (the only living spec) · `docs/adr/0023-guard-proof-for-test-only-repairs.md` (planted-fault proof for guard tests, accepted) · `plans/changes/archive/2026-09-20-2ee-triage/research.md` (origin of the RB-H valves, stale hook paths).
