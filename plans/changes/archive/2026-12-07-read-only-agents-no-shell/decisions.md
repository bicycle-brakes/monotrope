---
title: "Decisions — read-only-agents-no-shell"
category: decisions
status: accepted
implementation_status: done
date: 2026-11-28
created: 2026-11-28
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-5ane.22
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-28", model: "claude-opus-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [decisions, agents, ramp-valves]
---

# Decisions — read-only-agents-no-shell

Phase-1a record for `read-only-agents-no-shell` (bead `coding-harness-5ane.22`).

## SKIP · interview

status: skipped
reason: "Bounded enforcer whose content the maintainer set in the bead (2026-11-25, bead coding-harness-5ane.1) and run autonomously under the bounded standing grant (2026-11-25): one test, tests/test_agents.py::test_read_only_agents_have_no_bash, that holds on today's agent definitions and goes red on a planted read-only agent with a shell tool; then the ramp valve agents-tool-scopes is closed and rule RB-A2 raised as the bead names. Any edit of a human-decided file (docs/governance/regelwerk.md, if provenance.yaml marks it so) is prepared as text for the maintainer, not written. Follow-up governance question Q-1 was answered by the maintainer on 2026-12-02."

## Q-1 · Governance of RB-A2 partial enforcement (Option 1)

asked: 2026-12-02
answer: "Option 1 — mark RB-A2 as partially enforced (no-Bash/Write/Edit clause enforced now via tests/test_agents.py::test_read_only_agents_have_no_bash), open a new dated ramp valve + follow-up bead (coding-harness-1ecn, deadline 2026-12-31) for the remaining clauses (declared shell scopes and four permissions.deny entries), maintainer applies docs/governance/regelwerk.md row edit in the same Decision PR."
answered_by: maintainer
status: answered
context: |
  Topic: How to report and govern RB-A2 when `tests/test_agents.py::test_read_only_agents_have_no_bash` enforces only the read-only no-shell/no-write clause while shell-scope declarations and the four `permissions.deny` categories remain unenforced.
  Intention: Settle round-1 spec-review `[DECISION]` (`findings.md` F-1, F-4, F-5, F-6, F-7) so `agents-tool-scopes` can progress without claiming full RB-A2 enforcement or leaving `make verify` red.
  Today: `docs/governance/regelwerk.md` (human-decided) lists RB-A2 at level 2 naming `Ramp:agents-tool-scopes`, whose predicate in `scripts/ramp_valves.py` points to `tests/test_agents.py::test_read_only_agents_have_no_bash` (`deadline: 2026-12-31`).
  Repository change: Add `tests/test_agents.py::test_read_only_agents_have_no_bash` (to existing `tests/test_agents.py` from `coding-harness-5ane.20`), re-point `scripts/ramp_valves.py` entry `"agents-tool-scopes"` to the deferred-clauses test `tests/test_agents.py::test_read_only_agents_scope_and_deny_clauses` (tracked in `coding-harness-1ecn`, deadline `2026-12-31`, with dated comment noting partial enforcement), leave `docs/governance/regelwerk.md` untouched by automation, and propose the exact `docs/governance/regelwerk.md` RB-A2 Option-1 row update in the Decision PR body for the maintainer to apply on merge.
  Architecture change: None; existing agent permissions and deny lists stay unchanged until follow-up `coding-harness-1ecn`.

In the context of partial RB-A2 test coverage where shell scopes and `permissions.deny` remain unenforced, facing a choice between delaying until all clauses are automated or marking RB-A2 partially enforced, we decided on Option 1 (enforce the read-only clause now, re-point the valve to `tests/test_agents.py::test_read_only_agents_scope_and_deny_clauses` under `coding-harness-1ecn` until `2026-12-31`, and propose the `docs/governance/regelwerk.md` partial-enforcement edit in the Decision PR), to achieve immediate verified regression protection without misstating coverage, accepting that shell-scope and deny-list enforcement waits for `coding-harness-1ecn`. — 2026-12-02

## Orchestrator `[DETAIL]` resolutions for Round-1 Spec Review (F-1..F-8)

