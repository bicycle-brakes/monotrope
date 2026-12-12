---
title: "Findings — flash-spec-round"
category: findings
status: accepted
implementation_status: done
date: 2026-12-07
created: 2026-12-07
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-1ajx
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-07"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — flash-spec-round

Stage-2 call, 2026-12-07: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1479 files, 6985 commits, 12 rules.

Stage-2 call, 2026-12-07: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1483 files, 6923 commits, 12 rules.

## Phase 2a — Opus 5.5, 2026-12-07

Spec fingerprint: sha256:a3f9380bcb152916a97bfc10084034c035f306df1ad15c8eb5e08bd642f4bef3

Spec review commit: 36346d729079a73398e3daf506e091c73cc94406

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md AC 1, 7, 8, 9 | It is unclear whether the Flash round runs once per change or on every spec-review call before the first Opus review. Reading A: once a Flash record (rows or a recorded skip) exists, the next call goes straight to Opus. A skip caused by a short outage then leaves the change without any Flash round. Reading B: every call that would start the first Opus review runs a fresh five-pass round, after triage and redraft as well. As long as any pass raises a row, which the role-free pass makes likely, Opus never starts. "Eligible" in AC 1 is not defined: it could mean "no qualifying round yet" or something else, for example a change that is already mid-review when this merges. The spec also does not rule whether a clean or skipped Flash round lets Opus start in the same call or only on the next one. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md AC 10 (substitute reviewer) | The fallback is chosen only after the Opus call has failed twice (scripts/stage2.py:5197). By then the Flash round has already run. Reading A: no new Flash round starts between the Opus failure and the fallback call. That is always true, so this half can never go red. Reading B: no Flash round runs on a call that ends in a fallback, or on the Opus re-check after a fallback block. That needs the route known in advance or a re-check rule the spec does not state. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md AC 2 vs AC 4 | Reading A: the code fixes exactly the four named roles. Central configuration changes only their wording and the model, and a configuration naming a different set is refused. Reading B: the four roles are only the shipped default, and the configuration may add, remove or rename roles. Then any such change refutes AC 2 by design. The spec also does not say what a role is in the configuration (a name, a prompt text, a file under prompts/). Nor does it say whether editing a prompt file counts as the "code edit" that AC 4 rules out. | Opus | in spec | — |
| S-4 | [AMBIGUITY] | SPEC | base | spec.md AC 2, AC 4; decisions.md Q-6 vs Q-9 | Q-6 says one declared selection, the review loop's Flash swarm, with "no second list". Q-9 says one specified model, declared centrally in "the model registry". Reading A: a new single-model entry, for example in the spec_review block of model-endpoints.yaml. Changing the review loop's swarm then leaves the Flash round unchanged. Reading B: the model is taken from the review loop's declared Flash swarm, so changing the swarm also changes the spec round. The spec names neither the configuration location nor the model set at merge (Q-9 names DeepSeek v4.1 Flash). | Opus | in spec | — |
| S-5 | MAJOR | SPEC | base | spec.md AC 2, 3, 5 | The spec says each pass gets the entire spec, but not what else it gets. Missing: whether it also gets decisions.md, research.md, the ADRs in adr_files and the neighbour specs, or read-only tools as the Opus review has. The contradiction role checks against "an earlier decision, an ADR or itself" (Q-9), and Q-8 adds the neighbour specs. It cannot do that from the spec body alone. Also missing: whether a role pass gets prompts/02a-spec-review.md plus a role text, or the role text alone. What instructions the fifth, role-free pass gets is unsaid: the unchanged 02a prompt, or only the spec and the answer format. Also unsaid: whether "entire spec" means the fingerprinted body or the file including its front matter. | Opus | in spec | — |
| S-6 | MAJOR | SPEC | base | spec.md AC 7, 8 | The spec does not say how a Flash row gets triaged or how the runner reads that. The triage verb takes only loop ids such as L1-1 and writes the loop record, not findings.md (scripts/stage2.py:12749). Not named: which Status values count as triaged (taken, rejected, a [DETAIL] answer), who writes them, and whether an [AMBIGUITY] Flash row must go to the maintainer before Opus starts. AC 8 also lacks a test for "redrafted": for example, a body fingerprint stored with the Flash record that differs from the current body, or a draft commit after the record. Without these, neither AC 7 nor AC 8 has a state the runner can check to refute it. | Opus | in spec | — |
| S-7 | MAJOR | SPEC | base | spec.md AC 9, 13 | AC 9 only covers the case where "the configured model is unreachable". The spec does not say how that is established: a prepare-loop availability receipt as in Q-2, a probe, or a failed call. It also does not cover failures that are not "unreachable" and come after earlier passes succeeded: a pass times out, a pass's answer is neither readable six-cell rows nor exactly "No finding.", or a leak-check BLOCK stops a pass (AC 13). It does not say whether to retry as Opus does, record a partial round, skip with a reason, or refuse the verb. Also unnamed: the time limit for each pass, and whether the five passes run one after another or in parallel. | Opus | in spec | — |
| S-8 | MINOR | SPEC | base | spec.md AC 6 | Five passes answering independently will each number their rows from the same start, so row ids will collide within one Flash record. Triage and a "[DETAIL] <row id>:" answer name a row by id alone. The spec does not say how ids stay unique across passes. | Opus | in spec | — |
| S-9 | MAJOR | SPEC | base | spec.md AC 1, 7 | The spec does not say what spec-review returns when it stops after a Flash round that produced rows. Nor does it say what it returns when it refuses the Opus review because Flash rows are untriaged or a taken row is unrepaired. Exit code and standard output are open: a refusal (exit 2), success (exit 0), or a "next:" line like the review loop prints. The orchestrator and night runs branch on this, so whoever builds it would have to make it up. | Opus | in spec | — |
| S-10 | MINOR | SPEC | base | spec.md AC 10 (stage 2 off) | spec-review refuses --stage2-off on every call (scripts/stage2.py:16807; decisions.md Q-3 "Today"), and the spec does not change that. No input exists where stage 2 is off and spec-review runs, so this half of AC 10 cannot go red. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 6929 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1483 files, 6936 commits, 12 rules.

## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:5f6e0d8b5f0e4e8021fa7d057b3df399aeeb3d0e6b3ad6e7f67a93a376bba451

