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

Stage-2 call, 2026-12-01: review-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1347 files, 6389 commits, 12 rules.

Stage-2 call, 2026-12-01: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1347 files, 6389 commits, 12 rules.

## Phase 6 — Codex, 2026-12-01

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | base | `scripts/hooks/install_stamp_hook.py::has_invocation` | If the hook replaces the stamping command with an `echo` line containing `stamp_staged.py \|\| exit 1`, the check treats it as an invocation. `make verify` can pass even though commits never run stamping. [Criterion 14] | Codex | fixed — tests/test_commit_hook_stamp.py::test_echo_does_not_count_as_stamp_invocation | — |
| P6-2 | MINOR | SPEC | base | `scripts/hooks/stamp_staged.py::_staged_map`, `main` | If the staged map has a required prefix but the repository contains no held documents, stamping exits successfully without reporting that the held set is empty. The commit remains unchanged, but the required diagnostic is missing. [Criterion 7] | Codex | fixed — tests/test_commit_hook_stamp.py::test_empty_held_documents_reports_measurement_refusal | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_commit_hook_stamp.py::test_staged_map_uses_currency_loader — fault: reads the working-copy provenance map instead of the staged map — catches without switch: yes; the assertion compares the result with the staged map, so the same faulty implementation fails without the switch.

Reviewed commit: 6899db232d4bf15dc35079be010dd75b4001fb03

Phase 6 verdict: codex 01a230b2-2ba8-73d1-ab7b-dbba89f70d85, 2026-12-01
Reviewer session: codex 01a230b2-2ba8-73d1-ab7b-dbba89f70d85 — a fresh session reviewed: no phase-2a session was recorded

