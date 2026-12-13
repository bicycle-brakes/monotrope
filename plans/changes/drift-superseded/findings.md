---
title: "Findings — drift-superseded"
category: findings
status: draft
implementation_status: none
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-0vzd
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — drift-superseded

Stage-2 call, 2026-12-13: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1641 files, 7912 commits, 12 rules.

Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7916 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7916 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7916 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7917 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7916 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7916 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7916 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-13

Flash round record: {"fingerprint": "sha256:484d10a5f0c6458aa417af5e0ee2257923971c1d6e0e07a6c36c6abc6d2f9eb5", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F2-1", "F2-2", "F3-1", "F3-2", "F3-3", "F3-4", "F4-1", "F4-2", "F5-1", "F5-2", "F5-3"]}

- pass 1 (ambiguity): 4 rows
- pass 2 (testability): 2 rows
- pass 3 (contradiction): 4 rows
- pass 4 (gap): 2 rows
- pass 5 (role-free): 3 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("a `superseded_by` pointer to an existing registry artefact"); Open decisions, the `[DETAIL]` line; decisions.md, Q-1 ("that successor exists") | Nothing in the spec constrains the pointer beyond resolving: it does not say the successor must lie outside the superseded folder, nor that it must itself be a live (non-superseded) change. Reading A: any pointer that resolves settles the folder, whatever it names. Reading B: "successor" means a later, live change, so a pointer back into the same folder, or two folders naming each other, does not qualify. Differing input: `plans/changes/foo/spec.md` with `status: superseded` and `superseded_by: plans/changes/foo/decisions.md`, where that `decisions.md` carries `supersedes: plans/changes/foo/spec.md` — mutuality is clean, so under A every artefact in `foo` loses the closed-bead line while the exemption is self-referential, the outcome Q-1 ruled out ("the line cannot be stamped away"); under B the line stays. The same split holds for `plans/changes/a/spec.md` pointing to `b/spec.md` and `b/spec.md` pointing back to `a/spec.md`, both superseded. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md, AC1–AC3 ("change folder"); Non-goals ("historical artefacts"); Protected areas, first sentence | The spec never says whether `plans/changes/archive/<date>-<name>/` is a "change folder" for the new rule. Reading A: yes — the registry treats any artefact whose path segments begin `changes/archive/` as a change artefact, and the folder's `spec.md` is still a `spec.md`. Reading B: no — the non-goals put "historical artefacts" out of scope, and the protected-areas sentence promises existing records are left alone, so archived folders keep their current lines. Differing input: `plans/changes/archive/2026-11-30-x/spec.md` with `status: superseded` and a resolving pointer, plus `plans/changes/archive/2026-11-30-x/research.md` at `implementation_status: none` with a closed bead (archived but not `done`, so today's closed-bead line fires). Under A the line disappears for both artefacts; under B it stays for both. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 and AC3 ("existing registry artefact"); research.md, "The supersession rule" and "Which files a change would have to touch" | "Existing registry artefact" admits two resolutions, and the code holds one precedent for each: the artefact map `by_name`, keyed by repo-relative paths that `artefacts()` builds from `plans/**/*.md` minus `_README.md`, `INDEX.md` and `_`-prefixed names (`plans_registry.py:352`), versus plain existence on disk, the way the sibling `supersedes` pointer is checked (`plans_registry.py:463`, `(REPO / target).exists()`, deliberately resolved outside the artefact set). Reading A: only a member of the artefact set qualifies, so a pointer to anything else is no successor. Reading B: any path that exists qualifies, including targets the artefact set excludes. Differing input: `superseded_by: plans/changes/other/_notes.md` (or `docs/journal/entry.md`) in a superseded `spec.md` of a closed bead's folder — under A the folder is not settled and the existing BLOCK "superseded_by points to '…', which does not exist" fires as today; under B the closed-bead line vanishes while the BLOCK, whose wording says "does not exist", would have to keep firing anyway. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-4 | MINOR | SPEC | base | spec.md, Definition of Done, second bullet ("alongside the code and tests"); decisions.md, SKIP · interview ("Both cases are tested") and Q-1 ("Test both cases") | No criterion and no DoD bullet says which cases must have a test, so an implementer decides, and the cheapest honest reading is one positive test for AC1 — which meets "alongside the code and tests" while AC2, AC3, AC4 and AC5 stay unasserted. That is exactly the set that has to go red if the exemption is written too wide (any `status: superseded` folder, any pointer string, folder without a pointer), so a wrong implementation passes CI and the pointer condition the maintainer attached to his answer is enforced by code that no test contradicts. Input that would show the gap: an implementation that exempts every superseded folder — the DoD as written is still green. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F2-1 | MAJOR | SPEC | base | `plans/changes/drift-superseded/spec.md` Problem, Protected areas, Definition of Done; evidence at `plans/changes/archive/2026-12-08-model-registry-core/spec.md` lines 3 and 9 and `plans/changes/archive/2026-12-08-one-model-registry/spec.md` lines 3 and 9; `scripts/plans_registry.py` check() closed-bead branch ≈491–504 | The exemption is only reachable through `status: superseded` plus a resolving pointer, and no record in the repository has either: the two folders behind the 12 lines are archived, carry `status: draft`, `superseded_by: null`, `implementation_status: none` — six artefacts each, so twelve closed-bead lines. Protected areas forbids rewriting them (“the rule must work on existing records without rewriting them”) and Non-goals puts “historical artefacts” outside, so after this change the twelve lines stay exactly where they are. Nothing in the spec decides who marks those two specs superseded and with which pointer path (the folder names carry a date prefix, so the pointer must name `plans/changes/archive/2026-12-08-model-registry-core/spec.md` and the successor’s `supersedes` must point back or the kept mutuality rule adds a new DRIFT), and the DoD closes the bead without any step showing the twelve lines gone. Implementer must invent a data edit that the spec's own protected area seems to forbid, or ship a rule that fires on nothing. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-2 | [AMBIGUITY] MAJOR | SPEC | base | `plans/changes/drift-superseded/spec.md` acceptance criterion 1, Read against Non-goals; evidence at `plans/changes/archive/2026-12-08-model-registry-core/` and `plans_registry.py` check() lines 394–404, 491–504 | “A closed bead's change folder” does not say whether a folder under `changes/archive/` is in scope. Reading A (all change folders, archived included): the exemption applies and twelve lines go green — this is the only case any data in the repository will exercise. Reading B (active folders only, since archived folders are the “historical artefacts” the Non-goals exclude): the rule is written for folders that cannot occur today, because the closed-bead drift also fires on archived artefacts — `archived` alone does not settle it while `implementation_status` is `none`, which is precisely the target folders' state. The two readings produce opposite outcomes for the reported problem, and neither the criteria nor the Open decisions says which one was meant. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F3-1 | MAJOR | SPEC | base | spec.md, Definition of Done ("`make verify` green"; "`plans/_README.md` describes the revised closed-bead rule alongside the code and tests"); decisions.md, SKIP · interview ("Both cases are tested, with a successor that exists and without a pointer") | No DoD item requires a test, although `decisions.md` commits to two tested cases, and the only green gate the DoD names cannot see the rule. `decisions/gates.yaml:133-139` runs `python3 scripts/plans_registry.py --check` without `--strict`, and the closed-bead branch reports DRIFT (`scripts/plans_registry.py:490-504`), which exits 0 without `--strict` (`plans_registry.py:648-650`); the sharp run is the separate `plans-registry-strict` gate in job `drift` (`gates.yaml:367-373`), named nowhere in the spec. As written, the change could ship with no new test and with the exemption unimplemented, and every DoD line would still be green. The spec does not say which gate or test is meant to go red for AC1–AC5. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-2 | MAJOR | SPEC | base | spec.md, Problem; Non-goals ("Changing archive behaviour"); Acceptance criteria 1 | The spec leaves out the tool that already acts on exactly these folders. `scripts/archive_closed_changes.py` selects every active `plans/changes/` folder whose bead reads `closed`, ignoring `implementation_status` and the artefacts' `status` (`archive_closed_changes.py:18-20, 405-470`), then rewrites `status` to `accepted` and `implementation_status` to `done` (`:99-101, 500-506`). For the folders in the Problem it therefore either (a) archives them, which already removes the closed-bead drift while stamping the false `done` the Problem refuses and erasing the `status: superseded` that AC1 keys on, or (b) must be stopped from doing so, which is an archive behaviour change the Non-goals forbid. The spec decides neither, so an implementer cannot know whether the new exemption is live beyond the next nightly archiving run, or whether a superseded folder must be excluded from archiving. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("a `superseded_by` pointer to an existing registry artefact"); AC3 ("does not resolve to an existing registry artefact") | The criterion does not say what the successor has to be, and the two readings give opposite results for the same input. Reading A: any registry artefact whose name resolves in `by_name` counts, so a folder whose `spec.md` points at its own sibling `decisions.md` or at itself is exempt and loses the drift. Reading B: a successor is a different change, so a pointer inside the same folder still reports the drift. Nothing in AC1–AC3 or in the Open decisions excludes a self- or sibling-pointer, and `research.md` only says the lookup should reuse `by_name`. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-4 | [AMBIGUITY] | SPEC | base | spec.md, Problem ("12 drift lines"; "the research did not independently verify that count or those folders"); AC5; research.md ("The two named folders are not in this checkout") | No criterion connects the rule to the reported lines, so two readings of the goal produce different work. Reading A: the change is done when the rule exists and its tests pass, whatever the live drift output says; AC5 even keeps the other rules, so the 12 lines may survive if they arise from "built and not archived" (`plans_registry.py:396-404`) rather than the closed-bead branch. Reading B: the change is done only when the reported lines are gone, which requires a measurement the research says it could not take (folders absent, count unverified) and which AC2/AC3 deliberately keep red for other folders. The spec should say which, or how the count is to be shown before and after. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F4-1 | [AMBIGUITY] | SPEC | Phase 2a | spec.md · AC1 vs Problem and Protected areas; contradicted-by-decisions.md Q-1 | AC1 needs two conditions on the folder's `spec.md` — `status: superseded` **and** a pointer that resolves — while Q-1 (the maintainer's answer this change rests on) names only the successor pointer, and research.md records that no artefact in the repository carries `status: superseded` today. Two readings: (a) implementation also edits the two replaced folders' `spec.md` to add the status, which the "Protected areas" section and the non-goal "historical artefacts" forbid; (b) the rule ships as written and the 12 drift lines the Problem cites stay, because those specs remain `draft`, and no criterion or DoD line says the lines must fall — so the bead can close with its motivation unmet. The spec never says which, and the implementer must pick one. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-2 | MINOR | SPEC | Phase 2a | spec.md · AC1 ("any artefact in that folder") | The exemption is read from the folder's `spec.md`, but the closed-bead check fires per artefact on that artefact's own `bead` field, so a folder whose artefacts name different beads is not ruled. Two readings: (a) folder-level — every artefact in a superseded folder is exempt, including one of an unrelated closed bead; (b) bead-level — only artefacts of the superseded change's own bead are exempt, an unrelated closed bead's artefact keeps the drift. decisions.md settles that the spec supplies status and pointer for the folder's siblings, but not whose bead the exemption covers. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F5-1 | [AMBIGUITY] | SPEC | base | spec.md AC1 ("a `superseded_by` pointer to an existing registry artefact"); decisions.md Q-1 ("so that the line cannot be stamped away"); scripts/plans_registry.py:446-455 and :493-498 | AC1 fixes only that the pointer names "an existing registry artefact". Reading A: any artefact in `by_name` counts, including the folder's own `spec.md` or a sibling in the same folder; a spec that names itself in both `superseded_by` and `supersedes` also passes the mutuality check (`back != rel` is false), so one frontmatter pair of self-pointers silences the closed-bead drift for a whole folder. Reading B: the successor must lie outside the folder, so a self or in-folder pointer leaves the line. A is what `target in by_name` implements by default; B needs an extra guard the spec never asks for. (pass: role-free) | deepseek-v4.1-flash | taken | — |
| F5-2 | [AMBIGUITY] | SPEC | base | spec.md AC1 ("a closed bead's change folder"); Non-goals ("historical artefacts ... outside this change"); scripts/plans_registry.py:488-498 (the closed-bead branch runs for `in_changes`, active or archived) | The spec says "change folder" without saying whether `plans/changes/archive/<date>-<name>/` counts. Both folders the Problem names are archived (`plans/changes/archive/2026-12-08-model-registry-core/`, `…/2026-12-08-one-model-registry/`, six artefacts each — the twelve lines). Reading A: the exemption covers every folder under `changes/`, archived ones included, so their `spec.md` can settle their siblings. Reading B: only active folders, and the feature never fires for the case it was built for. The build picks this in one line of the condition. (pass: role-free) | deepseek-v4.1-flash | taken | — |
| F5-3 | [AMBIGUITY] | SPEC | base | spec.md Definition of Done bullet 4 (closes `coding-harness-0vzd`) against Protected areas ("historical change folders remain untouched") and Non-goals ("historical artefacts"); plans/changes/archive/2026-12-08-model-registry-core/spec.md:3-9 and …/2026-12-08-one-model-registry/spec.md:3-9 (both `status: draft`, `superseded_by: null`, `implementation_status: none`) | Neither archived spec has `status: superseded`, so AC1 settles neither folder as they stand. Reading A: the PR ships only the rule; the two folders stay draft and pointer-less, the twelve lines survive, and "closes the bead" means the rule shipped. Reading B: for the bead's outcome the two `spec.md` files must be set to `status: superseded` with a pointer (only the specs, per decisions.md SKIP), which is exactly what Protected areas and Non-goals exclude. Both readings satisfy every AC and the DoD's own wordings, so the plan stage would decide it silently. (pass: role-free) | deepseek-v4.1-flash | taken | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

From pass 2 (testability):

> I read the change's four artefacts, the registry code the rule lives in, the two folders the problem names, and the README's status fields. Two findings.
> </｜DSML｜ parameter>
> </｜DSML｜ invoke>
> </｜DSML｜ calls>

From pass 5 (role-free):

> Three rows, after reading `spec.md`, `research.md`, `decisions.md`, `scripts/plans_registry.py` (`check()`, `by_name` at :352, closed-bead branch :486-504), `scripts/_verdict.py`, and the two folders the topic names (which do exist here, under `plans/changes/archive/`).

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1644 files, 7919 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:70826ed15660c8b73eaf3fe235def3881df235c3074bf466f9a7df882db902bb

Spec review commit: 836827597defbdf1520d74f57df6e7000cc04b62

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S1 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("A successor that is itself `status: superseded`"; "must reach an artefact that is not superseded"); Open decisions, the `[DETAIL]` line; decisions.md, Q-3 | The spec does not say whose status decides whether a successor inside another change folder is superseded. Reading A: the named artefact's own `status` field. Reading B: the status of that artefact's folder, read from its `spec.md`, as the `[DETAIL]` line has it for siblings. Differing input: `a/spec.md` is superseded with `superseded_by: plans/changes/b/research.md`; `b/spec.md` is superseded with `superseded_by: plans/changes/a/research.md`; both `research.md` files read `status: draft`, the state the skip note in `decisions.md` describes for siblings, where only the specs carry the pointer. Under A each chain ends after one step at a "not superseded" artefact, so the two replaced folders settle each other and all their closed-bead lines vanish, which is the outcome Q-3 was written to prevent. Under B both chains continue through the other folder's spec, run in a circle, and every line stays. The same split decides a pointer to a draft sibling in a folder whose superseded spec has no pointer (A settles, B is a dead end). It also decides which pointer is followed when a chain passes through an artefact that is not a `spec.md`. | Opus | in spec | — |
| S2 | MINOR | SPEC | base | spec.md, AC5 ("done artefact with an open bead loses its existing finding") against Definition of Done, test list, the entries for (5); `scripts/plans_registry.py:400-404`, `:446-455`, `:476-504` | AC5 names three findings that must survive, but the test list covers only two: the non-mutual pointer and built-but-unarchived. Both of those are raised outside the bead-coupling block. The third, `done` with an open bead (`:499-504`), sits inside the block the exemption has to change, as does the "does not appear in the tracker render" line (`:486-489`). An implementation that skips the whole block for a settled folder therefore drops both findings while every listed test stays green. Refuting state no listed test builds: a folder with a valid outside successor whose sibling reads `implementation_status: done` and names an open bead. | Opus | in spec | — |
| S3 | MINOR | SPEC | base | spec.md, AC1 ("whatever bead the artefact names"; "without coming back to any artefact or folder it passed") against Definition of Done, test list, the entries for (1) and (3) | Two clauses of AC1 have no listed test that could go red. (a) Return to a passed folder through a different file: `a/spec.md` (superseded) points to `b/spec.md` (superseded), which points to `a/decisions.md` (draft). AC1 keeps the line for `a`, but an implementation that remembers only visited artefacts, not folders, settles it. The listed case "two folders pointing at each other" passes either way when the pointers run from spec to spec. (b) A sibling that names a different closed bead than its folder's `spec.md`: AC1 exempts it, but an implementation that exempts only artefacts sharing the spec's bead still reports it, and no listed test uses mixed beads. | Opus | in spec | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1644 files, 7920 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:d0e33fe1fb1613c61b7d2c2d35a6643a3cca264a64f8ece416b63d00ce1b403c

Spec review commit: c388b7d53d91ab7acc3c18e70617903920d842eb

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S4 | MAJOR | SPEC | base | spec.md criteria 2, 3 and 4 ("Refuted by"); Definition of Done, test list; `scripts/plans_registry.py:493` | The refuting cases are narrower than the criteria. Each criterion keeps the drift "unless individually done and archived", so an archived artefact with `implementation_status: none` must still be reported. The "Refuted by" lines name only an "unfinished, unarchived artefact", and the test list asks for an archived folder only under criterion 1. An implementation that exempts every archived folder with a superseded spec, with or without a valid pointer, would trip no stated refutation and could pass every listed test. Both folders behind the 12 reported lines are archived, so the missing case is the one Q-1 is about ("without the pointer the line stays"). | Opus | in spec | — |
| S5 | [AMBIGUITY] | SPEC | base | spec.md criteria 1, 2 and 3, "a closed bead's change folder" | It is not said whose bead makes the folder "a closed bead's change folder". Reading A: the bead named by the folder's `spec.md` must be closed. With a superseded spec on an open bead and a sibling naming a closed bead, the sibling's drift line stays. Reading B: it is enough that the artefact being checked names a closed bead. In the same case the sibling's line disappears. "Whatever bead the artefact names" settles the sibling's side but not the state of the spec's own bead. The listed test "a sibling naming another closed bead" has both beads closed, so it passes under either reading. | Opus | in spec | — |
| S6 | MINOR | SPEC | base | spec.md criterion 1, "A replaced successor (`status: superseded`)"; criterion 3 | The spec does not say what holds when a successor's standing cannot be read: the `spec.md` of its folder, or the file itself where its own frontmatter counts, has no readable frontmatter, or has a missing or unknown `status`. The registry still lists such a file as an artefact and reports it with its own BLOCK. Taken literally, it is not `superseded`, so it ends the chain and the folder counts as settled. Taken by Q-2's and Q-3's reasoning (the drift line stays in every doubtful case), it settles nothing. The implementer has to choose, and no listed test would show which was chosen. | Opus | in spec | — |
| S7 | MINOR | SPEC | base | spec.md criterion 1, "a successor outside every change folder, or in a folder without a `spec.md`, is read from its own frontmatter"; Definition of Done, test list | This clause has no refuting case and no listed test. The input that would refute it: a superseded folder points to an artefact under `plans/specs/`, or to a `research.md` in a folder without a `spec.md`, and that target is itself `status: superseded` without a pointer, yet the drift disappears. An implementation that treats every such target as live, without reading its frontmatter, could pass all the listed tests, because they name only "an outside successor" and chains between folders. | Opus | in spec | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1644 files, 7923 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:3d92ad16d637ed4d0792ebbc32a6d922ab2453d8864f3e040464b43c9140ee57

Spec review commit: 27989827d98c2604cec9c824e5e6b8f168b3680c

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S8 | MINOR | SPEC | base | spec.md criterion 3 ("a value that is not one path string"), Definition of Done, test list (3) "a list as pointer", Non-goals ("other drift rules"); `scripts/plans_registry.py:446-449` | The registry cannot reach the closed-bead branch for a list pointer today. For `superseded_by: [plans/changes/b/spec.md]`, the existing pointer check evaluates `target not in by_name` with a list against a dict. That raises `TypeError` (unhashable) and ends `check()` without a verdict; a mapping does the same. Criterion 3 and its listed test therefore need a change to the existing supersession-pointer rule, which the spec never mentions and the non-goals appear to exclude ("other drift rules"). The spec also does not say what that rule should report for such a value. It could be the existing BLOCK "points to '…', which does not exist", a finding of its own, or nothing beyond the closed-bead line. With the last choice, a malformed pointer in a folder that is not replaced would pass without any finding. The implementer has to choose. | Opus | open | — |
| S9 | MINOR | SPEC | base | spec.md, term "Standing of a successor" (last sentence), criteria 3 and 4 ("Refuted by"); Definition of Done, test lists (3) and (4) | Two refuting states that the spec itself names have no listed test. (a) A standing is unreadable in two ways: the frontmatter does not parse, or its `status` is not one the registry knows. The list asks for one case, "a successor whose standing cannot be read". An implementation that rejects only unparseable frontmatter and otherwise tests `status != "superseded"` passes with a broken-frontmatter fixture, yet it settles a folder whose successor has a missing or misspelt `status`. (b) Criterion 4 names a spec bead that is missing from the tracker, but the list covers only a superseded spec on an open bead. An implementation that keeps the line only when the spec's bead is reported with a non-closed status passes every listed test. It still drops the line of a sibling on a closed bead when the spec's bead is unknown. | Opus | open | — |

Stage-2 call, 2026-12-13: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1644 files, 7926 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1644 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1644 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1644 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1644 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1644 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1644 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1644 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1644 files, 7929 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1644 files, 7930 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1644 files, 7930 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7930 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1644 files, 7931 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1644 files, 7933 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1644 files, 7933 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1644 files, 7934 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1644 files, 7934 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1644 files, 7934 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1644 files, 7935 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1644 files, 7936 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1644 files, 7937 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1644 files, 7937 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1644 files, 7937 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1644 files, 7937 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1644 files, 7938 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1644 files, 7939 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1644 files, 7940 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1644 files, 7941 commits, 12 rules.

Stage-2 call, 2026-12-13: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1644 files, 7941 commits, 12 rules.

Runner restoration, 2026-12-13: repair · attempt 1 · route codex — lifecycle fields: plans/changes/drift-superseded/plan.md, plans/changes/drift-superseded/spec.md — unchanged
