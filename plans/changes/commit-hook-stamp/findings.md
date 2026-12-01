---
title: "Findings — commit-hook-stamp"
category: findings
status: draft
implementation_status: none
date: 2026-11-23
created: 2026-11-23
last_reviewed: 2026-11-23
updated: 2026-12-01
supersedes: null
superseded_by: null
bead: coding-harness-yv9i.2
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-11-23"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — commit-hook-stamp

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1185 files, 5522 commits, 12 rules.

Stage-2 call, 2026-11-23: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1188 files, 5526 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-23

Spec fingerprint: sha256:3ac85dfc893ad79153951ccc40b6cf827f5103399e63c8ef6de00f77ccf63c07

Spec review commit: 7f490884ecabb49af110ed27b29b19afdef31b41

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] BLOCKER | SPEC | base | `spec.md`, criterion 1 ("stampable frontmatter") and criterion 4 ("unreadable") | The two readings of "stampable" differ on input the repo already classifies. (a) "stampable" means the existing `STAMPABLE = (MISSING, UNREADABLE, STALE, FUTURE)` (`scripts/check_frontmatter_current.py:51`): a staged `updated:` whose value is not a valid date is `UNREADABLE` (`read_updated`, `:167`) and `--stamp` repairs it, so the hook writes today and the commit proceeds — "unreadable frontmatter" in criterion 4 can then only mean what `stamp` cannot write (non-UTF-8). (b) Criterion 4 read literally refuses every `UNREADABLE` finding, so a document that `python3 scripts/check_frontmatter_current.py --stamp` fixes today now blocks any commit that touches it. Same staged input (`updated: 2026-13-01`) commits under (a) and is refused under (b). | deepseek-v4.1-flash | in spec | — |
| S-2 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criteria 1, 4 and 6; `scripts/check_frontmatter_current.py:283-291` | A held document staged with no frontmatter block at all, or with two `updated:` lines, has two readings and they decide whether a new held document can be committed. (a) Refused: criterion 4's "malformed, duplicate or unreadable frontmatter" covers both, so a commit that adds a held document without a header fails. (b) Left alone: the existing `--stamp` path prints and skips `no-frontmatter` and `duplicate` because there is no single line to write, and criterion 1's "with stampable frontmatter" is a precondition that excludes them, so the document is committed untouched and only CI reports it. | deepseek-v4.1-flash | in spec | — |
| S-3 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criterion 1 ("a normal Git commit"); `scripts/stage2.py:9412-9424` (`derived_leftover`, `checkpoint`) | "Normal" is undefined for the runner's own commits, which run with hooks enabled. (a) The hook fires on a checkpoint commit and stamps staged held documents into it — the exact opposite of the runner's stated contract "A protected document's derived stamp may enter the run, but must not enter its commit" and of `derived_leftover` restoring stamp-only paths before `git add -A`, and it moves the commit the "one clean descendant commit" proof is taken from. (b) A checkpoint commit is not "normal" and must be skipped, but no detection mechanism is named anywhere (no marker variable, no `GIT_REFLOG_ACTION`, no spec text). | deepseek-v4.1-flash | in spec | — |
| S-4 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criterion 1 ("the local date at hook execution"), Terms ("Held document") | "Local date" has two sources with different outputs, and research records the timezone as undecided. (a) The host's local date, as the script does today (`date.today()`), which on a UTC-configured runner or CI host is the UTC date. (b) The date of the commit's committer offset, which is what the gate compares against (`reference_dates` reads `git log --format=%cs`). A commit made at 00:30 Europe/Berlin on a host in UTC gets `updated: 2026-11-23` under (a) for a commit dated 2026-11-24, and the gate reports the file that was just stamped as stale — the midnight failure the change exists to remove. | deepseek-v4.1-flash | in spec | — |
| S-5 | MAJOR | SPEC | base | `spec.md`, criteria 1 and 4; `scripts/check_frontmatter_current.py` (`preflight`, `findings`, `CannotMeasure`, `CannotStamp`) | The spec does not decide what the hook does when the measurement itself refuses, and a builder must invent it. `preflight` refuses a shallow clone, `findings` refuses an empty held set, `stamp` raises `CannotStamp` on non-UTF-8 bytes, and a hook that shells out to the script fails where `python3` or PyYAML is absent. Criterion 4 covers only frontmatter that cannot be stamped, not a question that cannot be answered. The two outcomes pull in opposite directions: refusing blocks every commit in a shallow clone (`--depth 1`, some CI checkouts), skipping makes the hook silently absent in exactly those places. | deepseek-v4.1-flash | in spec | — |
| S-6 | MAJOR | SPEC | base | `spec.md`, criteria 1, 2, 3 and 4 | Nothing says whether a refused commit must leave the index exactly as the user staged it. The hook stamps several paths in one run and then hits a refusal; the spec states only that the hook "refuses the commit and identifies the path and reason". Test input that separates the readings: five staged held documents, the fifth carrying a duplicate `updated:` — under all-or-nothing the index still holds the user's four stale stamps after the failure, under write-as-you-go it holds today's date for four of them. Whether the stamped result is re-measured before the commit is allowed through is likewise unspecified. | deepseek-v4.1-flash | in spec | — |
| S-7 | MAJOR | SPEC | base | `spec.md`, criterion 1 ("the installed repository pre-commit hook"), Protected areas, Definition of Done; `.beads/hooks/pre-commit`; `research.md` "What is unclear" (item 4) | Where the stamping step lives is undecided and decides whether it survives. `.git/hooks` is not versioned, the only tracked pre-commit is `.beads/hooks/pre-commit` whose content is regenerated by `bd hooks install` (only the preamble outside the `BEADS INTEGRATION v1.1.2` markers survives), and research records that the installer's treatment of a foreign hook beside its managed section is undocumented. (a) The step goes into `.beads/hooks/pre-commit` outside the markers and travels through the Beads installer. (b) A new tracked hook and installer are added beside it. Definition of Done says "Updated hook" without naming either, and criterion 1 presupposes an installation that nothing in the change defines — so nothing fails if existing checkouts and fresh clones never receive the hook. | deepseek-v4.1-flash | in spec | — |
| S-8 | MINOR | SPEC | base | `spec.md`, criterion 1 ("or future date"), criterion 4; `scripts/check_frontmatter_current.py` (`FUTURE`, `grenze = utc_today + timedelta(days=1)`) | "Future" has two thresholds. (a) Any date after today must be rewritten to today. (b) The gate's own `FUTURE` finding — later than tomorrow (UTC) — so a document staged with tomorrow's date is already current, is not stampable, and is committed unchanged. Test input `updated: 2026-11-24` staged on 2026-11-23: the commit carries 2026-11-23 under (a) and 2026-11-24 under (b), and under (b) a test written from criterion 1's refutation text would fail an implementation that is right by the gate. | deepseek-v4.1-flash | in spec | — |
| S-9 | MINOR | SPEC | base | `spec.md`, Definition of Done ("Updated hook, stamp command, tests and workflow documentation"); `research.md` "Which files a change would have to touch"; `scripts/kit/manifest.yaml` | Whether the hook and any installer travel into kit copies is not decided and not covered by anything in the Definition of Done. Research names `scripts/kit/manifest.yaml` (entry `scripts/check_frontmatter_current.py`, role `mechanismus`) as a file a change may have to touch; the DoD's list omits it, so a change that leaves the manifest alone keeps `make verify` green while kit copies receive the stamp command without the hook that was the point of the bead — or, with the hook's dependencies carried, without the answer to how they resolve there. | deepseek-v4.1-flash | in spec | — |

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1188 files, 5532 commits, 12 rules.

