---
title: "Findings — stamp-during-merge"
category: findings
status: draft
implementation_status: none
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-y6h0
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — stamp-during-merge

Stage-2 call, 2026-12-13: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1656 files, 7998 commits, 12 rules.

Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 7999 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-13

Flash round record: {"fingerprint": "sha256:8f3bedb3a1979f0f000950944c61158212d904abc0556598b670c556a75dab37", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F1-6", "F2-1", "F2-2", "F2-3", "F2-4", "F2-5", "F3-1", "F3-2", "F3-3", "F4-1", "F4-2", "F4-3", "F4-4", "F4-5", "F5-1"]}

- pass 1 (ambiguity): 6 rows
- pass 2 (testability): 5 rows
- pass 3 (contradiction): 3 rows
- pass 4 (gap): 5 rows
- pass 5 (role-free): 1 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("equals a parent's version"), AC2 ("differs from every parent"), AC3 ("byte-for-byte") | Nothing says whether "equals a parent's version" compares the working file's content bytes or the whole git entry (mode and blob). The commit hook compares staged blob oids (scripts/hooks/stamp_staged.py, `_selected`), while the gate reads bytes and follows links (`held_files` uses `is_file()`). A held symlink in a parent whose target bytes are copied into a regular file, or a type change 100644 to 120000, makes the readings disagree: content-bytes reading = inherited, so AC1 dates the document by the parent's history and AC3 leaves it alone; git-entry reading = differs from every parent, so AC2 dates it today and AC4 stamps it. A kit consumer with a converting `.gitattributes` (eol, crlf) splits the same way, and AC3's stricter "byte-for-byte" can license stamping a document AC1 treats as inherited. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-2 | [AMBIGUITY] | SPEC | base | spec.md, AC3 and AC5; Open decisions, second DETAIL | An inherited document is reported but not stamped, and no criterion gives the run's verdict. Reading A: `--stamp` exits 1 and still prints `fix: python3 scripts/check_frontmatter_current.py --stamp` (the existing FIX_COMMAND), so the fix loop names a command that does nothing and any merge inheriting a stale, missing, unreadable or future header keeps the gate red until a hand edit. Reading B: the run exits 0 because no stamp is left to apply, so a merge passes green while a document it inherited carries a broken header. Input: unfinished merge, inherited held document with `updated: 2020-01-01` older than the matching parent's reference date. Both readings satisfy AC3's refutation, and neither is refuted by any criterion. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-3 | [AMBIGUITY] | SPEC | base | spec.md, AC1 ("the newest non-merge change in the history of the first matching parent") | "History of the parent" admits two walks. Reading A: every commit reachable from that parent, i.e. `git log -1 --no-merges <parent> -- <file>` semantics, so a change carried into the parent by an earlier merge counts. Reading B: only the parent's first-parent line, where a change arriving through a merge does not count. Input: a held file whose content at the matching parent came from a side branch merged into that parent months earlier (side-branch change 2026-11-01, first-parent change 2026-06-01). Reading A dates it 2026-11-01, reading B 2026-06-01, so a document with `updated: 2026-07-01` is current under A and stale under B. AC1's refutation ("against a different parent's history") catches neither. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-4 | [AMBIGUITY] | SPEC | base | spec.md, AC1 and AC5 | AC1 needs "the newest non-merge change in the history of the first matching parent", and a parent whose version of the file was created or resolved by a merge commit alone has no such change. AC5 names only the inability to obtain that history, which is a different state. Input: a merge in progress where the working copy equals HEAD's version of a file HEAD introduced in a merge-conflict resolution, so no non-merge commit ever changed it. Reading A: the check cannot measure, exits 3 and `--stamp` writes nothing, matching today's "git log cannot date" refusal. Reading B: the document counts as changed today and is stamped. Opposite verdicts and opposite write behaviour on one input, with the spec silent. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-5 | [AMBIGUITY] | SPEC | base | spec.md, AC6 refutation ("A normal dirty document receives a historical date or existing ordinary stamp and history tests fail") | The refutation is satisfied by the correct behaviour: receiving the "existing ordinary stamp" is exactly what AC6 requires of a normal dirty document. Reading A: a word is missing and the intent is "loses the existing ordinary stamp", so AC6 is refuted when a normal dirty document is not stamped. Reading B: the sentence is literal, and its first disjunct turns red on an implementation that meets AC6. A test that refutes AC6 under one reading passes it under the other, so AC6 cannot be shown to go red without first deciding the reading. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F1-6 | [AMBIGUITY] | SPEC | base | spec.md, Terms ("Parent"), AC1 and AC6 ("When no merge is unfinished") | The state that switches the whole rule is never tied to an observable git fact. Terms define Parent through `MERGE_HEAD` and AC5 speaks of determining the merge parents, but no sentence says a merge is unfinished exactly when `MERGE_HEAD` names parents. Input: `git merge --no-commit other` that auto-merges cleanly — `MERGE_HEAD` present, no unmerged (stage above 0) index entries. Reading A (`MERGE_HEAD` present is the test): every inherited document is dated by its parent's history and left unstamped, which is the change's purpose. Reading B (an unfinished merge means unresolved conflicts): this state is "no merge is unfinished" under AC6, so every merged-in document is dated today and stamped — the 2026-11-23 behaviour AC6 treats as correct. (pass: ambiguity) | deepseek-v4.1-flash | taken | — |
| F2-1 | [AMBIGUITY] | SPEC | base | spec.md, Terms ("Parent"), Acceptance criterion 1–5 | "Unfinished merge" is never defined; only `MERGE_HEAD` appears, and only inside the term *Parent*. Reading A: the rule applies exactly when `MERGE_HEAD` exists, so a `git merge --squash main` (staged changes, `MERGE_MSG`, no `MERGE_HEAD`), a `git cherry-pick`/`revert` (`CHERRY_PICK_HEAD`), and a rebase window keep today's behaviour — every merged-in held document is a working modification, dated today and stamped. Reading B: "a merge needs no stamps" covers any in-progress merge, so the parent rule (or an unmade decision about it) also applies there. Input that separates them: `git merge --squash main` on a branch, then `check_frontmatter_current.py --stamp` — roughly twenty inherited held documents get `updated: <today>` under A and stay untouched under B. `scripts/pr_sync.py:185` already treats `MERGE_HEAD`, `rebase-merge` and `rebase-apply` as "in progress", and `scripts/check_worktree_state.sh:34` adds `CHERRY_PICK_HEAD`, so the repository has no single notion for the spec to lean on. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-2 | MAJOR | SPEC | base | spec.md, Problem; Acceptance criteria 1–6; Definition of Done | No criterion's refuting input is the recorded failure, so the change can be green while bead `coding-harness-y6h0` still reproduces. The Problem states the caller was not established, and `scripts/pr_sync.py:908` `merge_main` does not open a `MERGE_HEAD` window at all: it builds a prepared merge commit (`prepare_merge`, line ~938) and fast-forwards onto it, so criteria 1–5 describe a state that path never enters, while criterion 6 requires the post-merge state to keep its existing handling. Input that separates a fix from a non-fix: `pr_sync merge-main`, then `check_frontmatter_current.py --stamp` — if the ~20 stamp-only diffs of 2026-11-23 still appear, criteria 1–6 can all hold. The spec never says which constructed run demonstrates the incident is gone, so nothing in the acceptance set can go red on the symptom the DoD promises to close. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-3 | [AMBIGUITY] | SPEC | base | spec.md, Acceptance criterion 1 ("equals a parent's version"), Acceptance criterion 3 ("byte-for-byte") | The spec does not say on which basis working content is compared with a parent, and two readings exist. Reading A: raw worktree bytes against the parent blob's bytes (criterion 3's "byte-for-byte"). Reading B: git's own comparison, i.e. `git hash-object`/`ls-tree` OIDs, which applies `.gitattributes` clean filters and `core.autocrlf`. Input that separates them: a repository with `* text=auto`, a held document checked out with CRLF while the parent blob holds LF, during a merge — under A it differs from every parent, is dated today and stamped (criterion 2), under B it is inherited, keeps its date and `--stamp` leaves it unchanged (criteria 1 and 3). The same input also decides whether the check and `scripts/hooks/stamp_staged.py` (`_selected`, which compares staged blob OIDs, line ~222) agree about one file in one merge, which is the mirroring the spec's intent rests on. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-4 | [AMBIGUITY] | SPEC | base | spec.md, Acceptance criterion 5 ("`--stamp` writes no files") | "Writes no files" names the end state but not the ordering that produces it. Reading A: all measurements must complete before the first write, so one unreadable parent tree leaves every file untouched. Reading B: only writes after the failure are suppressed, so documents measured earlier in the same run are already stamped. Input that separates them: three inherited held documents plus one whose matching parent object is unreadable (for example a corrupt object or a parent entry missing from the object store) — under A the run ends with zero edits, under B with three edits and a non-zero exit, i.e. exactly the "partial stamp" the refutation claims to exclude. Nothing in the spec tells the implementer which phase the parent lookups belong to, and today's `run` measures everything in `findings()` before its stamp loop (`scripts/check_frontmatter_current.py:600`), so A is a choice, not a given. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F2-5 | MAJOR | SPEC | base | spec.md, Acceptance criterion 3; Open decisions, second `[DETAIL]`; Acceptance criterion 4 | The spec keeps findings for inherited documents that genuinely need header repair and forbids stamping them, but does not say what the run then reports: exit status and the repair line are undecided. Today `run` returns 1 for every finding a stamp cannot repair and prints "a stamp cannot repair this; edit the header by hand" (`scripts/check_frontmatter_current.py:612-621`). Input: a merge where `main`'s copy of a held document carries a stale `updated:` (or a duplicate/`unreadable` one), so criterion 1 yields `STALE` for an inherited file that criterion 3 forbids touching. Two implementers diverge: one returns 0 with the finding listed, one returns 1 and prints the hand-edit advice, which during a merge tells the developer to make exactly the foreign edit the change exists to prevent. Since the gate's verdict and its fix hint are what `make verify` and the developer react to, this is invented while building, not decided here. (pass: testability) | deepseek-v4.1-flash | taken | — |
| F3-1 | [AMBIGUITY] | SPEC | base | `spec.md`, criterion 6 (`*Refuted by:*`) | The refutation reads "A normal dirty document receives a historical date or existing ordinary stamp and history tests fail." Two readings: (a) the refuting state is "a dirty document receives a historical date"; (b) read as written, a dirty document that "receives ... existing ordinary stamp" is also a refuting state, although keeping the ordinary today-stamp is exactly what criterion 6 asserts — so the criterion's own correct behaviour appears in its failure line. The trailing "and history tests fail" additionally makes the refutation a test-suite outcome rather than an observable state of the check. An implementer cannot tell whether criterion 6's test asserts today's date, the ordinary stamp, or the pass/fail of pre-existing history tests. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-2 | MAJOR | SPEC | base | `spec.md`, criterion 3 and Open decisions item 2 | Criterion 3 says `--stamp` leaves an inherited document unchanged "even if its header is reported as needing repair", and Open decisions item 2 keeps the finding, but neither states whether that retained finding makes the check and `--stamp` fail, nor what repair the output names. Reading (a): nonzero exit, and the existing path for non-stamp kinds prints "a stamp cannot repair this; edit the header by hand" — advice that is wrong during a merge, where the date is repaired only after the merge commit, while the ordinary `fix: python3 scripts/check_frontmatter_current.py --stamp` line names a command that now changes nothing. Reading (b): the inherited finding is reported without failing, on the grounds that the merge commit repairs it. The two give opposite results for `make verify` (gate `frontmatter-current` blocks) while a merge is open, and criterion 3's and 6's tests must assert one of them. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F3-3 | [AMBIGUITY] | SPEC | base | `spec.md`, criteria 1, 2, 3 and Terms ("Held document") | The comparison domain is unfixed. Criterion 3 says the working content equals a parent "byte-for-byte"; criteria 1 and 2 say only "equals" and "differs from every parent", and nothing says whether the check must agree with the commit hook on the same file. Reading (a), raw working bytes against the parent's blob, is what criterion 3 states; reading (b) is the blob Git would write from the working file (clean filters, `core.autocrlf`, `.gitattributes` `text`/`-text`) against the parent's blob — the comparison `scripts/hooks/stamp_staged.py` makes. For a worktree file with CRLF line endings whose parent blob holds LF, reading (a) reports "differs from every parent", so the file is dated today and `--stamp` stamps it — the foreign stamp this change exists to remove — while reading (b) reports it inherited and dates it from the parent's history. The two also disagree about whether the check and the hook can reach different verdicts on one file during the same merge. (pass: contradiction) | deepseek-v4.1-flash | taken | — |
| F4-1 | MAJOR | SPEC | base | criteria 3 and 4; criterion 6; Open decisions [DETAIL] 2 | [AMBIGUITY] *What the command returns when the only remaining findings are inherited documents.* Criterion 3 leaves an inherited document unchanged and the [DETAIL] keeps its finding, but no criterion or decision says whether that finding fails the run. Reading A: retained findings are ordinary findings, so `check_frontmatter_current.py --stamp` exits 1 while the merge is open, exactly as `run` treats every non-stampable leftover today, and the fix line it prints is the same `--stamp` that just refused to touch the file. An unfinished merge over one inherited document whose `updated:` is missing, duplicate, unreadable, stale or future then blocks every gate run under `make verify` with no in-lane repair — and after the merge is committed the finding is still there, so the lane must hand-edit a foreign document, which is the foreign diff this change exists to prevent. Reading B: while `MERGE_HEAD` exists, retained inherited findings are reported but do not fail the command, so the gate is green during the merge and red one commit later for the same file. The readings give different exit codes for the same input and different advice to the lane; criterion 6 covers only the no-merge case. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-2 | MINOR | SPEC | base | criterion 2; criterion 4; plan.md ("handle untracked files, unresolved conflicts … without guessing") | [AMBIGUITY] *Whether an unresolved conflicted held document is a changed document.* The plan asks the builder to handle "unresolved conflicts … without guessing", so only the spec could rule it, and criterion 2 names only "a conflict resolution". Reading A (criterion 2 read literally): a path with unmerged index stages has working content holding conflict markers, therefore differs from every parent, therefore is measured as an uncommitted change and, under criterion 4, stamped — `stamp()` writes the working file, so `--stamp` puts today's date into a document that still holds `<<<<<<<` markers and that the merge commit will not contain until someone resolves it, carrying the stamp into the resolution of a foreign document. Reading B: an unmerged path is not yet a document, so the check reports it as not measurable (exit 3, nothing written) until it is resolved. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-3 | MINOR | SPEC | base | Terms "Held document"; criterion 1; criterion 3 "byte-for-byte" | *What is missing: a held path that is a symlink.* `held_files` accepts it (`Path.is_file()` follows the link) and `read_updated`/`stamp` act on whatever the link resolves to, while the commit hook compares staged blob ids, which for a link is the link text. The spec does not say which of the two is "a parent's version" for such a path. Reading A: the link's own bytes as `git cat-file` returns them — a link inherited unchanged from a merge parent counts as inherited and is left alone. Reading B: the bytes the path resolves to — those never equal the parent's blob, so every held link counts as changed during every merge, is dated today, and `--stamp` rewrites the file behind the link (possibly another document, or a file outside the held set), while criterion 3 says an inherited document stays unchanged. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-4 | MINOR | SPEC | base | criterion 6, refutation | *The refutation names a case that cannot only go red.* It reads "A normal dirty document receives a historical date or existing ordinary stamp and history tests fail", and a dirty document receiving the existing ordinary stamp is criterion 6's own required behaviour. Reading A: only "receives a historical date" refutes, and the matching test asserts a dirty document keeps today as its reference. Reading B: both alternatives refute, and the matching test asserts the unchanged ordinary stamp output, which is red whenever the check does what criterion 6 asks. The conjunction "and history tests fail" compounds it: a wrong historical date with green tests is not a refutation under the literal sentence, so no single input pins the criterion. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F4-5 | MINOR | SPEC | base | Terms "Parent"; criterion 6; Non-goals | *What is missing: the other in-progress operations.* Terms defines a parent only from `MERGE_HEAD`, so a `git cherry-pick`, `git revert` or `git rebase` in progress is "no merge unfinished" and falls to criterion 6: a document the picked or replayed commit touches is dirty, is dated today and is stamped, so a lane that cherry-picks or rebases a main commit over another change's documents produces the foreign stamp-only diffs named in the Problem. Neither a criterion nor a non-goal says whether that is accepted. Reading A: it is the same incident through another door and the bead's premise ("a merge needs no stamps") does not cover it. Reading B: it is deliberately out of scope and should be excluded in Non-goals, because criterion 6's refutation will then be written against merge-free dirty trees only. (pass: gap) | deepseek-v4.1-flash | taken | — |
| F5-1 | [AMBIGUITY] | SPEC | base | `plans/changes/stamp-during-merge/spec.md`, "Acceptance criteria" 3 and 5, against `scripts/check_frontmatter_current.py` `run()` (exit 1 when a finding is left unstamped; the measurement prints `fix: python3 scripts/check_frontmatter_current.py --stamp`) | AC 3 says `--stamp` leaves an inherited document unchanged "even if its header is reported as needing repair" and the `[DETAIL]` in Open decisions says such findings are retained, but no criterion says what that report yields, and this is reachable: a merge can bring in a document that is stale against its own side's history (that side committed it without the hook, so nothing stamped it), which was current in the lane before the merge and is red after it. Reading A: the finding is reported and `--stamp` exits 1, and the measurement keeps printing `fix: --stamp` — so the gate is red during the merge over a document AC 3 forbids the command to touch, and the only ways out are a hand edit of a foreign document or a red gate, which is the outcome the change exists to prevent. Reading B: inherited findings are reported as notices and the run exits 0, so the same merge is green. The two differ in the exit status that `make verify` and CI read and in the message the lane is told to act on. (pass: role-free) | deepseek-v4.1-flash | taken | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1659 files, 8000 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:16548aefad9c1dbe650b02d47e2289bbaedccb1e898868b2a1a02d88f4cadcd8