Spec review commit: 5b82018c7bcb37529f9aed8e51df950bd0db62e7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-11 | [AMBIGUITY] | SPEC | base | spec.md AC 3, AC 20, Open decisions ¶2 | It is unclear what the call that records a skip does next. Reading A: the same call goes on to Opus ("Opus may start", AC 20). A completed Opus review then forbids any Flash round (AC 4). AC 3's retry would then happen only when Opus and its fallback also fail, and a one-call outage leaves the change with no Flash round at all. Reading B: the call stops after recording the skip, and the next call retries the Flash round ("retried on a later call", Open decisions ¶2). The exit code and `next:` line of such a stop are unstated. A lasting OpenCode Go outage then never lets Opus start, because nothing counts skips or says when a call falls through to Opus. Until one reading is fixed, AC 20's refutation ("the missing answers block Opus") has no state to check. | Opus | in spec | — |
| S-12 | [AMBIGUITY] | SPEC | base | spec.md AC 1, AC 3, AC 4; decisions.md Q-3 | AC 1, 3 and 4 depend on whether an "Opus review" exists. A qualifying phase-2a round can also be a declared-fallback block, which Opus re-checks on the next call within the same round (scripts/stage2.py:4393-4407, 5223, 5275). Reading A: any qualifying block, fallback included, counts as an Opus review, so no Flash round runs before the re-check. Reading B: only an Opus block counts. A change whose only block is a fallback (one in flight at merge, or one whose Flash round was skipped) then gets a Flash round before the re-check. Repairing a taken Flash row changes the body, which makes the fallback block stale and turns the re-check into a new counted round. Q-3 ("none when Opus falls back") supports A; the wording of the criteria supports B. | Opus | in spec | — |
| S-13 | [AMBIGUITY] | SPEC | base | spec.md AC 25 vs AC 19-21; decisions.md S-7 | The leak check reads each pass's own prompt (checked_prompt, scripts/stage2.py:2249), so a BLOCK can hit a single pass. Reading A (S-7, "stops the whole call"): a BLOCK refuses the whole spec-review call with exit 2. No later pass runs, no skip is recorded and Opus does not start. AC 25's "a model call … runs after a BLOCK" supports this. Reading B: a BLOCK is one failed pass under AC 19. Its reason is recorded and the other passes run. If no pass answered, AC 20 records a skip and lets Opus start. The readings differ in exit code, in the findings.md record and in whether Opus runs. AC 25's "and fallback" also has no referent: the Flash round declares one model and no fallback. It could mean the Opus call after the round or the Opus route's Pi fallback. | Opus | in spec | — |
| S-14 | [AMBIGUITY] | SPEC | base | spec.md AC 17; neighbour ladder-next-step AC 16-17 | AC 17 prints `next: triage <change>`. Reading A: this is a runner instruction like the neighbour's `next:` lines, so the orchestrator runs `scripts/stage2.py triage <change>`. That verb needs a `<row>=<status> <reason>` operand, accepts only loop ids such as `L1-1`, and writes only loop.md (scripts/stage2.py:12749-12793). Under A it must be extended to F-ids and findings.md, and `triage` added to the neighbour's next.json verb list (review, repair, hand, review-loop). Reading B: the line is a label only. The orchestrator edits the Status cells in findings.md by hand, and no next.json is published; followed literally, the existing verb refuses. The spec states neither the verb change nor that the line is not a runnable instruction. | Opus | in spec | — |
| S-15 | [AMBIGUITY] | SPEC | base | spec.md Open decisions ¶1, AC 14-16 | A `[DETAIL]` disposition is recorded "in the findings or decisions". Reading A: it is a `[DETAIL] F<p>-<n>:` line in the spec's own Open decisions section, where the existing detail reader looks (scripts/stage2.py:4413-4418). That line changes the spec body, so the body fingerprint no longer matches the Flash block's. Under AC 15/16 every taken row then reads as repaired although nothing was redrafted, and Opus starts. Reading B: the line goes in decisions.md (decisions.md S-6). The body stays the same, but AC 14 then needs a new decisions.md reader, and nothing says which line form it accepts or how it checks that the answer is "reasoned". The readings differ on whether Opus can start while a taken row is unrepaired. | Opus | in spec | — |
| S-16 | [AMBIGUITY] | SPEC | base | spec.md AC 13 vs Open decisions ¶1; decisions.md Q-10 | Two things are open. First, how a Flash ambiguity row gets settled. Reading A: only by a reasoned `[DETAIL]` answer (AC 13), so a `taken` or `rejected — <reason>` Status on such a row still blocks Opus. Reading B: any of the three dispositions in Open decisions ¶1 settles it, so a taken and redrafted ambiguity row lets Opus start with no `[DETAIL]`. Second, which rows "their ambiguities" covers. The existing detail rule refuses `[DETAIL]` answers to MAJOR or BLOCKER rows whose Finding begins with `[AMBIGUITY]` (scripts/stage2.py:4489-4499). Q-10 lets the orchestrator settle all Flash ambiguities. One reading lets the orchestrator settle those rows; the other leaves them to the maintainer before Opus starts. | Opus | in spec | — |
| S-17 | [AMBIGUITY] | SPEC | base | spec.md AC 10; decisions.md Q-9 | The base prompt (`prompts/02a-spec-review.md`) tells the reviewer to answer "three questions and nothing else". The contradiction role in Q-9 ("against an earlier decision, an ADR or itself") asks for something outside those three. Reading A: a role narrows a pass within the three questions. A contradiction is reported only when it produces two readings, a hole or an untestable criterion, and the base prompt stays as it is. Reading B: a role widens the pass. Contradictions are reportable on their own, and the prompt edit in the Definition of Done must lift "nothing else". If the edit lands in the shared base prompt, it also widens the Opus reviewer that reads the same file. The readings differ in what the contradiction pass may return. | Opus | in spec | — |
| S-18 | MAJOR | SPEC | base | spec.md AC 5-7 | The spec does not say what spec-review does when the central declaration cannot be used. Cases: the entry is missing or malformed; the role list is empty; a role has no text; there are two role-free entries; the model is not an OpenCode Go model; or the model is not declared or admitted on its terms (checked_prompt raises AdmissionRefused, scripts/stage2.py:2241-2248). Each case could refuse the call with exit 2 and block the lane, count as failed passes that lead to a skip and Opus, or fall back to the shipped default. Q-2's intention ("a missing model never stops a lane") points one way; the runner's habit of refusing bad configuration (spec_review_call_config) points the other. Whoever builds it has to invent the behaviour. | Opus | in spec | — |
| S-19 | MINOR | SPEC | base | spec.md AC 19 | AC 19 counts a pass that "times out", but no time limit is named for a Flash pass. It could be the spec_review block's 30-minute `call_limit_minutes`, a new key in the central declaration, or another value. The spec also does not say whether the passes run one after another or in parallel. Run in sequence at the existing limit, five passes can hold one call for 2.5 hours. AC 19's timeout case cannot be set up until a limit is named. | Opus | in spec | — |
| S-20 | MINOR | SPEC | base | spec.md AC 16 | AC 16's When clause states a property of hashing: a changed body always yields a different SHA-256. Its Refuted-by ("Opus starts after a taken finding with the same body fingerprint") is AC 15's refutation, not a state in which the When clause is false. No input makes AC 16 go red on its own. | Opus | in spec | — |
| S-21 | MINOR | SPEC | base | spec.md AC 7, AC 10, Open decisions ¶1 | AC 7 requires a renamed role to be followed, but no criterion says where a role's name appears. The prompt is the base prompt plus the role text (AC 10), and row ids are `F<pass>-<n>`, numbered by position. Unless the Flash block records each pass's role name, a rename changes nothing observable, so the rename case of AC 7 cannot go red. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 6943 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1483 files, 6952 commits, 12 rules.

## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:9d2918b32eeefce5a268d33a9a16685a39aa9736c02c3080da62bffa2a7f07b7

Spec review commit: 270f3562315b812136ee8afcea754da961eed043

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-22 | [AMBIGUITY] | SPEC | base | spec.md AC 28, AC 1-4; model-endpoints.yaml:213-217 | AC 28 does not say on which calls the declaration is checked. Reading A: every spec-review call checks it. Then a declaration problem also refuses calls that would start no Flash round: Opus rounds two and three, a fallback re-check, a change whose Flash round completed, and a change with two skips. The shipped model's terms reading ends on 2026-12-31 (valid_until, renewed monthly). When it lapses, every phase-2a lane stops with exit 2, which goes against Q-2's "a missing model never stops a lane". Reading B: it is checked only on a call where AC 1 would start a Flash round, and every other call goes to Opus as today. The readings differ in exit code, and in whether Opus runs at all for changes already past their Flash round. | Opus | in spec | — |
| S-23 | [AMBIGUITY] | SPEC | base | spec.md AC 12, AC 28; decisions.md S-3 | The spec does not say how the declaration tells the role-free pass from a broken role. decisions.md S-3 makes the role-free pass "an entry without a role text", and AC 28 refuses "a role without text". Reading A: an entry without text is the role-free pass. Then "a role without text" can only mean a named entry without text, and two text-less entries trip both refusals at once. Reading B: the role-free pass is marked separately, and every role entry needs text. Also open: whether a declaration with no role-free entry is valid (AC 28 refuses only "multiple"), and whether a list holding only the role-free entry is "an empty role list". AC 12 needs each row's "pass role name", but the role-free pass has no role. Under one reading its rows always refute AC 12. Under the other they record a name the declaration may not contain. | Opus | in spec | — |
| S-24 | [AMBIGUITY] | SPEC | base | spec.md AC 24 vs AC 5, AC 2; scripts/stage2.py:2249 | AC 5 runs the passes in parallel, and checked_prompt runs the leak check over each pass's own prompt just before that call. Reading A: all five prompts are checked before any pass starts, so a BLOCK means no pass ran. Reading B: each pass is checked as it is sent, so a BLOCK can arrive while other passes are running or have already answered. Under B the spec does not say whether running passes are stopped or awaited, or whether rows of passes that already answered are written to findings.md. If they are written, the round has at least one answer and AC 2 forbids any later Flash round. If they are thrown away, paid answers are lost and the next call reruns all five passes. AC 24's "without starting further passes" has a state to check only under reading B. | Opus | in spec | — |
| S-25 | [AMBIGUITY] | SPEC | base | spec.md AC 27 vs AC 17, AC 26 | AC 27 says the call that records a second skip "may proceed to Opus". Reading A: that call starts Opus, as AC 17 does after a clean round. Reading B: the record only permits Opus. The call stops, and the next call starts Opus without a Flash round (AC 1). Under B the exit code and `next:` line of that stop are unstated. The refutation "the skip blocks Opus" does not tell A from B, so neither the one-call nor the two-call behaviour can be refuted. | Opus | in spec | — |
| S-26 | MINOR | SPEC | base | spec.md AC 29; scripts/stage2.py:5015-5043 | No state of spec-review can turn AC 29 red. readable_review accepts any six-cell row with a valid Severity and never sorts rows by the base prompt's three questions, so the runner has no way to discard a row "because it falls outside those questions". Such a finding can only be dropped by the model, which reads "three questions and nothing else" before its role text, or by the orchestrator during triage. AC 29 constrains neither in a way a test can check. | Opus | in spec | — |
| S-27 | [AMBIGUITY] | SPEC | base | spec.md AC 18, AC 5; scripts/stage2.py:5244-5269 | AC 18 lists "fails after one retry" and "times out" side by side. Reading A: a timeout ends the pass with no retry. Reading B: a timeout is one kind of failure and gets the single retry, as the Opus call does. Also not stated: whether AC 5's per-pass call limit bounds each attempt or the whole pass, retry and format reminder included. Under B with a per-attempt limit, one pass can hold the call for about three times the limit (90 minutes today) before AC 18 records its failure. Under A, or with a per-pass limit, it ends after 30 minutes. | Opus | in spec | — |