Stage-2 call, 2026-11-23: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1188 files, 5537 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-23

Spec fingerprint: sha256:08eb84d02fbbf4884d5cd1983c50c090fe450cb924c6755d85f5f6a36e1f9d7b

Spec review commit: d00cefb355bdc68ff419b3d766c3d8d5398e7227

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-10 | [AMBIGUITY] BLOCKER | SPEC | base | `spec.md`, criterion 4 (refutation: a commit succeeds with "malformed, duplicate or unreadable frontmatter") against the [DECISION] block "Invalid date values (phase-2a finding S-1)" | The spec still carries both readings of an unreadable `updated:` and asks the maintainer to choose, while criterion 4 has already answered "refuse". Input that separates them: a staged held document with `updated: 2026-13-01`. Under the [DECISION] recommendation A, `read_updated` returns `UNREADABLE`, `UNREADABLE` is in `STAMPABLE`, `--stamp` rewrites the line and the commit proceeds; under criterion 4 as written the same commit is refused, and a document `python3 scripts/check_frontmatter_current.py --stamp` repairs today becomes uncommittable. Answering A does not by itself settle the spec: criterion 4's refutation text must stop naming unreadable frontmatter, and nothing says the answer moves it. | deepseek-v4.1-flash | in spec | — |
| S-11 | [AMBIGUITY] BLOCKER | SPEC | base | `spec.md`, criterion 12 ("the applicable currency rules") with criteria 3 and 7; `scripts/check_frontmatter_current.py:157` `reference_dates` and `:193` `findings` (both read working files, and a path in `git diff HEAD` is given the reference `today`/`uncommitted`) | Criterion 12 does not say what is measured, and the only existing measurement is over the working tree, which criterion 3 forbids the hook to touch. Reading (a): re-run `check_frontmatter_current.py` unchanged. Every path the hook stamped into the index still carries the old date in the working copy, is dirty against HEAD, and `findings` therefore reports it `STALE` against `today` — the post-stamp check fails on exactly the document the change exists to fix, so every stamping commit is refused. Reading (b): measure the staged blobs of the documents the commit touches, which needs a new measurement mode the spec never names, and an unstated held set: restricted to the staged paths, or the whole provenance map, in which case an untouched held document stale elsewhere in the tree (today a CI-only finding) refuses the commit. | deepseek-v4.1-flash | in spec | — |
| S-12 | MAJOR | SPEC | base | `spec.md`, criteria 1, 3 and 12; `scripts/check_frontmatter_current.py:157` `reference_dates`, `held_files` reading `--cached --others` | Nothing says what the working copy holds after a commit that stamped the index, and criterion 3 forbids the one repair. Input: a fully staged held document with `updated: 2026-11-23`, committed at 00:30 local on 2026-11-24. The commit carries 2026-11-24; the working file keeps 2026-11-23, so `git status` immediately shows the committed document as modified and a local `make verify` gives it the reference `today` because it is dirty, reporting it `STALE` — the midnight incident recorded in `research.md`, moved one step later, with the hand-stamp duty intact. Reading (b), that the hook also writes the working copy when it is identical to the staged version, is what criterion 3 rules out, and nothing replaces it. | deepseek-v4.1-flash | in spec | — |
| S-13 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criterion 7 against Open decisions, second [DETAIL] ("A missing runtime is a hook execution failure, reported by the hook rather than treated as a measurement result") | A missing `python3` or PyYAML has two readings with opposite effects on every commit on that host. (a) The measurement cannot run at all, so criterion 7 governs: print the reason on standard error and allow the commit unchanged. (b) The [DETAIL] classifies it as a hook execution failure, which in a pre-commit hook means a non-zero exit: every commit on a machine without the runtime is refused, including in a kit copy that carried `scripts/hooks/stamp_staged.py` but not its dependency. The spec states no exit status for either case and does not say which of the two sentences wins. | deepseek-v4.1-flash | in spec | — |
| S-14 | MAJOR | SPEC | base | `spec.md`, criteria 4, 5 and 8; `.beads/hooks/pre-commit` (managed section runs before any line the change adds) | Criterion 8 requires the whole index to be as it was only when *stamping* fails. Nothing covers a commit aborted after stamping for a different reason, though criterion 5 requires the tracker path to keep stopping commits. Input: five staged held documents with stale stamps, all stamped into the index, then the Beads managed section exits non-zero (or the user aborts the message editor, or an interrupt arrives). The commit does not exist, the index still holds today's date for five documents the user never restaged, and no criterion requires a rollback. Whether the stamping step must be ordered so that nothing is staged until the last other step has passed is likewise unstated. | deepseek-v4.1-flash | in spec | — |
| S-15 | MAJOR | SPEC | base | `spec.md`, criterion 9 and Open decisions, third [DETAIL] ("The tracked `.beads/hooks/pre-commit` invokes `scripts/hooks/stamp_staged.py` outside the managed section so installation and regeneration retain the invocation"); `research.md` "What is unclear", item 4; Definition of Done ("temporary-repository commit tests") | Criterion 9 rests on an assumption research records as undocumented — whether `bd hooks install` preserves foreign content beside the managed section — and neither the criterion nor the [DETAIL] says what happens if it does not, although no repository-owned hook installation path exists today (`tools/beads/install.sh` installs only the binary, research "What exists today"), so a fallback installer file would be a new file the Definition of Done's list does not name. Criterion 9 also cannot go red within the declared test scope: a regeneration simulated by copying the tracked file to `.git/hooks` passes whether or not the real installer preserves it, and running `bd hooks install` needs a Dolt database the temporary-repository commit tests do not provide. | deepseek-v4.1-flash | in spec | — |

