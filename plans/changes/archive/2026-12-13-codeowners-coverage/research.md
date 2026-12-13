---
title: "Research — codeowners-coverage"
status: accepted
implementation_status: done
date: 2026-11-29
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-5ane.25
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-29", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: bounded
---

# codeowners coverage — Research

## Topic (bead coding-harness-5ane.25)

Class: bounded. Ramp valve 'codeowners-here' (scripts/ramp_valves.py), rule RB-M7 in docs/governance/regelwerk.md; maintainer 2026-11-25 (bead coding-harness-5ane.1): build the enforcer in the 72-hour run; the valve was re-dated to 2026-12-31 meanwhile. Write tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path so that it holds today and fails on a planted fault; then the valve is due and the rule is raised in the rule set (tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open).

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

Stage-2 call, 2026-11-29: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1325 files, 6235 commits, 12 rules.

## Runner exploration — 2026-11-29

Exploration complete — I have read every source the topic touches. Here is the research, ready to append to `plans/changes/codeowners-coverage/research.md`.

---

## What exists today

**The valve.** `codeowners-here` is one of the rule valves in `REGEL_VENTILE` in `scripts/ramp_valves.py` (entry with the re-date comment "Re-dated 2026-11-30 -> 2026-12-31 (maintainer, 2026-11-25, bead coding-harness-5ane.1): the enforcer is not written yet; it is built as its own bounded bead in the 72-hour run of 2026-11-25"): what is waited for is "RB-M7: CODEOWNERS covers every decision path with a line of its own", the enforcer ref is `tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path`, deadline `2026-12-31`. The predicate is `_enforcer_exists` (`scripts/ramp_valves.py`, deliberately a text search and not an import): it greps `^def test_codeowners_covers_every_human_decided_path(` over `tests/test_repo_settings.py`. The moment a module-level `def` of that exact name exists there, `Ramp.due` flips true (`scripts/_verdict.py`, `Ramp.due` — predicate holds or `date.today() >= deadline`).

**The rule.** RB-M7 stands in the M-table of `docs/governance/regelwerk.md`: "Die Eigentümer-Datei deckt jeden Entscheidungs-Pfad ab Tag eins — mit einer **eigenen** Zeile. Ein Auffangeintrag benennt niemanden für einen Pfad, sondern jemanden für alles" — Stufe 2, enforcer column `Ramp:codeowners-here`, `Gilt in: P L I`. The level ladder is §3 "Die Leiter": 1 Konvention, 2 Review, 3 CI berichtend (DRIFT), 4 CI blockierend (BLOCK), 5 Sperre. A rule at Stufe ≤ 2 must name a dated valve (`tests/test_regelwerk.py::test_rules_without_an_enforcer_are_at_most_level_two_and_carry_a_dated_ramp`); from Stufe 3 it must name an existing non-Ramp enforcer (`tests/test_regelwerk.py::test_rules_at_level_three_or_higher_name_an_existing_enforcer`, existence checked by `_enforcer_da`, same `^def name(` text search as the valve predicate).

