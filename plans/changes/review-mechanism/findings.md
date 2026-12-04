---
title: "Findings — review-mechanism"
category: findings
status: draft
implementation_status: none
date: 2026-12-01
created: 2026-12-01
last_reviewed: 2026-12-01
updated: 2026-12-04
supersedes: null
superseded_by: null
bead: coding-harness-har2.1
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-01"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — review-mechanism

Stage-2 call, 2026-12-01: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1379 files, 6442 commits, 12 rules.

Stage-2 call, 2026-12-01: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6446 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-01

Spec fingerprint: sha256:42a304136bc3636196e589a582da4d6ee987b7e6bc4195ae0b92d0fb303ba2bb

Spec review commit: 84d955ba9f9e6b1aa8d556066cb231a8eb26bca9

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md criterion 5 | Criterion 5 does not say how the runner decides that a proof "covers" a listed path, and the decisions note leaves both options open ("per-place anchor or explicit coverage check"). Reading A: each anchor declares in the fixed line which Where path it covers, and the runner checks that every listed path is declared by a passing anchor. That changes the fixed-line grammar but cannot tell "exercises" from "mentions", so the criterion's own refutation (a test that merely mentions the path) can never go red. Reading B: the runner measures what is executed during the proof run inside the private repository and requires every listed path to be hit. That adds instrumentation to the proof and needs a rule for which run decides: the red-first run on the baseline code can stop at its first failing assertion before it reaches later paths, while the fixed-code run or the clean guard run executes the repaired code. The two readings give different fixed-line formats, proof machinery and refusals. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md criterion 5, plans/changes/review-mechanism/decisions.md | The maintainer's Q-1 answer requires the test to cover "every place listed in Where", but criterion 5 says "every listed path" of "distinct repository file paths". Reading A, file level: a row naming scripts/stage2.py at line 1200 and at line 8800 counts as one path, and any test that runs any line of that file satisfies it. Most runner rows here name only scripts/stage2.py, so this reading almost never refuses a repair that missed a sibling place. Reading B, place level: every listed line or range must be exercised. That needs line-level measurement, since where_locations drops line suffixes today, and a rule for places named without a line. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md criterion 5 | Nothing defines what exercising a path means when the file is not executed Python, such as a Markdown prompt, a doc, YAML or a shell script. Reading A: a test that opens the file and asserts on its content exercises it. Prompt and doc rows can then be proven, but reading a file by its path is hard to tell apart from the refuted "test merely mentions that path". Reading B: only executed code counts. A row whose Where names prompts/04b-review-loop.md and prompts/06-review.md can then never satisfy criterion 5, and every repair of it is refused. This change's own kind of row (prompts plus runner) hits this case directly. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md criterion 5, scripts/stage2.py | The spec does not say whether the existing route for a row taken `taken — not a test — <reason>` still applies to rows with several paths. Today such a row is answered `fixed — not a test — <reason>` with no proof and gets the mark `no — not a test`. Reading A: criterion 5 binds only repairs that name a test anchor, so a not-a-test answer on a row with several paths is accepted as today, in line with the non-goal of not replacing existing repair rules. Reading B: "accepted only if its red-first or guard proof covers every listed path" binds every taken row with several paths, so that answer is refused and the row needs a test or must be split. The two readings give different refusal code and different triage guidance. | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | plans/changes/review-mechanism/spec.md Terms and criterion 2, scripts/stage2.py repair_scope | The spec asks reviewers to name a choke point but does not say whether it must also be listed in Where. The frozen repair scope is only the change folder, tests/ and the taken rows' Where grants, and the non-goals keep that rule. A choke point named only in the Finding cell, such as a shared helper in a file none of the listed places is in, is therefore out of scope, and a repair that applies the structural fix there is refused. If the choke point must be listed in Where instead, it becomes a listed path that criterion 5 then requires the proof to cover. Whoever builds this has to invent which rule applies. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | plans/changes/review-mechanism/spec.md criterion 3 | Criterion 3 refuses a "missing, empty or malformed" mechanism name, but the spec gives no grammar for a valid one. It does not say: where in the Finding cell the name may stand (anywhere, or only as the trailing suffix the decisions note mentions); what ends it (end of cell, a following choke-point label, a full stop); which characters are allowed and what length "short" means; whether backticks or `\|` may appear; which occurrence counts when `Mechanism:` appears twice, for example once quoted in prose; or the form and position of the optional choke point. Without these, no case for the "malformed" refutation can be built, and the free, paid and phase-6 prompts cannot tell reviewers what will pass. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | plans/changes/review-mechanism/spec.md criterion 4 | Criterion 4's refutation, "equivalent names normalize differently", has no definition of equivalence. The non-goals exclude semantic equivalence, but nothing says which spelling differences count as the same name: letter case, surrounding or inner whitespace, hyphen vs underscore vs space, backticks, trailing punctuation. Any normalization, even leaving the name unchanged, satisfies the criterion as written, so it cannot go red until the rule is stated. | Opus | in spec | — |
| S-8 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md Problem and criterion 4 | The spec does not say what actually lets the orchestrator identify a returning mechanism, or across which rows. Reading A: a pure extract-and-normalize helper with unit tests (the decisions note). The orchestrator still compares rows by reading them, so the Problem's "identified by reading prose" stays true while criterion 4 passes. Reading B: the runner reports matches itself, for example review-loop or review naming a mechanism already recorded in an earlier loop round or phase-6 block. The span is also unstated: the loop-record rounds of one change, the phase-6 re-check blocks in findings.md, the released blocks, or other changes. The documented case that motivates the rule spanned three pull requests. | Opus | in spec | — |
| S-9 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md criterion 3, scripts/stage2.py | "Under the existing format-retry policy" only fits phase 4b. review-loop asks a malformed member once more with the format reminder, but phase 6 has no format retry: a malformed verdict is written as a rejected block and the call fails. Reading A: phase 6 keeps its current policy, so one finding without a mechanism name throws away the whole paid Codex verdict, and phase 6 has to be called again after its full verification. Reading B: phase 6 gains the single format-reminder retry, for example on its verdict thread like the German-language replacement. That is new phase-6 behaviour, which the non-goal of not replacing phase-6 review rules may rule out. | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | plans/changes/review-mechanism/spec.md criterion 5, scripts/stage2.py | The spec does not fix which Where tokens count as "listed paths", and the two existing parsers disagree. where_locations returns tracked files only and refuses other path-like tokens. repair_scope_locations also grants untracked paths and trailing-slash directories, and resolves bare change-folder file names. It is unstated whether a directory grant, a path to be created, a change-folder file or a path under tests/ in Where must be covered by the proof. | Opus | in spec | — |
| S-11 | MINOR | SPEC | base | plans/changes/review-mechanism/spec.md criterion 5, scripts/stage2.py repair_hand_rows | A row that names one runner-held path beside ordinary paths goes entirely to the orchestrator's hand repair, where no runner proof runs. The spec does not say whether criterion 5's coverage rule applies to hand-repaired rows (and who checks it) or only to runner repairs. Grouping places by mechanism makes such mixed rows more common. | Opus | in spec | — |
| S-12 | MINOR | SPEC | base | plans/changes/review-mechanism/spec.md criterion 6, scripts/stage2.py | With several anchors, the spec does not define the Status and `Broke a test` values the runner writes. Today they each name one anchor: `fixed — <anchor>`, and the mark `yes — <anchor>` or `yes — guard test — <anchor>`. It also does not say whether a guard row may name several anchors, each of which must plant its own fault, or how the phase-6 `Guard evidence:` line, which names one test, relates to a row proven by several guard anchors. | Opus | in spec | — |