Stage-2 call, 2026-11-23: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1188 files, 5540 commits, 12 rules.

Stage-2 call, 2026-11-23: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1188 files, 5542 commits, 12 rules.
## Phase 2a — fallback deepseek-v4.1-flash, 2026-11-23

Spec fingerprint: sha256:1fc888c92e02f67e461ad0ecf684e0aadfae11d2407c6069558145334cec47a2

Spec review commit: 0bb971e7f30ae79bd0bd1406750665fd05f19eaf

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-16 | [AMBIGUITY] BLOCKER | SPEC | base | `spec.md`, criterion 4 refutation ("malformed, duplicate or unreadable frontmatter") against criterion 1 ("with stampable frontmatter") and the [DECISION] block "Invalid date values (phase-2a finding S-1)" | The spec carries two answers for an invalid `updated:` and asks the maintainer in the same breath. Input: a staged held document with `updated: 2026-13-01`. `read_updated` returns UNREADABLE, UNREADABLE is in STAMPABLE, so criterion 1 stamps it to the local date and the commit proceeds — while criterion 4's refutation says a commit that succeeds with unreadable frontmatter refutes the spec. The [DECISION] block's recommendation A is option (a), its option B is criterion 4 as written; answering A does not by itself move criterion 4, and nothing in the spec says the answer rewrites the criterion. Until one of the two sentences is removed, a test written from criterion 4 and a test written from criterion 1 cannot both pass. | deepseek-v4.1-flash | in spec | — |
| S-17 | [AMBIGUITY] BLOCKER | SPEC | base | `spec.md`, criterion 12 ("the applicable currency rules"), criteria 2 and 3; `scripts/check_frontmatter_current.py` `reference_dates` (working files, `git diff HEAD` paths get reference "today") and `findings` (`(root / f).read_bytes()`) | Criterion 12 does not say what is measured. Reading (a), re-run the existing command: it reads working files, and a partially staged document keeps its old date in the working copy while `git diff HEAD` makes its reference today — so it is reported STALE and the hook refuses the very commit criterion 2 requires to succeed, on exactly the partially staged case the plan's pre-mortem names. Reading (b), measure the staged blobs: no such mode exists, and the held set is unstated — restricted to the staged paths, or the whole map, in which case an untouched held document stale in the index, today a CI-only finding, refuses an unrelated commit. Both readings need something the spec does not name, and they differ on whether ordinary stamping commits are allowed through. | deepseek-v4.1-flash | in spec | — |
| S-18 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criterion 1 ("the local date at hook execution") against criterion 10 (tomorrow, UTC) and the gate's `main` (`date.today()` and `datetime.now(UTC).date()`); `reference_dates` reading `git log --format=%cs` | "Local" names a host, not a date, and the gate compares against a different one. Input: a host with TZ=UTC, a commit at 00:30 Europe/Berlin on 2026-11-24. `date.today()` yields 2026-11-23, the commit's committer date in its own offset is 2026-11-24, so the gate reads the document the hook just stamped as STALE — the midnight failure the change exists to remove, reproduced by the reading the spec's own script implies. Reading (b), the committer-offset date, requires a clock the script does not have today and that criterion 10's UTC threshold sits beside. The spec decides the future threshold's timezone (criterion 10) and leaves the stamp's own timezone open. | deepseek-v4.1-flash | in spec | — |
| S-19 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criterion 1 ("a normal Git commit"), criteria 5 and 13; `scripts/stage2.py` `checkpoint` and `derived_leftover` (restores stamp-only paths before `git add -A`, disables only signing and identity, leaves hooks enabled) | "Normal" is the only word separating the hook's commits from the runner's, and the runner's checkpoint commits run with hooks on. Reading (a), the hook fires there: the checkpoint commit carries stamps the runner deliberately restored away ("a derived stamp may enter the run, but must not enter its commit") and moves the commit the clean-descendant proof is taken from. Reading (b), checkpoint commits are exempt, but no detection mechanism is named anywhere — no marker variable, no `GIT_REFLOG_ACTION`, no text — so a builder must invent the exclusion and a test cannot check it. A third case sits between them and is likewise unstated: `git commit --amend`, `git cherry-pick` and rebase-driven commits, all of which the word "normal" does not settle. | deepseek-v4.1-flash | in spec | — |
| S-20 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criterion 1's precondition ("with stampable frontmatter") against criterion 4 ("malformed, duplicate or unreadable frontmatter"); `check_frontmatter_current.py` `STAMPABLE`, `run` printing `no-frontmatter` and `duplicate` and exiting 1 | The two sentences split the same input, and the input is a new document. Input: a commit that adds a held document whose `---` block is missing, or whose block has two `updated:` lines. Criterion 1's precondition excludes both (they are not stampable; the existing `--stamp` path prints them and leaves them alone), so the document is committed untouched and only CI reports it. Criterion 4's refutation covers "malformed, duplicate", so the same commit is refused. Nothing says which, so whether a new held document can be committed without a correct header — the most common way a header gets written wrong — is left to the implementer. | deepseek-v4.1-flash | in spec | — |
| S-21 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criterion 7 against the third [DETAIL] of Open decisions ("A missing runtime is a hook execution failure, reported by the hook rather than treated as a measurement result") | A host without `python3` or PyYAML has two outcomes and the spec states neither exit status. Reading (a), the measurement cannot run, so criterion 7 governs: reason on standard error, commit allowed, index untouched. Reading (b), the [DETAIL] calls it a hook execution failure, and a failing pre-commit hook is a non-zero exit: every commit on that host is refused, including in a kit copy that carried the script but not its dependency. The two sentences are both in the spec and point opposite ways; the [DETAIL] names no exit code and criterion 7's refutation list does not mention the runtime at all. | deepseek-v4.1-flash | in spec | — |
| S-22 | MAJOR | SPEC | base | `spec.md`, criteria 3 and 8; criterion 3's refutation ("a different working file is changed") | Criterion 8 constrains the index only; criterion 3 makes the hook write working files, and nothing says when. Input: two fully staged held documents with stale dates, the first stamped, the second raising CannotStamp. The index is restored to the user's staging as criterion 8 demands, but the first document's working copy already carries today's date — a modification the user never made, now showing as dirty, and criterion 3's refutation does not cover it because that file did match its staged version. Whether working-copy writes are deferred until every stamp has succeeded, or done per document, is a decision a builder must invent and a test must pin; the spec's all-or-nothing sentence is written for the index alone. | deepseek-v4.1-flash | in spec | — |
| S-23 | MAJOR | SPEC | base | `spec.md`, criterion 9 and the fourth [DETAIL] ("The tracked `.beads/hooks/pre-commit` invokes `scripts/hooks/stamp_staged.py` outside the managed section so installation and regeneration retain the invocation"); `research.md` "What is unclear" item 4; Definition of Done's file list | Criterion 9 asserts as settled what research records as unknown: whether `bd hooks install` preserves content beside its managed section is undocumented in the tree, and the [DETAIL] states that it does, so the whole installation story rests on an unverified premise with no fallback if regeneration drops the line. Criterion 9 also cannot go red inside the declared scope: the temporary-repository tests cannot run `bd hooks install` (it needs the Dolt tracker), and a regeneration simulated by copying the tracked file passes whether or not the real installer preserves anything. Meanwhile the Definition of Done's file list names no installer file, so a change that only edits `.beads/hooks/pre-commit` keeps every gate green while a real reinstall silently removes the invocation. | deepseek-v4.1-flash | in spec | — |
| S-24 | MINOR | SPEC | base | `spec.md`, criterion 3 ("reports that it was left unchanged") against criteria 4 (path and reason) and 7 (standard error) | Criteria 4 and 7 name the channel and the content of their messages; criterion 3 names neither a stream nor a required content for its notice, though its refutation turns on one being emitted ("left unchanged without a notice"). A test for criterion 3 must therefore invent where to look and what counts as present, and an implementation writing the notice to stdout passes the same test as one writing it to stderr. | deepseek-v4.1-flash | in spec | — |

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1344 files, 6321 commits, 12 rules.

