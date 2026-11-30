---
title: "Research — commit-identity"
status: draft
implementation_status: none
date: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-11-30
supersedes: null
superseded_by: null
bead: coding-harness-5ane.21
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-11-30", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: bounded
---

# commit identity — Research

## Topic (bead coding-harness-5ane.21)

Class: bounded. Ramp valve 'commit-identity' (scripts/ramp_valves.py), rule RB-P4 in docs/governance/regelwerk.md; maintainer 2026-11-25 (bead coding-harness-5ane.1): build the enforcer in the 72-hour run; the valve was re-dated to 2026-12-31 meanwhile. Write tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers so that it holds today and fails on a planted fault; then the valve is due and the rule is raised in the rule set (tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open).

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).

Stage-2 call, 2026-11-30: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1325 files, 6259 commits, 12 rules.

## Runner exploration — 2026-11-30

Research complete. Here is the phase-1 result for `commit-identity`, prose ready to append to `plans/changes/commit-identity/research.md`.

---

## What exists today

**The rule.** RB-P4 stands in `docs/governance/regelwerk.md` (§5, family P — Provenienz, row `RB-P4`), German: "Commits tragen eine echte Identität und, wo ein Assistent beigetragen hat, den entsprechenden Trailer. Auf Entscheidungs-Pfaden lehnt die CI Verstöße ab" — Stufe 2, enforcer column `Ramp:commit-identity`, gilt in P L I. The rule set's frontmatter reads `version: 7.0.0`, `updated: 2026-11-18`, `provenance: human-decided`. The level ladder (§3 of the same file) defines Stufe 2 as review-only ("ein Mensch sieht es im Pull Request — wenn er hinsieht"), Stufe 3 as CI reporting (DRIFT) and Stufe 4 as CI blocking (BLOCK, "ohne Fix kein Merge").

**The valve.** `scripts/ramp_valves.py` carries `REGEL_VENTILE["commit-identity"]`: "RB-P4: real identity and trailers on commits that touch decisions", enforcer `tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers`, deadline `2026-12-31`. The comment above the entry records the re-date 2026-11-30 → 2026-12-31 (maintainer, 2026-11-25, bead coding-harness-5ane.1: the enforcer is built as its own bounded bead in the 72-hour run). The predicate is `_enforcer_exists` in the same file: a deliberate text search for `^def test_recent_commits_carry_a_real_identity_and_trailers(` at line start in `tests/test_repo_settings.py` — so only a top-level `def` with exactly that name makes the valve due, and it does so regardless of whether the test passes. `Ramp.due` (`scripts/_verdict.py`) is true when the predicate holds **or** `date.today() >= deadline`; after 2026-12-31 the valve is due even without the enforcer.

**What turns red when the valve is due.** The gate `ramp-valves` in `decisions/gates.yaml` runs `python3 scripts/ramp_valves.py` with `job: verify`, `enforcement: block`, `placement: both`; `main()` in `scripts/ramp_valves.py` exits 1 when any valve is due. So once the enforcer function exists (or the deadline passes), every local `make verify` and hosted verify run is red until the valve leaves the list — the test and the rule raise must land together. Separately, the due-check test `test_no_valve_is_due_and_still_open` — named in the bead topic, in a comment in `scripts/ramp_valves.py` ("`tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` demands that the rule be raised"), and in the rule set's §7 entry 1.0.0 — is **not there** in this repository: `tests/test_ramp_valves.py` contains only `test_the_valve_list_is_not_empty` (its docstring calls it "the first, small enforcer" here), and the rule set's 6.0.0 entry (§7, "Tests:" line) documents "tests/test_ramp_valves.py nennt kein einzelnes Ventil mehr". The 1.0.0 entry is append-only history (RB-P5) and cannot be corrected in place. The working enforcement of "due" is the gate, not a named test.