Stage-2 call, 2026-12-01: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6450 commits, 12 rules.

Stage-2 call, 2026-12-01: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6452 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-01

Spec fingerprint: sha256:42a304136bc3636196e589a582da4d6ee987b7e6bc4195ae0b92d0fb303ba2bb

Spec review commit: e77feca20573247e857b3f859465052bdc58710e

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-13 | MAJOR | SPEC | base | plans/changes/review-mechanism/spec.md criteria 3 to 6, plans/changes/review-mechanism/decisions.md S-1 to S-12 | The round-1 answers exist only as orchestrator [DETAIL] notes in decisions.md. The criteria and their refutations are word for word what round 1 reviewed. The round-1 [AMBIGUITY] rows S-1 to S-4, S-8 and S-9 were settled there by the orchestrator, with no maintainer answer. Phase 6 measures against spec.md, and its text now contradicts the notes. Criterion 5 says a repair of a multi-path row "is accepted only if" its proof covers every listed path. The decided `fixed — not a test` route (S-4) and the hand repair of a row naming a held path such as prompts/ (S-11) accept such repairs with no proof, so they refute criterion 5 as written. Criteria 3, 4 and 6 state no slug grammar, no equivalence rule and no Status or mark text. An implementation with a different grammar, normalization or anchor-list format than S-6, S-7 and S-12 therefore passes all seven criteria. | Opus | in spec | — |
| S-14 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/decisions.md S-1 and S-2, plans/changes/review-mechanism/spec.md criterion 5, tests/test_stage2.py:81 | Nothing says whether lines executed and files opened while pytest imports test modules count toward coverage. tests/test_stage2.py imports stage2 at module level. That import executes every def line, decorator and module constant of scripts/stage2.py and opens its source. Reading A, the whole pytest process counts: any anchor in tests/test_stage2.py covers scripts/stage2.py at file level, and also any cited range that starts at a def line. A test that only asserts on an unrelated string is then accepted, so criterion 5's "merely mentions" refutation can never go red for an imported module. Reading B, only the named test's setup, call and teardown count: module constants never execute in that window. A row citing scripts/stage2.py:301-307 (ANSWER_FORMAT) or scripts/stage2.py:598 (FIXED_TEST) could then never be proven by any test, and every repair of it would be refused. That is exactly the kind of row this change produces. | Opus | in spec | — |
| S-15 | MAJOR | SPEC | base | plans/changes/review-mechanism/decisions.md S-1 to S-3, tests/test_pr_sync.py:201 | The coverage rules do not say what happens across process boundaries, and many tests start scripts as child processes, for example `sys.executable` with scripts/pr_sync.py. Lines run by a child Python process are invisible to sys.monitoring or trace in the pytest process. A row citing a line of scripts/pr_sync.py that is exercised only through its command line is therefore refused, even though the test runs that code. The other direction over-accepts: S-3 counts any non-Python path passed to a subprocess as exercised. A test that runs `git add docs/WORKFLOW.md` then covers docs/WORKFLOW.md without ever reading it, which is the merely-mentions case criterion 5 refutes. S-1 limits the subprocess evidence to shell scripts, while S-3 extends it to every non-Python file. Neither says whether a Python file named without a line counts as covered when it is opened, imported or passed to a child process. | Opus | in spec | — |
| S-16 | MAJOR | SPEC | base | plans/changes/review-mechanism/decisions.md S-1, S-2 and S-5, plans/changes/review-mechanism/spec.md criterion 5 | S-1 measures place-level coverage on the repaired tree, but the line numbers in Where come from the tree the reviewer saw. Nothing says which numbering applies. If a repair inserts ten lines above scripts/stage2.py:8800, the cited range shifts onto other code. Read literally on the repaired tree, the check then passes on unrelated executed lines or fails on a comment, depending on what lands there. Nothing says either what happens when the repair removes a listed place. A choke-point repair often deletes the duplicated code at a listed place, or a whole listed file. That leaves nothing to execute or open there, so exactly the structural fix S-5 points reviewers at is refused, unless some rule maps or exempts removed places. | Opus | in spec | — |
| S-17 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md criterion 5, plans/changes/review-mechanism/decisions.md S-2 and S-10 | Criterion 5 applies only when a row names "multiple distinct repository file paths", but S-2 makes coverage place-level when line numbers are given. Take Where `scripts/stage2.py:1200, scripts/stage2.py:8800`. Reading A: that is one distinct path, so criterion 5 does not apply, and a proof that runs neither place is accepted as today. That leaves unchecked the case of two siblings in one file, which research.md names the commonest runner row. Reading B: every listed place counts, so both ranges must execute. The count is also open for a row naming scripts/stage2.py beside tests/test_stage2.py or a change-folder file. That is two distinct paths before the S-10 filter and one after it. So the check either runs for the one remaining path or does not run at all. | Opus | in spec | — |
| S-18 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/decisions.md S-6 and S-7, plans/changes/review-mechanism/spec.md criteria 3 and 4 | S-6 refuses any name that is not lowercase kebab case, while S-7 normalizes case, spaces and underscores into that form. Take a row ending `Mechanism: Repair_Scope.`. Reading A validates the raw text: the row is refused. A 4b member gets its one format retry, and a phase-6 verdict is rejected whole (S-9). Normalization then only ever sees names that are already valid, so criterion 4's "equivalent names normalize differently" can never go red on a new row. Reading B normalizes first and then validates: the row is accepted as `repair-scope`. But a name with spaces, such as `Mechanism: repair scope; Choke point: x`, then needs a rule for where the name ends, and the S-6 grammar gives none. | Opus | in spec | — |
| S-19 | MAJOR | SPEC | base | plans/changes/review-mechanism/spec.md Problem and criterion 4, plans/changes/review-mechanism/decisions.md S-8 | S-8 decides that review-loop and review print `returning mechanism: <slug> (first seen in <ID>)`, comparing against the change's loop record, its released blocks and its earlier phase-6 blocks. No criterion asks for this. Criterion 4 is met by an extract-and-normalize helper alone. An implementation that compares and prints nothing, or compares only within the loop record, passes all seven criteria. The Problem's "returning mechanisms are identified by reading prose" then stays true. The trigger, the sources compared and the printed line have no refuting case. | Opus | in spec | — |
| S-20 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md Terms and criterion 3, prompts/06-review.md:73-76 | Terms defines a mechanism as "the shared cause of the reported failure", but phase 6 and 4b also write rows that report no failure: an `[AMBIGUITY]` row naming two readings of the spec, or a gap row naming a criterion without a test. Reading A: every new row needs a valid name. Reviewers then invent names such as `spec-ambiguity`, and those names match each other as returning mechanisms across rounds (S-8). One such row without a name also rejects the whole paid phase-6 verdict (S-9). Reading B: rows marked `[AMBIGUITY]` are exempt. The validator then has to read the Severity and Finding cells, and the prompts have to say which rows need a name. | Opus | in spec | — |
| S-21 | MINOR | SPEC | base | prompts/06-review.md:104-106, plans/changes/review-mechanism/decisions.md S-6 and S-9 | The phase-6 prompt says the acceptance criterion "goes in brackets at the end" of a finding. S-6 says the `Mechanism:` suffix, with its optional choke point and full stop, must end the Finding cell. A reviewer who follows the existing rule writes `... Mechanism: x (criterion 5)`. S-6 refuses that, and under S-9 the whole phase-6 verdict is rejected. The spec does not say which position wins, or whether the parser allows a bracketed criterion after the suffix. | Opus | in spec | — |
| S-22 | MINOR | SPEC | base | plans/changes/review-mechanism/spec.md criterion 7 and Non-goals, scripts/stage2.py:301-383 | SPEC_REVIEW_ANSWER_FORMAT is built from the shared ANSWER_FORMAT, so if the mechanism ask goes into ANSWER_FORMAT, the phase-2a prompt also asks spec reviewers for a `Mechanism:` suffix. Criterion 7 is refuted only when a 2a answer is rejected, not when the 2a prompt asks for the suffix. That change to phase 2a, which the non-goals exclude, therefore has no refuting case. | Opus | in spec | — |