Stage-2 call, 2026-11-30: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1344 files, 6322 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-11-30

Spec fingerprint: sha256:003ca7a37c9d925a964397335859e39998366668da21b91c8ae22766a9a8c701

Spec review commit: c4f99079f6a642126bde02d58f25f2bb3112c7f3

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-25 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criteria 1 and 6 ("staged added or modified held document") | The spec does not say which status a moved or copied held document has. Under rename detection, which `git diff --cached` uses by default, a `git mv` of a held document shows as `R` (rename), so it is neither added nor modified. Archiving `plans/changes/<x>/` to `plans/changes/archive/…` is that case. (a) Read in Git's status terms, only `A` and `M` are stamped. The moved document then commits with its old date, and the gate turns red: the gate reads history `--no-renames` (`scripts/check_frontmatter_current.py:201`) and dates the new path by the move commit, which is today. (b) Read the way the gate sees it, without rename detection, a move is a deletion plus an addition, so every moved held document gets today's date. Copies (`C`) and type changes (`T`) raise the same question. The same `git mv` commits stale under (a) and stamped under (b). | Opus | in spec | — |
| S-26 | MAJOR | SPEC | base | `spec.md`, criterion 1 ("any Git commit") and criterion 12 | The spec does not say what "staged added or modified" is compared against when a commit is not a plain child of HEAD. (i) Finishing a conflicted merge with `git commit` or `git merge --continue` runs pre-commit. Compared with HEAD, every held document the other side changed counts as modified, and the hook would stamp all of them to today. The gate dates those documents by their own non-merge commits (`git log --no-merges`, `scripts/check_frontmatter_current.py:9-11`), so they need no stamp. The merge commit would then carry stamp-only edits to documents nobody touched in it, and this branch already contains `Merge origin/main` commits. (ii) After local midnight, `git commit --amend` can have an empty staged diff against HEAD, yet the amended commit gets a new committer date, so documents changed in the original commit go stale. The spec does not say whether merge conclusions are stamped, or whether amends are covered or are a stated limit. The implementer would have to invent both. | Opus | in spec | — |
| S-27 | MAJOR | SPEC | base | `spec.md`, criteria 2, 3, 8 and 13 ("the index", "the stamped index remains in place") | The criteria assume a single index. For `git commit -a`, `git commit -i <paths>` and `git commit <paths>` (`--only`), Git runs pre-commit with `GIT_INDEX_FILE` pointing at a lock file or temporary index, not at `.git/index`. With `--only`, Git writes the unstamped blob into the real index before the hook runs. After a successful commit, the real index therefore still holds the old date, and `git status` shows a staged change that undoes the stamp. With `-a`, `-i` and `--only`, a later abort throws the lock away, so criterion 13 cannot hold unless the hook also writes the real index. The spec does not say which index the hook writes in these modes, or whether criteria 3 and 13 apply to them. | Opus | in spec | — |
| S-28 | MAJOR | SPEC | base | `spec.md`, criteria 7 and 8 | Criterion 8 says what happens to the index and working files after a stamping or validation failure. It does not say whether the commit is then refused or let through. Criterion 7's list of "cannot run" conditions is open-ended ("including"). That leaves the implementer to sort conditions such as these: an unreadable or malformed `provenance.yaml`, where the gate raises `CannotMeasure` (`scripts/check_frontmatter_current.py:119-128`); a repository with no HEAD yet (`:95`); a failed `git hash-object` or `git update-index`, or an existing `index.lock`; or a worktree whose branch has no `scripts/hooks/stamp_staged.py` while it runs a hook shared through another checkout's `core.hooksPath`. If such a failure lets the commit through, a stale document commits and criterion 1 is refuted. If it refuses, the hook blocks a commit because it could not run itself, which S-5 rules out. | Opus | in spec | — |
| S-29 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criteria 9 and 14 ("the pre-commit hook") | Two different files can be "the pre-commit hook". (a) The tracked `.beads/hooks/pre-commit`, which Git runs through `core.hooksPath`. This follows the committed LANE SETUP block in `.beads/hooks/post-checkout`. The call line is committed; after `bd hooks install` rewrites the file, the installer repairs a tracked file and leaves a working-tree diff; and the check can run in CI on that file. (b) The hook installed in the configured hooks directory (`core.hooksPath` or `.git/hooks/pre-commit`). This is local to each machine, no committed file carries the call line, and in a CI checkout the check finds no hook to inspect. The two readings change different files and give a different CI verdict. | Opus | in spec | — |
| S-30 | MAJOR | SPEC | base | `spec.md`, criteria 9 and 14, Definition of Done ("Updated hook and installer") | The research says no repository-owned hook installer exists; `tools/beads/install.sh` installs only the `bd` binary. Yet the Definition of Done speaks of an "updated" installer. The spec names neither the installer's entry point nor what triggers it. It is open whether the documented fresh-clone path (`tools/beads/install.sh && tools/bd bootstrap --yes`) and `bd hooks install` run it automatically, or a person has to run a separate command after every regeneration. The second option brings back the remembering the Problem section sets out to remove. The criterion-14 check is just as unplaced: a `decisions/gates.yaml` gate, `make verify`, or a manual command, whether it blocks, and what it reports when no pre-commit hook is installed at all. A gate entry would touch `decisions/gates.yaml`, `.github/workflows/ci.yml` and `docs/governance/gate-catalog.md`, and none of them is in the Definition of Done file list. | Opus | in spec | — |
| S-31 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md`, criterion 5 against criteria 4 and 13 | The spec does not say whether stamping runs before or after the Beads section, and the two orders give different results. (a) Before: a stamp refusal (criterion 4) exits before `bd hooks run pre-commit` runs. Criterion 5's refutation "tracker execution is skipped" then counts every refused commit as a failure. (b) After: a tracker failure (`exit $_bd_exit`, `.beads/hooks/pre-commit:34`) leaves the documents unstamped. The tracker step also runs for commits the stamp then refuses, and a tracker failure can never be criterion 13's "aborted for another reason after stamping". The same no-frontmatter commit passes criterion 5 under (b) and fails it under (a). | Opus | in spec | — |
| S-32 | MAJOR | SPEC | base | `spec.md`, criterion 11 ("its installation dependencies") | The spec does not list the installation dependencies, so the refutation "lacks a required script or installer" cannot be tested. `scripts/kit/manifest.yaml` marks `.beads/` (`:416`) and `tools/` (`:425`) as `bestand` (they stay in this repository). So the pre-commit hook that would carry the call line, and the `tools/bd` entry point, do not travel into a kit copy. The spec does not say whether a kit instance must end up with a working stamping hook or only carry the script and installer. A kit copy that has `scripts/hooks/stamp_staged.py` but no hook calling it passes under one reading and fails under the other. | Opus | in spec | — |
| S-33 | MINOR | SPEC | base | `spec.md`, Terms ("Held document"), criteria 6 and 12 | The spec does not say which `provenance.yaml` decides whether a path is held when the map itself is staged with changed `paths:` or `excluded:`, or differs between the working file, the index and HEAD. The gate reads the working file (`load_map`, `scripts/check_frontmatter_current.py:119-121`), while criterion 12 binds the hook to staged content. With the working-file map, a commit that adds a held prefix lands with the newly held documents unstamped, or stamps documents the committed map no longer holds. With the staged map, the hook disagrees with a gate run over the same working tree. | Opus | in spec | — |

Stage-2 call, 2026-11-30: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1344 files, 6324 commits, 12 rules.

Stage-2 call, 2026-11-30: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1344 files, 6326 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +37 -1
> - `plans/changes/commit-hook-stamp/plan.md` +15 -15
> - `scripts/ci_gates.py` +10 -0
> - `scripts/hooks/install_stamp_hook.py` +131 -0
> - `scripts/hooks/stamp_staged.py` +422 -0
> - `tests/test_commit_hook_stamp.py` +923 -0
> - `tools/bd` +31 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/hooks/stamp_staged.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> scripts/hooks/install_stamp_hook.py:112:9: PTH101 `os.chmod()` should be replaced by `Path.chmod()`
>     |
> 110 |         path.parent.mkdir(parents=True, exist_ok=True)
> 111 |         path.write_text(text, encoding="utf-8")
> 112 |         os.chmod(path, 0o755)
>     |         ^^^^^^^^ PTH101
> 113 |     except OSError as exc:
> 114 |         print(f"{LABEL}: {path} cannot be written ({exc})", file=sys.stderr)
>     |
>
> tests/test_commit_hook_stamp.py:438:5: F841 Local variable `doc` is assigned to but never used
>     |
> 436 |     log = tmp_path / "bd.log"
> 437 |     log.write_text("", encoding="utf-8")
> 438 |     doc = _write(repo, "docs/tracked.md", _doc("2020-01-01", body="tracker\n"))
>     |     ^^^ F841
> 439 |     _git(repo, "add", "-A")
> 440 |     env = _env_with(bd_dir, BD_LOG=str(log), BD_DOC="docs/tracked.md", BD_TODAY=_today_iso())
>     |
>     = help: Remove assignment to unused variable `doc`
>
> tests/test_commit_hook_stamp.py:770:22: ARG005 Unused lambda argument: `today`
>     |
> 768 |         module.gate,
> 769 |         "stamped",
> 770 |         lambda text, today: text.replace("updated: 2020-01-01", "updated: not-a-date"),
>     |                      ^^^^^ ARG005
> 771 |     )
> 772 |     err = io.StringIO()
>     |
>
> Found 3 errors.
> No fixes available (1 hidden fix can be enabled with the `--unsafe-fixes` option).
> ```