**The target file.** `tests/test_repo_settings.py` exists and holds the RB-M6/RB-G7 ruleset assertion: the pure function `ruleset_findings` and `measure`, the live test `test_master_has_a_ruleset_with_required_checks` behind the environment variable `RULESET_ASSERT` (gate `ruleset`, `placement: writer`), and planted-fault tests (`test_the_ruleset_check_goes_red_when_a_rule_is_removed` — comment "planted fault F03", `test_an_unreachable_api_is_not_a_pass`). It defines neither `test_recent_commits_carry_a_real_identity_and_trailers` nor `test_codeowners_covers_every_human_decided_path`; the archived spec `plans/changes/archive/2026-10-05-rb-m6-one-account/spec.md` (criterion 10) reserved both names on purpose so their valves would not fall due early. The file's kit role is `mechanismus` (`scripts/kit/manifest.yaml`, entry `tests/test_repo_settings.py`, reason: the live part runs only in the gate `ruleset`, the rest checks invented API answers, so it holds in the probe copy).

**The raise contract.** `tests/test_regelwerk.py` holds the rule-set mechanics: `test_rules_at_level_three_or_higher_name_an_existing_enforcer` (a rule at level ≥ 3 must name an existing `tests/…::function`), `test_rules_without_an_enforcer_are_at_most_level_two_and_carry_a_dated_ramp`, `test_every_named_ramp_exists_and_no_valve_is_orphaned`, `test_version_is_semver_and_history_is_monotone`, `test_sync_impact_entry_exists_for_the_current_version`. §4 SYNC IMPACT of the rule set: every change raises `version:` and adds a §7 entry with exactly four lines (Geändert · Tests · Agents/Hooks/Templates · lakeswitch-ai); MAJOR when a rule's meaning changes.

**Three closed valves show the established raise pattern**, each as an inline closing comment where the entry stood in `REGEL_VENTILE` (`scripts/ramp_valves.py`): "ruleset-assert" (RB-M6) closed 2026-10-05 with rule set 4.0.0 — change `plans/changes/archive/2026-10-05-rb-m6-one-account/`, row rewritten in German, Stufe 2 → 4, `Ramp:` replaced by two test references, maintainer decided 2026-10-05, decision PR; "merge-freshness" (RB-G7) closed 2026-10-08 with rule set 6.0.0 — change `plans/changes/archive/2026-10-08-rb-g7-merge-freshness/spec.md`; "agents-evidence-contract" (RB-A1) closed 2026-11-18 with rule set 7.0.0 — level 2 → 4 because the enforcer test already existed while the valve "named a file that never existed": "The test was there; the assignment was missing", MAJOR "because the promise of enforcement changes" (§7 entry 7.0.0).