Stage-2 call, 2026-12-01: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6455 commits, 12 rules.

Stage-2 call, 2026-12-01: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6458 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-01

Spec fingerprint: sha256:510c86a5310003861973fc9d2b6a7ae7023d0d14d86821ebdbade060a149cd2c

Spec review commit: 965ac10baaa5643d82e09cf9fa78649f45d4a331

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-23 | MAJOR | SPEC | base | plans/changes/review-mechanism/spec.md Open decisions and criteria 3 to 8, plans/changes/review-mechanism/decisions.md | The spec still has two open [DECISION] blocks, and the phase-2 gate is "no open [DECISION]". Their options change more than the paragraph after criterion 8 admits. That paragraph names only the scope of "applicable", the non-test and hand repairs, and the refusal policy. Option B of the second decision accepts only names that are already normalized and leaves the comparison to people. Under it, criterion 3 refuses `Repair_Scope.`, which it accepts today, criterion 4 no longer decides acceptance, and criterion 8 has to be removed. The Problem's "returning mechanisms are identified by reading prose" then stays true. Option B of the first decision requires the multi-place proof for repairs answered `fixed — not a test — <reason>`, which name no test. It also requires it for orchestrator hand repairs, where no runner proof runs. Nothing says who checks the anchors of a hand repair, or with which command. decisions.md meanwhile records the same questions (S-4, S-9, S-11, S-18, S-20) as orchestrator [DETAIL] choices and holds no maintainer answer to either block. This is the third phase-2a round in findings.md, so unless the maintainer records a fourth round, the criteria rewritten after the answers are not reviewed again. | Opus | in spec | — |
| S-24 | MAJOR | SPEC | base | plans/changes/review-mechanism/spec.md criteria 1 to 3 and 8, prompts/04b-review-loop.md, prompts/06-review.md, scripts/stage2.py | No criterion requires the free, paid or phase-6 instructions to ask for the `Mechanism: <name>` suffix, its grammar or the `; Choke point: <target>` form. Criteria 1 and 2 require grouping, places and a named choke point, in any words. Criterion 3 begins "when a new applicable finding contains a mechanism name", so a finding without a name lies outside it. In round 1, criterion 3 still refused a "missing" name, and that word is now gone. Take an implementation whose three prompts never mention `Mechanism:` and whose runner accepts every row without a suffix. It passes criteria 1 to 8, no reviewer writes a name, and criterion 8 never fires. The criteria do not say whether an applicable finding without a suffix is refused or accepted without a name. Refused means phase 4b asks once more and a phase-6 verdict is rejected. Neither outcome has a refuting case. | Opus | in spec | — |
| S-25 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md criteria 5 and 6, scripts/stage2.py:10599-10625 | For a parametrized anchor, criterion 5 counts cases but does not say how many must be red. Today red first holds when at least one selected case of the named test fails on the baseline's code; the other cases may pass. The planted guard leg uses the same classifier. Reading A keeps that proof. For a row with three places, a parametrized test passes criterion 5 with one case that fails on the baseline and two that already pass there. The anchor route then needs three red tests, while the parametrized route needs one red case plus two cases that need not exercise anything the repair changed. Reading B requires every case to fail on the baseline, or under the planted fault for a guard row. The probe then has to classify each case and refuse a case that passes, which today's single-test proof does not do. The two readings accept different repairs and need different proof code. | Opus | in spec | — |
| S-26 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md criteria 2 and 5 | Criterion 2 makes reviewers add the choke point's file to Where when it lies outside the affected places. Criterion 5 counts every distinct tracked file or line range in Where outside tests and the change folder. Take two sibling places, `scripts/stage2.py:1200` and `scripts/stage2.py:8800`, whose choke point is a helper in another tracked file. Reading A: the added entry is a place like the others, so the count is three and the repair needs a third red-first anchor. Nothing fails at the choke point on the baseline beyond the two siblings. The same row with its choke point inside scripts/stage2.py adds no entry and needs two anchors, so the count depends on which file the choke point happens to live in. Reading B: the choke-point entry only grants repair scope and is not counted. The runner then has to recognise that entry by matching the free-text `Choke point: <target>` (a path or a symbol, up to 120 characters) against a Where token, and the spec gives no rule for that match. | Opus | in spec | — |
| S-27 | MINOR | SPEC | base | plans/changes/review-mechanism/spec.md criterion 5 | The counting rule in criterion 5 leaves cases the implementer has to decide. On places, it does not say whether `scripts/stage2.py` beside `scripts/stage2.py:1200` is one place or two, whether `:1200` and `#L1200` are the same place, or whether overlapping ranges such as `:1200-1210` and `:1205` count twice. On anchors, it does not say whether the same anchor listed twice in one fixed line counts as two, or whether cases of a parametrized anchor add to other anchors. An example is two parametrized anchors of two cases each for three places. Today's answer check removes identical repeated fixed lines, not repeated anchors within one line. The refutation, "fewer anchors and fewer cases than places", reads differently in each of these cases. Two implementations can both pass it and still disagree about which repairs to refuse. | Opus | in spec | — |
| S-28 | [AMBIGUITY] | SPEC | base | plans/changes/review-mechanism/spec.md Open decisions, plans/changes/review-mechanism/decisions.md, scripts/stage2.py:4131 | Option A of the first decision exempts ambiguity findings from the mechanism name, but the spec does not say how the runner recognises one. decisions.md S-20 exempts rows whose Severity is `[AMBIGUITY]`. The runner's existing open-ambiguity rule also counts a row whose Finding cell begins with the mark beside BLOCKER, MAJOR or MINOR. Reading A, Severity only: a phase-6 row of severity MAJOR whose Finding begins `[AMBIGUITY]` and carries no name is malformed, and the whole verdict can be rejected. Reading B, both positions: that row is exempt. In phase 4b the Severity cell is free text, so a member can write AMBIGUITY without brackets, and neither reading covers that form. | Opus | in spec | — |
| S-29 | MINOR | SPEC | base | plans/changes/review-mechanism/spec.md criterion 3, prompts/06-review.md:91-106 | Criterion 3 lets only a parenthetical `(criterion ...)` follow the suffix. The phase-6 prompt says the acceptance criterion "goes in brackets at the end", and a gap row may name a violated non-goal instead. Rows ending `Mechanism: repair-scope (criteria 3 and 5)`, `Mechanism: repair-scope [criterion 5]` or `Mechanism: repair-scope (non-goal 2)` do not match `(criterion ...)` literally. The bracket then becomes part of the raw name, which normalizes to a malformed name. The spec does not say whether these forms are accepted. If a malformed name refuses the answer, one such row rejects the whole phase-6 verdict. | Opus | in spec | — |
| S-30 | MINOR | SPEC | base | plans/changes/review-mechanism/spec.md criterion 8 | Criterion 8 names its sources as "the loop record, released blocks or earlier phase-6 blocks", but its refutation names only an ignored phase-6 match. An implementation that compares only against earlier phase-6 blocks satisfies the "or" and is never refuted. A name repeated across two loop rounds of the same change then goes unreported. The spec also does not say which finding ID is "first" when the same name appears in several sources, for example a released row and a later loop row. | Opus | in spec | — |