Stage-2 call, 2026-11-30: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1347 files, 6335 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/commit-hook-stamp/plan.md` +15 -15
> - `scripts/hooks/install_stamp_hook.py` +19 -11
> - `scripts/hooks/stamp_staged.py` +6 -1
> - `tests/test_commit_hook_stamp.py` +22 -8
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> <frozen importlib._bootstrap>:488: in _call_with_frames_removed
>     ???
> scripts/hooks/stamp_staged.py:102: in <module>
>     @dataclass
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/dataclasses.py:1275: in dataclass
>     return wrap(cls)
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/dataclasses.py:1265: in wrap
>     return _process_class(cls, init, repr, eq, order, unsafe_hash,
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/dataclasses.py:983: in _process_class
>     and _is_type(type, cls, dataclasses, dataclasses.KW_ONLY,
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> annotation = 'str', cls = <class '_stamp_hook_4475473920._Stamp'>
> a_module = <module 'dataclasses' from '/opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/dataclasses.py'>
> a_type = <dataclasses._KW_ONLY_TYPE object at 0x1096f5cd0>
> is_type_predicate = <function _is_kw_only at 0x109729f80>
>
>     def _is_type(annotation, cls, a_module, a_type, is_type_predicate):
>         # Given a type annotation string, does it refer to a_type in
>         # a_module?  For example, when checking that annotation denotes a
>         # ClassVar, then a_module is typing, and a_type is
>         # typing.ClassVar.
>     
>         # It's possible to look up a_module given a_type, but it involves
>         # looking in sys.modules (again!), and seems like a waste since
>         # the caller already knows a_module.
>     
>         # - annotation is a string type annotation
>         # - cls is the class that this annotation was found in
>         # - a_module is the module we want to match
>         # - a_type is the type in that module we want to match
>         # - is_type_predicate is a function called with (obj, a_module)
>         #   that determines if obj is of the desired type.
>     
>         # Since this test does not do a local namespace lookup (and
>         # instead only a module (global) lookup), there are some things it
>         # gets wrong.
>     
>         # With string annotations, cv0 will be detected as a ClassVar:
>         #   CV = ClassVar
>         #   @dataclass
>         #   class C0:
>         #     cv0: CV
>     
>         # But in this example cv1 will not be detected as a ClassVar:
>         #   @dataclass
>         #   class C1:
>         #     CV = ClassVar
>         #     cv1: CV
>     
>         # In C1, the code in this function (_is_type) will look up "CV" in
>         # the module and not find it, so it will not consider cv1 as a
>         # ClassVar.  This is a fairly obscure corner case, and the best
>         # way to fix it would be to eval() the string "CV" with the
>         # correct global and local namespaces.  However that would involve
>         # a eval() penalty for every single field of every dataclass
>         # that's defined.  It was judged not worth it.
>     
>         match = _MODULE_IDENTIFIER_RE.match(annotation)
>         if match:
>             ns = None
>             module_name = match.group(1)
>             if not module_name:
>                 # No module name, assume the class's module did
>                 # "from dataclasses import InitVar".
> >               ns = sys.modules.get(cls.__module__).__dict__
> E               AttributeError: 'NoneType' object has no attribute '__dict__'. Did you mean: '__dir__'?
>
> /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/dataclasses.py:749: AttributeError
> =========================== short test summary info ============================
> FAILED tests/test_commit_hook_stamp.py::test_post_stamp_validation_blocks_invalid_result
> FAILED tests/test_commit_hook_stamp.py::test_worktree_stamp_respects_partial_staging
> FAILED tests/test_commit_hook_stamp.py::test_installed_and_regenerated_hook_stamps
> FAILED tests/test_commit_hook_stamp.py::test_future_threshold_matches_currency_gate
> FAILED tests/test_commit_hook_stamp.py::test_later_commit_abort_keeps_stamp
> FAILED tests/test_commit_hook_stamp.py::test_commit_stamps_staged_held_documents
> FAILED tests/test_commit_hook_stamp.py::test_unsafe_header_blocks_commit_with_diagnostic
> FAILED tests/test_commit_hook_stamp.py::test_partial_staging_preserves_index_content
> FAILED tests/test_commit_hook_stamp.py::test_later_failure_preserves_entire_index
> 9 failed, 6 passed in 3.34s
> ```

