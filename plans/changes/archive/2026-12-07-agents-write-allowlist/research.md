---
title: "Research — agents-write-allowlist"
status: accepted
implementation_status: done
date: 2026-11-29
last_reviewed: 2026-12-07
updated: 2026-12-07
supersedes: null
superseded_by: null
bead: coding-harness-5ane.20
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-29", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: bounded
---

# agents write allowlist — Research

## Topic (bead coding-harness-5ane.20)

Class: bounded. Ramp valve 'agent-writes-allowlist' (scripts/ramp_valves.py), rule RB-A4 in docs/governance/regelwerk.md; maintainer 2026-11-25 (bead coding-harness-5ane.1): build the enforcer in the 72-hour run; the valve was re-dated to 2026-12-31 meanwhile. Write tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write so that it holds today and fails on a planted fault; then the valve is due and the rule is raised in the rule set (tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open).

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

Stage-2 call, 2026-11-29: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1325 files, 6243 commits, 12 rules.

## Runner exploration — 2026-11-29

Phase 1 für `agents-write-allowlist` ist abgeschlossen — rein lesend, nichts geändert, nichts ausgeführt. Der Befund steht unten als Prosa, die der Runner unverändert an `plans/changes/agents-write-allowlist/research.md` anhängen kann. Zwei Befunde vorab: Die Skeleton-Frontmatter trägt kein `neighbours:` (der bounded-Präzedenzfall `agent-policy-list/research.md` führt `neighbours: []`), und der Test `test_no_valve_is_due_and_still_open`, den das Thema nennt, existiert nicht — die Fälligkeit hält heute der CI-Gate `ramp-valves`.

