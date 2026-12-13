---
title: "Findings — supersedes-guard"
category: findings
status: draft
implementation_status: none
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-ets4
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — supersedes-guard

Stage-2 call, 2026-12-13: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1656 files, 7967 commits, 12 rules.

Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7968 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7969 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7968 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7969 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7968 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7968 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7968 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7969 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-13

Flash round record: {"fingerprint": "sha256:9c0a86bf58bfeaaffacb7784ea96c0b0498c0db10ff0e8619b00db76a6d184d7", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": false, "pass": 2, "reason": "the answer is neither six-cell findings nor exactly `No finding.`", "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F3-1", "F3-2", "F4-1", "F4-2", "F4-3"]}

- pass 1 (ambiguity): 4 rows
- pass 2 (testability): failed — the answer is neither six-cell findings nor exactly `No finding.`
- pass 3 (contradiction): 2 rows
- pass 4 (gap): 3 rows
- pass 5 (role-free): 0 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | MAJOR | SPEC | base | `spec.md`, Definition of Done (bullets 1–3) against Acceptance criteria 1–3; `decisions/gates.yaml:93-98` (`pytest`) and `:133-136` (`plans-registry`, `python3 scripts/plans_registry.py --check`) | No criterion and no DoD bullet requires a test, and the only gate the DoD names cannot see this rule: no artefact in the tree carries a non-null `supersedes`, so `plans_registry.py --check` never enters the branch being hardened, and the `pytest` gate only says the suite passes. An implementer can ship the guard with no test at all and every DoD bullet is satisfied while AC1, AC2 and AC3 stay unasserted. Differing input: the tree as committed, plus a diff that changes only `scripts/plans_registry.py` — `make verify` green, criteria unproven. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-2 | [AMBIGUITY] | SPEC | base | `spec.md`, Acceptance criterion 3 ("resolves it against the repository root"); `scripts/plans_registry.py:513-515` (`(REPO / supersedes).exists()`) | "Resolves it against the repository root" does not say whether the value is interpreted strictly as a repository-relative path or simply joined the way the code joins it today, and `pathlib` joins absolutely: `REPO / "/etc/hosts"` is `/etc/hosts`, and `REPO / "../../etc/hosts"` leaves the repository. Reading A (plain join, today's behaviour): `supersedes: /etc/hosts` and `supersedes: ../../../etc/hosts` resolve outside the root, exist, and receive no BLOCK — a pointer accepted that names nothing in the repository. Reading B (strictly repository-relative): such a value is not a root-relative target, so it is a BLOCK. A third value splits them differently: a nonempty string with an embedded NUL (`supersedes: "a\u0000b"`) is a string per AC1 and AC3, so reading A raises `ValueError` from the join and the run ends with a traceback — exactly the failure class this change exists to remove — while reading B reports it. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-3 | [AMBIGUITY] | SPEC | base | `spec.md`, Acceptance criterion 1 ("reports the existing missing-target BLOCK"); `scripts/plans_registry.py:515` (`supersedes points to '{supersedes}', which does not exist`) | For a value that is not a path at all, "the existing missing-target BLOCK" admits two verdicts. Reading A: the existing message is reused verbatim with the raw value interpolated, so `supersedes: [x]` is reported as "points to '[x]', which does not exist" — a statement about a path that is false about the data. Reading B: the same BLOCK is raised with wording that names the type error ("supersedes is not one path string"), since the existing sentence asserts an existence failure that did not happen. Differing input: any artefact with `supersedes: [x]` — both readings satisfy AC1's refutation clause, they produce different verdict text, and a test written against one fails against the other, so the choice is settled by whoever writes the test rather than by the spec. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-4 | [AMBIGUITY] | SPEC | base | `spec.md`, Non-goals ("Changing `superseded_by` … is outside this change"), Protected areas ("None beyond the non-goals"), Definition of Done (bullet 3, "non-goals unbuilt, shown by the pull request's file list"); `scripts/plans_registry.py:225-227` (`_listed_successor`), `:497-499`, `:513-515`; `decisions.md`, SKIP · interview ("`supersedes` follows the same rule in the same check") | The two pointers share the condition "one nonempty string", and the repository has already recorded a finding against duplicating it (`plans/changes/drift-superseded/findings.md`, row L5-1: `_settled_folder` re-implements the pointer condition instead of sharing it). Reading A: `superseded_by`'s code is untouchable, so the type test is written a second time inside the `supersedes` branch and any later edit to "one nonempty path string" must change both copies. Reading B: a behaviour-preserving extraction used by both pointers is not "changing `superseded_by`", so sharing is allowed and is the better implementation. Differing input: a diff that edits `_listed_successor` to call a new shared helper while leaving every `superseded_by` verdict identical — under reading A it is "a change to `superseded_by`" that the DoD's file-list bullet says must not appear, under reading B it is the preferred fix; the two readings produce different resolutions of the same pull request. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F3-1 | [AMBIGUITY] | SPEC | base | spec.md, AC3 ("resolves it against the repository root") and AC1; decisions.md, SKIP · interview ("a path string is resolved against the repository root as today"); scripts/plans_registry.py `check()` line 514 (`(REPO / supersedes).exists()`) | AC3 fixes only that a nonempty string is joined to the root as today and BLOCKed when it does not exist, so a value that leaves the root has two outcomes. Reading A (literally "as today"): `supersedes: ../README.md` or an absolute `/etc/passwd` joins to a path outside the repository, `exists()` is true, and the artefact passes with no finding — a `supersedes` pointer escapes the root while being counted as root-relative. Reading B ("against the repository root" as a constraint): such a value resolves to nothing inside the root, so the missing-target BLOCK is owed. The input differs observably (`../README.md`, existing, and `/etc/passwd`, existing) and neither AC1's refutation list (list, mapping, number, boolean, empty string) nor AC3's (existing root-relative target rejected, missing target accepted) covers it, so an implementer and a test author each pick a reading without noticing, and one of them gets a green run for a value that points outside the repository. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-2 | MINOR | SPEC | base | spec.md, AC1 ("reports the existing missing-target BLOCK"); Definition of Done ("`make verify` green"); scripts/plans_registry.py line 515 (`supersedes points to '{supersedes}', which does not exist`) | The spec never says what the BLOCK says for a value that is not a path, yet that text is the only user-visible evidence of the new guard and the only thing a test can assert. Reusing line 515 verbatim renders a list as `points to '['x']', which does not exist` — a message that claims a non-path is a missing file — while a new sentence naming the type ("is not one path string") also satisfies "reports the existing missing-target BLOCK" if read as the verdict class rather than the line. The two readings produce different assertions for every AC1 input, and nothing in the criterion, the DoD or decisions.md settles which one the test pins. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F4-1 | [AMBIGUITY] MINOR | SPEC | base | spec.md AC 3 ("resolves it against the repository root") and its *Refuted by*; `scripts/plans_registry.py:514` | The criterion leaves out-of-tree pointer values undecided, because joining to the root only pins relative values. Reading A: the existing join is kept, so `supersedes: /etc/hosts` discards the root in pathlib and `supersedes: ../../outside.md` escapes it, and either passes silently whenever the named file exists. Reading B: "against the repository root" means the pointer must stay inside the repository, so the same frontmatter names no valid target and gets the BLOCK. Both readings satisfy the *Refuted by* line, which names only an "existing root-relative target" and a "missing target", and no decision in `decisions.md` settles it. The two readings also need different tests, so an implementer must invent one, and a test for a path that escapes the root has no stated expected verdict. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-2 | MAJOR | SPEC | base | spec.md, Definition of Done ("`make verify` green") against AC 1 and its *Refuted by*; `tests/test_plans_registry_branches.py:357` (`record` helper) | No test is required anywhere in the spec, and the suite is green on the tree that carries the defect — the crash was found by reading `check()`, not by a run (`research.md`, 2026-12-13), so no existing test exercises a non-string pointer. Every acceptance criterion is therefore unpinned: the change can be marked done, and `make verify` stays green, with the guard absent or written for only part of the five types AC 1's refutation lists (list, mapping, number, boolean, empty string, with the empty string the falsy case that a truthiness test misses — the pre-mortem in `plan.md` names exactly that risk). Neither the criteria nor the DoD say which of those types must be exercised, whether an absent, null and `""` case are each required, or that the "completes its check" clause needs a second artefact with an unrelated finding to be observable. The neighbouring change `plans/changes/drift-superseded/spec.md` listed a test per criterion in its DoD; this spec leaves that choice to phase 4. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-3 | [AMBIGUITY] MINOR | SPEC | base | spec.md AC 1 ("reports the existing missing-target BLOCK"); `decisions.md` SKIP · interview; `plans/_README.md:109`; `scripts/plans_registry.py:515` | "The existing missing-target BLOCK" can mean two different verdict lines for an invalid type. Reading A: reuse the block text as it stands, `supersedes points to '<value>', which does not exist`, so a list prints as `['x']`, a mapping as `{'a': 1}` and a boolean as `True` inside a sentence that speaks of a pointer. Reading B: a type error is not "a supersession pointer into nothing" (`plans/_README.md` names that as the BLOCK), so the artefact gets a distinct BLOCK that says the value is not one path string, and the existing text stays reserved for a string target that is missing. Both readings report a BLOCK for the artefact and complete the check, as the *Refuted by* line demands, but the registry's tests assert message text, so an implementer must pick one and a test writer must invent the expected wording. (pass: gap) | deepseek-v4.1-flash | taken | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1659 files, 7971 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:4ed2011cac395d9bc66a10d95855bd5af506e60d0459babd6ae13a1b14fac009

Spec review commit: 1e710b8e9c5661d12faf28228dcabfd612e3fe32

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| SR-1 | [AMBIGUITY] | SPEC | base | spec.md, criteria 1 and 3; `scripts/plans_registry.py:514` | A nonempty string without a NUL is a path string by criterion 1's definition, but resolving it can still raise. On the project's Python 3.12, `Path.exists()` swallows only not-found-type errors and `ValueError`. A path component over the file system's name limit (about 255 bytes, e.g. a sentence written into the field) raises `OSError`, and a target below an unreadable directory raises `PermissionError`. Reading A: criterion 3's "resolves it exactly as today" keeps that behaviour, so the run still ends in a traceback with every other finding lost, and the change is still conformant. Reading B: the goal sentence "without crashing" and criterion 3's "reports the existing missing-target BLOCK if the target does not exist" require a BLOCK and a completed check, so the builder must also catch `OSError`. The two readings produce different code and opposite verdicts on the same input. Neither the criteria's refutations nor the Definition of Done names this case. | Opus | in spec | — |
| SR-2 | MINOR | SPEC | base | spec.md, criterion 1 (NUL kind) and Definition of Done, second bullet | The NUL case does not go red on the fault this change repairs. On Python 3.12 `Path.exists()` returns False for a string with an embedded NUL, so today's unguarded line 514 already reports the existing BLOCK with the raw value. With the new type guard missing or removed, a NUL test stays green, unlike the other five kinds, which crash or pass silently. Only a different fault refutes it, such as code that skips a NUL string or gives it another message. The Definition of Done demands a test for each of the six kinds that is "red on the planted fault it names", but does not say which fault that is for NUL. The Problem section also does not say that this kind already behaves as required. The builder has to invent the fault or record a red run that cannot happen. | Opus | in spec | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1659 files, 7972 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:41276af4d11133372c7d5f482ba5522c56bfcf839eac973636cda4f0ad14ea4c

Spec review commit: f7bbb9b727fc7237abfb63ca46c781b60510e0f9

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| SR-3 | MINOR | SPEC | base | spec.md, criterion 1 ("completes its check"), criterion 3 ("the check then completes") and Definition of Done, second bullet; `scripts/plans_registry.py:513-559` | The "completes its check" clause has no refuting case for the artefact that carries the bad pointer. Criterion 1's refutation names only a lost finding "of another artefact", criterion 3's only a lookup that "ends the run", and the Definition of Done asks only for "a second artefact whose own finding still appears". The bead coupling of the same artefact runs after the `supersedes` check in the same loop body (lines 524-559). A guard that reports the BLOCK and then does `continue`, as the frontmatter guard at line 418 already does, passes every refutation and every listed test. Refuting input: `supersedes: [x]` in a change artefact whose bead is closed. Today's code, given a missing string target, reports both the BLOCK and the closed-bead DRIFT; the `continue` guard loses the DRIFT. If the bead is `in_progress` and this is its only artefact, line 525 is skipped too, and the run falsely reports that the bead has no artefact. The spec does not say that the artefact's own later findings must survive, so neither criterion can go red on this fault. | Opus | open | — |

Stage-2 call, 2026-12-13: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1659 files, 7977 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 7984 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 7986 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 7987 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 7999 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8001 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8002 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1659 files, 8003 commits, 12 rules.

Runner restoration, 2026-12-13: repair · attempt 1 · route codex — lifecycle fields: plans/changes/supersedes-guard/plan.md, plans/changes/supersedes-guard/spec.md — unchanged
