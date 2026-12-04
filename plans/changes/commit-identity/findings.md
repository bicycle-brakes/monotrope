---
title: "Findings — commit-identity"
category: findings
status: draft
implementation_status: none
date: 2026-11-30
created: 2026-11-30
last_reviewed: 2026-11-30
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-5ane.21
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-30"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — commit-identity

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1325 files, 6260 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/commit-identity/plan.md` +51 -0
> - `plans/changes/commit-identity/spec.md` +75 -0
>
> Diagnostics:
> ```text
> - Runner verification scope: document checks only, no tests ran; result: red; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); not the full `make verify`; a fresh full `make verify` is still required before phase 6; reported without blocking: ` [… 45 characters left out …]
> - `plan.md` does not open with the plan card (For you:, Done when:, Appetite:, Not now:, Pre-mortem:)
> ```

Stage-2 call, 2026-11-30: draft · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason the first draft attempt failed · leak check clean over 1328 files, 6260 commits, 12 rules.

> Attempt 2 (codex-repair): the runner put back what a draft may not change:
> - `plans/INDEX.md`

Stage-2 call, 2026-11-30: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1328 files, 6262 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-30

Spec fingerprint: sha256:89ed021582f95be2a19db3340988942da1af13f53fe86ddde5880b61274e3239