- **[DETAIL] F-1 / F-4 / F-5 / F-6 / F-7 (valve & rule-set choreography without touching `human-decided` `regelwerk.md` before merge):** `tests/test_regelwerk.py::test_every_named_ramp_exists_and_no_valve_is_orphaned` requires `"agents-tool-scopes"` to stay present in `scripts/ramp_valves.py` while `docs/governance/regelwerk.md` still names `Ramp:agents-tool-scopes`. Re-pointing `REGEL_VENTILE["agents-tool-scopes"]` in `scripts/ramp_valves.py` to `"tests/test_agents.py::test_read_only_agents_scope_and_deny_clauses"` (deferred clauses, bead `coding-harness-1ecn`, deadline `"2026-12-31"`) with a comment naming `coding-harness-5ane.22` keeps both `ramp-valves` and `test_regelwerk.py` green. Criterion 5 verifies BOTH (a) against a synthetic `REGEL_VENTILE` mapping pointing to `test_read_only_agents_have_no_bash`, `ramp_valves` detects the valve as due (`_enforcer_exists` is True), and (b) in the live `scripts/ramp_valves.py`, `"agents-tool-scopes"` points to `test_read_only_agents_scope_and_deny_clauses` with deadline `"2026-12-31"`. Stale references to nonexistent `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` are dropped; `tests/test_agents.py` already exists (added by `coding-harness-5ane.20`), so new tests are appended cleanly to `tests/test_agents.py` without removing existing RB-A4 tests.
- **[DETAIL] F-2 (allowlist + malformed rejection):** Require each identified read-only agent's YAML frontmatter `tools:` field to be explicitly present, non-null, and non-empty (parsed from YAML list or comma-separated string), strictly matching only safe read-only tools (`Read`, `Grep`, `Glob`, `WebFetch`, `WebSearch` — `READ_ONLY_TOOLS` in `tests/test_agents.py`) and explicitly rejecting `Bash`, `Write`, `Edit`, `MultiEdit`, `NotebookEdit`, `Task`, `mcp__*`, scoped `Bash(...)`, missing/null/empty `tools:`, non-string elements, or lowercase tool names.
- **[DETAIL] F-3 (planted shell demonstration without modifying protected `.claude/agents/*.md`):** Both `test_read_only_agents_have_no_bash` and the planted-fault tests share one checker helper function in `tests/test_agents.py`; planted faults run against temporary copies of the baseline agent files and an explicit `STAGE2_PLANT_FAULT=1` switch (matching the existing `tests/test_agents.py` precedent) instead of committing temporary mutations under `.claude/agents/`.
- **[DETAIL] F-8 (missing or renamed baseline agent definition):** Assert all five named baseline files (`explorer.md`, `reviewer.md`, `consistency-auditor.md`, `migration-supervisor.md`, `preconditions-gate-runner.md`) exist before checking tool lists; a missing file fails immediately.

## Q-2 · Target level for RB-A2 in `docs/governance/regelwerk.md` (F-9, Option B)

asked: 2026-12-03
answer: "Option B — maintainer answered on 2026-12-03 (ask_question): keep RB-A2 at level 2 in docs/governance/regelwerk.md, name tests/test_agents.py::test_read_only_agents_have_no_bash · Ramp:agents-tool-scopes (honest partial enforcement, PATCH version bump); raise RB-A2 to level 4 only when coding-harness-1ecn enforces the remaining shell-scope and permissions.deny clauses."
answered_by: maintainer
status: answered
context: |
  Topic: Target level for rule RB-A2 in docs/governance/regelwerk.md (Round-2 spec-review F-9).
  Intention: Propose an exact, unambiguous regelwerk.md row diff and version bump in the Decision PR without overstating enforcement of unenforced clauses.
  Today: RB-A2 is at level 2 naming Ramp:agents-tool-scopes; tests/test_regelwerk.py accepts both level 2 and level 4 with a Ramp: entry.
  Repository change: Propose keeping RB-A2 at level 2 with tests/test_agents.py::test_read_only_agents_have_no_bash · Ramp:agents-tool-scopes and a PATCH version bump in the Decision PR body (docs/governance/regelwerk.md remains untouched by automation).
  Architecture change: None.

In the context of RB-A2 having its read-only no-shell clause enforced now while executor shell scopes and permissions.deny remain deferred to coding-harness-1ecn, facing a choice between raising RB-A2 to level 4 (like RB-A4) or keeping it at level 2 with an explicit partial-enforcement entry, we decided on Option B (keep level 2, name tests/test_agents.py::test_read_only_agents_have_no_bash · Ramp:agents-tool-scopes, PATCH bump), to avoid claiming level-4 blocking protection for unenforced clauses, accepting that the level-4 promotion waits for coding-harness-1ecn. — 2026-12-03