## Phase 4b — loop rows, released 2026-12-01

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test | Phase 6 |
|---|---|---|---|---|---|---|---|---|---|
| L1-1 | BLOCKER | SPEC | base | `.beads/hooks/pre-commit` (unchanged by this diff), `.beads/hooks/post-checkout` LANE SETUP block, `docs/WORKFLOW.md:2391-2396` | The change promises that a commit stamps its staged held documents, and nothing in the tree calls the script. The tracked hook still ends with the Beads section only; `.beads/hooks/post-checkout` runs `make venv`, `tools/pi/install.sh`, a yaml import and a Pi version check and never calls `scripts/hooks/install_stamp_hook.py`. The only path that adds the call is `tools/bd` after `bootstrap`/`hooks install`, so a fresh clone, a lane worktree and every existing checkout have no stamping call, and the tracked file committed by this change lacks it too (the installer would have to dirty it on every run). Criteria 1 and 9 are not delivered; the feature is inert as shipped. | deepseek-v4.1-flash | fixed — orchestrator hand edit 00f4bb03: the installer wrote the call block into the tracked .beads/hooks/pre-commit, before the Beads section | no | disagree — The tracked hook contains the stamping call before the Beads section. |
| L1-2 | MAJOR | SPEC | base | `tests/test_commit_hook_stamp.py:568` and `:789`, `Makefile:18-22`, criterion 14 | Criterion 14 demands a blocking `make verify` check that fails on the tracked hook without the invocation. None exists: the Makefile is untouched, `test_installation_check_reports_missing_invocation` runs `install_stamp_hook.py --check` against a temporary directory, and `test_installed_and_regenerated_hook_stamps` reads the real tracked hook only to reuse its Beads section — it never asserts that the checkout's own hook names the stamp. A run against the repository as it stands would report the call missing, yet `make verify` stays green, which is precisely the state this change leaves behind. | deepseek-v4.1-flash | fixed — orchestrator hand edit 00f4bb03: test_tracked_hook_calls_the_stamp checks the real tracked hook in make verify | no | disagree — `test_tracked_hook_calls_the_stamp` checks the tracked hook, and the test suite runs under `make verify`. |
| L1-3 | MAJOR | SPEC | base | `tests/test_commit_hook_stamp.py:686-721`, `scripts/kit/manifest.yaml`, criterion 11 | Criterion 11 says the assembled kit includes both scripts. The manifest is unchanged (no entry for `scripts/hooks/`), and the test fabricates the claim: it monkeypatches `probe.regeln` to append the two manifest rules and `probe.getrackte_dateien` to report the two files as tracked, then asserts the assembly copied what the fake inventory produced. It passes with the manifest untouched and cannot fail if a kit copy never receives the scripts, so the only evidence for criterion 11 is a test of its own mock; the comment at `:690-692` admits it is a stand-in for an edit that is not in this change. | deepseek-v4.1-flash | fixed — orchestrator hand edit 00f4bb03: scripts/kit/manifest.yaml lists both scripts; the kit test reads the real manifest rules | no | disagree — The manifest contains both entries, and the test reads the real manifest rules. |
| L1-4 | MAJOR | MAINT | base | `docs/WORKFLOW.md:2391-2402` | The new doctrine states four things as fact that this tree does not do: the call line is "committed in the tracked hook" (it is not), "the LANE SETUP block of `.beads/hooks/post-checkout` calls it" (it does not), "a blocking check in `make verify` reports the tracked hook without the line" (no such check), and "A kit copy carries both scripts (`scripts/kit/manifest.yaml`)" (the manifest is unchanged). A maintainer reading the section believes the hook runs on every commit and is policed by verification; neither is true, and the failure surfaces only as silently stale documents. | deepseek-v4.1-flash | fixed — orchestrator hand edit 00f4bb03: docs/WORKFLOW.md states only what the tree does | no | disagree — The tracked hook, verification test, and manifest entries exist; the current documentation does not claim that lane setup calls the installer. |
| L1-5 | MINOR | MAINT | base | `scripts/hooks/stamp_staged.py:118-136` | The test seam `STAMP_STAGED_TODAY` and `STAMP_STAGED_UTC_TODAY` is honoured unconditionally by the production hook: any value that parses as an ISO date silently replaces the host clock in every commit made in that environment, with no warning and no way to tell the committer the date was overridden, while a parse failure only warns. An exported variable kept around for tests, or inherited by CI, therefore stamps a wrong `updated:` into a commit and the currency gate reports it afterwards — the failure this change exists to remove, re-entered through an unguarded seam. | deepseek-v4.1-flash | fixed — tests/test_commit_hook_stamp.py::test_clock_override_requires_test_marker | yes — tests/test_commit_hook_stamp.py::test_clock_override_requires_test_marker | disagree — Clock overrides require `STAMP_STAGED_TEST_CLOCK=1`; otherwise they are ignored with a warning. |
| L1-6 | MINOR | MAINT | base | `scripts/hooks/stamp_staged.py:363-372`, `tests/test_commit_hook_stamp.py:341` | A held path whose staged blob is a symlink is always refused: the script reads the staged blob (the link target string), gets `no-frontmatter` and blocks the commit, and the test at `:341` pins that behaviour for an added `docs/link.md`. The currency gate classifies the same path differently — `held_files` keeps any path with `is_file()` and `read_updated` reads through the link — so a symlink to a current document is refused by the hook while the gate reports nothing, and a commit that adds a link together with its target cannot be made at all. The change claims one classification with the gate; this input has two. | deepseek-v4.1-flash | fixed — tests/test_commit_hook_stamp.py::test_current_staged_symlink_follows_gate | yes — tests/test_commit_hook_stamp.py::test_current_staged_symlink_follows_gate | disagree — The implementation resolves staged symlinks and permits a link to a current target. |
| L1-7 | MAJOR | SPEC | impl | `docs/WORKFLOW.md`, "The commit hook stamps held documents" | The new section states three things as present fact that this change does not contain: that the tracked `.beads/hooks/pre-commit` calls `scripts/hooks/stamp_staged.py` (that file is absent from the diff, and the call line cannot already exist in the merge base since this change introduces it), that a blocking check in `make verify` reports the tracked hook without the line (no `Makefile` and no `scripts/ci_gates.py` change), and that a kit copy carries both scripts through `scripts/kit/manifest.yaml` (the manifest is not in the diff either). `plan.md` steps 4 and 5 assign all three to later orchestrator edits, yet the text reads "Since 2026-12-01 … calls …", so the documentation promises an installation that is not in the tree and the shipped change is inert. | mimo-v2.6-flash | rejected — Same finding as L1-4, fixed there by hand. |  | disagree — The tracked hook and manifest are in the diff, and the test suite supplies the blocking check. |
| L1-8 | MAJOR | SPEC | impl | tests/test_commit_hook_stamp.py | The test carrying spec criterion 11 fakes both halves of the condition it must prove: it monkeypatches `probe.regeln` to append the two manifest entries and also monkeypatches `probe.getrackte_dateien` to a hard-coded four-file inventory (its own comment calls both "stand-ins … that come out" once the manifest is edited). Whatever `scripts/kit/manifest.yaml` actually declares, the test passes, so criterion 11's refutation "the assembled kit lacks either script" can never go red in `make verify` — while this diff indeed leaves `scripts/kit/manifest.yaml` unedited although the Definition of Done requires it to move in the same pull request. | mimo-v2.6-flash | rejected — Same finding as L1-3, fixed there by hand. |  | disagree — The test reads the actual manifest rules before assembling the selected files. |
| L1-9 | MAJOR | SPEC | impl | tests/test_commit_hook_stamp.py | No test inspects the repository's own tracked hook: the installation check runs `--check` only against a synthetic hook under `tmp_path`, and `test_installed_and_regenerated_hook_stamps` runs the installer over a copy of the real hook, so it passes whether or not the invocation exists in `.beads/hooks/pre-commit`. In this diff that file carries no invocation and neither `Makefile` nor `scripts/ci_gates.py` changed, so the promised blocking check in `make verify` does not exist and criterion 14's own refutation — verification passes for the tracked hook without that invocation — is exactly the current state of the head. | mimo-v2.6-flash | rejected — Same finding as L1-2, fixed there by hand. |  | disagree — `test_tracked_hook_calls_the_stamp` inspects the tracked hook directly. |
| L1-10 | MAJOR | MAINT | base | `scripts/hooks/install_stamp_hook.py` (`_write_atomic`); `tools/bd` | `_write_atomic` calls `Path.write_text(text, encoding="utf-8", newline="\n")`, an argument Python added in 3.10, and the installer has no version guard — while `stamp_staged.py` deliberately survives an old interpreter. The diff's own diagnostics (`findings.md`, attempts 2 and 3) show the host's hook-time `python3` is 3.9 (`Python3.framework/Versions/3.9/.../datetime.py`), so the first repair dies with `TypeError` instead of installing; `tools/bd` then takes its installer-failure branch, which either aborts the documented fresh-clone prerequisite `tools/bd bootstrap --yes` or, if `die` is not a function defined earlier in `tools/bd`, prints "die: not found" and exits 0, swallowing the failure — both contradicting the file's own comment that a missing installer or interpreter only warns. | mimo-v2.6-flash | fixed — orchestrator hand edit 00f4bb03: _write_atomic writes through Path.open(newline=), valid before Python 3.10 | no | disagree — The current installer uses `Path.open`, not `Path.write_text`, with `newline`. |
| L1-11 | MAJOR | MAINT | base | `scripts/hooks/install_stamp_hook.py` (`with_stamp_block`, truncated-block branch) | When the hook holds a `# --- BEGIN STAMP STAGED v1 ---` marker without its END marker, `with_stamp_block` executes `lines[start:] = BLOCK_LINES`, deleting every line from BEGIN to the end of the file — and the Beads managed section sits after that block, so one damaged line turns an idempotent "repair" into silent destruction of the protected tracker section: the resulting hook exits 0 and never runs the tracker. That is the exact loss the spec's Protected areas exist to prevent, the branch's own comment anticipates a truncated block, and no test covers it. | mimo-v2.6-flash | fixed — orchestrator hand edit 00f4bb03: a BEGIN block without END is refused, never deleted to the end of the file | no | disagree — A truncated block raises `ValueError` rather than deleting the following section. |
| L1-12 | MAJOR | MAINT | base | `scripts/hooks/stamp_staged.py:52-54`; `plans/changes/commit-hook-stamp/plan.md` "Time used"; `findings.md` attempt 3 | Nothing in the change attests a green run of the code: `plan.md`'s Time used ends with all three implement attempts marked rejected and no accepted attempt after them, and the last recorded verification (attempt 3) is "1 failed, 7591 passed" — `test_venv_guard::test_all_third_party_imports_are_guarded` failing on `scripts/hooks/stamp_staged.py:52,53`, "statement with an effect before the guard (a restart would repeat it)". The file still performs a side effect before its guard (`sys.path.insert(...)` at line 52 precedes `import venv_guard` at line 54), and the recorded diffs (+422, then +6 −1, then +157 −159) leave 425 lines where the tree now holds 448, so the file was edited after that failing run with no record of a re-run — the head may still be red on exactly the blocking gate the runner last reported. | mimo-v2.6-flash | fixed — orchestrator hand edit 00f4bb03: findings.md "Orchestrator hand finish — 2026-12-01" records the kept attempt and the green make verify | no | disagree — A historical failed attempt does not establish that the current code or verification is failing. |
| L1-13 | MAJOR | SPEC | base | `docs/WORKFLOW.md`, new section "The commit hook stamps held documents" | The section states as current fact wiring that no file in this change contains: the tracked `.beads/hooks/pre-commit` with the stamping call, the `.beads/hooks/post-checkout` LANE SETUP call, the `scripts/kit/manifest.yaml` entries for both scripts, and the `Makefile` blocking check appear in none of the files of the diff, so the document is false until the deferred orchestrator step lands and a reader of this change alone cannot reconcile it with the code. | glm-5.3-flash | rejected — duplicate of L1-4: fixed there by hand (00f4bb03) | | disagree — The tracked hook and manifest entries are present, and the current documentation does not claim a lane-setup call. |
| L1-14 | MAJOR | MAINT | base | `tests/test_commit_hook_stamp.py::test_installed_and_regenerated_hook_stamps` and `::test_installation_check_reports_missing_invocation` | No test pins the real tracked hook: the first test writes the tracked hook's content, then runs the installer before asserting the invocation, so the installer supplies the line and the test passes even when the actual `.beads/hooks/pre-commit` never gained it; the second only exercises the installer's `--check` against a temporary root, so a real tracked hook without the call passes the whole suite and the make-verify-level refusal the change promises is never exercised against the file users commit with. | glm-5.3-flash | rejected — duplicate of L1-2: fixed there by hand (00f4bb03) | | disagree — `test_tracked_hook_calls_the_stamp` checks the actual tracked hook. |
| L1-15 | MAJOR | MAINT | base | `tests/test_commit_hook_stamp.py::test_kit_contains_staged_stamp_script` | The kit test monkeypatches both the manifest rules (`probe.regeln`) and the tracked inventory (`probe.getrackte_dateien`) with stand-in lists that already contain the two new scripts, so the assembled kit includes them by construction; the real `scripts/kit/manifest.yaml` without the entries keeps verification green and the criterion's refutation (assembled kit lacks a script) can never fire against reality, as the test's own comment admits. | glm-5.3-flash | rejected — duplicate of L1-3: fixed there by hand (00f4bb03) | | disagree — The test uses the real manifest rules; only the file inventory is substituted. |
| L1-16 | MAJOR | MAINT | base | `scripts/hooks/stamp_staged.py`, `_staged_map` | The hook parses `provenance.yaml` with a second, weaker parser — manual `paths:`/`excluded:` shape checks, no schema version or rule-field validation — instead of importing the currency gate's own loader, so the hook and the gate can disagree about the same map file (one accepts what the other refuses or holds differently); the one-definition promise of the change covers classification only, not the held-set definition. | glm-5.3-flash | fixed — tests/test_commit_hook_stamp.py::test_staged_map_uses_currency_loader | yes — tests/test_commit_hook_stamp.py::test_staged_map_uses_currency_loader | disagree — `_staged_map` calls the currency gate’s `load_map` with the staged text. |
| L1-17 | MINOR | MAINT | base | `scripts/hooks/stamp_staged.py`, `_clocks` | The stamp reads `STAMP_STAGED_TODAY` and `STAMP_STAGED_UTC_TODAY` from the live process environment outside tests; any exported value in a user or CI environment silently changes every stamp the hook writes, and post-stamp validation compares against the same tampered clock so it cannot detect the tampering, leaving only a stderr warning. | glm-5.3-flash | rejected — Same finding as L1-5, taken there. |  | disagree — The overrides are ignored unless the explicit test-clock marker is set. |
| L1-18 | MINOR | MAINT | base | `scripts/hooks/stamp_staged.py`, `_selected` | The `MERGE_HEAD` read (`read_text(encoding="utf-8")`) is unguarded; an unreadable or non-UTF-8 merge-head file escapes as an unhandled exception, the hook dies through a traceback, and the commit is refused without the path, reason and fix diagnostic the refusal contract requires, instead of the warn-and-continue path the surrounding code uses for every other unreadable input. | glm-5.3-flash | fixed — tests/test_commit_hook_stamp.py::test_unreadable_merge_head_refuses_with_diagnostic | yes — tests/test_commit_hook_stamp.py::test_unreadable_merge_head_refuses_with_diagnostic | disagree — The current code catches read and decoding errors and reports the path and fix. |
| L2-1 | MAJOR | SPEC | base | `plans/changes/commit-hook-stamp/spec.md` criterion 9; `.beads/hooks/post-checkout`; `docs/WORKFLOW.md` "Installation" | Criterion 9 says the installer must ensure the hook call "when bootstrap, hook installation **or lane setup** installs or reinstalls repository Beads hooks", and `decisions.md` S-30 states that "the LANE SETUP block of .beads/hooks/post-checkout … call[s] it". The diff never touches `.beads/hooks/post-checkout`: its `_lane_setup()` runs `make venv`, the pi install and two version checks, and no line anywhere in the repository calls `scripts/hooks/install_stamp_hook.py` except `tools/bd`. A lane whose hook was regenerated by `bd hooks install` outside `tools/bd` (the post-checkout path being exactly such a lane setup) therefore keeps a stamp-less hook, and `docs/WORKFLOW.md`, which the change also edits, describes installation with only `tools/bd` — so the shipped doctrine and the shipped spec now disagree about who repairs the hook. | qwen3.8-flash | fixed — orchestrator hand edit 61dcaa7a: decisions.md S-30 amended — lane setup installs no Beads hooks, the call line is tracked; criterion 9 holds through tools/bd | no | disagree — The criterion applies when lane setup installs or reinstalls Beads hooks; the cited lane setup does neither. |
| L2-2 | MAJOR | MAINT | base | scripts/hooks/stamp_staged.py; scripts/check_frontmatter_current.py | A staged `provenance.yaml` whose `paths:` list is only partly malformed makes every commit in the repository fail with a Python traceback instead of the warn-and-pass the criterion demands. `_staged_map` refuses only when **no** rule is a mapping with `frontmatter: required`; a mixed map such as `paths: ["docs/", {prefix: plans/, frontmatter: required}]`, or a rule `{frontmatter: required}` without a `prefix`, passes that guard and then reaches `currency.is_held`, which does `str(p.get("prefix",""))` in the filter but `p["prefix"]` inside `max(...)` — a plain string item raises `AttributeError` and a prefix-less dict raises `KeyError`. Neither is caught: the only handlers in `main()` wrap the measuring block, and the loop over `held` has none, so the exception escapes `sys.exit(main())`, the hook exits 1, and every commit that touches any document is refused. Criterion 7 lists "unreadable or malformed staged provenance" among the conditions that must "exit zero, report the reason on standard error and leave the index and working files unchanged", and `test_measurement_refusal_warns_and_preserves_index` only uses the wholly-broken map (`paths: [ broken`), which `load_map` rejects before `is_held` is reached. | qwen3.8-flash | fixed — tests/test_commit_hook_stamp.py::test_partly_malformed_map_warns_and_preserves_index | yes — tests/test_commit_hook_stamp.py::test_partly_malformed_map_warns_and_preserves_index | disagree — `_staged_map` now rejects each malformed path rule before calling `is_held`. |
| L2-3 | MAJOR | MAINT | base | scripts/hooks/stamp_staged.py; tests/test_commit_hook_stamp.py | A held symlink whose resolved target is not itself held can never be committed. The branch resolves the link through the staged index, reads the target's `updated:`; when the value is not a date in the current window it checks `if target in held` — where `held` is the set of paths *this commit* changes that are held — and otherwise appends `"{path}: link target needs a stamp — commit refused; fix: stage the target"`. For `docs/link.md -> ../README.md`, or a link to a target under a `frontmatter: none` prefix, the target is never in `held` however often the user stages it, so the named fix cannot clear the refusal; the only escape is deleting the link or adding frontmatter to a document the map does not hold. Spec criterion 4 does not name the symlink case, `docs/WORKFLOW.md`'s "What refuses the commit" list does not either, and the only symlink test covers the passing branch (target already current), so nothing in the change pins or documents this dead end. | qwen3.8-flash | fixed — tests/test_commit_hook_stamp.py::test_nonheld_symlink_target_can_commit | yes — tests/test_commit_hook_stamp.py::test_nonheld_symlink_target_can_commit | disagree — The current symlink branch permits a target that is not held. |
| L2-4 | MINOR | MAINT | base | scripts/hooks/stamp_staged.py; scripts/check_frontmatter_current.py | For a staged held document with an unreadable `updated:` the refusal prints `fix: python3 scripts/check_frontmatter_current.py --stamp` (`currency.FIX_COMMAND`). That command measures the whole working tree and stamps every held document reported MISSING, STALE, FUTURE or UNREADABLE — hundreds of files in this repository — to repair the one line the commit refused, and the user must then unstage all of them. The hook already holds the exact single-line repair (`currency.stamped(text, today)` is computed a few lines later for the other classes), so a per-file fix could be named; as written, the "applicable fix" criterion 4 promises invites a repository-wide edit into a one-document commit. | qwen3.8-flash | fixed — tests/test_commit_hook_stamp.py::test_unreadable_date_suggests_only_manual_fix | yes — tests/test_commit_hook_stamp.py::test_unreadable_date_suggests_only_manual_fix | disagree — The current diagnostic directs the user to edit the header by hand. |
| L2-5 | MINOR | SPEC | base | `plans/changes/commit-hook-stamp/spec.md` "Definition of Done"; `Makefile`; `scripts/kit/manifest.yaml` | The Definition of Done says "The tracked hook and lane setup, `tools/bd`, `Makefile`, … move in the same pull request", and its last bullet asks a reviewer to check that list against the pull request's files. The pull request moves no `Makefile` and no lane-setup file: criterion 14's blocking check is `tests/test_commit_hook_stamp.py::test_tracked_hook_calls_the_stamp`, picked up only because `make test` globs `tests/`, and `scripts/kit/manifest.yaml` keeps `tests/` in the `bestand` group (line 413) — the new test file is not among the enumerated `tests/test_*.py` rules, so it does not travel. Either the DoD's file list or the placement of the check is wrong; today a reader of the DoD looks for a Makefile change that the change deliberately does not make. | qwen3.8-flash | fixed — orchestrator hand edit 61dcaa7a: the Definition of Done lists the files the change moves (no Makefile, no lane setup) | no | disagree — The current Definition of Done does not require the Makefile or lane-setup file to change. |
| L2-6 | MINOR | MAINT | base | tools/bd | The wrapper repairs the hook only when the verb is literally the first argument: `bootstrap/*` and `hooks/install` are matched against `$1/$2`. `tools/bd -C /path/to/repo hooks install`, or any bd global option placed before the verb, falls to `exec "$BD_BIN" "$@"` and silently skips the installer, with no message — the same regeneration the block exists to survive. Every other guard in the file warns on the path it takes; this one is invisible, and no test covers an option-bearing invocation. | qwen3.8-flash | fixed — tests/test_commit_hook_stamp.py::test_wrapper_installs_after_global_options | yes — tests/test_commit_hook_stamp.py::test_wrapper_installs_after_global_options | disagree — The wrapper parses the cited global option before locating the verb, and a test covers it. |
| L2-7 | MINOR | MAINT | base | tests/test_commit_hook_stamp.py | The test named for the staged-map rule cannot distinguish a staged read from a working-copy read: it writes the new `provenance.yaml`, runs `git add`, and then compares `stamp._staged_map(...)` with `currency.load_map(repo)`, which reads the working file — the two are byte-identical, so an implementation that measured the working copy passes. The run's own log records exactly this (`L1-16: pytest ended 0 on the baseline's code`). The behavior it is supposed to pin is covered only by a sub-case inside `test_post_stamp_validation_blocks_invalid_result`; as written the test adds no red-capable evidence and its name claims coverage it does not provide. | qwen3.8-flash | fixed — guard test — tests/test_commit_hook_stamp.py::test_staged_map_uses_currency_loader | yes — guard test — tests/test_commit_hook_stamp.py::test_staged_map_uses_currency_loader | disagree — The current test changes the working map after staging and compares against the staged map. |
| L2-8 | MINOR | MAINT | base | scripts/hooks/install_stamp_hook.py | The temporary file is `target.name + ".stamp-new"` — a fixed name with no process id, and no cleanup on failure: if `handle.write`, `tmp.chmod` or `tmp.replace` raises, the half-written `.beads/hooks/pre-commit.stamp-new` stays in the tracked hook directory, where `git status --untracked-files=all` reports it and the runner's `checkpoint` refuses the attempt with "the runner checkpoint left a dirty worktree". Two concurrent installs also collide on the same name. The function further forces mode 0o755 on every write and, when `.beads/hooks/pre-commit` does not exist, creates it from a bare `#!/usr/bin/env sh` plus the stamp block — a pre-commit hook that runs the stamp and never calls the tracker. | qwen3.8-flash | fixed — tests/test_commit_hook_stamp.py::test_installer_cleans_unique_temporary_on_failure | yes — tests/test_commit_hook_stamp.py::test_installer_cleans_unique_temporary_on_failure | agree |
| L3-1 | MAJOR | MAINT | diff | tools/bd:67-81 | The hand\|rolled loop that finds the verb only knows four value\|taking flags (`-C\|--db\|--actor\|--lock-timeout`) and treats every other `-*` token as a single flag (`i+=1`). If a maintainer adds a new global flag that takes a space\|separated value (e.g. `--config /path`), the parser skips the flag but treats the value as the verb — so `tools/bd --config /path bootstrap --yes` falls into the `exec` branch and the stamp installer never runs. Criterion 9 promises the installer runs after every `bootstrap` and `hooks install`; a new global flag silently defeats it. The coupling is not documented in the wrapper's comment or in `docs/WORKFLOW.md`, so the next maintainer has no signal to update both places. | qwen3.7-plus | rejected — The loop names the value-taking global flags of the pinned bd version; a bd upgrade that adds one is a change to tools/bd anyway (the pin moves in the same file). A speculative future flag is no fault of this change. |  | disagree — The example depends on a hypothetical new option; no current failing invocation is identified. |
| L3-2 | MINOR | MAINT | diff | scripts/hooks/stamp_staged.py:344-348 | The symlink\|target loop reads the blob with `cat-file blob` and decodes it with `os.fsdecode(link.stdout)`. `link.stdout` is the raw blob bytes; `os.fsdecode` uses `sys.getfilesystemencoding()` with the platform error handler. On a Linux host whose filesystem encoding is not UTF\|8 (e.g. `LANG=C`, ASCII with surrogateescape), a symlink target that is valid UTF\|8 in the blob but contains bytes outside ASCII is decoded with surrogate escapes; the subsequent `posixpath.normpath` / `posixpath.join` produces a path containing surrogates, which `subprocess.run` then re\|encodes with the same lossy codec. The resolved path therefore depends on the hook host's locale even though the symlink target is committed in UTF\|8 — a maintainer debugging a commit refusal on a C\|locale CI host would not see the encoding as the cause, and the diagnostic names the path, not the decode mismatch. | qwen3.7-plus | rejected — os.fsdecode uses surrogateescape on POSIX, so a non-UTF-8 link target decodes without error and round-trips; the hook then classifies the path as the currency gate does. |  | disagree — Filesystem decoding with surrogate escapes preserves undecodable bytes when they are re-encoded; it is not lossy in the described case. |