Stage-2 call, 2026-12-01: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6460 commits, 12 rules.

Stage-2 call, 2026-12-02: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1382 files, 6477 commits, 12 rules.

Stage-2 call, 2026-12-03: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1382 files, 6513 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-03

Spec fingerprint: sha256:8aaa753335ac7cbca2447935dbda470af8c8acd757d3de8a849eaf7c74fcbb5d

Spec review commit: 5556ed1579abeb003a72d5600d0f43d98293acb8

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-31 | [AMBIGUITY] | SPEC | spec | spec.md, Open decisions; criteria 3, 4, 5, 8 and 9 | Both `[DECISION]` blocks still ask the maintainer to choose, and the spec says the criteria are not final until they are answered. Reading A (option A in both): ambiguity rows need no suffix, non-test and hand repairs skip the count, names are normalized before validation, phase 6 has no retry, and returning mechanisms are printed. Reading B (option B in both): every row and repair must comply, `Repair_Scope.` is refused, phase 6 retries once, and no returning-mechanism notice exists, which contradicts criteria 4 and 8 as written. decisions.md Q-5 already records the maintainer's answer on the ambiguity exemption, yet the spec makes that answer depend on the open decision. | Opus | open | — |
| S-32 | [AMBIGUITY] | SPEC | spec | spec.md, Open decisions, first [DETAIL]; decisions.md Q-5 | It is unclear whether a finding with Severity `[AMBIGUITY] MAJOR` is exempt from the suffix. Reading A: the Severity cell must equal `AMBIGUITY` or `[AMBIGUITY]`, as the detail says. The row then needs a suffix, and without one the whole phase-6 verdict is rejected. Reading B: the cell only has to begin with the mark, as in the existing detection that Q-5 says it matches (`scripts/stage2.py:4131` uses `startswith`). The row is then exempt and the verdict stands. Recorded spec-review rows use this combined form, for example in `plans/changes/commit-hook-stamp/findings.md`. | Opus | open | — |
| S-33 | MAJOR | SPEC | spec | spec.md, criteria 3 and 9 | No criterion goes red when the runner accepts a new finding that has no `Mechanism:` suffix. Criterion 3 starts only when a finding contains a name, and its refutation covers only bad names. Criterion 9's refutation covers only the prompt text. The sentence "omission is malformed", with its reminder and rejection behavior, is conditional and has no refuting case. A runner that never enforces the suffix therefore passes every criterion, and returning mechanisms go undetected for those rows. | Opus | open | — |
| S-34 | [AMBIGUITY] | SPEC | spec | spec.md, criteria 1 and 5 | It is unclear how many places a Where cell such as `scripts/stage2.py:1104-1114, 989-993, 1067-1068` lists. Reading A: three, because it names three ranges in one tracked file, so a repair needs three failing cases. Reading B: one, because the existing Where parser splits at commas and ignores the bare numbers, so one failing case is enough and the multi-place check never starts. Reviewers have used this shorthand repeatedly in archived findings. The spec neither defines how it counts nor requires the prompts to ask for a full path per place. | Opus | open | — |
| S-35 | [AMBIGUITY] | SPEC | spec | spec.md, criteria 5 and 7; decisions.md Q-1 | It is unclear whether the N-failing-cases rule covers findings that carry no mechanism name, such as rows already taken in open changes when this merges, or exempt ambiguity rows. Reading A: criterion 5 covers every runner-repaired finding with two or more places. An older row citing a code line and the document it contradicts is then refused with one valid red-first test. Reading B: only rows reported as one mechanism are covered, as Q-1 says ("a repair of such a row"), so the older row is accepted with one test. Criterion 7 protects only the reading of historical rows, not their repair. | Opus | open | — |
| S-36 | MINOR | SPEC | spec | spec.md, criteria 3 and 4 | The spec does not say whether a full stop may follow the trailing reference, as in `Mechanism: stale-lock (criterion 5).`. Criterion 4 strips punctuation from the name, and criterion 3 allows a reference only at the end. The implementer must therefore choose between accepting the row and treating it as malformed, which in phase 6 discards the whole verdict. An archived finding in `plans/changes/archive/2026-11-06-pi-pin/findings.md` ends with a reference and a full stop. | Opus | open | — |