Spec review commit: d40bff1983b41be07567009a175496192b31dbe7

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | spec.md, Acceptance criteria 3 (with 2) | "The check still exits 1" does not say whether a `--stamp` run is meant; criterion 7 names "the check and `--stamp`" as two things. Reading A: only the measuring run. A `--stamp` run that skips a stale inherited document under criterion 2 may then exit 0 and say nothing, because `run` today returns 1 only for hand-edit kinds or a refused stamp (`scripts/check_frontmatter_current.py:625`). The caller takes the tree as repaired. Reading B: both runs. `--stamp` then exits 1 and prints the commit-first advice for each skipped document. The refuter "The run exits 0" fits either reading, so a test of the measuring run alone passes under both. | Opus | in spec | — |
| S-2 | [AMBIGUITY] | SPEC | base | spec.md, Acceptance criteria 5 and 7 | Criterion 5 lacks the "During an unfinished merge" limit that 1, 2 and 4 carry. Unmerged index entries also arise from a conflicted cherry-pick, revert, rebase or stash pop, which the Terms exclude. Reading A: 5 holds for every unmerged entry. `--stamp` then stops writing into a conflicted file during a cherry-pick, which breaks criterion 7 ("behave as before"; today it stamps that file). Reading B: 5 holds only while `MERGE_HEAD` exists. `--stamp` then still writes into a conflicted file during a cherry-pick, which is literally criterion 5's refuter. Both criteria cannot hold as written in that state. | Opus | in spec | — |
| S-3 | [AMBIGUITY] | SPEC | base | spec.md, Terms "Inherited document" and Acceptance criterion 1 | Inheritance is decided on working content, but `git commit` records the index. Case: a merged document is staged with an edit, then `git restore --source=MERGE_HEAD -- doc` resets only the working copy. The document is inherited by definition. Reading A: "after the merge is committed" means a plain `git commit` of the index. The file is then still modified against the new HEAD and dated today, so the history date given before the commit refutes criterion 1. Reading B: it means the working tree committed as it stands (`commit -a`), and the history date is right. The spec does not say which holds when index and working copy differ, or when the path is missing from the index. | Opus | in spec | — |
| S-4 | MAJOR | SPEC | base | spec.md, Acceptance criterion 5 | The spec is silent on what is reported for an unmerged document that has a stampable finding. Criterion 5 forbids the write, but criterion 3's exit and advice rule covers inherited documents only. A builder must invent three things: whether `--stamp` exits 1 or 0 after leaving the file alone, whether it names the file at all, and what fix the measuring run prints. Unchanged, the run prints `fix: ... --stamp` (`scripts/check_frontmatter_current.py:632`), a command that by criterion 5 never repairs this file. That is the defect criterion 3 rules out for inherited documents. A resolution saved but not yet added with `git add` is the everyday case. | Opus | in spec | — |
| S-5 | [AMBIGUITY] | SPEC | base | spec.md, Non-goals "Held paths that are symlinks" and Acceptance criterion 2 | Today's handling of a held symlink writes through it: `held_files` accepts it through `is_file()` and `stamp` calls `path.write_bytes`, which follows the link. Case: a merge brings in a held link whose target is an inherited document with an older `updated:`. The link is uncommitted, so it is dated today and reported stale. Reading A: the link keeps today's handling, so `--stamp` rewrites the inherited target and criterion 2 is refuted. Reading B: criterion 2 protects the target, so the link is no longer handled as today and the non-goal is broken. | Opus | in spec | — |
| S-6 | [AMBIGUITY] | SPEC | base | spec.md, Terms "Unfinished merge" | The two sentences contradict each other for `git rebase --rebase-merges`: when it stops on a conflicted merge step, git has written `MERGE_HEAD`. Reading A: `MERGE_HEAD` exists, so it is an unfinished merge and criteria 1 to 6 apply. Reading B: a rebase is never an unfinished merge, so the code must also detect the rebase state and keep today's behaviour, under which `--stamp` writes into merged-in documents. Criterion 7's refuter covers only trees without `MERGE_HEAD`, so no criterion decides this state. | Opus | in spec | — |
| S-7 | MINOR | SPEC | base | spec.md, Terms "Parents" and "Inherited document", Acceptance criterion 1 | The spec never says which parent's history dates a document that equals several parents by blob id. The ordered list with `HEAD` first and "the file mode is not compared" suggest the first blob match. The committed walk does compare modes: `--raw` lists a mode-only change, and `_History.dates` follows the first parent with no change. Case: the side branch only changes a document's mode in a later commit. A first-blob-match build dates it by `HEAD`'s history before the commit and by the side's mode commit after it, which refutes criterion 1. The builder has to find this rule alone. | Opus | in spec | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1659 files, 8001 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:5af6cce1b786397f25a95a361d0813654995cc988755bc2c5a3fc666002bf59e