Spec review commit: 2cc0a47f029f80cd3598a472857be6abd6ee7144

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | BLOCKER | SPEC | base | spec.md, Open decisions; Definition of Done, first bullet; decisions.md, SKIP · interview | The spec still carries an open `[DECISION]`, but the phase-2 gate in docs/WORKFLOW.md:84 is "no open `[DECISION]`". Even the "ok" branch leaves the time window and the measurable identity and attribution rules unnamed ("müssen noch konkret benannt werden, bevor implementiert wird"). The DoD puts `make verify` green only "after … the criteria made measurable". decisions.md says the interview was skipped because "No product or architectural choice is open" and records no answer. So the implementer would have to invent every element that decides which commits CI rejects: the window, the path set, what makes an identity disallowed, what triggers the attribution duty, which trailer keys and values are accepted (`Co-Authored-By:` vs `Assisted-by:`/`Assisted-By:`, whether `Claude-Session:` alone counts, the value form `Claude Opus 5.5 (1M context) <noreply@anthropic.com>`), and whether author, committer or both are checked. | Opus | open | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("requires assistant attribution"); RB-P4 ("wo ein Assistent beigetragen hat") | Reading A: under ADR 0008 git metadata cannot tell an assistant from the maintainer, so every in-scope commit must carry `Co-Authored-By:` or `Assisted-by:`. Then the maintainer's own hand-made commits and merge commits on a decision path are rejected. Reading B: only commits recognisable as assistant work must carry it (committer `stage2-runner`, a `Claude-Session:` trailer, the runner's body line "Runner format before …"). Then an assistant commit with no marker passes, and the check only polices commits that already announce themselves. History has the case that splits them: the runner commit 034a2d62 "fix(interview-context): repair taken findings L2-1, L2-2" has no attribution trailer (ledger in plans/changes/ontology-relation-layer/research.md). | Opus | open | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, AC2 ("disallowed identity"); scripts/stage2.py:9962-9964 | The stage-2 runner commits as `stage2-runner <stage2-runner@invalid>`. Reading A: a declared tool identity is "real" because it names its author truthfully, so runner commits pass the identity check. Reading B: the reserved `.invalid` domain, plus an identity other than the maintainer account that ADR 0008 names, is a placeholder and therefore disallowed. Then every runner commit in scope is red, and under the second option (all paths) every runner commit is. Under either reading the runner writes no attribution trailer: no `Co-Authored-By` or `Assisted-by` string exists anywhere in scripts/. The spec does not say whether this change must alter the runner's commit call, and research.md's file list does not include scripts/stage2.py. | Opus | open | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md, Open decisions, option 1 ("Entscheidungspfade"); provenance.yaml:129-171; research.md, "Decision paths" | Reading A: a decision path is every provenance.yaml prefix whose `allowed` list contains `human-decided`. That includes the broad `docs/governance/` (also human-written and ai-drafted-reviewed) and `docs/decisions/` (also ai-drafted-reviewed), so a commit touching any AI-drafted governance doc is in scope. Reading B: only prefixes where `human-decided` is the sole class are decision paths (`docs/adr/`, regelwerk.md, quality-gates.md, `decisions/answers/`, `decisions/adoption.yaml`, `decisions/gates.yaml`, `.claude/rules/`). research.md mixes the two: it lists `docs/governance/fehler-katalog.md`, which provenance.yaml maps to `[ai-drafted-reviewed]` only. The spec also does not say whether the set is read live from provenance.yaml (so the scope moves with every map edit) or fixed in the test. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md, AC1–AC3 ("a commit in scope"); .github/workflows/ci.yml:7-11 | CI runs on push to main, pull_request and merge_group. Main's history holds merge commits with no assistant trailer whose diff touches whatever the PR touched: 0516dcb2 "Merge pull request #396 …" and 062706f6 "Merge remote-tracking branch 'origin/main' into fix/explore-provenance" (ledger). The spec does not say whether merge commits are in scope, or how a commit "touches" a path. A first-parent diff counts the merge. `git log -- <path>` with default history simplification drops most merges. A combined diff counts almost none. Each choice changes whether AC1 is green on the next push to main. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md, Open decisions ("ein festgelegter neuer Zeitraum"); test name "recent" | The window has no bound, and the plausible bounds behave differently. A fixed anchor commit fails or gets skipped wherever the anchor is missing, e.g. a shallow or partial local clone, while CI uses `fetch-depth: 0`. An author date can be set freely, and the committer date changes on rebase. Last-N commits slides, so commits drop out of the check. `origin/main..HEAD` is empty on the push-to-main run, a vacuous pass. On pull_request, HEAD is GitHub's synthetic merge commit. The spec does not say which bound applies, or what the test does (pass, skip or fail) when the bound cannot be resolved. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | spec.md, Definition of Done ("make verify green"); scripts/kit/manifest.yaml:309-311; scripts/kit/probe.py:438-445; decisions/gates.yaml:110-118 | tests/test_repo_settings.py has kit role `mechanismus`. So the blocking floor gate `leerprobe` copies it into a fresh repository and runs pytest there with `HARNESS_KIT_PROBE=1`. That repository's only commit is `probe <probe@invalid>` "Leerprobe", with no trailers. The spec is silent on what the new test does there: skip under the probe, pass vacuously because no decision path is copied, or apply the rule and fail on `probe@invalid`. The manifest reason ("the live part runs only in the gate `ruleset` … so it holds in the probe copy") stops being true for a history-reading test unless one of these is chosen, and DoD's `make verify` green depends on the choice. | Opus | in spec | — |
| S-8 | BLOCKER | SPEC | base | spec.md, AC1 | AC1 cannot go red. Its refutation is "fails on compliant history in the agreed scope". No scope is agreed, and "compliant" is defined by the enforcer itself. So a red run can always be read as non-compliant history and a green run as compliance. The input that would refute it, the test red on today's main inside the chosen window, is ruled out by the word "compliant". Rewriting history is a non-goal, yet the spec does not require the scope to be chosen so that today's history passes. Nor does it say what happens when no such scope exists. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | spec.md, AC2, AC3 | "Disallowed identity" and "accepted trailer" are undefined, so the implementer picks both the rule and the planted fault that tests it. Any fault the checker happens to reject satisfies AC2 and AC3. No criterion requires an out-of-scope violation (outside the window, or off the decision paths under option 1) to pass. An enforcer that over-reaches, checking all paths or the whole history, therefore passes AC2 and AC3. Only AC1 could catch that, and AC1 cannot go red (S-8). | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | spec.md, AC2, AC3 ("a planted … passes") | The named test reads real history, so a fault can only be planted in a fixture. The spec does not say whether the planted commit must go through git, i.e. a temp repository read with the real `git log` format and `git interpret-trailers` as in scripts/close_merged_beads.py::raw_trailers, or only through a pure function on invented records (the file's existing style). Under the second, the git-reading path is never exercised: author vs committer field, folded trailers, key case. | Opus | in spec | — |
| S-11 | [AMBIGUITY] | SPEC | base | spec.md, AC4; Open decisions ("die Regel wird entsprechend angehoben"); tests/test_regelwerk.py:158-187 | Closing the ramp only requires level 3 or higher with an existing enforcer, so both Stufe 3 (CI reports, DRIFT) and Stufe 4 (CI blocks) satisfy AC4. Reading A: Stufe 4, as RB-P4's own wording ("lehnt die CI Verstöße ab") and the RB-M6 and RB-A1 precedents suggest, with a MAJOR rule-set version under §4 SYNC IMPACT. Reading B: Stufe 3, a smaller step. But the enforcer runs in the blocking floor gate `pytest`, so the rule set would then say "reports" while CI actually blocks. | Opus | in spec | — |
| S-12 | MINOR | SPEC | base | spec.md (silent); research.md:23 (bead topic); scripts/ramp_valves.py:171-174 | The bead topic and the ramp_valves comment name `tests/test_ramp_valves.py::test_no_valve_is_due_and_still_open` as the check that demands the raise. That test does not exist. The spec does not say whether this change recreates it, which touches a file research.md lists as not to touch, or relies on the gate `ramp-valves` alone. | Opus | in spec | — |

Stage-2 call, 2026-12-04: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1407 files, 6609 commits, 12 rules.