Stage-2 call, 2026-11-30: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1347 files, 6337 commits, 12 rules.

Stage-2 call, 2026-12-01: implement · attempt 1 · route flash · endpoint glm-coding-plan · model glm-5.3-flash · leak check clean over 1344 files, 6345 commits, 12 rules.

> Attempt 1 (flash) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +49 -1
> - `plans/changes/commit-hook-stamp/plan.md` +16 -16
> - `scripts/hooks/install_stamp_hook.py` +125 -0
> - `scripts/hooks/stamp_staged.py` +452 -0
> - `tests/test_commit_hook_stamp.py` +715 -0
> - `tools/bd` +23 -1
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/hooks/install_stamp_hook.py`, `tests/test_commit_hook_stamp.py`; ruff check left findings without a safe fix or a file that does not parse.
> - Runner cheap checks before post-run verification: `.venv/bin/ruff check` exited 1
> tests/test_commit_hook_stamp.py:70:10: ARG001 Unused function argument: `repo`
>    |
> 70 | def _env(repo: Path, **extra: str) -> dict[str, str]:
>    |          ^^^^ ARG001
> 71 |     env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
> 72 |     env["GIT_CONFIG_GLOBAL"] = "/dev/null"
>    |
>
> tests/test_commit_hook_stamp.py:213:5: PTH107 `os.remove()` should be replaced by `Path.unlink()`
>     |
> 211 |     shutil.copy(repo / "docs/movable.md", repo / "docs/copied.md")  # a copy is an addition
> 212 |     _git(repo, "mv", "docs/movable.md", "docs/moved.md")  # a move is an addition (--no-renames)
> 213 |     os.remove(repo / "docs/tc.md")  # symlink to regular file: a type change is a modification
>     |     ^^^^^^^^^ PTH107
> 214 |     _write(repo, "docs/tc.md", tc)
> 215 |     _git(repo, "add", "-A")
>     |
>
> Found 2 errors.
> ```

Stage-2 call, 2026-12-01: implement · attempt 2 · route flash-repair · endpoint glm-coding-plan · model glm-5.3-flash · reason first Flash post-run check failed · leak check clean over 1347 files, 6346 commits, 12 rules.

