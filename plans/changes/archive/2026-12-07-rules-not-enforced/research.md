---
title: "Research — rules-not-enforced"
status: accepted
implementation_status: done
date: 2026-12-05
last_reviewed: 2026-12-07
updated: 2026-12-08
supersedes: null
superseded_by: null
bead: coding-harness-eh3w
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-05", model: "glm-5.3-flash"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
class: spike
---

# rules not enforced — Research

## Topic (bead coding-harness-eh3w)

> Class: spike. Why: the maintainer asked on 2026-11-14 (2026-11-14T17:35Z) how to get more compliance into the runner and the processes, and added: and thereby less redundancy. Observed on 2026-11-14: free-text cells and citations refused or misread (swarm citations with # marks, 3 unknown Where cells and 13 free-text Origin cells in the loop of verify-cheap-before-admission, a folder name read as a bead id in pull request 390); the orchestrator edited loop-record cells by script because the runner has no verb for it; a test pinned a read date; bead notes carried estimated instead of clock times; the same mechanism at many sites (seven git launches until run_git, four more tools launching git themselves; the worker default computed twice, in scripts/stage2.py and scripts/verify_run.py; one rule restated in four to six documents that then disagree, loop rows L1-4, L1-7, L1-10 of verify-cheap-before-admission; two free-model rules with separate exclusion lists). What: one ranked list, by observed failures, of (1) rules AGENTS.md or WORKFLOW.md state but no code enforces ('stated, not enforced'), (2) free-text fields in runner records that should take closed values, (3) places where a person or agent edits runner output by hand, (4) mechanisms or statements that exist more than once and drift; for each the choke point that would hold it (one helper plus a source test, a closed value set issued by the runner, a derived instead of stored value, a single source a document cites instead of restating) and whether a bead exists (coding-harness-z3d2, coding-harness-91bf, coding-harness-6zpj, coding-harness-t2wm are known). Output: a research note and one bead per item worth building. Appetite: 3 hours.

Stage-2 call, 2026-12-05: explore · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1410 files, 6738 commits, 12 rules.

## Runner exploration — 2026-12-05

Research complete. Here is the phase-1 report for `rules-not-enforced`, as prose ready to append to `plans/changes/rules-not-enforced/research.md`.

---

**Suggested header addition** (the runner owns the file):

```
neighbours:
  - plans/changes/ontology-relation-layer/research.md
  - plans/changes/ontology-relation-layer/decisions.md
  - plans/specs/implementation-verification/spec.md
  - plans/changes/archive/2026-11-26-verify-cheap-before-admission/findings.md
  - plans/changes/archive/2026-11-16-swarm-citation-feedback/spec.md
  - plans/changes/archive/2026-11-26-flaky-swarm-leak-test/spec.md
```

## What exists today

**The rule-statement side.** The repository states its rules in three places: `AGENTS.md` (repo root, the one instruction file, pinned by `tests/test_entry_points.py::test_agents_md_is_the_only_instruction_file`, RB-S1), `docs/WORKFLOW.md` (the full doctrine), and `docs/governance/regelwerk.md` v9.0.0 — the rule registry: 33 normative rules with stable ids `RB-<Familie><n>` (frontmatter `id_scheme`, docs/governance/regelwerk.md:20), a five-level enforcement ladder (§3, "Die Leiter": 1 Konvention … 5 Sperre), an enforcer column naming `tests/<file>::<function>` or `ci.yml#<step>` per rule, and a hard rule of its own: a rule below level 3 must name a dated ramp valve (`Ramp:<ventil>`, §2). `tests/test_regelwerk.py` checks the *assignment*, not the rules: every rule at level 3+ names an enforcer that exists, every rule below carries a valve (`_regeln`, `ZEILE_RE`; its docstring: "a rule with neither is a request pretending to be a rule"). Valves live in `scripts/ramp_valves.py` and turn loud on their date through the `ramp-valves` gate (decisions/gates.yaml:294-302). Examples of stated-but-deliberately-unenforced rules inside the registry: RB-A2 (agent tool scopes, level 2, `Ramp:agents-tool-scopes`) and RB-A3 (self-declared verification is none, level 2, `Ramp:skill-outputs-transfer`) (regelwerk.md §5, table A).

**The enforcement machinery that exists.** `decisions/gates.yaml` is "THE ONE LIST" (D-10, its header line 1): 24 gates, closed vocabularies `enforcement: advisory/report/block`, `placement: hosted/writer/both`, `cost: seconds/minutes` (constants `ENFORCEMENT`, `JOBS`, `SUBSETS`, `PLACEMENT` in scripts/ci_gates.py:46-77); `.github/workflows/ci.yml` is generated from it and held by the `ci-drift` gate; `docs/governance/gate-catalog.md` is generated via `ci_gates.py --catalog` (docstring lines 17-18, bead i0l) — the repository already has one derived-document pattern. The stated-rules-without-gates cases, each checked against the full gate list read above:

- **Tracker one-writer rule (house rule 4):** AGENTS.md states its own non-enforcement ("Until the D-60 write guard exists, this is stated, not enforced"). A `D-60` search of the tree matches only plan and journal documents (plans/changes/ontology-relation-layer/, plans/changes/archive/*, docs/journal/*) — no code; the write guard is not there.
- **English-only rule (house rule 1):** the gate list contains no language gate, and `scripts/check_docs.py` checks frontmatter core keys (`PFlicht`, :28-39), local links and anchors only (its docstring). The remaining German is tracked as bead coding-harness-yim (AGENTS.md rule 1).
- **House rules 10 (accepted minor limits) and 11 (code before prose):** no gate in gates.yaml and no `check_*.py` named for either (the 15 `check_*.py` scripts are enumerated in the gate list's commands).
- **P1 cap (≤ 10 beads):** tracker-side; no gate in gates.yaml reads tracker priorities (`needs_tracker` gates render the export for parsing only — `bead-export`, `dangling-beads`, gates.yaml:155-176).
- **PR shape rules ("three per hot file, sliced over ~800 lines", daily sync, 15:00 question block):** `scripts/pr_sync.py` and `scripts/enqueue_pr.py` contain no match for hot-file, slicing or count rules (grep `hot|800|slice|three`: no matches in either). `enqueue_pr.py` does enforce the trailer: the head "carries exactly one `Closes-Bead`, naming a known bead that is not closed" (:18, `_closes_bead` at :758).
- The enforcement philosophy is stated doctrine: "The stop hook is the comfort layer, not the enforcement" (docs/WORKFLOW.md:633), and a hook that locks the wrong things gets switched off (regelwerk.md §3, level-5 warning). A rule-registry gap was already measured: "The nine house rules and the operating rules of docs/WORKFLOW.md are outside it. All seats agree that no check reads a rule-to-gate edge from decisions/gates.yaml" (ontology-relation-layer decisions.md Q-2 context, :91). The registry-era statement says *nine* house rules; AGENTS.md now carries *eleven* (rules 10 and 11 are dated 2026-11-22 and 2026-11-24) — the summary and the doctrine have drifted by two rules since 2026-11-19.

**Free-text fields and the closed vocabularies that already exist.** The findings/loop row reader is one module, `scripts/findings_reader.py` ("the one reader of findings rows", bead coding-harness-qut1): row columns are fixed (`ROW_COLUMNS = ["ID", "Severity", "Dimension", "Origin", "Where", "Finding", "Reviewer", "Status", "Broke a test"]`, :107) but Origin, Where and Finding are free text; `Status` has a closed cell grammar (`STATUS_CELL`, :316; `LEGACY_DUPLICATE_STATUSES`, :167); the whole input grammar (headings, table lines, gaps) is written down once in its docstring. The `finding-duplicates` gate holds the canonical duplicate form only for rows added or changed against the merge base (gates.yaml:178-186, bead qut1). Swarm citations are typed references resolved against frozen source bytes (`scripts/stage2_research_refs.py`, docstring; the form is free text `"path::heading"` — swarm-citation-feedback decisions.md Q-1 context, :31); runner-issued citation ids were split out as their own feature bead coding-harness-z3d2 (swarm-citation-feedback decisions.md Q-1 answer, :27; spec.md:118). Model declarations already have a closed vocabulary check: `free_rule_problems` (scripts/stage2.py:2572-2608) refuses a free rule whose provider is not the Go launch provider, whose input is not `implementation-diff`, or whose exception entries lack id/date/reason. Plan time records have one writer/grammar: `scripts/time_records.py` ("the one writer, parser and inserter of a plan's fixed time records", bead coding-harness-v6vk), imported by the runner, `harness.py time-log` and the run report. Runner-verb output is schema-validated where it exists (`scripts/next_step_schema.json` beside `scripts/next_step.py`). Front matter has two declared debts: the hand-written header parser `scripts/plans_registry.py:215` (`_git_bytes`; the parser itself at :39 per ontology-relation-layer research.md:264) and bead coding-harness-rg8i (one front-matter module, a gate against private parsers — ontology-relation-layer research.md:268-272).

**Hand edits of runner output — observed and codified.** The archived loop record of verify-cheap-before-admission is the evidence base: nearly every row's status reads "fixed — orchestrator hand edit `<sha>` (Opus subagent, maintainer's word of 2026-11-14)" (plans/changes/archive/2026-11-26-verify-cheap-before-admission/findings.md, rows L1-1 through L3-4, :500-525). The runner's verb set is `VERBS` (scripts/stage2.py:15781-15793: explore, draft, implement, repair, triage, spec-review, review-loop, release-loop, review, probe, prepare-loop) plus `session` and `prepare-explore` (dispatch :15956-16030). `triage` is the one verb that edits a loop row, and only its status: argument `ROW=STATUS` plus a reason, with "the Broke a test proof mark stays the runner's" (argparse help, :15806-15824). No verb writes Origin or Where cells (not found in the VERBS dispatch or the argparse help). AGENTS.md codifies the hand paths: findings returned as text are "committed unchanged by the orchestrator, which says so in the commit"; a hand repair "marks the loop row `fixed`, regenerates the index after a header edit and stamps after local midnight" (docs/WORKFLOW.md §4 per AGENTS.md's citation). The boundary doctrine exists: when no choke point closes a mechanism, the spec names it (docs/WORKFLOW.md:2296-2298).

**Duplications and their current state.** Three of the four mechanisms the bead observed are still open, one is repaired:

- *Repaired — worker sizing:* the rule lived three times with three machine readings (loop row L2-6, findings.md:518); today it lives once, `verify_run.worker_bound` (scripts/verify_run.py:324, docstring: "so the rule lives once"), and the targeted check sizes through it (`verify_run.worker_bound` call at scripts/stage2.py:9547); the proof is `tests/test_stage2.py::test_targeted_and_full_check_size_workers_by_one_rule` (named in L2-6's status cell).
- *Open — git launchers:* `run_git` exists only in scripts/stage2.py:6841; three further git helpers sit in the same module (`_git_bytes` :4174, `_git_output` :6670, `_git_bytes` :7201), and about twenty other modules define their own wrappers (`_git`/`_git_bytes`/`_git_run`/`_git_dir` in check_frontmatter_current.py, check_interview_minimums.py, ci_gates.py, close_merged_beads.py, enqueue_pr.py, hooks/stamp_staged.py, leakcheck.py, outcome_test.py, plans_registry.py, research_capture.py, stage2_research_history.py, stage2_runs.py, stage2_session.py, stage2_swarm.py, touch_map.py, verify_duration.py, verify_run.py — counted from a `def .*git` search over scripts/). Whether every stage2.py git path reaches `run_git` was not audited.
- *Open — two free-model exclusion lists, stated:* `model-endpoints.yaml` carries the review loop's `free_stage` rule with its own dated exclude records (:495-509) and the research swarm's `online_free` rule with a plain exclude list (:730-734); the comment between them states the drift risk verbatim: "The research swarm's free rule keeps the same exclusions as the review loop's free stage … Until one shared exclusion list exists, an exclusion added above is added here as well" (:724-729). Consumers: `stage2_free.py` (the loop's policy), `stage2_availability.py` (:701-705, :1206) and `stage2_research_run.py` (:805-:2073, `online_free` role checks) for the swarm's.
- *Open — one prose rule restated in six places:* loop rows L1-4, L1-7, L1-10, L1-11 name `prompts/05-verify.md`, `docs/governance/gate-catalog.md`, `docs/how-it-works.md`, `docs/testing.md`, `docs/WORKFLOW.md` and the `decisions/gates.yaml` header as carriers of the admission/slot rule that disagreed with the gate list (findings.md:503-510); the repairs were hand edits (commits c366c2a2, d5f36b49 per the status cells), not a derivation, so nothing holds the six texts together today. House rule 9 is likewise restated outside AGENTS.md: `templates/agents-working-pace.md` repeats it ("One entry point and one writer per action … one choke point", :10-14) together with the second-finding rule (:24-28) that docs/WORKFLOW.md also carries (:2282-2298).

**Related known beads, as far as repository text shows** (tracker states not readable here — see below): coding-harness-z3d2 runner-issued citation ids (feature, own explore — swarm-citation-feedback decisions.md:27); coding-harness-91bf "derived, not stored: provenance, implementation status, updated, index" (ontology-relation-layer research.md:268-271); coding-harness-6zpj the contract widening the stand-in log name guard (flaky-swarm-leak-test decisions.md Q-3, :74-84, spec.md:182); coding-harness-t2wm the swarm-citation-feedback change itself, done (plans/INDEX.md:561-565); coding-harness-73gi the rule-registry epic, which per the maintainer's split answer owns "the rule list and its enforcement states" while the ontology change owns the typed `Rule` reading and the "rule loses its last gate" check (ontology-relation-layer decisions.md Q-2, :73-94); coding-harness-rg8i one front-matter module; coding-harness-qut1 the findings reader; coding-harness-v6vk the time records.

## Where it lives

Rule statements: `AGENTS.md`, `docs/WORKFLOW.md`, `docs/governance/regelwerk.md`, `templates/agents-working-pace.md`, `prompts/01…07-*.md`. Machine gates: `decisions/gates.yaml` (the list), `scripts/ci_gates.py` (its one reader), `scripts/verify_all.sh`/`scripts/verify_run.py` (the local runner), generated: `.github/workflows/ci.yml`, `docs/governance/gate-catalog.md`. Valves: `scripts/ramp_valves.py`. Registry test: `tests/test_regelwerk.py`. Loop-record grammar and columns: `scripts/findings_reader.py`; the writer it mirrors: `scripts/stage2.py`. Citations: `scripts/stage2_research_refs.py`. Free-model rules: `model-endpoints.yaml` (`free_stage`, `online_free`), readers `scripts/stage2_free.py`, `scripts/stage2_availability.py`, `scripts/stage2_research_run.py`. Front matter: `scripts/check_docs.py`, `scripts/plans_registry.py`, `provenance.yaml`. Time records: `scripts/time_records.py`. PR admission: `scripts/enqueue_pr.py`, `scripts/pr_sync.py`. Verbs: `scripts/stage2.py` (`VERBS`), `scripts/harness.py` (`decide`, `questions adr`, `log`).

## What is unclear

- **Tracker state of the six beads** (z3d2, 91bf, 6zpj, t2wm, 73gi, yim, and the ones the spike will propose): the tracker is the Dolt database under `.beads/` and no rendered copy is committed (AGENTS.md house rule 2), so this phase cannot read open/closed or priority for any id; the repository text shows identities and dates, not states. Not read — which is not the same as closed.
- **Bead notes as a free-text surface:** the observed failure ("bead notes carried estimated instead of clock times") lives in the tracker, outside every tree gate; nothing in `scripts/` reads bead notes (not found), so today's state of that surface is unknown from the tree alone.
- **Whether the six admission-rule documents agree today:** the disagreements were repaired by hand edits (status cells L1-4…L1-11), but no gate compares those prose documents against the gate list's semantics ("no check reads a rule-to-gate edge from decisions/gates.yaml" — ontology-relation-layer decisions.md Q-2 context), so current agreement is unmeasured.
- **`run_git` coverage inside stage2.py:** the helper exists, but whether all of the module's git paths go through it (versus the three sibling helpers) was not audited line by line.
- **The night-run rules** (30-minute wake, watchdog, two lanes): an archived change `plans/changes/archive/2026-11-16-night-stall-guard/` exists; whether its mechanism shipped and what enforces the wake cadence today was not traced in this pass.
- **The exact scope split for category 1:** the registry epic 73gi owns rule list and enforcement states, and the nine (now eleven) house rules were outside it as of 2026-11-19; whether the spike's output should rank house rules into the registry or beside it is the maintainer's call ([DECISION]), already framed by ontology-relation-layer Q-2's split answer.

## Which files a change would have to touch

Per category of the topic, the files the repository itself points at: (1) rules stated but not enforced — `docs/governance/regelwerk.md`, `tests/test_regelwerk.py`, `scripts/ramp_valves.py`, `decisions/gates.yaml` (each new enforcement is a gate entry; `scripts/ci_gates.py` and `ci.yml` follow as derivations), with the ontology-relation-layer's Rule reading as the consumer side; (2) free-text fields → closed values — `scripts/findings_reader.py` and its writer mirror in `scripts/stage2.py` (a test pins the mirror), `scripts/stage2_research_refs.py`/z3d2 for citation ids, `model-endpoints.yaml` plus `scripts/stage2_free.py`, `scripts/stage2_availability.py`, `scripts/stage2_research_run.py` for one shared free exclusion list, `scripts/check_docs.py`/`scripts/plans_registry.py`/rg8i for front matter; (3) hand edits of runner output — `scripts/stage2.py` verb surface (`triage` today writes status cells only), `scripts/plans_registry.py` (index regeneration), the stamp path (`scripts/hooks/stamp_staged.py`, `scripts/check_frontmatter_current.py`); (4) duplicated mechanisms — one git helper beside `scripts/stage2.py:run_git` (twenty-plus call sites), the free-rule consolidation above, and the derived-document pattern (`ci_gates.py --catalog`) as the existing precedent for a document a rule cites instead of restates.

## Ranked list (orchestrator, 2026-12-05)

Ranked by observed failures: what went wrong in recorded runs first, then what is stated but has never failed visibly. Tracker states were read on 2026-12-05 with `tools/bd show`.

| Rank | Item | Category | Observed failure | Choke point | Bead |
|---:|---|---|---|---|---|
| 1 | Loop and findings cells edited by hand (status, Where, Origin) | 3 hand edits | verify-cheap-before-admission: nearly every row "orchestrator hand edit"; this run (2026-12-05) edited findings status cells by script again | a runner verb that writes a status cell from a closed value set (`taken`, `rejected — …`, `fixed — …`, `answered — …`) | new |
| 2 | Free-model exclusion lists twice (`free_stage`, `online_free`) | 4 duplication | spelling drift (`longcat-2.5-preview-free` in one list only, measured again 2026-12-05 in `model-catalog-catch-up` S-6) | one exclude list both rules read | new; part of `coding-harness-xzjs` for the current spellings |
| 3 | Admission and slot rule restated in six documents | 4 duplication | loop rows L1-4, L1-7, L1-10, L1-11 (disagreeing documents) | the documents cite `decisions/gates.yaml` instead of restating it, plus a test that finds restatements | new |
| 4 | Git launched by about twenty private wrappers | 4 duplication | seven git launches before `run_git`; the explorer counts about twenty wrappers today | one shared git helper and a source test that refuses others | new |
| 5 | Swarm citations as free heading text | 2 free text | refused citations with `#` marks | runner-issued anchor ids | `coding-harness-z3d2` (open); `coding-harness-t2wm` (closed) repaired the refusal message |
| 6 | Stored instead of derived header values (provenance, `updated`, index) | 2 free text | stamps and index edits by hand before each commit (this run, every commit) | derived values | `coding-harness-91bf` (open) |
| 7 | Bead notes with estimated times | 2 free text | this run: two notes carried a wrong clock time and were corrected (2026-12-05) | `bd` stamps the time itself; notes carry no typed time | new |
| 8 | Tracker one-writer rule | 1 stated, not enforced | none recorded in the tree | the D-60 write guard | part of the epic `coding-harness-73gi` |
| 9 | English-only rule | 1 stated, not enforced | remaining German (bead) | a language gate | `coding-harness-yim` (open) |
| 10 | PR shape rules (three per hot file, about 800 lines) and the P1 cap | 1 stated, not enforced | none recorded | a check in `enqueue_pr.py` and a tracker check | new, low |

Repaired since the bead was written: the worker-count rule lives once (`verify_run.worker_bound`).

Proposed new beads, one per item worth building: ranks 1, 2, 3, 4 and 7. Rank 10 stays a named limit until a failure is observed. Whether the house rules go into the rule registry (epic `coding-harness-73gi`) or stay beside it is the maintainer's question.

## Outcome (2026-12-06)

The maintainer answered the one question with Ja (chat, 2026-12-06): the five
proposed beads are open at P2, each related to the rule registry epic
`coding-harness-73gi`:

| Rank | Bead |
|---:|---|
| 1 | `coding-harness-25os` — a runner verb writes a status cell from a closed value set |
| 2 | `coding-harness-1hq7` — one free-model exclude list |
| 3 | `coding-harness-zug3` — documents cite `decisions/gates.yaml` instead of restating it |
| 4 | `coding-harness-jr2o` — one shared git helper |
| 7 | `coding-harness-xx4m` — `bd` stamps note times itself |

The spike `coding-harness-eh3w` is closed.