Stage-2 call, 2026-12-08: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 6961 commits, 12 rules.

Stage-2 call, 2026-12-08: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1483 files, 6984 commits, 12 rules.

## Phase 2a — Opus 5.5, 2026-12-08

Spec fingerprint: sha256:55ffeb3e2e4938868bf0e3db79a119a4e9878a7bf7e8864e76a90eb36386c023

Spec review commit: 381936d00d382291f220a965795bf081b19ea8fc

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-28 | [AMBIGUITY] | SPEC | base | spec.md AC 13, AC 14, Open decisions S-16; scripts/stage2.py:4489-4499 | AC 13 lets a reasoned detail settle "an ambiguity or MINOR row". The base prompt calls a row an ambiguity when `[AMBIGUITY]` starts either its Severity cell or its Finding cell. Open decisions S-16 says MAJOR and BLOCKER rows need `taken` or a reasoned `rejected`. A MAJOR or BLOCKER Flash row whose Finding begins with `[AMBIGUITY]` falls under both rules. Reading A: it is an ambiguity row. A `[DETAIL] F<p>-<n>:` line in decisions.md settles it, and Opus starts. Reading B: it is a MAJOR row, as the existing detail rule reads it (Severity cell exactly MINOR or `[AMBIGUITY]`). With only a detail answer it stays untriaged, and spec-review exits 2. Also unstated: whether the runner enforces S-16 at all. Suppose Opus starts after a plain MAJOR or BLOCKER row was answered only by a detail line: no criterion goes red. So an implementation that counts any detail line as triage passes every criterion. | Opus | in spec | — |
| S-29 | MAJOR | SPEC | base | spec.md AC 13-15, Open decisions S-15; scripts/stage2.py:1989, 4418, 5945-5957 | AC 14 and AC 15 depend on "untriaged" and "taken", but the spec does not say which Status cell values the runner reads as which. The runner writes `open` into each row. This change's own Opus rows were moved to `in spec`. The loop accepts `taken — <reason>`, and a bare `rejected` too. Not stated: whether `in spec` or any other value besides `open` counts as triaged. If it does, a row marked `in spec` is triaged but not taken. AC 15's repair check then never applies, and Opus starts on the unchanged body. Also not stated: whether a bare `rejected` meets AC 13's "with a reason". Nor whether a row whose Status is still `open` counts as triaged when decisions.md holds its detail line. Nor where in decisions.md that line must stand, or in which form. That file's own records use `- **[DETAIL] S-1:** …` bullets, which the existing one-line form does not match. Until one value set is fixed, AC 14 has no state that refutes it. | Opus | answered in decisions.md (spec review round four) and in the plan; the spec body stays as reviewed | — |
| S-30 | [AMBIGUITY] | SPEC | base | spec.md AC 29, AC 6; decisions.md Q-9, S-17 | Q-9 defines three of the four default roles exactly as the base prompt's three questions. Ambiguity ("where a sentence reads two ways") is question 1. Gap ("which case is not ruled") is question 2. Testability ("whether each criterion can go red") is question 3. Only contradiction lies outside them. AC 29 requires each shipped role text to ask explicitly for findings beyond those questions "in its declared aspect". Reading A: every role text must name a kind of finding outside the three questions. The implementer then has to invent extra scope for the ambiguity, gap and testability roles that Q-9 does not name. A text that only focuses its pass turns AC 29 red in phase 6. Reading B: "beyond" only lifts "three questions and nothing else" for the role's own aspect. For the three matching roles that changes nothing, so a focusing text passes and only the contradiction role widens its pass. The readings produce different shipped texts, and phase 6 judges the same text in opposite ways. | Opus | in spec | — |
| S-31 | MINOR | SPEC | base | spec.md AC 18, AC 24, AC 28; scripts/stage2.py:2253-2261, 5261, 16323 | AC 24 and AC 28 put every leak check and terms check before any model call. The runner checks again before each retry (5261), and the review loop before its format-reminder call (16323), so that an admission from before UTC midnight cannot authorize a later call (2253-2261). Under AC 18 a pass can retry or get a format reminder after other passes have already answered. The spec does not say whether those later prompts are checked up front, which drops the midnight rule, or when they are sent. If they are checked when sent, the spec does not say what a BLOCK or lapsed terms does at that point. One option: exit 2 and throw away the answered passes, which AC 24's "without starting any pass" cannot describe. The other: record only that pass as failed under AC 18, and keep the rows already returned. | Opus | in spec | — |

Stage-2 call, 2026-12-08: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1483 files, 6988 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/flash-spec-round/plan.md` +27 -27
> - `scripts/stage2.py` +370 -1
> - `tests/test_stage2.py` +486 -2
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_stage2.py:38835:24: ARG002 Unused method argument: `ctx`
>       |
> 38833 |         monkeypatch.setattr(stage2, "run_reviewer", self)
> 38834 |
> 38835 |     def __call__(self, ctx, model, prompt, key, *, free=False, timeout_seconds=0, **_kwargs):
>       |                        ^^^ ARG002
> 38836 |         found = re.search(r"RT-([a-z]+)-MARK", prompt)
> 38837 |         label = found.group(1) if found else "role-free"
>       |
>
> tests/test_stage2.py:38835:44: ARG002 Unused method argument: `key`
>       |
> 38833 |         monkeypatch.setattr(stage2, "run_reviewer", self)
> 38834 |
> 38835 |     def __call__(self, ctx, model, prompt, key, *, free=False, timeout_seconds=0, **_kwargs):
>       |                                            ^^^ ARG002
> 38836 |         found = re.search(r"RT-([a-z]+)-MARK", prompt)
> 38837 |         label = found.group(1) if found else "role-free"
>       |
>
> Found 2 errors.
> ```