Spec review commit: 3b88b8724061f941411831b56956e75d9056f0e4

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-8 | [AMBIGUITY] | SPEC | spec | spec.md Terms "Inherited document"; criteria 2 and 4 | A held document whose working copy equals a parent's version while its index entry holds another version falls under no criterion. Example: after `git merge --no-commit side`, `git restore --source=HEAD docs/a.md` leaves the index at side's blob and the working copy at HEAD's. The Terms say it is not inherited, so criteria 1 to 3 do not apply. Criterion 4 covers only a document that "differs from every parent", and this content does not. Reading A (Q-1: "a held file whose content equals a merge parent's version is dated by the history of that side"; criterion 2's refutation: `--stamp` changes "a file that equals a parent's version"): it gets the parent's history date and is never written. Reading B (Terms: not inherited, so an uncommitted change): it is dated today, reported stale and stamped. A test of criterion 2's refutation fails an implementation of B, and a test of the Terms fails an implementation of A. | Opus | open | — |
| S-9 | [AMBIGUITY] | SPEC | spec | spec.md criterion 5, "is measured as today" | Two readings give different results for an unmerged document whose working copy equals HEAD's version (a modify/delete conflict that keeps HEAD's file, or `git checkout --ours` without `git add`). Reading A, "as the check measures it at present": `reference_dates` treats a file as uncommitted only when `git diff HEAD` lists it. This one has no content difference, so it gets its history date, usually has no finding, and the run can exit 0. Reading B, "as an uncommitted change, against today's date" (the sense of criterion 4): the same file is stale, both runs exit 1, and the output says to resolve the conflict and add the file first. The refutation line catches neither, because it only concerns what happens once a finding exists. | Opus | open | — |
| S-10 | [AMBIGUITY] | SPEC | spec | spec.md criterion 5, "The same holds for a held symlink" | It is open whether "the same" includes the advice text. Reading A: a held symlink with a finding is also told to resolve the conflict and add the file first. For a link that merged cleanly, or was never touched, there is no conflict and nothing to add, so the only advice cannot be followed. Such findings are expected: a link newly merged in is still dated today until the commit (Non-goals). Reading B: only the exit 1, the naming and the no-write rule carry over, and the link needs other advice (commit the merge first, or repair the target). The spec does not state that advice, so the builder would invent it. The refutation line excludes only `--stamp` as the fix, so both outputs pass. | Opus | open | — |

Stage-2 call, 2026-12-13: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1659 files, 8002 commits, 12 rules.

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

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8003 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8005 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8007 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 8007 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1659 files, 8009 commits, 12 rules.

Stage-2 call, 2026-12-13: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1659 files, 8009 commits, 12 rules.