Stage-2 call, 2026-12-03: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1400 files, 6527 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +54 -1
> - `plans/changes/review-mechanism/plan.md` +9 -9
> - `scripts/stage2.py` +416 -43
> - `tests/test_stage2.py` +568 -12
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/stage2.py`, `tests/test_stage2.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>                 "body Mechanism: shared-mechanism (criteria 3 and 5)",
>                 "shared-mechanism",
>                 None,
>                 True,
>                 id="parenthesized-ref",
>             ),
>             pytest.param(
>                 "body Mechanism: shared-mechanism [criterion 5].",
>                 "shared-mechanism",
>                 None,
>                 True,
>                 id="bracketed-ref",
>             ),
>             pytest.param(
>                 "body Mechanism: shared-mechanism (non-goal 2)",
>                 "shared-mechanism",
>                 None,
>                 True,
>                 id="non-goal-ref",
>             ),
>             pytest.param(
>                 "the note quotes `Mechanism: old-name` Mechanism: new-name",
>                 "new-name",
>                 None,
>                 True,
>                 id="quoted-label-behind",
>             ),
>             pytest.param("body without any suffix", None, None, False, id="no-suffix"),
>             pytest.param("the text names `Mechanism: old-name` only in quotes", None, None, False, id="quoted-label-only"),
>             pytest.param("Mechanism: x", None, None, False, id="one-char-name"),
>             pytest.param("Mechanism: " + "a" * 65, None, None, False, id="overlong-name"),
>             pytest.param("Mechanism: shared.mechanism", None, None, False, id="dotted-name"),
>             pytest.param("Mechanism: shared|mechanism", None, None, False, id="raw-pipe"),
>             pytest.param("Mechanism: shared; Choke point:   ", None, None, False, id="empty-choke"),
>             pytest.param("Mechanism: shared; Choke point: " + "t" * 121, None, None, False, id="overlong-choke"),
>             pytest.param("Mechanism: shared; Choke point: one; two", None, None, False, id="second-semicolon"),
>             pytest.param("Mechanism: shared-mechanism (criteria 3) and more", None, None, False, id="prose-after-ref"),
>         ],
>     )
>     def test_mechanism_answer_validation(finding: str, name: str | None, choke: str | None, valid: bool) -> None:
>         """Criterion 3. Planted fault: a valid suffix is refused, or an empty, overlong or
>         otherwise malformed one passes as a name."""
>         if valid:
>             assert stage2.mechanism_suffix(finding) == (name, choke), finding
>             assert stage2.mechanism_problem(mechanism_cells(finding=finding)) is None, finding
>         else:
>             problem = stage2.mechanism_problem(mechanism_cells(finding=finding))
> >           assert problem is not None and problem.startswith("L1-9: "), finding
> E           AssertionError: Mechanism: shared; Choke point:   
> E           assert (None is not None)
>
> tests/test_stage2.py:37278: AssertionError
> ______________ test_a_returning_mechanism_is_reported_in_the_loop ______________
> [gw1] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/review-mechanism/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4832/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> capsys = <_pytest.capture.CaptureFixture object at 0x106badb20>
>
>     def test_a_returning_mechanism_is_reported_in_the_loop(world: World, capsys: pytest.CaptureFixture[str]) -> None:
>         """Criterion 8, the loop wiring. Planted fault: a round started without consulting the record's
>         earlier rounds, or the notice replaced the round."""
>         write_cells_record(
>             world, [record_cells("L1-1", "taken — test_a", finding="first sighting Mechanism: shared-mechanism")]
>         )
>         world.script(
>             pi=[{"stdout": "| A1 | MAJOR | SPEC | criterion 1 | spec.md:1 | second sighting Mechanism: shared-mechanism |"}]
>         )
>         capsys.readouterr()
> >       assert world.run("review-loop") == 0
> E       AssertionError: assert 2 == 0
> E        +  where 2 = run('review-loop')
> E        +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4832/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:37617: AssertionError
> ----------------------------- Captured stderr call -----------------------------
> refused: taken rows are not repaired yet (L1-1); run `repair` and make `make verify` green before the next round starts.
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_mechanism_answer_validation[empty-choke] - ...
> FAILED tests/test_stage2.py::test_a_returning_mechanism_is_reported_in_the_loop
> 2 failed, 62 passed in 16.96s
> ```

Stage-2 call, 2026-12-03: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1400 files, 6531 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1400 files, 6543 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1400 files, 6543 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1400 files, 6543 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1400 files, 6543 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1400 files, 6544 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1400 files, 6544 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1400 files, 6544 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1400 files, 6545 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1400 files, 6545 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1400 files, 6545 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1400 files, 6545 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1400 files, 6545 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1400 files, 6546 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1400 files, 6546 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1400 files, 6546 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1400 files, 6547 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1400 files, 6547 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1400 files, 6547 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1400 files, 6547 commits, 12 rules.

Stage-2 call, 2026-12-03: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1400 files, 6547 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1400 files, 6547 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1400 files, 6547 commits, 12 rules.

Stage-2 call, 2026-12-03: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1400 files, 6547 commits, 12 rules.

## Hand steps for the orchestrator — 2026-12-03

The runner handed the taken rows below to the orchestrator before any model call: each row's `Where` names a path the runner does not commit. The runner left every Status and `Broke a test` cell of these rows unchanged.

- L1-3 — `prompts/04b-review-loop.md`, `prompts/06-review.md` — runner-held path

Each row's Status and `Broke a test` cells live in: L1-3 in the loop record `/Users/mikypiky/.local/state/coding-harness/stage2/review-mechanism@3e59ac7c/loop.md`.

Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its `Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test fits, retake the row as `taken — not a test — <reason>` by editing its Status in the file named above by hand (correct its `Where` cell there first when `triage` refuses it); only then book it as `fixed — not a test — orchestrator hand edit <sha>`.

Stage-2 call, 2026-12-03: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1400 files, 6551 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +1 -1
> - `plans/changes/review-mechanism/spec.md` +10 -43
> - `scripts/stage2.py` +11 -4
> - `tests/test_stage2.py` +23 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/review-mechanism/plan.md, plans/changes/review-mechanism/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - L1-4: the anchors' runs show 1 distinct failing case(s), but the Where cell lists 2 places; every place needs its own failing case on the baseline or planted run
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/review-mechanism/stage2/attempts/review-mechanism/attempt-1-20261203T225429736668Z-e2e5fb8c.md
> ```

Stage-2 call, 2026-12-04: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1400 files, 6556 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/review-mechanism/plan.md, plans/changes/review-mechanism/spec.md — unchanged

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1400 files, 6564 commits, 12 rules.

Stage-2 call, 2026-12-04: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1400 files, 6565 commits, 12 rules.

Stage-2 call, 2026-12-04: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1400 files, 6566 commits, 12 rules.

Runner restoration, 2026-12-04: repair · attempt 1 · route codex — lifecycle fields: plans/changes/review-mechanism/plan.md, plans/changes/review-mechanism/spec.md — unchanged