## Orchestrator `[DETAIL]` resolutions for Round-2 Spec Review (F-10..F-14, 2026-12-03, final draft)

- **[DETAIL] F-10 (always-on planted-shell fixture test, no `STAGE2_PLANT_FAULT` toggle):** Reading A — demonstrate the planted-shell refutation via an always-on pytest test in `tests/test_agents.py` that copies a baseline read-only agent file to `tmp_path`, adds `Bash` to its `tools:` frontmatter, and asserts that the shared checker helper reports the violation. No `STAGE2_PLANT_FAULT=1` switch is added for RB-A2; the PR reports the ordinary green pytest run.
- **[DETAIL] F-11 (no pytest assertion on `docs/governance/regelwerk.md` before maintainer edit):** Do NOT add a pytest test asserting the `docs/governance/regelwerk.md` RB-A2 row text (which would stay red on every automated head until the maintainer edits the `human-decided` file). Existing `tests/test_regelwerk.py` checks enforce valid enforcer and `Ramp:` references once the maintainer applies the proposed diff in the Decision PR.
- **[DETAIL] F-12 (strict definition of "malformed" `tools:`):** Reading B — treat `tools:` as malformed if missing, null, empty, neither a string nor a list, OR if a comma-separated string has empty segments / trailing commas (e.g. `Read, Grep,`, `Read,,Grep`) or a YAML list contains blank/non-string entries (e.g. `[Read, ""]`). The RB-A2 parser validates raw segments strictly rather than silently dropping empty parts.
- **[DETAIL] F-13 (narrowed `agents-tool-scopes` valve tuple text and comment):** Narrow the first element of `REGEL_VENTILE["agents-tool-scopes"]` in `scripts/ramp_valves.py` to `"RB-A2 (remaining clauses): executor shell scopes and four permissions.deny entries (read-only no-shell enforced by coding-harness-5ane.22)"`, add a dated comment naming `coding-harness-5ane.22` and `coding-harness-1ecn`, and assert the updated tuple in `tests/test_agents.py`.
- **[DETAIL] F-14 (`Closes-Bead` trailer commit choreography):** Reading A — the last automated commit on the Decision PR carries `Closes-Bead: coding-harness-5ane.22`; when the maintainer adds the `docs/governance/regelwerk.md` commit on the PR before merge, that final commit (or a trailing commit) carries `Closes-Bead: coding-harness-5ane.22` on the PR head.

## Orchestrator `[DETAIL]` resolutions for Round-3 Spec Review (F-15..F-17, 2026-12-03, final draft)

- **[DETAIL] F-15 (complete `regelwerk.md` change-history & sync-impact block in Decision PR proposal):** The proposed `docs/governance/regelwerk.md` diff in the Decision PR body includes not only the RB-A2 row update and PATCH version bump, but also the matching top change-history entry with all four mandatory sync-impact lines required by `tests/test_regelwerk.py` (`Geändert:`, `Tests:`, `Agents/Hooks/Templates:`, `lakeswitch-ai: keine Nachführung nötig — Enforcer prüft Framework-Agenten unter .claude/agents/; Projekt-Instanz übernimmt bei Bedarf über Kit`).
- **[DETAIL] F-16 (honest DoD wording for level-2 test reference):** Update DoD bullet 1 so it does not claim `tests/test_regelwerk.py` machine-verifies a test name on a level-2 row (that check returns early below level 3); `tests/test_regelwerk.py` validates the `Ramp:agents-tool-scopes` reference and the change-history/sync-impact block, while the RB-A2 test name is verified by the Decision PR review and pytest execution of `tests/test_agents.py::test_read_only_agents_have_no_bash`.
- **[DETAIL] F-17 (explicit tracking of future read-only roles in `coding-harness-1ecn`):** Note explicitly in the spec and `scripts/ramp_valves.py` comment that any future read-only agent role beyond the five named baseline files is tracked alongside shell-scope and `permissions.deny` enforcement in `coding-harness-1ecn` before RB-A2 is promoted to level 4.