Rounds run: 3

Record digest: sha256:5860a5a7cc445d09f66befb87bb9298689fb76a099123fe2a66ae3502e9125d7

Record identity: sha256:5a1b9eed5f33adc6891d1f12388c40944fc37bf43106a93691c6c51de9ce63cd

Loop state: {"availability": {"checked_at": "2026-12-01T01:37:20+00:00", "failed": {"deepseek-v4-pro": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "glm-5.3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "grok-4.7": "pi call failed: exit 1: opencode-go API error (403): {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "hy4-flash-free": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Model hy4-flash-free isn't included in OpenCode Go. See the models it includes at https://opencode.ai/console/go.\"}", "hy4-preview": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "kimi-k2.7-code": "pi call failed: exit 1: 400: {\"type\":\"server_error\",\"message\":\"Upstream request failed: Model is unavailable.\"}", "kimi-k3": "pi call failed: exit 1: 403: {\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}", "mimo-v2.5": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5 has been deprecated.\"}", "mimo-v2.5-pro": "pi call failed: exit 1: 410: {\"type\":\"ModelDeprecated\",\"message\":\"Model mimo-v2.5-pro has been deprecated.\"}", "qwen3.8-max": "pi call failed: exit 1: 403 {\"type\":\"error\",\"error\":{\"type\":\"permission_error\",\"message\":\"Model access is disabled. Change model access at https://opencode.ai/console/org_01M4B95TJJFHPCVG762QQEEA05/go.\"}}"}, "reachable": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "skipped": {"beam-free": "a paid model; the free class does not admit it", "glm-5.2": "absent from the fresh provider catalog", "hy4": "not admitted; data terms have not been read", "muse-spark-1.2-contributor": "not admitted; data terms have not been read", "muse-spark-1.3-contributor": "not admitted; data terms have not been read", "qwen4-max": "not admitted; data terms have not been read"}, "slow": {}, "terms_skipped": ["gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 \"thinking.type.enabled is not supported for this model; use thinking.type.adaptive\" (a Pi adapter setting, bead coding-harness-36za evidence))", "gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 \"Model access is disabled\")", "gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again)", "kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))", "beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30))"], "terms_warnings": []}, "consumed": ["flash", "rung:qwen3.8-flash", "rung:qwen3.7-plus"], "free": {"billing": "not measured: pi.dev is a live catalog, not a billing statement", "catalog": [{"model": "beam-free", "provider": "opencode"}, {"model": "big-pickle", "provider": "opencode"}, {"model": "claude-fable-5", "provider": "opencode"}, {"model": "claude-fable-5-1", "provider": "opencode"}, {"model": "claude-fable-5-2", "provider": "opencode"}, {"model": "claude-haiku-4-5", "provider": "opencode"}, {"model": "claude-haiku-5-5", "provider": "opencode"}, {"model": "claude-opus-4-5", "provider": "opencode"}, {"model": "claude-opus-4-6", "provider": "opencode"}, {"model": "claude-opus-4-7", "provider": "opencode"}, {"model": "claude-opus-4-8", "provider": "opencode"}, {"model": "claude-opus-5", "provider": "opencode"}, {"model": "claude-opus-5-5", "provider": "opencode"}, {"model": "claude-sonnet-4-5", "provider": "opencode"}, {"model": "claude-sonnet-4-6", "provider": "opencode"}, {"model": "claude-sonnet-5", "provider": "opencode"}, {"model": "claude-sonnet-5-5", "provider": "opencode"}, {"model": "deepseek-v4-pro", "provider": "opencode"}, {"model": "deepseek-v4.1-flash", "provider": "opencode"}, {"model": "deepseek-v4.1-flash-free", "provider": "opencode"}, {"model": "flint-40b-free", "provider": "opencode"}, {"model": "gemini-3-flash", "provider": "opencode"}, {"model": "gemini-3.1-pro", "provider": "opencode"}, {"model": "gemini-3.5-flash", "provider": "opencode"}, {"model": "gemini-3.5-flash-lite", "provider": "opencode"}, {"model": "gemini-3.6-flash", "provider": "opencode"}, {"model": "gemini-3.7-flash", "provider": "opencode"}, {"model": "gemini-3.8-flash", "provider": "opencode"}, {"model": "gemini-4-argon", "provider": "opencode"}, {"model": "gemini-4-carbon", "provider": "opencode"}, {"model": "gemini-4-hydrogen", "provider": "opencode"}, {"model": "gemini-4-neon", "provider": "opencode"}, {"model": "glm-5", "provider": "opencode"}, {"model": "glm-5.1", "provider": "opencode"}, {"model": "glm-5.2", "provider": "opencode"}, {"model": "glm-5.3", "provider": "opencode"}, {"model": "glm-5.3-flash", "provider": "opencode"}, {"model": "glm-5.3-flash-free", "provider": "opencode"}, {"model": "gpt-5", "provider": "opencode"}, {"model": "gpt-5-codex", "provider": "opencode"}, {"model": "gpt-5-nano", "provider": "opencode"}, {"model": "gpt-5.1", "provider": "opencode"}, {"model": "gpt-5.1-codex", "provider": "opencode"}, {"model": "gpt-5.1-codex-max", "provider": "opencode"}, {"model": "gpt-5.1-codex-mini", "provider": "opencode"}, {"model": "gpt-5.2", "provider": "opencode"}, {"model": "gpt-5.2-codex", "provider": "opencode"}, {"model": "gpt-5.3-codex", "provider": "opencode"}, {"model": "gpt-5.4", "provider": "opencode"}, {"model": "gpt-5.4-mini", "provider": "opencode"}, {"model": "gpt-5.4-nano", "provider": "opencode"}, {"model": "gpt-5.4-pro", "provider": "opencode"}, {"model": "gpt-5.5", "provider": "opencode"}, {"model": "gpt-5.5-pro", "provider": "opencode"}, {"model": "gpt-5.6-luna", "provider": "opencode"}, {"model": "gpt-5.6-sol", "provider": "opencode"}, {"model": "gpt-5.6-terra", "provider": "opencode"}, {"model": "gpt-6-astra", "provider": "opencode"}, {"model": "gpt-6-luna", "provider": "opencode"}, {"model": "gpt-6-sol", "provider": "opencode"}, {"model": "gpt-6.1-sol", "provider": "opencode"}, {"model": "gpt-6.2-astra", "provider": "opencode"}, {"model": "gpt-6.2-sol", "provider": "opencode"}, {"model": "grok-4.5", "provider": "opencode"}, {"model": "grok-4.6", "provider": "opencode"}, {"model": "grok-4.7", "provider": "opencode"}, {"model": "grok-build-0.1", "provider": "opencode"}, {"model": "hy4-flash-free", "provider": "opencode"}, {"model": "iceman-free", "provider": "opencode"}, {"model": "inkling-2-small-free", "provider": "opencode"}, {"model": "kimi-k2.5", "provider": "opencode"}, {"model": "kimi-k2.6", "provider": "opencode"}, {"model": "kimi-k2.7-code", "provider": "opencode"}, {"model": "kimi-k3", "provider": "opencode"}, {"model": "longcat-2.5-free", "provider": "opencode"}, {"model": "mimo-v2.6-flash-free", "provider": "opencode"}, {"model": "minimax-m2.5", "provider": "opencode"}, {"model": "minimax-m2.7", "provider": "opencode"}, {"model": "minimax-m3", "provider": "opencode"}, {"model": "mistral-large-4", "provider": "opencode"}, {"model": "muse-ember-1.0", "provider": "opencode"}, {"model": "muse-spark-1.2", "provider": "opencode"}, {"model": "muse-spark-1.3", "provider": "opencode"}, {"model": "muse-wonder-1.0", "provider": "opencode"}, {"model": "nemotron-3.5-lightning-free", "provider": "opencode"}, {"model": "nemotron-3.5-super-vl-free", "provider": "opencode"}, {"model": "qwen3.5-plus", "provider": "opencode"}, {"model": "qwen3.6-plus", "provider": "opencode"}, {"model": "qwen3.8-flash", "provider": "opencode"}, {"model": "qwen3.8-max", "provider": "opencode"}, {"model": "tidepool-alpha-free", "provider": "opencode"}, {"model": "beam-free", "provider": "opencode-go"}, {"model": "claude-haiku-5-5", "provider": "opencode-go"}, {"model": "deepseek-v4-pro", "provider": "opencode-go"}, {"model": "deepseek-v4.1-flash", "provider": "opencode-go"}, {"model": "gemini-4-argon", "provider": "opencode-go"}, {"model": "glm-5.2", "provider": "opencode-go"}, {"model": "glm-5.3", "provider": "opencode-go"}, {"model": "glm-5.3-flash", "provider": "opencode-go"}, {"model": "gpt-5.6-luna", "provider": "opencode-go"}, {"model": "gpt-6-luna", "provider": "opencode-go"}, {"model": "grok-4.7", "provider": "opencode-go"}, {"model": "hy3", "provider": "opencode-go"}, {"model": "hy4", "provider": "opencode-go"}, {"model": "hy4-flash-free", "provider": "opencode-go"}, {"model": "hy4-preview", "provider": "opencode-go"}, {"model": "iceman-contributor-free", "provider": "opencode-go"}, {"model": "kimi-k2.7-code", "provider": "opencode-go"}, {"model": "kimi-k3", "provider": "opencode-go"}, {"model": "kimi-k3.1-pro", "provider": "opencode-go"}, {"model": "longcat-2.0", "provider": "opencode-go"}, {"model": "longcat-2.5-free", "provider": "opencode-go"}, {"model": "mimo-v2.5", "provider": "opencode-go"}, {"model": "mimo-v2.5-pro", "provider": "opencode-go"}, {"model": "mimo-v2.6-flash", "provider": "opencode-go"}, {"model": "mimo-v2.6-pro", "provider": "opencode-go"}, {"model": "minimax-m3", "provider": "opencode-go"}, {"model": "minimax-m3.1-flash", "provider": "opencode-go"}, {"model": "muse-spark-1.2-contributor", "provider": "opencode-go"}, {"model": "muse-spark-1.3-contributor", "provider": "opencode-go"}, {"model": "qwen3.7-plus", "provider": "opencode-go"}, {"model": "qwen3.8-flash", "provider": "opencode-go"}, {"model": "qwen3.8-max", "provider": "opencode-go"}, {"model": "qwen4-max", "provider": "opencode-go"}, {"model": "step-5-preview", "provider": "opencode-go"}], "checked_at": "2026-12-01T01:30:31+00:00", "dropped": {"beam-free": "a paid model; the free class does not admit it"}, "models_store": {"opencode-go": {"checkedAt": 1796088630739, "etag": "W/\"cc2f04cbfe8260c9f7e1aa3de29586be\"", "lastModified": 1795094589000, "models": [{"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "beam-free", "input": ["text"], "maxTokens": 131072, "name": "Beam Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"forceAdaptiveThinking": true, "supportsMidConvoEffort": true, "supportsTemperature": false}, "contextWindow": 1000000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.05, "cacheWrite": 0.625, "input": 0.5, "inputTokensAbove": 100000, "output": 2.5}]}, "id": "claude-haiku-5-5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "Claude Haiku 5.5", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"max": "max", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.022, "cacheWrite": 0, "input": 0.66, "output": 1.98}, "id": "deepseek-v4-pro", "input": ["text"], "maxTokens": 384000, "name": "DeepSeek V4 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": "max", "medium": null, "minimal": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "requiresReasoningContentOnAssistantMessages": true, "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true, "thinkingFormat": "deepseek"}, "contextWindow": 1000000, "cost": {"cacheRead": 0.003, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "deepseek-v4.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 384000, "name": "DeepSeek V4.1 Flash 1017", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "google-generative-ai", "baseUrl": "https://opencode.ai/inference/go/google/v1beta", "contextWindow": 1048576, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 2, "output": 10}, "id": "gemini-4-argon", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Gemini 4 Argon", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.26, "cacheWrite": 0, "input": 1.4, "output": 4.4}, "id": "glm-5.3", "input": ["text"], "maxTokens": 131072, "name": "GLM-5.3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.03, "cacheWrite": 0, "input": 0.15, "output": 0.5}, "id": "glm-5.3-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "GLM-5.3-Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "output": 1.2, "tiers": [{"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "inputTokensAbove": 272000, "output": 1.8}]}, "id": "gpt-5.6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-5.6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession", "supportsAdditionalTools": true, "supportsMidConvoSystemMessages": true}, "contextWindow": 1050000, "cost": {"cacheRead": 0.01, "cacheWrite": 0.125, "input": 0.1, "output": 0.5, "tiers": [{"cacheRead": 0.02, "cacheWrite": 0.25, "input": 0.2, "inputTokensAbove": 272000, "output": 0.75}]}, "id": "gpt-6-luna", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "GPT-6 Luna", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": "none", "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 500000, "cost": {"cacheRead": 0.5, "cacheWrite": 0, "input": 2, "output": 6, "tiers": [{"cacheRead": 1, "cacheWrite": 0, "input": 4, "inputTokensAbove": 200000, "output": 12}]}, "id": "grok-4.7", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 500000, "name": "Grok 4.7", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 256000, "cost": {"cacheRead": 0.035, "cacheWrite": 0, "input": 0.14, "output": 0.58}, "id": "hy3", "input": ["text"], "maxTokens": 128000, "name": "Hy3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "hy4-flash-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Hy4 flash Free", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1024000, "cost": {"cacheRead": 0.042, "cacheWrite": 0, "input": 0.834, "output": 2.501}, "id": "hy4-preview", "input": ["text"], "maxTokens": 64000, "name": "Hy4 preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": null, "max": null, "medium": null, "minimal": null, "off": "none", "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "iceman-contributor-free", "input": ["text"], "maxTokens": 131072, "name": "Iceman Contributor Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 262144, "cost": {"cacheRead": 0.19, "cacheWrite": 0, "input": 0.95, "output": 4}, "id": "kimi-k2.7-code", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Kimi K2.7 Code", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.3, "cacheWrite": 3, "input": 3, "output": 15}, "id": "kimi-k3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": null, "low": null, "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsMidConvoSystemMessages": true, "supportsMidConvoToolAdditions": true, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.2, "cacheWrite": 2, "input": 2, "output": 10}, "id": "kimi-k3.1-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 1048576, "name": "Kimi K3.1 Pro", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": null, "minimal": null, "off": null, "xhigh": null}, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.006, "cacheWrite": 0, "input": 0.3, "output": 1.2}, "id": "longcat-2.0", "input": ["text"], "maxTokens": 131072, "name": "LongCat-2.0", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0, "cacheWrite": 0, "input": 0, "output": 0}, "id": "longcat-2.5-free", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "LongCat 2.5 Free", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.5", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 128000, "name": "MiMo V2.5", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.5-pro", "input": ["text"], "maxTokens": 128000, "name": "MiMo V2.5 Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.0028, "cacheWrite": 0, "input": 0.14, "output": 0.28}, "id": "mimo-v2.6-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1048576, "cost": {"cacheRead": 0.003625, "cacheWrite": 0, "input": 0.435, "output": 0.87}, "id": "mimo-v2.6-pro", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiMo-V2.6-Pro", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.06, "cacheWrite": 0, "input": 0.3, "output": 1.2, "tiers": [{"cacheRead": 0.12, "cacheWrite": 0, "input": 0.6, "inputTokensAbove": 512000, "output": 2.4}]}, "id": "minimax-m3", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "MiniMax-M3", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.015, "cacheWrite": 0, "input": 0.15, "output": 0.6}, "id": "minimax-m3.1-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 512000, "name": "MiniMax M3.1 Flash", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": "max", "medium": "medium", "minimal": null, "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.2-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.2 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "openai-responses", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"sessionAffinityFormat": "openai-nosession"}, "contextWindow": 1048576, "cost": {"cacheRead": 0.002, "cacheWrite": 0, "input": 0.1, "output": 0.2}, "id": "muse-spark-1.3-contributor", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Muse Spark 1.3 Contributor", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": "minimal", "off": null, "xhigh": "xhigh"}, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.04, "cacheWrite": 0.5, "input": 0.4, "output": 1.6, "tiers": [{"cacheRead": 0.12, "cacheWrite": 1.5, "input": 1.2, "inputTokensAbove": 256000, "output": 4.8}]}, "id": "qwen3.7-plus", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Qwen3.7 Plus", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "compat": {"allowEmptySignature": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.016, "cacheWrite": 0.2, "input": 0.15, "output": 0.47}, "id": "qwen3.8-flash", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Flash", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.25, "cacheWrite": 2.5, "input": 2, "output": 6}, "id": "qwen3.8-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 131072, "name": "Qwen3.8 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "anthropic-messages", "baseUrl": "https://opencode.ai/inference/go/anthropic", "contextWindow": 1000000, "cost": {"cacheRead": 0.075, "cacheWrite": 1.875, "input": 1.5, "output": 4.5}, "id": "qwen4-max", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 262144, "name": "Qwen4 Max", "provider": "opencode-go", "reasoning": true, "type": "chat"}, {"api": "openai-completions", "baseUrl": "https://opencode.ai/inference/go/openai/v1", "compat": {"maxTokensField": "max_tokens", "supportsDeveloperRole": false, "supportsStore": false, "supportsStrictMode": true}, "contextWindow": 1000000, "cost": {"cacheRead": 0.1, "cacheWrite": 0, "input": 1, "output": 2.7}, "id": "step-5-preview", "input": ["text", "image"], "inputLimits": {"images": {"resize": {"jpegQuality": 80, "maxBytes": 4718592, "maxHeight": 2000, "maxWidth": 2000}}}, "maxTokens": 65536, "name": "Step 5 Preview", "provider": "opencode-go", "reasoning": true, "thinkingLevelMap": {"high": "high", "low": "low", "max": null, "medium": "medium", "minimal": null, "off": null, "xhigh": null}, "type": "chat"}]}}, "notices": ["opencode-go/gemini-4-argon: wire api \"google-generative-ai\" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base"], "overlay": ["beam-free", "claude-haiku-5-5", "deepseek-v4-pro", "deepseek-v4.1-flash", "gemini-4-argon", "glm-5.3", "glm-5.3-flash", "gpt-5.6-luna", "gpt-6-luna", "grok-4.7", "hy3", "hy4", "hy4-flash-free", "hy4-preview", "iceman-contributor-free", "kimi-k2.7-code", "kimi-k3", "kimi-k3.1-pro", "longcat-2.0", "longcat-2.5-free", "mimo-v2.5", "mimo-v2.5-pro", "mimo-v2.6-flash", "mimo-v2.6-pro", "minimax-m3", "minimax-m3.1-flash", "muse-spark-1.2-contributor", "muse-spark-1.3-contributor", "qwen3.7-plus", "qwen3.8-flash", "qwen3.8-max", "qwen4-max", "step-5-preview"], "pi_version": "1.5.0", "rule": {"exclude": [{"date": "2026-11-13", "id": "longcat-2.5-free", "reason": "The maintainer took the longcat models out for good on 2026-11-13 (\"das scheint ein sehr langsames modell zu sein\"): longcat-2.0 timed out on all three online topics of that day's research swarm run; the free longcat id goes with it (bead coding-harness-363r.2)."}, {"date": "2026-10-17", "id": "step-5-preview-free", "reason": "In the freshly fetched opencode-go overlay, but every call fails with \"Upstream request failed: Model is unavailable\" (loop round 1 and the runner's probe, both 2026-10-17); excluding it saves a call that fails every time until the model is served."}, {"date": "2026-11-06", "id": "iceman-contributor-free", "reason": "New in the live Go catalog on 2026-11-06 and picked as the whole free swarm by prepare-loop; \"contributor\" ids on Go have meant that request data may be used for training, and the maintainer's decision of 2026-10-17 (question Q-12) keeps such models off. The Go page's privacy table, read 2026-11-06, confirms it: 'Iceman Contributor Free | Yes | Not ZDR'. A bridge until one central per-use-case model policy exists (bead coding-harness-k0ub with coding-harness-wq1m); maintainer, 2026-11-06, morning question Q-M9, option A."}, {"date": "2026-11-06", "id": "cat-jam-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it, so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}, {"date": "2026-11-06", "id": "longcat-2.5-preview-free", "reason": "New in the live Go catalog on 2026-11-06; the privacy table of the Go page (https://opencode.ai/docs/go, read 2026-11-06) does not list it (only LongCat-2.0), so its training and retention terms are unknown. Excluded until the page lists it as not training on request data; maintainer, 2026-11-06."}], "hinweis": "Class admission instead of individual declarations: every id this run's forced live catalog refresh finds under the provider, matching the suffix or an include, reviews the implementation diff with no tools (ADR 0021, decision 3). The retention and training terms of these ids are NOT read; this acceptance covers the diff-only review purpose alone \u2014 no paid model, no Zen id and no interactive session runs on it.", "id_suffix": "-free", "include": [], "input": "implementation-diff", "provider": "opencode-go"}, "selected": [], "source": "pi.dev"}, "paid": {"flash": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash"], "ladder": ["deepseek-v4.1-flash", "mimo-v2.6-flash", "glm-5.3-flash", "qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"], "rungs": ["qwen3.8-flash", "qwen3.7-plus", "minimax-m3.1-flash", "mimo-v2.6-pro", "minimax-m3", "step-5-preview"]}}

Kept from the loop record:

> Notice: free ids dropped: beam-free (a paid model; the free class does not admit it).
> Notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base.
> Notice: paid models skipped: gpt-6-luna (the model gpt-6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); claude-haiku-5-5 (the model claude-haiku-5-5 was skipped on 2026-11-06: Messages API measured 2026-11-06, but this model refuses Pi's request: 400 "thinking.type.enabled is not supported for this model; use thinking.type.adaptive" (a Pi adapter setting, bead coding-harness-36za evidence)); gpt-5.6-luna (the model gpt-5.6-luna was skipped on 2026-11-06: Responses API measured 2026-11-06 (grok-4.7), but this model answered 403 "Model access is disabled"); gemini-4-argon (the model gemini-4-argon was skipped on 2026-10-30: wire API not measured (the Go page names the Google endpoint; its measurement is bead coding-harness-twdu); the live catalog of 2026-11-08 lists gemini-4-argon again); kimi-k3.1-pro (the model kimi-k3.1-pro was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)); beam-free (the model beam-free was skipped on 2026-10-30: not in the live Go catalog (2026-10-30)).
> Notice: in the live catalog without a terms reading: hy4, muse-spark-1.2-contributor, muse-spark-1.3-contributor, qwen4-max.
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base
> Address notice: opencode-go/gemini-4-argon: wire api "google-generative-ai" has no recorded base; the record declares anthropic-messages, openai-completions, openai-responses; running on with the definition's own base

<!-- End of released loop record -->

Stage-2 call, 2026-12-01: review (loop marks) · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1347 files, 6389 commits, 12 rules.

Stage-2 call, 2026-12-01: repair · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1347 files, 6390 commits, 12 rules.

Runner restoration, 2026-12-01: repair · attempt 1 · route codex — lifecycle fields: plans/changes/commit-hook-stamp/plan.md, plans/changes/commit-hook-stamp/spec.md — unchanged

Stage-2 call, 2026-12-01: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1347 files, 6398 commits, 12 rules.

## Phase 6 — Codex, 2026-12-01

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| R-1 | MAJOR | SPEC | base | `scripts/hooks/stamp_staged.py` symlink handling | A staged held Markdown symlink whose target is outside the held prefixes is skipped, even when the target has no frontmatter or a stale date. The currency gate follows the symlink and checks its content, so the commit admits a staged held path that fails the applicable currency rules. [Criteria 1, 4, 12] | Codex | fixed — orchestrator hand edit b2ce9bf3: a held link is judged by its target's content whoever holds the target, as the gate does; a non-current non-held target refuses with the hand fix (test_held_symlink_to_a_nonheld_target_is_judged_like_the_gate) | no |
| R-2 | MAJOR | SPEC | base | `scripts/hooks/install_stamp_hook.py::has_invocation` | A hook containing the stamping command inside `if false; then ... fi` passes the installation check although the command never runs. Consequently, `make verify` can pass while commits receive no stamps. [Criterion 14] | Codex | fixed — orchestrator hand edit b2ce9bf3: second finding of P6-1's mechanism; has_invocation compares the canonical block byte for byte, and test_tracked_hook_calls_the_stamp commits through the real tracked hook | no |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_commit_hook_stamp.py::test_staged_map_uses_currency_loader — fault: reads the working `provenance.yaml` instead of the staged map — catches without switch: yes.

Reviewed commit: 34504900349f39d1b4f201d3b4d827ad87330f36

Phase 6 verdict: codex 01a230e8-b423-7213-a99c-67ddf9b82756, 2026-12-01
Reviewer session: codex 01a230e8-b423-7213-a99c-67ddf9b82756 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check

Stage-2 call, 2026-12-01: review · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1347 files, 6400 commits, 12 rules.

## Phase 6 — Codex, 2026-12-01

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| P6-1 | MAJOR | SPEC | impl | `scripts/hooks/install_stamp_hook.py::has_invocation` | A hook can contain the complete canonical stamping block inside `if false; then ... fi`. The check accepts the block byte for byte, but the shell never executes it, so `make verify` can pass while commits receive no stamps. The earlier fix checked for the canonical block; this nested-block case is new evidence that the check still fails open. [Criterion 14] | Codex | open | — |
| P6-2 | MAJOR | SPEC | impl | `scripts/hooks/stamp_staged.py::_publish_and_write` | For `git commit --only docs/a.md`, if the real index contains staged edits to `docs/a.md` that differ from its working file, stamping replaces the real index entry with the entire temporary commit-index blob. Those previously staged edits are lost, including if a later commit-message check aborts the commit. The stamp must preserve unrelated staged content. [Criteria 2, 13] | Codex | open | — |
| P6-3 | MAJOR | SPEC | impl | `scripts/hooks/stamp_staged.py::main` | A staged held symlink to an existing **untracked** file with no frontmatter is skipped because its target has no index entry. The currency gate follows the symlink and rejects its content, but the hook admits the commit. This target-outside-the-index case is new evidence beyond the earlier fix for staged non-held targets. [Criteria 4, 12] | Codex | open | — |

The answer was not only six-cell rows; what is not one is kept below as it came.

> Guard evidence: tests/test_commit_hook_stamp.py::test_staged_map_uses_currency_loader — fault: replaces the staged provenance-map reader with one that reads the working-tree map — catches without switch: yes; if that faulty implementation were present without the switch, the staged and working maps in the test differ and the assertion would fail.

Reviewed commit: 23e1148d4d4b4e815902d48c3c6d44529885b165

Phase 6 verdict: codex 01a230fc-1cd2-7eb1-af6c-0b6fc97c5be3, 2026-12-01
Reviewer session: codex 01a230fc-1cd2-7eb1-af6c-0b6fc97c5be3 — a fresh session reviewed: an earlier ## Phase 6 block makes this a re-check