```markdown
## Runner exploration — 2026-11-29

Cut-off: worktree `agents-write-allowlist` on `feat/agents-write-allowlist` at `40cd7b3c`, read 2026-11-29. Read-only; nothing edited, nothing run.

### What exists today

**The rule.** RB-A4 stands in `docs/governance/regelwerk.md` §5, family A: a writing agent declares where it may write — never into the decision tree, never into its own acceptance report —, keeps a section "what a human checks", and delivers a result in which `UNKNOWN` may occur. Its Stufe (enforcement level) is 2, its enforcer column names `Ramp:agent-writes-allowlist`, scope P L I. The rule set's frontmatter says `version: 7.0.0` and `provenance: human-decided`; `provenance.yaml` (prefix `docs/governance/regelwerk.md`) allows only `human-decided` there — edits are decision-PR territory (AGENTS.md house rule 8). The parser that reads the row is `_regeln()` in `tests/test_regelwerk.py` (pattern `ZEILE_RE`; enforcer refs split on `·`, a `::funktion` ref inherits the previous file; `_enforcer_da` treats any `Ramp:` ref as existing).

**The valve.** `scripts/ramp_valves.py`, dict `REGEL_VENTILE`, entry `"agent-writes-allowlist"`: ("RB-A4: a writing agent declares where it may write", enforcer `tests/test_agents.py::test_agents_declare_writes_allowlist_when_they_can_write`, deadline `2026-12-31`). The entry carries the re-dating comment (2026-11-30 → 2026-12-31, maintainer 2026-11-25, bead coding-harness-5ane.1: "built as its own bounded bead in the 72-hour run"). `_regel_ventil` turns this into a `Ramp` whose predicate is `_enforcer_exists(ref)`, target BLOCK, `until_then` INFO. `_enforcer_exists` is deliberately a text search, not an import: it demands a line matching `^def test_agents_declare_writes_allowlist_when_they_can_write(` in `tests/test_agents.py` — a module-level function; an indented method does not satisfy it.

**What holds the due condition today.** `tests/test_ramp_valves.py` contains exactly one test, `test_the_valve_list_is_not_empty` (every rule valve must appear in `valves()`, at least ten valves). **Not there:** the test function `test_no_valve_is_due_and_still_open` — named in the `ramp_valves.py` module comment and in the regelwerk §7 entry 1.0.0 — exists nowhere in `tests/` (repo-wide grep finds only those two prose citations). The due condition is held by the CI gate `ramp-valves` instead: `decisions/gates.yaml` declares it (command `python3 scripts/ramp_valves.py`, job `verify`, enforcement `block`, placement `both`), and `.github/workflows/ci.yml` renders it as step id `ramp-valves`; `main()` in `ramp_valves.py` exits 1 when any valve is due. Mechanical consequence: the moment the enforcer test exists, this gate goes red until the rule row is raised — test, declarations and raise must land in one change, or the tree is red between them.

**The agent definitions.** Nine Markdown definitions live under `.claude/agents/` (code-generation-orchestrator, consistency-auditor, entity-builder, entity-deployer, explorer, migration-supervisor, preconditions-gate-runner, reconciliation-orchestrator, reviewer). Their frontmatter carries a `tools:` comma string. Able to write files today: `code-generation-orchestrator` and `entity-builder` (`Read, Write, Edit, Grep, Glob, Bash`) and `reconciliation-orchestrator` (`Read, Write, Grep, Glob, Bash`). `entity-deployer` carries `Bash` but no `Write`/`Edit`. `explorer` and `reviewer` pin exactly `Read, Grep, Glob`, held by `test_helpers_allow_read_tools_only` in `tests/test_explorer_reviewer_agents.py`; the explorer's body states "You never write, edit or create files; the caller writes `research.md`" and the reviewer's "You never commit and make no tracker writes." **Not there:** no definition contains a write-allowlist declaration — grep over `.claude/agents/` for `allowlist`, `may write`, `darf schreiben`, `writes to` finds only those two prohibition sentences. AGENTS.md carries none either (same grep, no matches); the definitions reference AGENTS.md as the working contract ("Der Arbeitsvertrag steht in der `AGENTS.md` des Repositories", entity-deployer body) but embed their normative clause themselves.

**The byte-identical clause precedent (RB-A1).** Every definition carries a `## Evidence contract (RB-A1)` section whose paragraph must be byte-identical with the §6 blockquote: `_klausel_aus_regelwerk` and `_klausel_aus_agent` plus `test_rb_a1_clause_is_present_verbatim` in `tests/test_regelwerk.py`. All nine definitions match.

**The raise precedent (§7, version 7.0.0, 2026-11-18).** RB-A1 moved level 2 → 4; its enforcer column swapped from `Ramp:agents-evidence-contract` to the existing test ref; the valve left `REGEL_VENTILE` with a closure comment (that comment still stands at `scripts/ramp_valves.py`, "agents-evidence-contract (RB-A1) closed on 2026-11-18"); the bump was MAJOR "because the promise of enforcement changes"; the entry carries the four mandatory lines of §4 (`Geändert:` / `Tests:` / `Agents/Hooks/Templates:` / `lakeswitch-ai:`), held by `test_sync_impact_entry_exists_for_the_current_version` and `test_version_is_semver_and_history_is_monotone` in `tests/test_regelwerk.py`.

**Tests that constrain the raise** (all `tests/test_regelwerk.py`): `test_rules_at_level_three_or_higher_name_an_existing_enforcer` (parametrized; from level 3 a rule must name a real non-Ramp enforcer — this is what forces the column swap), `test_rules_without_an_enforcer_are_at_most_level_two_and_carry_a_dated_ramp`, `test_every_named_ramp_exists_and_no_valve_is_orphaned` (both directions between rule table and `valves()`), `test_a_ramp_without_a_deadline_is_caught`. One mutation test mutates the RB-A4 row **by literal string**: `test_a_level_four_rule_without_an_enforcer_is_caught` copies the file (`_kopie`, which asserts the search string is present) and replaces `| 2 | \`Ramp:agent-writes-allowlist\`` with the level-4 form — once the row is raised, that literal no longer occurs and this mutation test fails with "mutation does not take"; it must then mutate a rule that still stands at level 2 with a valve.

**The planted-fault convention.** Guard tests plant their real fault only under `STAGE2_PLANT_FAULT=1` — `SWITCH = "STAGE2_PLANT_FAULT"` in `scripts/check_guard_test_environment.py`, whose docstring states the repair runner sets the switch itself in the planted proof run alone (ADR 0023); the CI gate `guard-test-environment` fails if verification runs with the switch present. Existing shape: an early branch inside the test, e.g. `tests/test_agent_policy.py::test_subprocess_calls_have_timeouts` appends a faulty line to its own source under the switch; `tests/test_stage2.py` uses the same pattern repeatedly. The counter-check pattern for tests over agent definitions is `tests/test_explorer_reviewer_agents.py`: shared `_assert_*` helpers run against the real files and against planted fixtures, with `test_the_correct_fixture_passes` (RB-G7) plus per-mutation catch tests, including frontmatter `tools:` handling for comma strings and lists.

**Adjacent mechanisms, different layer.** Omnigent's layer-2 write protection covers exactly one path: `PROTECTED_PATHS = {"/.omnigent/config.yaml": …}` in `scripts/omnigent_policy.py`, rendered as the `Edit(//**/.omnigent/config.yaml)` deny rule — the only `Write`/`Edit` mention in `.claude/settings.json`. `scripts/agent_policy.py` (CI gate `agent-policy-drift`) renders and checks the ask/deny lists of `.claude/settings.json` and decides deny/ask/abstain for commands and MCP tool names — run-time permission decisions, not per-agent declarations. "Allowlist" elsewhere is unrelated: `tests/test_ci.py` documents that the CI path allowlist was removed 2026-09-08 and demands named-file allowlists for publish targets; `scripts/verify_lock.py` speaks of the foreign-model environment allowlist (`HARNESS_*`).

**Hand-off gate and bookkeeping.** `scripts/check_research_handoff.py` reads fenced `research-swarm/v2` records; a change without any v2 run is a reported legacy exemption and the gate exits 0 before `spec.md` exists — this bounded change has no v2 run. `plans/INDEX.md` is generated (`scripts/plans_registry.py --index`) and already carries this research.md's row; `plans/` requires frontmatter and allows `human-written, ai-drafted-reviewed` (`provenance.yaml`). `templates/agents-working-pace.md` carries no agent write rules, tools or evidence clause (grep) — the normative agent text lives only in `.claude/agents/` and regelwerk §6.

**Deadline context.** The valve deadline is `2026-12-31` (`ramp_valves.py` `REGEL_VENTILE`). The research note `docs/research/2026-11-24-verified-audit-synthesis-and-roadmap.md` still says twelve valves expire 2026-11-30 — it predates the 2026-11-25 re-dating recorded in the `ramp_valves.py` comment.

### Where it lives

Rule row: `docs/governance/regelwerk.md` §5 A. Valve: `scripts/ramp_valves.py` `REGEL_VENTILE`. Gate: `decisions/gates.yaml` id `ramp-valves`, rendered in `.github/workflows/ci.yml`. Valve-list tests: `tests/test_ramp_valves.py`; rule-assignment tests: `tests/test_regelwerk.py`; agent-definition test precedent: `tests/test_explorer_reviewer_agents.py`; planting switch: `scripts/check_guard_test_environment.py`. Definitions: `.claude/agents/*.md` (provenance: `human-written, ai-drafted-reviewed`, frontmatter `none`). The enforcer file `tests/test_agents.py` does not exist yet — `tests/` allows `human-written`, frontmatter `none` (`provenance.yaml`). `.codex/` holds only `config.toml` and `hooks.json`; **not found:** the `.codex/agents/*.toml` definitions the 7.0.0 entry anticipated.

### What is unclear

- **Bead text not read.** The records of beads coding-harness-5ane.20 and coding-harness-5ane.1 live in the tracker database; I read no tracker record — the topic paragraph in this file's skeleton is the only bead statement I have. [GAP → explore] addressed: no repository artifact states more than that paragraph.
- **Enforcer breadth undecided.** The valve condition names only the allowlist clause ("a writing agent declares where it may write", `ramp_valves.py`), while the RB-A4 row carries three further clauses (never decision tree / never own acceptance report, the "what a human checks" section, the `UNKNOWN` result). Nothing states whether the enforcer must hold all of RB-A4 or only the named clause.
- **Declaration format undecided.** Whether the declaration lives in the definitions' frontmatter (which `provenance.yaml` notes is Claude Code configuration, not a document header) or in a body section (the RB-A1 pattern), and in which wording, no artifact says.
- **Who counts as "able to write" undecided.** Definitions with `Write`/`Edit` are clear cases; `entity-deployer` (Bash without Write/Edit) and the two read-only helpers (prohibition already in prose) are not decided by any artifact.
- **Rule terms not pinned to paths.** "Entscheidungs-Baum" and "eigener Abnahmebericht" are not mapped anywhere I read to `decisions/` (adoption.yaml, answers/, gates.yaml) and the per-change `findings.md`; the mapping above is my reading of the tree.
- **Not read:** `plans/changes/archive/2026-09-29-omnigent-deny-layers/spec.md` (known from `plans/INDEX.md` and the AGENTS.md Omnigent mention), the remaining eight agent definitions' full bodies, `docs/WORKFLOW.md` §3's Omnigent rationale. Their content is an open question, not a guess.

### Which files a change would have to touch

1. `tests/test_agents.py` — new; the function must stand at module level for `_enforcer_exists`. It is also the named home of the still-open RB-A2 enforcer (`agents-tool-scopes` names `tests/test_agents.py::test_read_only_agents_have_no_bash`); writing only the RB-A4 test leaves that valve open — each predicate checks only its own named function.
2. The write-capable definitions under `.claude/agents/` the test holds (today: code-generation-orchestrator.md, entity-builder.md, reconciliation-orchestrator.md; possibly entity-deployer.md and the read-only pair, per the open question above).
3. `tests/test_regelwerk.py` — the RB-A4 literal mutation in `test_a_level_four_rule_without_an_enforcer_is_caught` breaks after the raise and needs a new victim or new literals; a §6 clause comparison (RB-A1 pattern) would extend this file further.
4. `docs/governance/regelwerk.md` — the RB-A4 row (Stufe, enforcer column), the version bump, the §7 entry with the four mandatory lines; `human-decided`, so decision-PR territory. Optionally a §6 clause.
5. `scripts/ramp_valves.py` — `REGEL_VENTILE` loses `agent-writes-allowlist`, closed with a comment per the RB-A1/G7/M6 precedent.
6. This `research.md` — frontmatter gains `neighbours:` (missing today; the bounded precedent `agent-policy-list/research.md` carries `neighbours: []`) and the `ai-drafted-reviewed` provenance block with `produced_by:` and `review:` per its own note and `provenance.yaml`.
7. `plans/INDEX.md` — regenerated by `scripts/plans_registry.py`, never hand-edited.
8. No change to `decisions/gates.yaml` or `.github/workflows/ci.yml`: the `ramp-valves` gate already runs `scripts/ramp_valves.py`.

### Neighbours

Paths for the `neighbours:` header, in descending closeness: `plans/changes/agent-policy-list/spec.md` (active, bead coding-harness-r7zc — one harness-neutral deny/ask policy check for Claude Code and Antigravity; adjacent mechanism, no RB-A4 overlap in its acceptance criteria), `plans/changes/archive/2026-11-06-explorer-reviewer-agents/spec.md` (archived, bead coding-harness-9ll — the agent-definition test precedent this enforcer would follow), `plans/changes/archive/2026-09-29-omnigent-deny-layers/spec.md` (archived — layer-2 denial; not read, listed from `plans/INDEX.md`), `plans/specs/implementation-verification/spec.md` (living spec, bead coding-harness-mfv — derived-file preparation in the verify pipeline the ramp gate runs in).
```