**No CODEOWNERS file exists.** Glob over `{CODEOWNERS, .github/CODEOWNERS, docs/CODEOWNERS}` finds nothing; the only `CODEOWNERS` in the tree is the vendored `tools/pi/node_modules/ecdsa-sig-formatter/CODEOWNERS` (third-party, not this repository's). One contradiction is on record: the 2ee-triage research (plans/changes/archive/2026-09-20-2ee-triage/research.md, Cluster A table, row RB-M7, snapshot `a144e37` of 2026-09-19) notes "`.github/CODEOWNERS` existiert hier" — today's tree has none. Whether it existed then and was removed, or the note meant the origin repository, cannot be read from this worktree (the explorer has no shell).

**The test file exists and is the intended home.** `tests/test_repo_settings.py` was built by the archived change `2026-10-05-rb-m6-one-account` (rule-set entry 4.0.0 in `docs/governance/regelwerk.md` §7). It holds the ruleset measurement (`measure`, `ruleset_findings`, the invented-answer stubs) and the live check `test_master_has_a_ruleset_with_required_checks` behind `RULESET_ASSERT` (gate `ruleset`, `decisions/gates.yaml`, command `RULESET_ASSERT=1 python3 -m pytest tests/test_repo_settings.py -q -rs`, `placement: writer`). It does **not** define `test_codeowners_covers_every_human_decided_path` (file read in full). The archived spec of rb-m6-one-account (`plans/changes/archive/2026-10-05-rb-m6-one-account/spec.md`, "The rest of the origin file") names the CODEOWNERS check among the origin-repo pieces this repo's file deliberately still lacks. Per the origin description in that change's research §1.2, the origin `portfolio-agentic-engineering/tests/test_repo_settings.py` held "the container fence and CODEOWNERS checks" beside `pruefe_rulesets`.

**The raise mechanism, with precedent.** There is no green state for a due valve: the designed close is "the enforcer is written, the valve falls due, the rule is raised and the valve leaves the list" (`scripts/ramp_valves.py` comment above `_enforcer_exists`; `docs/governance/regelwerk.md` §1.0.0; rb-m6 research §1.3). While due, the gate `ramp-valves` is red (`decisions/gates.yaml` id `ramp-valves`, command `python3 scripts/ramp_valves.py`, `enforcement: block`, `placement: both`; `main()` exits 1 when any valve is due). Two precedents show the raise shape, both MAJOR bumps with the four mandatory history lines of §4: entry 4.0.0 ("RB-M6 — Wortlaut neu, Stufe 2 → 4, Erzwinger um `::test_an_unreachable_api_is_not_a_pass` ergänzt, `Ramp:ruleset-assert` entfällt") and 7.0.0 ("RB-A1 moves from level 2 to 4"). Closed valves leave `REGEL_VENTILE` as dated comments in place (patterns: `merge-freshness` closed 2026-10-08, `ruleset-assert` closed 2026-10-05, `agents-evidence-contract` closed 2026-11-18 — all as comments above the remaining entries). Two ratchets couple the edits: `tests/test_regelwerk.py::test_every_named_ramp_exists_and_no_valve_is_orphaned` forbids both a named valve without a rule and an orphaned valve — removing `REGEL_VENTILE["codeowners-here"]` and swapping the rule row's `Ramp:codeowners-here` must land in one commit. The rule-set version stands at `version: 7.0.0` (frontmatter of `docs/governance/regelwerk.md`).

**What "every human-decided path" can mean — two definitions already in code.** `provenance.yaml` `paths:` carries nine prefixes whose `allowed:` names `human-decided`: `docs/governance/quality-gates.md`, `docs/governance/regelwerk.md`, `decisions/answers/`, `decisions/adoption.yaml`, `decisions/gates.yaml`, `docs/adr/`, `.claude/rules/` (each `allowed: [human-decided]` alone), plus `docs/decisions/` and `docs/governance/` (human-decided among two other classes). The two existing consumers both use **strict equality**: `scripts/enqueue_pr.py` builds its decision-path list with `item["allowed"] == ["human-decided"]` and fails an enqueue with "the pull request touches paths provenance.yaml reserves for human-decided"; `scripts/pr_sync.py` protects branches with `set(allowed) == {"human-decided"}`. A membership reading would additionally cover `docs/decisions/` and `docs/governance/`. The test name alone does not settle this.

**The owner side.** `provenance.yaml` `roles:` maps `data-architect` and `framework-architect` to the single handle `@MPAdesso`; `data-product-owner` and `operations-owner` carry `handle: null` (vacant since 2026-08-14). The valve `provenance-review` (`scripts/ramp_valves.py`) states the roster holds a single handle today.

**GitHub binds nothing yet.** The branch ruleset does not require code-owner review (`require_code_owner_review: false`, live read 2026-10-05, rb-m6 research §1.4; same in the invented answers of `tests/test_repo_settings.py::_todays_rules`), and the second approval is deliberately not asked for while one account holds every role (module docstring of `tests/test_repo_settings.py`; rule-set entry 4.0.0). A CODEOWNERS file today is a coverage statement, not a GitHub-enforced gate. Context in the architecture docs: CODEOWNERS is the lakeswitch-ai boundary — `docs/architecture/target-architecture.md`: "Branch protection is the security boundary in all three (portfolio ruleset RB-M6; lakeswitch CODEOWNERS + `floor.yml`)".

**The due-check test the topic names does not exist.** `tests/test_ramp_valves.py` holds exactly one test, `test_the_valve_list_is_not_empty`. `test_no_valve_is_due_and_still_open` occurs in the tree only as a claim: `scripts/ramp_valves.py` docstring ("`tests/test_ramp_valves.py` fails as soon as a valve is due and still open"), the comment above `_enforcer_exists`, and `docs/governance/regelwerk.md` §1.0.0 ("…wird das Ventil fällig, und `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` verlangt, dass die Regel hier hochgestuft wird"). Today the only forcing function is the `ramp-valves` gate's exit code. Not found anywhere as code.

**Mutation evidence.** The ratchet lives in `scripts/mutation_evidence.py` (moved out of `tests/test_ci.py`, bead coding-harness-diic): `MUTATIONS_NAMEN` counts `def test_…goes_red|red_on|refuses|is_not_a_pass|notices…(` name forms; `pruefling` resolves the script a gate runs, and for a gate that runs a test file (the `ruleset` gate runs `tests/test_repo_settings.py`) the evidence lies in that file. The caution comment in `tests/test_ci.py` (lines ~549-555) explains when a planted-fault name counts as evidence and when `flags` naming is the honest choice.

## Where it lives

Valve: `scripts/ramp_valves.py`, `REGEL_VENTILE["codeowners-here"]`, predicate `_enforcer_exists`; verdict vocabulary `scripts/_verdict.py` (`Ramp.due`, `Level`). Rule: `docs/governance/regelwerk.md` M-table row RB-M7, ladder §3, change procedure §4, history §7 (version 7.0.0). Enforcer home: `tests/test_repo_settings.py`. Path map: `provenance.yaml` (`paths:`, `classes:`, `roles:`). Existing human-decided-path consumers: `scripts/enqueue_pr.py`, `scripts/pr_sync.py`. Gate list: `decisions/gates.yaml` (ids `ramp-valves`, `ruleset`). Due-check claim: `docs/governance/regelwerk.md` §1.0.0 and the `scripts/ramp_valves.py` docstring. Kit classification: `scripts/kit/manifest.yaml` — `tests/test_repo_settings.py` `mechanismus` (lines ~309-311), `provenance.yaml` `mechanismus` (~367-369), `.github/` `bestand` catch-all (~422-424) with three mechanismus exceptions (`.github/workflows/ci.yml`, `.github/PULL_REQUEST_TEMPLATE/`, `.github/pull_request_template.md`), `templates/repo-settings.md` `mechanismus` as "the hosting settings the rules rely on" (~350-352); probe rules in `scripts/kit/probe.py` (`REIST_NICHT` map, ~194-207) under the rule "falls in der Leerprobe grün aus, oder steht mit Grund in probe.REIST_NICHT" (manifest header). Neighbouring artefacts already on the topic: `plans/changes/archive/2026-10-05-rb-m6-one-account/` (research §1.2, §1.3, spec "The rest of the origin file"), `plans/changes/archive/2026-09-20-2ee-triage/research.md` (row RB-M7), `plans/changes/archive/2026-11-06-ledger-instance-layout/research.md` (describes the valve vocabulary and names the due-check claim as a docstring claim, not a test). `plans/INDEX.md` already lists this change's research.md (row `changes/codeowners-coverage/research.md`, bead coding-harness-5ane.25).

## What is unclear

1. Whether `.github/CODEOWNERS` existed at the 2ee snapshot (`a144e37`, 2026-09-19) and was removed, or the 2ee note referred to the origin repository — not readable from this worktree (no shell, no git history). Today: not there.
2. Which "human-decided path" definition the new test uses — strict equality as both existing consumers read it, or membership. Open for spec; the two consumers agree on strict.
3. Where the owners file lives (repository root, `.github/`, `docs/`). GitHub's search order for the file is external knowledge and is not stated in any repository text; the only in-repo location claim is the 2ee note's `.github/CODEOWNERS`. Which paths the entries name (the single roster handle `@MPAdesso` for all nine prefixes?) is unspecified by the bead topic.
4. Whether the change also writes `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` — the topic names it as the raiser, regelwerk §1.0.0 and the ramp_valves docstring claim it, but it does not exist and the topic does not say to build it. Open for spec/plan.
5. Whether the CODEOWNERS file travels: `tests/test_repo_settings.py` is `mechanismus` and must hold in the probe copy, while `.github/` is a `bestand` catch-all — a file the traveling test reads but that stays home turns the Leerprobe red unless the file is marked `mechanismus` (the three exceptions' pattern) or a `REIST_NICHT` entry states the reason. Not decided anywhere.
6. Target Stufe of the raise — 3 (berichtend) or 4 (blockierend); both raise precedents went 2 → 4. The maintainer's row to write, not the agent's.
7. Whether `templates/repo-settings.md` (mechanismus, "the hosting settings the rules rely on") gains an owners-file section so RB-M7 reaches instances — the word "codeowners" occurs nowhere under `templates/` (repo-wide grep), and RB-M7's `Gilt in` is P L I, so §4's fourth history line must say something either way.

## Which files a change would have to touch

- `tests/test_repo_settings.py` — the enforcer exactly as `test_codeowners_covers_every_human_decided_path` (module-level `def`, name pinned by `_enforcer_exists`'s text search), plus planted-fault tests; the file's module docstring says what the file may claim (ruleset only today).
- The CODEOWNERS file itself (location an open point above).
- `docs/governance/regelwerk.md` — RB-M7 row (Stufe, enforcer column from `Ramp:codeowners-here` to the test ref), frontmatter `version:`/`updated:`, §7 entry with the four mandatory lines (§4); `Gilt in` stays P L I. A PR touching this file is a decision PR by class (`provenance.yaml` reserves `docs/governance/regelwerk.md` for `human-decided`; precedent PR #55: title `decide(governance): …`, label `decision`, rb-m6 research §1.8).
- `scripts/ramp_valves.py` — remove `REGEL_VENTILE["codeowners-here"]`, leave the dated close comment (pattern of the three closed valves), in the same commit as the rule row per the two `tests/test_regelwerk.py` ratchets.
- Conditionally: `scripts/kit/manifest.yaml` (mechanismus entry for the owners file) and/or `scripts/kit/probe.py` (`REIST_NICHT`), per unclear point 5; `tests/test_ramp_valves.py` if the missing due-check test is in scope; `templates/repo-settings.md` if instances are to carry the file.
- Not touched: `decisions/gates.yaml` (no new gate — the enforcer runs under the floor `pytest` gate and inside the `ruleset` gate's file run), `provenance.yaml` (read, not edited).

---

That is the complete phase-1 exploration for the change. Nothing was designed, recommended or judged; the seven open points are stated as questions, not decisions, and every fact carries its source path and symbol.