Stage-2 call, 2026-12-08: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1483 files, 6991 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1483 files, 7011 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1483 files, 7012 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1483 files, 7013 commits, 12 rules.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7022 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/flash-spec-round/decisions.md` +8 -8
> - `plans/changes/flash-spec-round/plan.md` +7 -7
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L1-3: no fixed line
> - L1-5: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-1-20261208T144331917116Z-84028f0f.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1483 files, 7023 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/flash-spec-round/decisions.md` +6 -6
> - `plans/changes/flash-spec-round/plan.md` +8 -8
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L1-3: no fixed line
> - L1-5: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-2-20261208T144331917116Z-84028f0f.md
> ```

Stage-2 call, 2026-12-08: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1483 files, 7023 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/flash-spec-round/decisions.md` +7 -7
> - `plans/changes/flash-spec-round/plan.md` +8 -8
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files none; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L1-3: no fixed line
> - L1-5: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-3-20261208T144331917116Z-84028f0f.md
> ```

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1483 files, 7027 commits, 12 rules.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7030 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +49 -10
> - `tests/test_stage2.py` +77 -1
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [finding-duplicates] $ python3 scripts/check_finding_duplicates.py
> plans/changes/flash-spec-round/findings.md:S-29: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'settled — decisions.md "Spec review round 4" binds the implementation and plan.md; the spec body stays as reviewed'
> ── [finding-duplicates] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 85892 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-1-20261208T153124842993Z-a9358725.md
> ````

Stage-2 call, 2026-12-08: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1483 files, 7031 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [finding-duplicates] $ python3 scripts/check_finding_duplicates.py
> plans/changes/flash-spec-round/findings.md:S-29: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'settled — decisions.md "Spec review round 4" binds the implementation and plan.md; the spec body stays as reviewed'
> ── [finding-duplicates] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 85939 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-2-20261208T153124842993Z-a9358725.md
> ````

Stage-2 call, 2026-12-08: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1483 files, 7031 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +10 -5
> - `tests/test_stage2.py` +33 -0
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [finding-duplicates] $ python3 scripts/check_finding_duplicates.py
> plans/changes/flash-spec-round/findings.md:S-29: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'settled — decisions.md "Spec review round 4" binds the implementation and plan.md; the spec body stays as reviewed'
> ── [finding-duplicates] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 85988 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-3-20261208T153124842993Z-a9358725.md
> ````

Stage-2 call, 2026-12-08: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1483 files, 7039 commits, 12 rules.

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7047 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | fix-r2 | scripts/stage2.py:5485; scripts/stage2.py:5547; tests/test_stage2.py:39106 | All passes share one deadline equal to a single call limit. If a pass uses that limit and times out, the deadline has expired before its retry can start; the pass is recorded as failed after only one attempt. A retry or format reminder that starts near the deadline also receives less than the configured limit. The timeout test raises the timeout immediately and therefore does not exercise an elapsed call limit. Mechanism: shared-attempt-deadline; Choke point: run_flash_round (criteria 5, 18) | Codex | fixed — tests/test_stage2.py::test_flash_retry_after_a_full_timeout_still_runs — each attempt keeps the full call limit; the round deadline is two call limits | yes — the new test fails on f5b47deda (measured in a throwaway worktree, 2026-12-08) |
| P6-2 | MAJOR | SPEC | base | docs/adr/0007-stage-2-reviews-by-codex-and-glm.md; docs/adr/0016-codex-drafts-and-opus-reviews-the-spec.md; docs/WORKFLOW.md; AGENTS.md | The change contains no amendments to either existing ADR describing the pre-round, and its required workflow and agent-instruction updates are also absent from the diff. The pull request therefore cannot carry the specified decision and operating instructions. Mechanism: missing-governance-amendments (criterion 25 and Definition of Done) | Codex | fixed — not a test — ADR 0007 decision 6 and ADR 0016 amended, docs/WORKFLOW.md describes the round (f5b47deda, by the orchestrator); AGENTS.md carries the sentence with the maintainer's word of 2026-12-08 (chat: "ich erlaube die agents md zu ändern") | no — not a test (docs) |
| P6-3 | MAJOR | SPEC | base | tests/test_stage2.py:39217 | The parameter for expired model terms is `unread-terms`, but the test compares it with `unread terms`. That case consequently supplies a malformed string declaration instead of expiring the model’s terms, so the test passes without checking that a valid declaration with unadmitted terms stops before model calls. Mechanism: untested-terms-admission (criterion 28) | Codex | fixed — not a test — the criterion-28 case compares `unread-terms`, the parameter it is given | no — not a test (a test corrected) |

Reviewed commit: 78b0e596b1a406b486cfadc8e9ae1b666318d0cc

Phase 6 verdict: codex 01a25713-cf22-7673-a295-f9f16fc0672f, 2026-12-08
Reviewer session: codex 01a25713-cf22-7673-a295-f9f16fc0672f — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | MAJOR | SPEC | base | plans/changes/flash-spec-round/decisions.md | The record gives two different owners for a Flash `[AMBIGUITY]` row and never settles which one holds. S-6 (round 1) says such a row, when its answer changes the spec, "goes to the maintainer before Opus starts". Q-10 (round 2) decides the opposite: the orchestrator settles the Flash round's ambiguities itself as details with reasons, and only what Opus still finds ambiguous reaches the maintainer; S-16 repeats the detail route. S-6 is neither struck nor marked as narrowed, and plan.md step 1 does not say which rule the implementation follows, so whoever builds or runs the lane cannot tell whether an ambiguity row blocks Opus for the maintainer or is answered inline. Mechanism: contradictory-ambiguity-owner | deepseek-v4.1-flash | fixed — not a test — Q-10 holds: S-6 and S-16 are amended to name the orchestrator as owner of Flash ambiguities; only what Opus still finds ambiguous reaches the maintainer. (368e971d1, accepted by hand) | no — not a test (docs) | agree |
| L1-2 | MAJOR | SPEC | base | plans/changes/flash-spec-round/plan.md | Criterion 21's refutation reads "A Flash pass starts between them", and "them" has no antecedent anywhere in the ledger or the plan. On the only referent the record supplies — an Opus failure and its fallback — decisions.md S-2 already declares the state unreachable and says so in as many words ("That is always true, so this half can never go red"), because the fallback is chosen only after the Opus call has failed twice, long after that call's own Flash passes ran. A test written to this line has no red state, so the criterion stays unproven while the ledger reads as covered. Mechanism: dangling-fallback-refutation | deepseek-v4.1-flash | fixed — not a test — Criterion 21 refutation in the plan ledger is reworded to name its referent or the criterion is struck as unreachable, per S-2. (368e971d1, accepted by hand) | no — not a test (docs) | disagree — A test can detect a Flash pass inserted between the failed Opus attempt and the fallback. |
| L1-3 | MAJOR | SPEC | base | plans/changes/flash-spec-round/findings.md | The last review round's dispositions are recorded in a place and form that do not match the record's own rules, so nothing can read that the round was triaged. The round-4 preamble says S-28, S-30 and S-31 "stand as detail lines in the spec", while S-15 says a `[DETAIL]` answer "never" goes into the spec body and their answers exist only as bullets in decisions.md; the existing detail reader looks in the spec's open-decisions section. Their Status cells claim `in spec`, a value S-29 calls untriaged for the rows it governs. S-29 itself is MAJOR, is answered by a bullet that is not a `[DETAIL]` line at all, and its Status cell stays `open`, although S-28 states the rule that a MAJOR row needs `taken` or a reasoned `rejected` whatever its finding begins with. Mechanism: triage-record-not-readable | deepseek-v4.1-flash | fixed — not a test — The round-4 rows S-28 to S-31 get the settled Status form the record uses and the round-4 preamble matches S-15. (368e971d1, accepted by hand) | no — not a test (docs) | disagree — S-15 governs Flash-row details, not the Opus rows; the detail answers are present in the spec. |
| L1-4 | MINOR | SPEC | base | plans/changes/flash-spec-round/decisions.md | Two live details prescribe different output for the same state. S-9 says the call prints `next: triage <change>` after a Flash round with rows; S-14 says it prints `next: decide the Flash rows of <change> in findings.md, then spec-review <change>`, and adds that the triage verb stays loop-rows-only. S-9 is not struck and names a verb S-14 says cannot act on these rows, while criterion 16 checks only that "the next step" is present, so whichever string ships passes its test. Mechanism: conflicting-next-step | deepseek-v4.1-flash | rejected — duplicate of L1-7: its item 1 names the same S-9 against S-14 contradiction. |  | agree |
| L1-5 | MINOR | MAINT | base | plans/changes/flash-spec-round/findings.md | Every Phase 2a heading in the file is separated from the preceding paragraph by no blank line, which is the markdown lint rule the plan already records failing. The block boundary is the unit the record and the review counter go by (Q-1 gives the Flash block its own heading precisely so a counter can tell blocks apart), so it should not depend on a reader that tolerates a heading pressed against the line above. Mechanism: heading-without-blank-line | deepseek-v4.1-flash | fixed — not a test — A blank line before each Phase 2a heading in findings.md. (368e971d1, accepted by hand) | no — not a test (docs) | disagree — A missing blank line is a lint issue; no failure of the block reader is established. |
| L1-6 | MINOR | MAINT | base | plans/changes/flash-spec-round/decisions.md | The paragraph contradicts the file it introduces: it says the maintainer answered "six grouped questions" and that "The four neighbour items wait for one more answer", while the file holds twelve answered questions and Q-7 records the neighbour keep/drop decision in full. A reader uses that paragraph to judge which answers are still open before the draft is final. Mechanism: stale-summary-header | deepseek-v4.1-flash | fixed — not a test — The opening paragraph of decisions.md states twelve answered questions and no waiting neighbour items. (368e971d1, accepted by hand) | no — not a test (docs) | agree |
| L1-7 | MAJOR | SPEC | base | plans/changes/flash-spec-round/decisions.md S-6, S-9, S-11, S-19 (against Q-10, S-14, S-25, S-27); plans/changes/flash-spec-round/plan.md step 1 and criterion 27 | Four detail lines are contradicted by later answers in the same file and were never amended. (1) S-9 says a Flash round with rows ends with exit 0 and prints `next: triage <change>`, while S-14 says the line is not a runner verb and is `next: decide the Flash rows of <change> in findings.md, then spec-review <change>`; no criterion pins the line's text (criterion 16 and 26 only require that a next step is present), so both readings pass. (2) S-11 says the call that records a skip stops there with exit 0 and `next: spec-review <change>`, while S-25 says the call that records the second skip starts Opus in the same call; plan step 1 and criterion 27 follow S-25, leaving S-11's stop rule false for the second skip. (3) S-6 sends a Flash `[AMBIGUITY]` row whose answer changes the spec to the maintainer before Opus starts, while Q-10's own context says S-6 is narrowed and S-16 lets the orchestrator settle such rows as details. (4) S-19 says each pass has the 30-minute call limit, while S-27 has the limit bound each attempt and a timeout get one retry, which plan step 1 repeats (`the configured limit per attempt`), so one pass can run two attempts. A maintainer following the earlier line gets the opposite instruction from the later one. Mechanism: superseded-detail-left-standing | mimo-v2.6-flash | fixed — not a test — S-6, S-9, S-11 and S-19 are amended or struck to match Q-10, S-14, S-25 and S-27. (368e971d1, accepted by hand) | no — not a test (docs) | agree |
| L1-8 | MAJOR | SPEC | base | plans/changes/flash-spec-round/plan.md criterion ledger entries 2, 14, 15, 16, 26; plans/changes/flash-spec-round/decisions.md S-3, S-20; plans/changes/flash-spec-round/findings.md S-3, S-20 | The plan's criterion ledger does not match the criteria the decisions define. decisions.md S-3 states "Criterion 2 checks that the passes follow the declaration, not a fixed set of four" and findings.md S-3 locates that question at spec AC 2, but plan.md describes criterion 2 as "A second round starts", which is the once-per-change rule of AC 1/4. decisions.md S-20 states "criterion 16 is folded into criterion 15 (a taken row counts as repaired only after a redraft changed the body fingerprint)", yet plan.md keeps criterion 16 as its own test described as "The call reports another exit code or omits the next step" - matching neither the folded fingerprint criterion nor criterion 26, which is also about exit code and next step - and plan.md's criterion 15 description ("Opus starts or the refusal omits an outstanding row") is identical to criterion 14 and carries no fingerprint or redraft content, so the fold is invisible in the ledger. A phase-6 reader checking criteria against tests cannot tell which document defines the criterion set. Mechanism: criterion-ledger-out-of-sync; Choke point: plans/changes/flash-spec-round/plan.md criterion ledger | mimo-v2.6-flash | fixed — not a test — The plan criterion ledger entries 2, 14, 15, 16 and 26 are aligned with the criteria the decisions define. (368e971d1, accepted by hand) | no — not a test (docs) | disagree — The cited decision lines refer to earlier draft criterion numbers; the current ledger follows the current spec. |
| L1-9 | MINOR | SPEC | base | plans/changes/flash-spec-round/decisions.md S-18; plans/changes/flash-spec-round/plan.md step 1 and criterion ledger 28 | decisions.md S-18 requires that an unusable declaration "refuses the call with exit 2 before any model call and names the problem", listing six cases (missing or malformed entry, empty role list, role without text, more than one role-free entry, a model that is not an OpenCode Go model, a model the endpoint does not admit). plan.md step 1 only says the declaration is validated before an eligible Flash round and never mentions exit 2 or naming the problem, and criterion 28's refutation ("An invalid eligible declaration is accepted, or a later Opus call is blocked by that declaration") cannot go red on a refusal that exits 2 silently or with another code, so the promise that the refusal names the problem has no test. Mechanism: untested-required-diagnostic | mimo-v2.6-flash | fixed — not a test — Plan step 1 lists the six refusal cases of S-18. (368e971d1, accepted by hand) | no — not a test (docs) | agree |
| L1-10 | MINOR | MAINT | free | plans/changes/flash-spec-round/findings.md rows S-28, S-29, S-30, S-31; plans/changes/flash-spec-round/decisions.md "Spec review round 4" and S-29 | findings.md still marks rows S-28, S-30 and S-31 with Status `open`, although the decisions' round-4 section settles all of them as detail lines in the spec with no redraft following, while every earlier settled Opus row in the same table reads `in spec` and decisions.md S-29 asserts that this change's own Opus rows were moved to `in spec`. A maintainer checking whether the fourth review round is complete sees open rows and cannot tell from the file that they were settled elsewhere. Mechanism: settled-rows-left-open | mimo-v2.6-flash | rejected — duplicate of L1-3: same stale open Status of S-28 to S-31. |  | agree |
| L1-11 | MINOR | MAINT | base | plans/changes/flash-spec-round/decisions.md (intro paragraph) | The record's opening paragraph says the maintainer answered six grouped questions on 2026-12-06, that the four neighbour items wait for one more answer, and that each record links the items of the research run its answer closes. The file meanwhile holds twelve answered questions (Q-1 to Q-12, five of them dated 2026-12-08), Q-7's neighbour decision is recorded as answered, and Q-8 to Q-12 carry no `research_items` at all — a maintainer reading only the intro is told the record is smaller and less complete than it is. Mechanism: stale-decisions-intro | glm-5.3-flash | rejected — duplicate of L1-6: same stale opening paragraph. |  | agree |
| L1-12 | MINOR | MAINT | base | plans/changes/flash-spec-round/findings.md (round-4 table, rows S-28, S-29, S-30, S-31); plans/changes/flash-spec-round/decisions.md (section "Spec review round 4") | The round-4 section declares S-28, S-30 and S-31 settled as detail lines that stand in the spec and S-29 answered with a reading that binds the implementation, yet all four rows' Status cells still read `open`; S-29's answer exists in no machine-readable settlement form (it is neither a `[DETAIL]` line nor a Status value), so the change's own record leaves its one MAJOR row looking untriaged to any later reader or check that trusts the Status cells, unlike rounds 1 to 3 whose rows carry `in spec`. Mechanism: settled-rows-marked-open | glm-5.3-flash | rejected — duplicate of L1-3: same unsettled round-4 rows. |  | agree |
| L2-1 | BLOCKER | MAINT | base | model-endpoints.yaml:677-681 | The change never ships the declaration its own runner now requires. `model-endpoints.yaml` has no `spec_review.first_round` entry, and `first_round_declaration` raises `Refused` for a missing one, so the moment this merges every `spec-review` call for a change without a qualifying `## Phase 2a` block exits 2 before any model call — phase 2a is dead for all in-flight and future lanes, not just for the round that is missing. Nothing catches this: `test_flash_spec_round_criterion_6` reads the repository file and falls back to a fixture built inside the test (`... or shipped_first_round()`), so it asserts about its own dictionary and stays green precisely because the configuration is absent; criterion 6 ("When the configuration ships, its model is ... and its role passes cover ambiguity, testability, contradiction and gaps, plus one pass without a role") and criterion 29 (each *shipped* role text widens its pass) have no shipped text to satisfy, and criterion 29 is declared "not a test", so phase 6 has nothing to read either. The Definition of Done says the same pull request carries the model configuration; plan Step 3 defers it to "the orchestrator after the accepted implement attempt", which leaves a merged state that refuses every lane. Mechanism: unshipped-required-declaration; Choke point: model-endpoints.yaml | qwen3.8-flash | fixed — tests/test_stage2.py::test_flash_spec_round_criterion_6 now runs the shipped declaration (afe7b497a, held input written by the orchestrator) | no — the test fell back to a fixture before; green before and after | agree |
| L2-2 | MAJOR | SPEC | base | scripts/stage2.py:5357-5363 | The Flash gate invents a third status grammar and the strictest one in the repository. Every other reader of a row's Status cell lowercases it first (`row[7].lower().startswith("taken")`) or matches `STATUS_CELL` with `re.I`, and `findings_reader.py` is documented as "the one grammar" that the gates import. `require_flash_settled` compares the cell raw and demands the literal prefix `taken — ` / `rejected — ` with an em dash and one space on each side. So `Taken — a real hole`, `TAKEN — ...`, `taken – ...` (en dash), `taken—x` or `rejected - see criterion 3` read as untriaged: `spec-review` then exits 2 forever on a row that every other tool in the repository counts as decided, and the refusal message says only "untriaged rows: F1-1" without naming the spelling as the cause. Flash rows are triaged by hand (decisions.md S-14 removes the `triage` verb), so there is no runner-side writer guaranteeing the exact form. Mechanism: duplicate-case-sensitive-status-grammar; Choke point: scripts/findings_reader.py::parse_status | qwen3.8-flash | fixed — tests/test_stage2.py::test_flash_gate_reads_status_with_the_shared_grammar | yes — red on afe7b497a with the repair tests, green on 78b0e596b (orchestrator, 2026-12-08) | agree |
| L2-3 | MAJOR | SPEC | base | scripts/stage2.py:5441-5521 | When the live catalog refresh fails, the five clean leak-check receipts are computed and thrown away. `run_flash_round` stores each prompt's admission in `admitted`, then the unavailable branch replaces every outcome with `{"calls": [], ...}`, and `write_flash_block` emits a Flash block with no `Stage-2 call, ...` line at all: findings.md records a round that claims its prompts were leak-checked (criterion 24 and decisions.md S-24) while the durable audit file holds no evidence that any check ran, no file/commit/rule counts and no date. Everywhere else the runner pairs an admission with its audit line, and the same function does record them on the normal path, so the gap appears exactly in the outage case that the record is meant to explain. Mechanism: dropped-admission-receipt; Choke point: scripts/stage2.py::run_flash_round | qwen3.8-flash | fixed — tests/test_stage2.py::test_flash_block_keeps_leak_receipts_when_the_catalog_fails | yes — red on afe7b497a with the repair tests, green on 78b0e596b (orchestrator, 2026-12-08) | agree |
| L2-4 | MAJOR | SPEC | base | scripts/stage2.py:5268-5270 | An expired terms reading stops every fresh phase-2a lane instead of skipping the round. The declared model is admitted through a dated terms record that expires the day after `valid_until`, and `first_round_declaration` turns that lapse into `Refused` — exit 2, no round, no skip, before any call. The escape valve the change builds for unavailability (criterion 19 and 27: two consecutive skips let Opus start; Q-2's intention "a missing model never stops a lane"; design.md "two consecutive unavailable rounds permit Opus to proceed") only counts *failed calls*, and an admission refusal never reaches a call, so it cannot fire. On the first day after the monthly DeepSeek agreement ends without a re-read, each change entering phase 2a blocks outright and the block names a configuration problem rather than the renewal. Round 3's row S-22 noticed the expiry and chose to check the declaration only on a round-starting call, which does not help: those are exactly the blocked calls. Mechanism: admission-refusal-bypasses-skip-escape; Choke point: scripts/stage2.py::first_round_gate | qwen3.8-flash | rejected — Criterion 28 of the reviewed spec (after its last round) states that a model not admitted on its terms makes spec-review exit 2 before any call; changing that needs a spec change. The terms date 2026-12-31 is tracked as a terms reading, not by the runner. |  | disagree — Criterion 28 explicitly requires exit 2 when model terms do not admit the declaration. |
| L2-5 | MAJOR | SPEC | base | scripts/stage2.py:5281-5292 | The prompt handed to every Flash pass documents the wrong triage contract for the rows that pass produces. It tells the reader that a detail answer stands in the spec's Open decisions section, while the runner reads Flash detail answers from decisions.md only (decisions.md S-15, "never into the spec body"), and it introduces itself as a different reviewer on a different route than the one that is actually called. The consequence is not cosmetic: an orchestrator who follows the prompt writes `[DETAIL] F1-1: ...` into spec.md, which (a) settles nothing, because `flash_detail_rows` never looks there, so the call still exits 2 with no hint about the wrong file, and (b) changes the spec body fingerprint, which is the sole repair test for `taken` rows (criterion 15), so every taken row of the round simultaneously reads as repaired on an unrepaired spec — the exact pre-mortem the plan card names ("the runner admits Opus before a taken finding is repaired"). Mechanism: inherited-prompt-states-wrong-detail-home; Choke point: scripts/stage2.py::flash_prompt | qwen3.8-flash | fixed — tests/test_stage2.py::test_flash_prompt_names_the_flash_triage_contract | yes — red on afe7b497a with the repair tests, green on 78b0e596b (orchestrator, 2026-12-08) | agree |
| L2-6 | MINOR | MAINT | base | scripts/stage2.py:5403-5410 | A runner-side fault is written into findings.md as a model outage. `Refused` is the runner's exit-2 class ("the runner refuses before any call"), but inside a pass thread any exception, including `Refused` from `run_reviewer` or `dispatch_go`, becomes that pass's failure reason. If the cause is global (the Go address record unusable, the refreshed definitions missing), all five passes fail identically, the round is recorded as `skipped` with an outage-sounding reason, and after two such calls criterion 27 lets Opus start with the round permanently waived and no signal that the model was ever reachable. The catalog branch just above (5445-5451) shows the intended split: a discovery `Refused` is treated as unavailability deliberately, while refusals raised during the pass are swept up by accident. Mechanism: swallowed-refusal-recorded-as-outage | qwen3.8-flash | fixed — tests/test_stage2.py::test_runner_refusal_in_a_flash_pass_ends_the_call | yes — red on afe7b497a with the repair tests, green on 78b0e596b (orchestrator, 2026-12-08) | agree |
| L2-7 | MINOR | MAINT | base | scripts/stage2.py:5441-5471 | The round has no aggregate bound and no deadline, unlike its sibling in the review loop. Each of the five passes may make three attempts at the full `spec_review` limit (30 minutes today), so one round can hold the call for about 90 minutes before Opus has even been admitted, and `thread.join()` waits without a timeout — the review loop instead runs its members against one round deadline (`REVIEWER_MINUTES`, `remaining(deadline)` in `run_reviewer`) so a late member gets only what is left. Every retry and format reminder also repeats a whole-repository leak scan (the findings file shows scans over ~1480 files and ~7000 commits), so one round is 5 to 20 full scans plus up to 15 model calls, and S-19 bounds only one attempt of one pass. Nothing in the spec or the plan names a whole-round limit, so a slow endpoint silently triples the `spec-review` call the night runner schedules per change. Mechanism: unbounded-round-wall-clock | qwen3.8-flash | fixed — tests/test_stage2.py::test_flash_round_has_one_deadline | yes — red on afe7b497a with the repair tests, green on 78b0e596b (orchestrator, 2026-12-08) | disagree — The spec gives each attempt its own call limit and does not require a shorter aggregate deadline. |
| L2-8 | MINOR | MAINT | base | scripts/stage2.py:5507-5509 | The role name displaces the reviewer in a column whose contract is the reviewer's identity. `write_flash_block` puts `ambiguity`, `testability`, `contradiction`, `gap` or `role-free` into the Reviewer cell, so the model that produced a row survives only in the block heading and the record's JSON line; a Flash row lifted out of its block — into a phase-6 reading, the findings-per-model report, or a hand-written reference in `decisions.md` — is attributed to a role name that is not a model, which no other block in this file does. Criterion 12 asks for the role name "alongside" the row and S-21 wants a rename to be observable, but both are already satisfied by the `passes` list in the record and the block heading, so the overload buys nothing the record does not already carry. Mechanism: reviewer-column-overload | qwen3.8-flash | fixed — tests/test_stage2.py::test_flash_row_reviewer_cell_names_the_model | yes — red on afe7b497a with the repair tests, green on 78b0e596b (orchestrator, 2026-12-08) | agree |
| L3-1 | MAJOR | MAINT | review-loop | plans/changes/flash-spec-round/findings.md | All 31 findings in findings.md use free-text Status values (e.g., "in spec", "answered in decisions.md (spec review round four) and in the plan; the spec body stays as reviewed") rather than a standardized vocabulary. The S-29 ruling in decisions.md defines a controlled vocabulary for Flash rows (`open`, `taken`, `rejected`, etc.), but the file contains no Flash rows (which would be labeled F-1, F-2, etc. per S-8), only Opus review rows with undefined Status conventions. A maintainer would trip over this when trying to programmatically determine triage state or verify whether rows have been properly triaged. Mechanism: status-value-inconsistency | qwen3.7-plus | rejected — The Opus spec-review rows use the Status forms every change folder uses for them (open, in spec, an answer); the vocabulary of S-29 is for Flash rows, which this folder does not have because its own spec was reviewed before the round existed. Standardising spec-row Status values is outside this change. |  | disagree — The controlled status vocabulary applies to Flash rows; the finding establishes no broken reader for the Opus rows. |

Rounds run: 3

Record digest: sha256:352b1efa85586ffb275f2bbd378e6fea2b702de192f10477b039cfa6f736637f

Record identity: sha256:e0bae3717c5c9f997e9b84fbde97ecf4c85fa5ce857fe3f23ab2f5590fd34aa4

Cut rounds: 1, 2, 3

Loop state: {"availability": {"checked_at": "2026-12-08T12:49:14+00:00", "failed": {"mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "deepseek-v4-pro": "not admitted; data terms have not been read", "glm-5.2": "absent from the fresh provider catalog", "glm-5.3": "not admitted; data terms have not been read", "grok-4.7": "not admitted; data terms have not been read", "hy3": "not admitted; data terms have not been read", "hy4": "not admitted; data terms have not been read", "hy4-preview": "not admitted; data terms have not been read", "kimi-k2.7-code": "not admitted; data terms have not been read", "kimi-k3": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen3.8-max": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": ["the data terms of mimo-v2.6-pro expire on 2026-12-14 (6 days left)", "the data terms of glm-5.2 expire on 2026-12-14 (6 days left)", "the data terms of mimo-v2.5 expire on 2026-12-14 (6 days left)", "the data terms of mimo-v2.5-pro expire on 2026-12-14 (6 days left)", "the data terms of mimo-v2.6-flash expire on 2026-12-14 (6 days left)", "the data terms of qwen3.7-plus expire on 2026-12-14 (6 days left)", "the data terms of gpt-5.6-luna expire on 2026-12-14 (6 days left)", "the data terms of gemini-4-argon expire on 2026-12-14 (6 days left)", "the data terms of kimi-k3.1-pro expire on 2026-12-14 (6 days left)", "the data terms of minimax-m3.1-flash expire on 2026-12-14 (6 days left)", "the data terms of step-5-preview expire on 2026-12-14 (6 days left)", "the data terms of beam-free expire on 2026-12-14 (6 days left)"]}, "consumed": ["flash", "rung:qwen3.8-flash", "rung:qwen3.7-plus"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-08T12:40:59+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796733658019, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-12-06", "id": "hy4-flash-free", "reason": "Answered 400 \"isn't included in OpenCode Go\" when the runner probed it on 2026-12-05 (prepare-loop, model-catalog-catch-up research.md); maintainer answer Q-3 of model-catalog-catch-up (2026-12-06): both free rules exclude it."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: deepseek-v4-pro, glm-5.3, grok-4.7, hy3, hy4, hy4-preview, kimi-k2.7-code, kimi-k3, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen3.8-max, qwen4-max.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (6 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (6 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (6 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (6 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 35155 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (6 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (6 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (6 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (6 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 35223 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> Notice: the data terms of mimo-v2.6-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of glm-5.2 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5 expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.5-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of mimo-v2.6-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of qwen3.7-plus expire on 2026-12-14 (6 days left).
> Notice: the data terms of gpt-5.6-luna expire on 2026-12-14 (6 days left).
> Notice: the data terms of gemini-4-argon expire on 2026-12-14 (6 days left).
> Notice: the data terms of kimi-k3.1-pro expire on 2026-12-14 (6 days left).
> Notice: the data terms of minimax-m3.1-flash expire on 2026-12-14 (6 days left).
> Notice: the data terms of step-5-preview expire on 2026-12-14 (6 days left).
> Notice: the data terms of beam-free expire on 2026-12-14 (6 days left).
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> The diff was cut: the change diff was cut at 4000 of 35628 lines. A clean answer over a cut diff does not end the loop; the rest of the change needs a round of its own.
> From qwen3.7-plus:
> The answer was not only six-cell rows; what is not one is kept below as it came.
> 
> Looking at this diff, I can identify one issue from the visible portion:

<!-- End of released loop record -->

Stage-2 call, 2026-12-08: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7048 commits, 12 rules.

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7051 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +3 -5
> - `tests/test_stage2.py` +24 -4
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [finding-duplicates] $ python3 scripts/check_finding_duplicates.py
> plans/changes/flash-spec-round/findings.md:L1-10: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-3: same stale open Status of S-28 to S-31.'
> plans/changes/flash-spec-round/findings.md:L1-11: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-6: same stale opening paragraph.'
> plans/changes/flash-spec-round/findings.md:L1-12: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-3: same unsettled round-4 rows.'
> plans/changes/flash-spec-round/findings.md:L1-4: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-7: its item 1 names the same S-9 against S-14 contradiction.'
> ── [finding-duplicates] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 86129 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-1-20261208T192320854015Z-04979d00.md
> ````

Stage-2 call, 2026-12-08: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1483 files, 7052 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [finding-duplicates] $ python3 scripts/check_finding_duplicates.py
> plans/changes/flash-spec-round/findings.md:L1-10: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-3: same stale open Status of S-28 to S-31.'
> plans/changes/flash-spec-round/findings.md:L1-11: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-6: same stale opening paragraph.'
> plans/changes/flash-spec-round/findings.md:L1-12: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-3: same unsettled round-4 rows.'
> plans/changes/flash-spec-round/findings.md:L1-4: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-7: its item 1 names the same S-9 against S-14 contradiction.'
> ── [finding-duplicates] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 86179 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-2-20261208T192320854015Z-04979d00.md
> ````

Stage-2 call, 2026-12-08: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1483 files, 7053 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ````text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [finding-duplicates] $ python3 scripts/check_finding_duplicates.py
> plans/changes/flash-spec-round/findings.md:L1-10: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-3: same stale open Status of S-28 to S-31.'
> plans/changes/flash-spec-round/findings.md:L1-11: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-6: same stale opening paragraph.'
> plans/changes/flash-spec-round/findings.md:L1-12: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-3: same unsettled round-4 rows.'
> plans/changes/flash-spec-round/findings.md:L1-4: a new or changed duplicate row must read `rejected — duplicate of <ID>[: <reason>]` with ids joined by ` and `; found 'rejected — Duplicate of L1-7: its item 1 names the same S-9 against S-14 contradiction.'
> ── [finding-duplicates] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 86231 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:99 error MD040/fenced-code-language Fenced code blocks should have a language specified [Context: "```"]
> tools/claude-code/README.md:19:81 error MD013/line-length Line length [Expected: 80; Actual: 90]
> tools/claude-code/README.md:20:81 error MD013/line-length Line length [Expected: 80; Actual: 94]
> tools/claude-code/README.md:21:81 error MD013/line-length Line length [Expected: 80; Actual: 87]
> tools/claude-code/README.md:25:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:25:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:25:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:26:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 208]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 513]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 164]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:72:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:178:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:178:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:178:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:179:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:180:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:181:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-3-20261208T192320854015Z-04979d00.md
> ````


Hand acceptance, 2026-12-08 (orchestrator): the phase-6 repair's three attempts were rejected by the runner on one gate only, `finding-duplicates` — four loop rows mirrored into this file read `rejected — Duplicate of …` with a capital D, the orchestrator's own wording. The wording is corrected and the work of the attempts (scripts/stage2.py, tests/test_stage2.py) is accepted by hand: 60 flash tests green, the new test measured red on f5b47deda. A full `make verify` follows before the re-check.

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7063 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | fix-r3 | scripts/stage2.py:5400, scripts/stage2.py:5485 | A pass can need three attempts: an initial call times out, its retry returns an unreadable answer near the end of its full call limit, and the pass then needs a format-reminder call. The round deadline is only twice the call limit, so the reminder can be refused or its result discarded instead of receiving its own full limit. Mechanism: shared-round-deadline; Choke point: run_flash_round (criteria 5, 18) | Codex | fixed — tests/test_stage2.py::test_flash_pass_keeps_the_full_limit_for_all_three_attempts | — |
| P6-2 | BLOCKER | SPEC | base | plans/changes/flash-spec-round/spec.md:148, plans/changes/flash-spec-round/spec.md:207, model-endpoints.yaml:690 | [DIVERGENT] Criterion 29 requires **each** default role text to explicitly ask for findings beyond the base prompt’s three questions. Detail S-30 says the ambiguity, testability and gap roles may only focus on those same questions, and the shipped texts do so. The two places give opposite results when judging those roles. Mechanism: conflicting-role-scope (criterion 29) | Codex | fixed — not a test — the ambiguity, testability and gap texts in model-endpoints.yaml now say explicitly that they go beyond the base questions and keep their aspect, so criterion 29 and detail S-30 give the same result (b76c52e07, held file, by the orchestrator) | no — not a test (declaration text) |

Reviewed commit: b3dddda6142d1ecf54fc4354bd565e3a6ba9c875

Phase 6 verdict: codex 01a25769-06ba-7b51-8f75-7376e5c7db5a, 2026-12-08
Reviewer session: codex 01a25769-06ba-7b51-8f75-7376e5c7db5a — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-08: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7069 commits, 12 rules.

Runner restoration, 2026-12-08: repair · attempt 1 · route codex — lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged

Stage-2 call, 2026-12-08: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7107 commits, 12 rules.

## Phase 6 — Codex, 2026-12-08

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/stage2.py:run_flash_round, scripts/stage2.py:run_flash_pass, scripts/stage2.py:run_reviewer | If the live catalog refresh succeeds but no longer contains the configured model, Pi’s overlay check raises `Refused`. The round exits 2 without recording the failed passes or a skipped round, so repeated calls can never reach the two-skip path to Opus. The configured model can therefore disappear from the catalog and hold the lane indefinitely. Mechanism: unavailable-model-refusal; Choke point: run_flash_round (criteria 18, 19, 26, 27) | Codex | fixed — tests/test_stage2.py::test_flash_missing_catalog_model_records_two_skips, tests/test_stage2.py::test_flash_model_gone_from_the_refreshed_overlay_is_a_skip_on_the_real_call_path | — |

Reviewed commit: 98f70a258ef4d8318333b3bdb6c59bd17830f195

Phase 6 verdict: codex 01a257d9-af3a-7050-a6e4-3e52ff437778, 2026-12-08
Reviewer session: codex 01a257d9-af3a-7050-a6e4-3e52ff437778 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7114 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/stage2.py` +6 -0
> - `tests/test_stage2.py` +18 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - `make verify` did not finish: sh was stopped by the runner's step limit after 45 minutes
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-1-20261208T232532323867Z-ddbdb747.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1483 files, 7142 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: `scripts/stage2.py` is shared execution infrastructure
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-2-20261208T232532323867Z-ddbdb747.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1483 files, 7153 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 3 · route stage-1 — lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7163 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | tests/test_stage2.py::test_flash_spec_round_criterion_6 | If the shipped `spec_review.first_round` declaration is removed, this test substitutes its own fixture and still passes. The runner then refuses an eligible spec review because the declaration is missing, so the test cannot catch the loss of the required default configuration. Mechanism: fixture-masks-missing-declaration; Choke point: test_flash_spec_round_criterion_6 (criterion 6) | Codex | fixed — tests/test_stage2.py::test_flash_default_declaration_cannot_be_masked_by_fixture | yes — the criterion-6 test now fails when the shipped declaration is missing (repair attempt 1, accepted by hand: its full make verify was green and only the fixed line was missing) |

Reviewed commit: e2f1740dcb552e57b7d7e2913a9b849dc9581f92

Phase 6 verdict: codex 01a258e8-0245-7ef1-9c01-02b3a90bccb9, 2026-12-09
Reviewer session: codex 01a258e8-0245-7ef1-9c01-02b3a90bccb9 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7165 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_stage2.py` +2 -3
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it
> - F-1: no fixed line
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-1-20261209T090213286478Z-56705241.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1483 files, 7169 commits, 12 rules.

> Attempt 2 (codex-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `tests/test_stage2.py` +9 -0
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it
> - F-1: tests/test_stage2.py::test_flash_default_declaration_cannot_be_masked_by_fixture: pytest ended 0 on the baseline's code; red first needs exit 1 with an assertion failure or pytest's own failed outcome; the recorded outcome: the named test passed; no selected call failed
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-2-20261209T090213286478Z-56705241.md
> ```

Stage-2 call, 2026-12-09: repair · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Codex post-run checks failed · leak check clean over 1483 files, 7174 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: full `make verify` ran (result: green) because the targeted coverage was not safe: the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it
> - no work done: the attempt left no model work after runner bookkeeping, derived preparation and formatting; repair the taken rows of the loop record
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/flash-spec-round/attempt-3-20261209T090213286478Z-56705241.md
> ```

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1483 files, 7195 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.

Reviewed commit: 5e9c93d97ae0c1dc68d25ff3159da820885f12fb

Phase 6 verdict: codex 01a25aa8-c68c-7ae1-9993-1c31c7793321, 2026-12-09
Reviewer session: codex 01a25aa8-c68c-7ae1-9993-1c31c7793321 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1501 files, 7211 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F-1 | MAJOR | SPEC | base | scripts/stage2.py:2272, scripts/stage2.py:5484 | The first Flash passes can start after their model’s terms expire: all prompts are admitted before the Pi version check and live catalog refresh, but admission is not checked again when the threads dispatch. If those steps cross UTC midnight on the terms’ expiry date, the passes use the previous day’s admission. Each dispatch must check that admission remains valid. Mechanism: stale-pass-admission; Choke point: run_flash_round | Codex | fixed — tests/test_stage2.py::test_flash_dispatch_rechecks_expired_admission | — |

Reviewed commit: deb54b2240c0157cee16fca79f381a406ca757ba

Phase 6 verdict: codex 01a25ae0-9677-78f1-b1b3-949e24db7242, 2026-12-09
Reviewer session: codex 01a25ae0-9677-78f1-b1b3-949e24db7242 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-09: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1501 files, 7218 commits, 12 rules.

Runner restoration, 2026-12-09: repair · attempt 1 · route codex — lifecycle fields: plans/changes/flash-spec-round/design.md, plans/changes/flash-spec-round/plan.md, plans/changes/flash-spec-round/spec.md — unchanged

Stage-2 call, 2026-12-09: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1501 files, 7246 commits, 12 rules.

## Phase 6 — Codex, 2026-12-09

Codex reported no finding.

The answer was not only six-cell rows; what is not one is kept below as it came.

> No finding.

Reviewed commit: ec262c6b571136adebc5fb7a05b2d446527da1d9

Phase 6 verdict: codex 01a25b92-4dff-7d62-ab1f-19b534ef456a, 2026-12-09
Reviewer session: codex 01a25b92-4dff-7d62-ab1f-19b534ef456a — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