> Attempt 2 (flash-repair) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `plans/changes/commit-hook-stamp/plan.md` +15 -15
> - `tests/test_commit_hook_stamp.py` +4 -4
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> E           AssertionError: docs/nofm.md
> E           assert 'docs/nofm.md' in 'Traceback (most recent call last):\n  File "/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypi...\' (/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/datetime.py)\n'
> E            +  where 'Traceback (most recent call last):\n  File "/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypi...\' (/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/datetime.py)\n' = CompletedProcess(args=['git', '-C', '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytes...' (/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/datetime.py [… 12 characters left out …]
>
> tests/test_commit_hook_stamp.py:334: AssertionError
> _________________ test_deleted_and_nonheld_paths_are_untouched _________________
> [gw2] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/commit-hook-stamp/.venv/bin/python3
>
> tmp_path = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4439/popen-gw2/test_deleted_and_nonheld_paths0')
>
>     def test_deleted_and_nonheld_paths_are_untouched(tmp_path):
>         repo = _repo(tmp_path)
>         _write(repo, "docs/none/x.md", _doc())
>         _write(repo, "docs/archive/a.md", _doc())
>         _write(repo, "notes.txt", "text\n")
>         _git(repo, "add", "-A")
>         _git(repo, "commit", "-m", "more setup")
>         _install_hook(repo)
>         _git(repo, "rm", "docs/base.md")
>         _write(repo, "docs/none/x.md", _doc(body="changed\n"))
>         _write(repo, "docs/archive/a.md", _doc(body="arc\n"))
>         _write(repo, "notes.txt", "changed\n")
>         _git(repo, "add", "-A")
> >       erg = _git(repo, "commit", "-m", "deletion and neighbors")
>
> tests/test_commit_hook_stamp.py:396: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> repo = PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4439/popen-gw2/test_deleted_and_nonheld_paths0/repo')
> env_extra = None, check = True
> args = ('commit', '-m', 'deletion and neighbors')
> erg = CompletedProcess(args=['git', '-C', '/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytes...' (/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/datetime.py)\n')
>
>     def _git(
>         repo: Path,
>         *args: str,
>         env_extra: dict[str, str] | None = None,
>         check: bool = True,
>     ) -> subprocess.CompletedProcess[str]:
>         erg = subprocess.run(
>             [
>                 "git",
>                 "-C",
>                 str(repo),
>                 "-c",
>                 "user.name=t",
>                 "-c",
>                 "user.email=t@example.invalid",
>                 "-c",
>                 "commit.gpgsign=false",
>                 *args,
>             ],
>             capture_output=True,
>             text=True,
>             check=False,
>             env=_env(**(env_extra or {})),
>             timeout=120,
>         )
>         if check and erg.returncode != 0:
> >           raise AssertionError(f"git {' '.join(args)} failed ({erg.returncode}): {erg.stderr.strip()}")
> E           AssertionError: git commit -m deletion and neighbors failed (1): Traceback (most recent call last):
> E             File "/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-4439/popen-gw2/test_deleted_and_nonheld_paths0/repo/scripts/hooks/stamp_staged.py", line 48, in <module>
> E               from datetime import UTC, date, datetime, timedelta
> E           ImportError: cannot import name 'UTC' from 'datetime' (/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework/Versions/3.9/lib/python3.9/datetime.py)
>
> tests/test_commit_hook_stamp.py:109: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_commit_hook_stamp.py::test_measurement_refusal_warns_and_preserves_index
> FAILED tests/test_commit_hook_stamp.py::test_post_stamp_validation_blocks_invalid_result
> FAILED tests/test_commit_hook_stamp.py::test_commit_stamps_staged_held_documents
> FAILED tests/test_commit_hook_stamp.py::test_later_failure_preserves_entire_index
> FAILED tests/test_commit_hook_stamp.py::test_partial_staging_preserves_index_content
> FAILED tests/test_commit_hook_stamp.py::test_future_threshold_matches_currency_gate
> FAILED tests/test_commit_hook_stamp.py::test_worktree_stamp_respects_partial_staging
> FAILED tests/test_commit_hook_stamp.py::test_beads_hook_still_runs_and_propagates_failure
> FAILED tests/test_commit_hook_stamp.py::test_later_commit_abort_keeps_stamp
> FAILED tests/test_commit_hook_stamp.py::test_current_checkpoint_stamp_is_unchanged
> FAILED tests/test_commit_hook_stamp.py::test_unsafe_header_blocks_commit_with_diagnostic
> FAILED tests/test_commit_hook_stamp.py::test_deleted_and_nonheld_paths_are_untouched
> 12 failed, 3 passed in 1.14s
> ```

Stage-2 call, 2026-12-01: implement · attempt 3 · route stage-1 · endpoint claude-code-plan · model claude-sonnet-5-5 · reason two Flash post-run checks failed · leak check clean over 1347 files, 6346 commits, 12 rules.

> Attempt 3 (stage-1) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +3 -3
> - `scripts/hooks/install_stamp_hook.py` +6 -3
> - `scripts/hooks/stamp_staged.py` +157 -159
> - `tests/test_commit_hook_stamp.py` +153 -33
>
> Diagnostics:
> ````text
> - Runner format before post-run verification: ruff changed `scripts/hooks/stamp_staged.py`.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: `tools/bd` is an input kind the targeted selector does not cover
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 102 lines of this gate left out …]
> ........................................................................ [ 94%]
> ........................................................................ [ 95%]
> ........................................................................ [ 96%]
> ........................................................................ [ 97%]
> ........................................................................ [ 98%]
> ........................................................................ [ 99%]
> .................................................                        [100%]
> =================================== FAILURES ===================================
> ___________________ test_all_third_party_imports_are_guarded ___________________
> [gw3] darwin -- Python 3.12.15 /Users/mikypiky/coding-harness/.claude/worktrees/commit-hook-stamp/.venv/bin/python3
>
>     def test_all_third_party_imports_are_guarded() -> None:
>         files = sorted(SCRIPTS.rglob("*.py"))
>         assert SCRIPTS / "kit" / "probe.py" in files, "the scan must reach nested directories"
>         importing: list[str] = []
>         unguarded: list[str] = []
>         acting_first: list[str] = []
>         for path in files:
>             source = path.read_text(encoding="utf-8")
>             tree = ast.parse(source)
>             if any(_third_party(node) for node in ast.walk(tree) if isinstance(node, ast.stmt)):
>                 importing.append(path.relative_to(REPO_ROOT).as_posix())
>             name = path.relative_to(REPO_ROOT).as_posix()
>             if name in NOT_GUARDED:
>                 continue
>             unguarded += [f"{name}:{line} {dependency}" for line, dependency in unguarded_imports(source)]
>             if path != GUARD:
>                 acting_first += [f"{name}:{line}" for line in effects_before_guard(source)]
>         assert "scripts/harness.py" in importing and "scripts/omnigent_policy.py" in importing, importing
>         assert not unguarded, "third-party import without an earlier `import venv_guard`: " + ", ".join(unguarded)
> >       assert not acting_first, "statement with an effect before the guard (a restart would repeat it): " + ", ".join(
>             acting_first
>         )
> E       AssertionError: statement with an effect before the guard (a restart would repeat it): scripts/hooks/stamp_staged.py:52, scripts/hooks/stamp_staged.py:53
> E       assert not ['scripts/hooks/stamp_staged.py:52', 'scripts/hooks/stamp_staged.py:53']
>
> tests/test_venv_guard.py:249: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   /Users/mikypiky/coding-harness/.claude/worktrees/commit-hook-stamp/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=60608) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   /Users/mikypiky/coding-harness/.claude/worktrees/commit-hook-stamp/tests/test_stage2.py:28797: DeprecationWarning: This process (pid=60588) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_venv_guard.py::test_all_third_party_imports_are_guarded - A...
> 1 failed, 7591 passed, 17 skipped, 6 warnings in 1085.31s (0:18:05)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 71315 earlier lines left out …]
> tests/fixtures/research_refs/plan-prompt-d862bc2.md:85:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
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
> tools/claude-code/README.md:27:81 error MD013/line-length Line length [Expected: 80; Actual: 180]
> tools/claude-code/README.md:28:81 error MD013/line-length Line length [Expected: 80; Actual: 115]
> tools/claude-code/README.md:30:81 error MD013/line-length Line length [Expected: 80; Actual: 124]
> tools/claude-code/README.md:31:81 error MD013/line-length Line length [Expected: 80; Actual: 106]
> tools/claude-code/README.md:40:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:40:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:40:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:42:81 error MD013/line-length Line length [Expected: 80; Actual: 442]
> tools/claude-code/README.md:43:81 error MD013/line-length Line length [Expected: 80; Actual: 163]
> tools/claude-code/README.md:44:81 error MD013/line-length Line length [Expected: 80; Actual: 126]
> tools/claude-code/README.md:45:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:46:81 error MD013/line-length Line length [Expected: 80; Actual: 167]
> tools/claude-code/README.md:47:81 error MD013/line-length Line length [Expected: 80; Actual: 155]
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 113]
> tools/claude-code/README.md:71:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:136:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:136:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:136:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:137:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:138:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:139:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> ````

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model hy4-flash-free · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.5 · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model hy3 · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.5-pro · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model hy4-preview · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model kimi-k2.7-code · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model deepseek-v4-pro · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model step-5-preview · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model glm-5.3 · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model grok-4.7 · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model qwen3.8-max · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: prepare-loop · endpoint opencode-go · model kimi-k3 · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1347 files, 6349 commits, 12 rules.

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1347 files, 6349 commits, 12 rules.

## Orchestrator hand finish — 2026-12-01

The implement run of 2026-12-01 ended with all three attempts rejected: attempts 1 and 2 (GLM Flash) failed ruff and the targeted checks, attempt 3 (Sonnet) failed the full `make verify` only on `tests/test_venv_guard.py` (path setup before the venv guard in `scripts/hooks/stamp_staged.py`). The orchestrator kept attempt 3 and fixed that line (8743860d; full `make verify` green afterwards). The runner's sandbox cannot write `.beads/hooks/`, `scripts/kit/manifest.yaml` or the repository's own hook, so the wiring the spec and `docs/WORKFLOW.md` describe is the orchestrator's hand step after review-loop round 1: the installer wrote the call block into the tracked `.beads/hooks/pre-commit` (before the Beads section), the kit manifest lists both scripts, `test_tracked_hook_calls_the_stamp` checks the real tracked hook in `make verify`, the kit test uses the real manifest rules, the installer refuses a truncated block instead of deleting to the end of the file and writes without the Python 3.10-only `newline=` argument, and the doctrine states only what the tree does (loop rows L1-1..L1-4, L1-10..L1-15).

Stage-2 call, 2026-12-01: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1347 files, 6370 commits, 12 rules.

> Attempt 1 (codex) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `scripts/check_frontmatter_current.py` +2 -2
> - `scripts/hooks/stamp_staged.py` +43 -19
> - `tests/test_commit_hook_stamp.py` +50 -2
>
> Diagnostics:
> ```text
> - lifecycle fields: plans/changes/commit-hook-stamp/plan.md, plans/changes/commit-hook-stamp/spec.md — unchanged
> - Runner format before post-run verification: ruff changed no file.
> - Runner verification scope: targeted verification, not the full `make verify`; result: green; test files `tests/test_check_adr_answers.py`, `tests/test_commit_hook_stamp.py`, `tests/test_frontmatter_current.py`, `tests/test_harness_decide_adr.py`, `tests/test_harness_time_log.py`, `tests/test_run_report.py`, `tests/test_templates.py`, `tests/test_venv_guard.py`; extra ruff targets none beyond the cheap checks; gates `plans-registry` (block), `docs-links` (report), `frontmatter-current` (block), `dangling-beads` (block), `decision-continuity` (block), `adr-answers` (block), `interview-minimums` (block), `question-context` (block), `criterion-ledger` (block), `research-handoff` (block), `markdownlint` (report); reported without blocking: `docs-links` exited 1, `markdownlint` exited 1; a fresh full `make verify` is still required before phase 6
> - L1-16: tests/test_commit_hook_stamp.py::test_staged_map_uses_currency_loader: pytest ended 0 on the baseline's code; red first needs exit 1 with an assertion failure or pytest's own failed outcome; the recorded outcome: the named test passed; no selected call failed
> - the attempt's protected answer is saved at /Users/mikypiky/coding-harness/.git/worktrees/commit-hook-stamp/stage2/attempts/commit-hook-stamp/attempt-1-20261201T064046591176Z-e49a6ca2.md
> ```

Stage-2 call, 2026-12-01: repair · attempt 2 · route codex-repair · endpoint openai-codex · model gpt-6.1-terra · reason first Codex post-run check failed · leak check clean over 1347 files, 6370 commits, 12 rules.

Runner restoration, 2026-12-01: repair · attempt 2 · route codex-repair — lifecycle fields: plans/changes/commit-hook-stamp/plan.md, plans/changes/commit-hook-stamp/spec.md — unchanged

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1347 files, 6372 commits, 12 rules.

Stage-2 call, 2026-12-01: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1347 files, 6380 commits, 12 rules.

Runner restoration, 2026-12-01: repair · attempt 1 · route codex — lifecycle fields: plans/changes/commit-hook-stamp/plan.md, plans/changes/commit-hook-stamp/spec.md — unchanged