**What identity and trailers mean in practice here.** `prompts/07-commit.md` (phase 7) prescribes: Conventional Commits with a bead scope (`feat(<bead>): …`), English subject and body, "Provenance is declared: `Co-Authored-By:` or `Assisted-by:` where an assistant took part", and a `Closes-Bead: <id>` trailer when a commit finishes the work item. Observed practice, recorded in the commit ledger embedded in `plans/changes/ontology-relation-layer/research.md` (fields `author_utc`, `body`, `subject`, `touched_mapped_paths` per commit): real commits carry `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and sometimes `Claude-Session: <url>` under the maintainer's authorship. ADR 0008 (`docs/adr/0008-merge-confirms-a-decision.md`) is the identity basis: agents act under the maintainer's GitHub account; a bot identity for agents is the named upgrade path, "not now". No other repository text defines what a "real identity" is — the grep for `Co-Authored-By|Assisted-By|Generated-By` over the tree hits only `prompts/07-commit.md`, research plans/findings and two `docs/research/` notes, nothing in `docs/adr/` or `docs/governance/`.

**Existing code a history-reading test can stand on.** `scripts/close_merged_beads.py::raw_trailers(message)` selects and unfolds trailers through `git interpret-trailers --parse` in a scrubbed environment (no repository or user git config, `GIT_CONFIG_SYSTEM`/`GIT_CONFIG_GLOBAL` to `os.devnull`); it feeds the `Closes-Bead` collection with malformed-line reporting and is reused by `scripts/enqueue_pr.py::head_trailers`, which enforces "the head carries exactly one `Closes-Bead`, naming a known bead that is not closed". `scripts/stage2_research_history.py` demonstrates bounded local git-history collection with a deadline and an equally scrubbed environment; it produced the ledger above.

**Where the test would run.** The floor gate `pytest` in `decisions/gates.yaml` (`python3 -m pytest tests/ -q -n auto`, `enforcement: block`, `floor: true`, `placement: both`) runs the whole suite in every `make verify` and in the hosted CI job `verify`, which checks out with `fetch-depth: 0` (`.github/workflows/ci.yml`, `actions/checkout@v4`) — full history is present there. The scheduled drift job checks out without a fetch-depth, but the `pytest` floor gate is not part of it. The mutation-evidence convention lives in `tests/test_ci.py`: a gate whose command runs a test file carries mutation evidence as test names matching `MUTATIONS_NAMEN` (comment block above its RB-G7 section; names like `…goes_red…` and `…is_not_a_pass…`, `OHNE_MUTATIONSTEST` may only shrink) — and the comment warns that a `…flags…`-style name avoids being counted for the wrong gate.

**The sibling valve in the same file.** `codeowners-here` (RB-M7) names `tests/test_repo_settings.py::test_codeowners_covers_every_human_decided_path`, likewise re-dated to 2026-12-31, and **no CODEOWNERS file exists** in the repository (glob over `CODEOWNERS`, `.github/CODEOWNERS`, `docs/CODEOWNERS` finds none). Defining that second function name would make a second valve due; the `commit-identity` change has no reason to touch it.

**Decision paths.** RB-P4's second sentence ("Auf Entscheidungs-Pfaden lehnt die CI Verstöße ab") and the valve's "what" ("commits that touch decisions") meet the notion RB-M7 uses; the provenance map `provenance.yaml` (class `human-decided`: "Ein Mensch hat entschieden. ADRs, Regelwerk, Gate-Records, Roster") reserves it among others for `docs/adr/`, `docs/governance/regelwerk.md`, `docs/governance/quality-gates.md`, `docs/governance/fehler-katalog.md`, `decisions/answers/`, `decisions/adoption.yaml`, `decisions/gates.yaml`, `docs/decisions/`, `.claude/rules/`.

**The change folder's own state.** `plans/changes/commit-identity/` holds `research.md` (header: `class: bounded`, `bead: coding-harness-5ane.21`, `provenance: human-written` with an instruction to switch it to `ai-drafted-reviewed` plus `produced_by:`/`review:` once a model fills it) and `decisions.md` (phase-1a interview skipped, status `skipped`, reason: bounded enforcer the bead fully specifies, run under the bounded standing grant and the maintainer's 2026-11-25 order, bead coding-harness-5ane.1). `plans/INDEX.md` lists `changes/commit-identity/research.md` (draft, none, 2026-11-30). The header carries no `neighbours:` key yet; the candidates are named below.

## Where it lives

Rule row: `docs/governance/regelwerk.md`, §5 family P, row `RB-P4`. Valve: `scripts/ramp_valves.py`, `REGEL_VENTILE["commit-identity"]`, predicate `_enforcer_exists`, verdict class `Ramp` in `scripts/_verdict.py`. Gate: `ramp-valves` in `decisions/gates.yaml`; floor gate `pytest` in the same file. Target test: `tests/test_repo_settings.py`. Rule-set tests: `tests/test_regelwerk.py`. Due-list test: `tests/test_ramp_valves.py`. Trailer parsing: `scripts/close_merged_beads.py::raw_trailers`, reused in `scripts/enqueue_pr.py::head_trailers`. History reading: `scripts/stage2_research_history.py`. Practice text: `prompts/07-commit.md`. Identity basis: `docs/adr/0008-merge-confirms-a-decision.md`. Provenance map: `provenance.yaml`. Kit role: `scripts/kit/manifest.yaml`. Precedents: `plans/changes/archive/2026-10-05-rb-m6-one-account/` (spec, research), `plans/changes/archive/2026-10-08-rb-g7-merge-freshness/spec.md`, §7 entries 4.0.0, 6.0.0 and 7.0.0 of the rule set.

## What is unclear

1. **The bead's own text was not read in this phase.** The tracker is a Dolt database and this phase's tools are read-only file, grep and glob; the topic above is the copy in `research.md` and the skip reason in `decisions.md`. Whether the bead fixes the window ("recent" = how many commits or since when), the scope (all commits versus only commits touching decision paths), and what counts as a fake identity is not known from here — the copies read do not name them.
2. **No repository source defines "a real identity".** RB-P4's row is one sentence; `prompts/07-commit.md` states practice (whose trailers to declare), not a measurement. Which author/committer names or emails would count as violations (placeholders, unset identity, undeclared bot strings) is not written anywhere I read — and I distinguish this from "I read it and there is none": no governance file, ADR or prompt I opened defines it.
3. **The cited due-check test is not there.** `test_no_valve_is_due_and_still_open` is named in the bead topic, in a `scripts/ramp_valves.py` comment and in the rule set's append-only 1.0.0 entry, but does not exist in `tests/test_ramp_valves.py`; whether the change recreates it or relies on the gate `ramp-valves` is not stated by any source here.
4. **Target level of the raise.** The rule's own wording ("lehnt die CI Verstöße ab") and both precedents (RB-M6, RB-A1: Stufe 2 → 4) point to CI-blocking, but the raise is a decision pull request on a `human-decided` file (house rule 8, `prompts/07-commit.md`) — the level is the maintainer's to confirm, not a fact.
5. **Behavior in the kit probe.** `tests/test_repo_settings.py` has kit role `mechanismus` and the probe copy runs its tests in a foreign checkout (`scripts/kit/manifest.yaml` reason line); a history-reading test would see the probe checkout's real history, unlike the API answers the file invents today. No text I read addresses that.
6. **Whether the check looks only at `git log`** or also at GitHub-side data (author versus committer on merge-queue merges) is not stated anywhere read.

## Which files a change would have to touch

- `tests/test_repo_settings.py` — define `test_recent_commits_carry_a_real_identity_and_trailers` as a top-level function (the valve predicate matches `^def <name>\(`), with planted faults in the file's existing style.
- `docs/governance/regelwerk.md` — the RB-P4 row (level, enforcer reference replacing `Ramp:commit-identity`), `version:` bump, `updated:`, a new §7 entry with the four mandatory lines; the file is `human-decided`, so the raise travels as a decision PR (`decide(governance): …`, label `decision`, per house rule 8 and `prompts/07-commit.md`).
- `scripts/ramp_valves.py` — remove the `commit-identity` entry from `REGEL_VENTILE` with a closing comment in the established inline form ("closed on …, rule set …"); `tests/test_regelwerk.py::test_every_named_ramp_exists_and_no_valve_is_orphaned` holds both directions.
- `plans/INDEX.md` — regenerated through `scripts/plans_registry.py` (`--index`); a stale index is BLOCK in the gate `plans-registry`.
- The change folder's own `research.md` frontmatter — `provenance: human-written` → `ai-drafted-reviewed` with `produced_by:` and `review:` once a model fills it (instruction already in the skeleton; `provenance.yaml` classes).
- Not to touch, per the facts above: `tests/test_ramp_valves.py` (unless open question 3 decides otherwise), any CODEOWNERS file (none exists; RB-M7's valve `codeowners-here` must stay open — defining its function name would turn a second valve due), and `.github/workflows/ci.yml` (generated, held by the gate `ci-drift`; no new gate entry is needed because the enforcer runs in the floor gate `pytest`).

## Neighbours (for the header)

- `plans/changes/archive/2026-10-05-rb-m6-one-account/spec.md` — created the target test file, closed valve `ruleset-assert` the same way (rule set 4.0.0), reserved this change's function name in its criterion 10.
- `plans/changes/archive/2026-10-08-rb-g7-merge-freshness/spec.md` — enforcer extension and valve close on the same file, rule set 6.0.0.
- `plans/changes/ontology-relation-layer/research.md` — open change; its embedded commit ledger records author/trailer practice, collected through `scripts/stage2_research_history.py`.

---

Phase-1 exploration is done; no design, no recommendation, nothing written to disk — the runner owns `research.md`.
