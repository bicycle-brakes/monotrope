---
title: "Findings — lens-evidence-filter"
category: findings
status: draft
implementation_status: none
date: 2026-12-13
created: 2026-12-13
last_reviewed: 2026-12-13
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-5lpq
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: codex, version: "2026-12-13"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [findings, stage-2]
---

# Findings — lens-evidence-filter

Stage-2 call, 2026-12-13: draft · attempt 1 · route codex · endpoint openai-codex · model gpt-6.1-terra · leak check clean over 1667 files, 8032 commits, 12 rules.

Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1670 files, 8033 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1670 files, 8033 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1670 files, 8033 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1670 files, 8033 commits, 12 rules.
Stage-2 call, 2026-12-13: spec-review · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1670 files, 8033 commits, 12 rules.

## Flash spec round — deepseek-v4.1-flash, 2026-12-13

Flash round record: {"fingerprint": "sha256:d12e636dcebfd18a7b8468465f9f4da1637b3630f6115528f67e405993566d17", "model": "deepseek-v4.1-flash", "opus_may_start_without_round": false, "outcome": "completed", "passes": [{"answered": true, "pass": 1, "reason": null, "role": "ambiguity"}, {"answered": true, "pass": 2, "reason": null, "role": "testability"}, {"answered": true, "pass": 3, "reason": null, "role": "contradiction"}, {"answered": true, "pass": 4, "reason": null, "role": "gap"}, {"answered": true, "pass": 5, "reason": null, "role": "role-free"}], "rows": ["F1-1", "F1-2", "F1-3", "F1-4", "F1-5", "F1-6", "F2-1", "F2-2", "F2-3", "F2-4", "F2-5", "F2-6", "F2-7", "F2-8", "F3-1", "F3-2", "F3-3", "F3-4", "F4-1", "F4-2", "F4-3", "F4-4", "F4-5", "F5-1", "F5-2", "F5-3", "F5-4", "F5-5"]}

- pass 1 (ambiguity): 6 rows
- pass 2 (testability): 8 rows
- pass 3 (contradiction): 4 rows
- pass 4 (gap): 5 rows
- pass 5 (role-free): 5 rows

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| F1-1 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md:31` (Terms), criterion 1 (`spec.md:35–36`) | "Research-record files under a change's `research/` directory" admits three readings: (i) the runner's store at `record_dir(change)/research/` (`scripts/stage2_research_store.py:4`), which lives outside the repository and never appears in a diff, so the clause covers nothing; (ii) repository paths `plans/changes/<the reviewed change>/research/**` only; (iii) the same for any change in the diff, archived included. A diff adding `plans/changes/other-change/research/notes.md` is kept and reaches a lens under (ii), removed under (iii). Which files inside count is equally open (only `*.md`, numbered part files, or JSON store dumps). No `plans/changes/**/research/**` file exists in this worktree and the reported `runner-modules` examples are absent (`research.md`, "What the topic says"), so no example settles it. (pass: ambiguity) | deepseek-v4.1-flash | taken — the research/ category is removed, a record is a sidecar (Terms) | — |
| F1-2 | [AMBIGUITY] MAJOR | SPEC | base | `spec.md:31` (Terms), criteria 1 and 2 (`spec.md:35–38`) | "Fenced `research-swarm/v2` records embedded in a legacy `research.md`" leaves the unit of removal open. Reading (a): the fence alone, so the run markers `<!-- research-swarm/v2 run … -->` / `<!-- /research-swarm/v2 -->` (`scripts/research_records.py:30–31`), the run heading, the audit and the status line stay and the lens still reads a run's record in prose. Reading (b): the whole envelope between the markers, including that prose (`scripts/stage2_research_run.py:3170–3267`). Input where they differ: one hunk of a legacy `research.md` edit that changes a fenced `research-swarm/v2 report` and the envelope's status line — (a) keeps the status line (criterion 1 arguably red), (b) drops it (criterion 2's "unrelated content" arguably red). (pass: ambiguity) | deepseek-v4.1-flash | taken — inline records of a legacy research.md are out of scope, named in Non-goals | — |
| F1-3 | MAJOR | SPEC | base | `spec.md:35–38`, criteria 1 and 2; no criterion covers the refusal case | Removing lines from inside a hunk leaves the `@@ -a,b +c,d @@` counts wrong and holes in the context, and the spec never says what a lens receives in place of a removed record: the whole `diff --git` section, recomputed headers, or a placeholder like `bounded_review_diff`'s `## (…; the rest is not carried)`. Still undecided is the case where a legacy hunk mixes record and synthesis lines and cannot be split without losing unrelated content; the builder must invent either a stop before any model call — a new failure mode that no criterion makes green and that the non-goals do not mention — or the loss of unrelated lines (criterion 2 red). `plan.md` already chooses the stop; the spec states nothing, so the choice is filled silently. (pass: ambiguity) | deepseek-v4.1-flash | taken — the whole sidecar section goes, as the existing filter does; sidecar-only refusal is criterion 4 | — |
| F1-4 | [AMBIGUITY] MAJOR | SPEC | base | criterion 1 (`spec.md:35–36`) against non-goal 1 (`spec.md:49`) | "Reaches any lens prompt" versus "Changing the free or paid review's existing selection and limits". Reading (i): any lens, the paid swarm included, so the paid filter must also drop `research/` records and embedded legacy fences — today `drop_evidence_files` (`scripts/stage2.py:8344–8360`) matches only `research_records.is_evidence_path`, so a change that adds `plans/changes/<change>/research/01.md` still reaches the paid prompt. Reading (ii): the focused stages only, paid untouched. The same input yields two different implementations, and one of them breaks a non-goal. (pass: ambiguity) | deepseek-v4.1-flash | taken — the predicate and the paid review stay unchanged, one notion of evidence (Non-goals) | — |
| F1-5 | [AMBIGUITY] MAJOR | SPEC | base | criterion 4 (`spec.md:41–42`); `scripts/stage2.py:18453–18454`, `17133`, `18288` | "When filtering changes a resumed focused input" admits two readings. (a) Seats bind to the hash of the filtered text, so saved answers recorded under a pre-fix unfiltered revision are discarded whenever evidence was present — the only state in which the criterion can go red. (b) Filtering is deterministic in the new code, so a resumed input is never "changed" by filtering and the criterion merely restates the existing `_resumed_seats` revision check, becoming unrefutable once the repair has landed. Both are implementable and differ: the stored `focused_input` stays unfiltered and `_input_revision` hashes whatever text it is handed, so a run resumed from a pre-fix snapshot with saved seats passes under (b) and is discarded under (a). (pass: ambiguity) | deepseek-v4.1-flash | taken — filtered where consumed, revision over the filtered text (criterion 3) | — |
| F1-6 | [AMBIGUITY] MINOR | SPEC | base | criterion 6 (`spec.md:45–46`); `scripts/stage2.py:8362–8364` | "Another consumer" / "another `change_diff` caller" is not scoped. `paid_review_diff` is a `change_diff` caller that loses an evidence change by design, so read literally the criterion is red at once; read in context it names only the fingerprints and the availability digest. Input: a change that modifies a sidecar — the paid prompt carries no evidence change, which refutes the literal reading and leaves the intended one unstated. (pass: ambiguity) | deepseek-v4.1-flash | taken — criterion 6 is removed; Protected areas name the change_diff output | — |
| F2-1 | [AMBIGUITY] | SPEC | base | spec.md §Terms — "research-record files under a change's `research/` directory" | Two readings of "a change's `research/` directory": (a) the in-repo folder `plans/changes/<change>/research/*.md`, the paths the bead measured and the only ones a diff can contain; (b) the runner's record store `record_dir(change)/research/` (`scripts/stage2.py:6835`, `scripts/stage2_research_store.research_dir`, which resolves to `$XDG_STATE_HOME/coding-harness/stage2/<change>@<hash>/research`). Under (b) the predicate matches nothing in a change diff, since the store lives outside the worktree, so criterion 1's `research/` case stays red for the exact change that motivated the bead; under (a) it is reachable. The spec never names the repository-relative shape, and `research_records.is_evidence_path` today knows only `research-evidence/<32 hex>.md`. (pass: testability) | deepseek-v4.1-flash | taken — the research/ category is removed, a record is a sidecar (Terms) | — |
| F2-2 | MAJOR | SPEC | base | spec.md §Terms, criterion 1 | The spec never says what makes a file under that directory a research record, and nothing in the repository defines the layout: no schema, no fixture and no `plans/changes/*/research/` directory exists in the tree, so the implementer invents the predicate (every file under it, `*.md` only, `<nn>.md` parts only, or files whose content parses as `research-swarm/v2`). The choice is observable and decides criterion 2: dropping every file under `research/` also hides a non-record file a change keeps there, while a name-shaped predicate lets a renamed record through and fails criterion 1. (pass: testability) | deepseek-v4.1-flash | taken — the research/ category is removed, a record is a sidecar (Terms) | — |
| F2-3 | [AMBIGUITY] | SPEC | base | spec.md criterion 1, §Non-goals, decisions.md Q-1; scripts/research_records.py:87, scripts/stage2.py:8344, scripts/stage2_research_snapshot.py:34 | Whether the wider evidence notion may enter the shared predicate is unsettled. Reading (a): a focused-only filter, `research_records.is_evidence_path` and `drop_evidence_files` untouched, so the paid diff, the research snapshot's binding-ignore rule (`_binding_relevant`) and the handoff gate keep their current behaviour and a `research/` record still reaches the paid diff. Reading (b): widen `is_evidence_path`/`drop_evidence_files` so every consumer inherits it — the paid review's selection, the snapshot's binding-relevant set and the gate all change, which the non-goals and protected areas forbid. Q-1's "no lens ever sees a raw research record again" supports (b) for the paid path, the non-goals support (a). (pass: testability) | deepseek-v4.1-flash | taken — the predicate and the paid review stay unchanged, one notion of evidence (Non-goals) | — |
| F2-4 | MAJOR | SPEC | base | spec.md criterion 1, criterion 2, §Open decisions | Legacy inline records are specified by their content, not by how the filter finds them in a diff. `parse_envelopes` locates a record between `<!-- research-swarm/v2 run <id> -->` and `<!-- /research-swarm/v2 -->`, but a diff carries `+`/`-` prefixes, splits at hunk boundaries and repeats only three context lines, so a modification deep inside a large legacy record appears as a hunk containing neither fence nor run markers. The spec does not say whether filtering works from diff text alone or may read the change's `research.md` from the tree to find record extents; nor does it permit, forbid or describe the plan's fallback of stopping the focused review before model calls when the separation is unsafe. Without that decision the two criteria collide: drop-more fails criterion 2, drop-less fails criterion 1, and stopping is a user-visible behaviour the spec does not authorise. (pass: testability) | deepseek-v4.1-flash | taken — inline records of a legacy research.md are out of scope, named in Non-goals | — |
| F2-5 | [AMBIGUITY] | SPEC | base | spec.md criterion 3, criterion 4, §Open decisions | "Input revision" is undefined once the saved input is filtered. Reading (a): the stored snapshot in `lenses_run["focused_input"]` stays as saved and `_input_revision` is computed over the filtered bytes actually handed to the seats, so an old unfiltered snapshot keeps its raw records on disk and its seats are discarded. Reading (b): the saved snapshot is rewritten to the filtered text on resume and the revision follows the stored bytes, changing the state file's stored source data. The two differ in what the state file holds afterwards, and under a third implicitly available variant — keeping today's `_input_revision(whole)` over the unfiltered snapshot — filtering at consumption never changes the digest, so criterion 4 can never go red. (pass: testability) | deepseek-v4.1-flash | taken — the stored input stays as stored, the filter applies where it is consumed (criterion 3) | — |
| F2-6 | [AMBIGUITY] | SPEC | base | spec.md criterion 6; scripts/stage2_availability.py:binding, scripts/stage2_research_snapshot.py:34 | Criterion 6's refutation names the availability binding, which today digests `runner.change_diff(root)` unfiltered, while the research snapshot's binding-relevant set deliberately ignores evidence paths (`_binding_relevant`, criteria 14/26). Reading (a): the criterion only requires `change_diff` and its digests to stay unfiltered, so the snapshot's ignored evidence paths stay ignored and the criterion is green before and after the change. Reading (b): it requires the availability binding's frozen-input list to carry evidence changes, reversing an intentional exclusion in a protected area. A test written to (b) is red today and would demand a change the non-goals forbid. (pass: testability) | deepseek-v4.1-flash | taken — criterion 6 is removed; Protected areas name the change_diff output | — |
| F2-7 | MINOR | SPEC | base | spec.md criterion 5, plan.md criterion ledger row 5 | Criterion 5 cannot go red. `review_diff_chunks` already covers the whole input and never truncates — it packs whole files, splits an over-bound file into numbered pieces and records every unit — so a test asserting that no retained changed line is missing from the combined chunks passes on the unfixed tree as well as the fixed one, and the ledger's red-starting input does not exist. The only way the change could break it is a partial filter dropping a retained hunk, which is criterion 2's input. (pass: testability) | deepseek-v4.1-flash | taken — criterion 5 is folded into criterion 2 | — |
| F2-8 | MINOR | SPEC | base | spec.md criterion 1, §Problem | Criterion 1 names no lens-visible consumer besides the prompt text, while the focused seat also receives `frozen_policy` and the round body. That is not a hole, but the criterion's refutation ("reaches a lens") does not say whether evidence quoted inside the retained synthesis — the judge's report repeats record excerpts — counts as a raw record reaching a lens. `research.md` keeps its raw records today only in inline publications; under the synthesis reading the criterion is unmet for such a publication, under the record reading it is met. (pass: testability) | deepseek-v4.1-flash | rejected — excerpts inside the judge's synthesis are part of the report Q-1 wants the lenses to read | — |
| F3-1 | [AMBIGUITY] | SPEC | base | `plans/changes/lens-evidence-filter/spec.md` Terms and AC1 against AC2 | Terms makes a fenced `research-swarm/v2` record inside a legacy `research.md` a raw record; AC1 forbids it reaching a lens "including as an addition, modification, deletion", and AC2 forbids removing "unrelated content in a legacy research.md diff". A unified diff carries only changed lines plus a few context lines, so the fence that would identify a record is usually not in the hunk at all. Reading A: a `research.md` diff that shows any record marker is dropped whole, which turns AC2's refutation red for the synthesis. Reading B: only the diff lines that belong to a record are excised, which forces the implementer to invent what the spec never says — whether membership is read from the base revision, the head revision or both (a whole-file deletion leaves only the base one), which fence spelling opens a record, and what the kept section looks like afterwards (`@@` counts no longer match, and a section can keep its `diff --git`/`---`/`+++` header with no hunk left, so a lens reads a file that changed with nothing shown). The two readings differ in code, in the files touched and in which acceptance criterion goes red. (pass: contradiction) | deepseek-v4.1-flash | taken — inline records of a legacy research.md are out of scope, named in Non-goals | — |
| F3-2 | [AMBIGUITY] | SPEC | base | `plans/changes/lens-evidence-filter/spec.md` Terms ("research-record files under a change's `research/` directory") and AC1; `scripts/stage2.py:6835` (`record_dir`, "outside the worktree and outside the git directory"), `scripts/stage2_research_store.py:80-84` (`.../stage2/<change>@<hash>/research`), `scripts/research_records.py:40-89` | The term gives no repository path, and the only `research/` directory the code produces lies outside the repository, so no research-store file can appear in `change_diff` at all; the in-repo candidate is `plans/changes/<change>/research/`, which exists today only in the reported, unverified examples. Reading A: scope it to the change under review — an archive move that puts the records at `plans/changes/archive/<date>-<change>/research/…` then leaves them in the diff and AC1's own rename case is red. Reading B: cover any change folder, active or archived, mirroring `EVIDENCE_ACTIVE`/`EVIDENCE_ARCHIVE` — the filter then also drops another change's files that merely appear in this diff. Inside either reading it stays undecided whether a hand-written note a maintainer leaves under `research/` is a "research-record file", which decides whether AC2's "ordinary changed file" is red for changes that keep notes there. (pass: contradiction) | deepseek-v4.1-flash | taken — the research/ category is removed, a record is a sidecar (Terms) | — |
| F3-3 | MAJOR | SPEC | base | `plans/changes/lens-evidence-filter/spec.md` Non-goals and AC1 against `plans/changes/lens-evidence-filter/decisions.md#Q-1`; `scripts/research_records.py:40-89`, `scripts/stage2.py:8344-8364` | Non-goals rule out "Changing the free or paid review's existing selection and limits", and Q-1 grants the repair as applying "the existing evidence filter"; the existing filter is `is_evidence_path`, which matches only `plans/changes/<...>/research-evidence/<32 hex>.md` and can drop neither the `research/` records nor the embedded records AC1 names. Reading A: widen the shared predicate, and the paid path (`drop_evidence_files` inside `paid_review_diff`) starts dropping the same files too — the Non-goal is red, Q-1's "one more change to the locked file" grows a change to `research_records.py`, and the DoD's "the pull request's file list confirms the protected areas and non-goals" cannot be satisfied as written. Reading B: a lens-only predicate — the paid review stays as it is, but the runner then carries two incompatible notions of "evidence", and AC1's "no raw research record" becomes a property of one caller that no longer matches the filter the paid path uses. The spec chooses neither, so the contradiction is settled by nobody while the plan is built. (pass: contradiction) | deepseek-v4.1-flash | taken — the predicate and the paid review stay unchanged, one notion of evidence (Non-goals) | — |
| F3-4 | MINOR | SPEC | base | `plans/changes/lens-evidence-filter/spec.md` AC1 and AC5, and the round record | Nothing says whether the focused round records that content was withheld, and nothing says what a round does when filtering leaves nothing to review. Both are decisions the implementer must invent: the paid path records every cut it applies (`cut_note`), while the focused path would now hand a lens a diff from which whole sections vanished with no mark, so a reader of the released rows cannot tell a complete input from one the filter emptied; and a diff that filtering reduces to an empty chunk still yields one chunk with empty text (`review_diff_chunks`) and a round that can read as clean. The spec neither requires a notice nor refuses that round. (pass: contradiction) | deepseek-v4.1-flash | taken — sidecar-only refusal is criterion 4; no prompt note (Non-goals) | — |
| F4-1 | [AMBIGUITY] | SPEC | base | spec.md Acceptance criterion 1 against scripts/stage2.py:17996 and :18457 (`free-round`, `free_input = change_diff(root)`) | A focused run's second round is stage kind `free-round`; its input is the whole unfiltered `change_diff` and it is chunked exactly like a lens seat. Criterion 1 speaks of "a focused review" and "any lens prompt", and the non-goals exclude "changing the free or paid review's existing selection and limits", so two readings stand: (A) the free round is a free stage, so it keeps the raw diff — the reported 96k-line evidence diff still reaches it, the repair fixes only the lens stages, and criterion 1 passes because a free-round seat is no lens; (B) the free round is a seat of the focused run and is filtered too. Both readings pass all six criteria, and the choice decides whether the bead's symptom is fixed for that stage at all. (pass: gap) | deepseek-v4.1-flash | taken — the free round of a focused run is filtered too (Terms, criterion 1) | — |
| F4-2 | MAJOR | SPEC | base | spec.md Terms ("research-record files under a change's `research/` directory") against scripts/research_records.py:40-46 (`EVIDENCE_ACTIVE`/`EVIDENCE_ARCHIVE`) and criterion 1's *Refuted by* list | No criterion or decision says which files under a change's `research/` directory are records, nor whether archived change folders count. Reading A: every file under `plans/changes/<change>/research/**` and, mirroring the sidecar patterns, `plans/changes/archive/<date>-<change>/research/**`. Reading B: only the reviewed change's own folder and only `*.md` parts. The criterion's refutation list qualifies "archive" on the sidecar arm alone, so a test written from it passes under both; under B a diff that archives another change (a rename into the archive folder) and a non-`.md` file in an active `research/` still reach every lens. (pass: gap) | deepseek-v4.1-flash | taken — active and archived sidecars by is_evidence_path (Terms) | — |
| F4-3 | MAJOR | SPEC | base | spec.md Terms ("fenced `research-swarm/v2` records embedded in a legacy `research.md` publication") against scripts/stage2_research_run.py:1022-1031 and :3167-3188 | The removed span of a `research.md` publication is undefined. The runner writes, inside the same envelope, the `<!-- research-swarm/v2 run <id> -->` and closing markers, the identity line (`class`, `input digest`), a closing status line that carries `evidence: research-evidence/<id>.md · sha256 <hex>`, and an `### Audit` list — none of them a fenced record, none of them "the judge's synthesis". Reading A keeps them, so lenses read evidence paths, digests and the audit; reading B removes them. Because the `### Synthesis` prose sits inside the same envelope, a whole-envelope purge alternately refutes criterion 1 or criterion 2 depending on where the cut is placed, so the spec must say which lines survive. (pass: gap) | deepseek-v4.1-flash | taken — inline records of a legacy research.md are out of scope, named in Non-goals | — |
| F4-4 | [AMBIGUITY] | SPEC | base | spec.md Non-goals ("Changing the free or paid review's existing selection and limits") against scripts/stage2.py:8344 (`drop_evidence_files`) and scripts/research_records.py:87 (`is_evidence_path`) | The paid path already filters by `is_evidence_path`, so the new paths must either join that predicate or be kept lens-only, and the spec says neither. Reading A: one shared predicate — the paid review then stops carrying `plans/changes/<change>/research/**` records it carries today, a change to the paid review's selection that the non-goal excludes. Reading B: a separate lens-only predicate — the paid review keeps its selection and the two paths can drift, which the module's "every consumer reads through this module" docstring exists to prevent. Criterion 6 distinguishes neither, since both leave `change_diff` unfiltered. (pass: gap) | deepseek-v4.1-flash | taken — the predicate and the paid review stay unchanged, one notion of evidence (Non-goals) | — |
| F4-5 | MAJOR | SPEC | base | spec.md Acceptance criteria 1 and 2; no decision covers the case | A diff that touches an embedded legacy record without showing its fence is unruled: change interior lines of a record longer than the hunk's three context lines and no `+`/`-` line in the diff belongs to an opening or closing fence, so a diff-line filter cannot tell from the hunk alone whether a line is record content. The live choices are to reconstruct the fence state (whole file, or sections stitched per file) — the only one that satisfies criterion 1 —, to drop the whole `research.md` section, which refutes criterion 2's synthesis "in full", or to keep the visible lines, which refutes criterion 1. The same gap covers an unreadable or unparsable legacy diff: nothing says whether the round refuses (`Refused`), which no criterion or decision authorises, and the appetite note only allows such a stop at phase 4. (pass: gap) | deepseek-v4.1-flash | taken — inline records of a legacy research.md are out of scope, named in Non-goals | — |
| F5-1 | [AMBIGUITY] | SPEC | spec.md / scripts/stage2.py:18002 | Acceptance criteria 1, Non-goals | "Focused review" is never defined as to extent: reading (a), the focused *run*, includes its free second round, which builds `free_input = change_diff(root)` unfiltered and chunks it like a focused seat — the filter must reach it or a change with a 96k-line record still overflows the round that the change exists to unblock; reading (b), "focused review" is only the `focused` stages, and the free round keeps reading raw records, which Non-goals ("the free … review's existing selection and limits") can be read to require. The two readings produce different diffs for the same round. (pass: role-free) | deepseek-v4.1-flash | taken — the focused stages and the free round (Terms, criterion 1) | — |
| F5-2 | [AMBIGUITY] | SPEC | spec.md | Terms; Acceptance criteria 1 and 2 | For a legacy `research.md` the record sits in the same file as the synthesis, but the spec never says how a *diff* is stripped: reading (a) drops whole `diff --git` sections, which removes the judge's synthesis and refutes criterion 2; reading (b) drops changed `+`/`-` lines inside a fence and keeps hunk context lines, which leaves the record's own unchanged text in the lens prompt and refutes criterion 1; reading (c) drops `+`/`-` and context lines alike, which leaves hunks whose headers no longer match, or empty hunks. Also undecided: how a fence is recognised through `+`/`-`/` ` prefixes and what happens to a record whose fence is only partly inside the changed lines. (pass: role-free) | deepseek-v4.1-flash | taken — inline records of a legacy research.md are out of scope, named in Non-goals | — |
| F5-3 | [AMBIGUITY] | SPEC | spec.md / scripts/research_records.py | Acceptance criteria 1, 6; Non-goals | Two homes for the filter, with different blast radius: reading (a) widen `research_records.is_evidence_path` to cover `research/` and embedded records, which also widens `drop_evidence_files` and therefore the *paid* review's selection — a change the Non-goals forbid and criterion 6 does not test; reading (b) add a lens-only predicate beside it, so the paid path keeps its current selection and two evidence definitions coexist and can drift. Nothing states which, nor which one criterion 1's refutation is written against. (pass: role-free) | deepseek-v4.1-flash | taken — the predicate and the paid review stay unchanged, one notion of evidence (Non-goals) | — |
| F5-4 | [AMBIGUITY] | SPEC | spec.md | Terms ("a change's `research/` directory") | The scope of the second record kind: reading (a) only `plans/changes/<change>/research/**` of an active change — where the refuted-by "archived" qualifier attaches only to sidecars, so an archived change's records may pass; reading (b) also `plans/changes/archive/<date>-<change>/research/**`, symmetric with `EVIDENCE_ARCHIVE`; reading (c) any directory named `research/` at any depth, which would also drop `docs/research/*.md` prose notes and refute criterion 2's "ordinary changed file". The implementation cannot be written without choosing one, and each choice passes a different subset of criteria 1 and 2. (pass: role-free) | deepseek-v4.1-flash | taken — active and archived sidecars by is_evidence_path (Terms) | — |
| F5-5 | MINOR | SPEC | spec.md | Acceptance criteria 1, 5; Definition of Done | Whether the removal is disclosed is undecided: the round already records a `cut_note` for bounded diffs, but the spec says nothing about recording, in the round or in the lens prompt, that evidence was withheld from the focused input — so a seat that reports "the change is missing the research" cannot be told apart from a seat that never had it, and the implementer must invent whether a note is written and where. (pass: role-free) | deepseek-v4.1-flash | rejected — the paid review writes no note for removed sidecars either; the lens input follows the same rule | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1670 files, 8047 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:a436a72ac324422a9fa992032e44976b982682aa853ea2452e69a6d8a1b7238c

Spec review commit: afeba69c7b4601d5d1fb8dabbe3e85f3028bea5b

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-1 | [AMBIGUITY] | SPEC | base | `spec.md:39-40` (criterion 3); `scripts/stage2.py:18288-18311`, `19036-19043`, `17623-17653` | "Seats completed on the unfiltered revision are not reused" and "a result saved under the unfiltered revision is counted" fit two kinds of saved result. A focused run has one stage per lens, and all of them share one saved `focused_input`. Reading A: only the half-finished round's `seat_answers` are meant. `_resumed_seats` discards them when the revision differs, and lenses already written stay consumed. Reading B: lens rounds already finished on the unfiltered input are meant too, so they must be run again or left out of the free-round decision. Input where they differ: `lens:1` is consumed before the repair and `lens:2` is resumed after it. Under A, the rows and panel of `lens:1` still feed `_lens_state_for_decision`, so by the literal refutation an unfiltered result is counted and the criterion is red. Under B, the builder must un-consume stages, which nothing in the spec describes. | Opus | taken — criterion 3: seat answers of the unfinished round are discarded, written rounds stay | — |
| S-2 | [AMBIGUITY] | SPEC | base | `spec.md:41-42` (criterion 4); `scripts/stage2.py:18003-18004`, `18451-18459`, `3297-3327` | "Refused … as for an empty change diff" points to behaviour that exists only for the free round. A `focused` lens stage has no such check: `review_diff_chunks("")` returns one chunk with empty text and the seats are called on it. Reading A: every lens stage whose filtered input is blank is refused, so a truly empty change diff is now refused too, which is a behaviour change beyond the filter. Reading B: only an input that the filter emptied is refused, and a lens stage on an empty change diff still calls its seats. The condition ("only sidecar sections") supports B; the refutation ("a seat is called with an empty diff") supports A. | Opus | taken — criterion 4: only an input the filter emptied is refused | — |
| S-3 | [AMBIGUITY] | SPEC | base | `spec.md:41-42` (criterion 4); `scripts/stage2.py:17276-17280`, `scripts/stage2_review_lenses.py:58-67` | On a fresh run, a change that holds only sidecars never reaches a lens stage. Every sidecar is a `.md` file under `plans/`, so `text_only_change` is true and `_focused_snapshot` raises `CleanStop` ("a text-only change skips the focused loop"), which ends with the finished-loop exit code and not a refusal. Reading A: criterion 4 applies only once a stage is prepared, so this clean stop stays, and the lens case can be reached only with a saved state or a diff that changed after the snapshot. Reading B: a sidecar-only change must be refused and must not read as clean, so the text-only stop has to change for it. A test that starts `review_loop` on a sidecar-only diff passes under A only if it expects `CleanStop`, and is red under B. | Opus | taken — the existing text-only skip stays (Non-goals); criterion 4 binds a prepared stage | — |
| S-4 | MINOR | SPEC | base | `spec.md:39-40` (criterion 3), `spec.md:67` (second [DETAIL]); `scripts/stage2.py:17998-18004`, `18456-18465` | Criterion 3 and the [DETAIL] cover only a "saved input". The free round has none: it rebuilds `change_diff` on every call but does save `seat_answers` with a revision. An implementation that filters the free round's prompts but still computes `_input_revision` over the unfiltered text would reuse seats that had read the sidecars, and no criterion would go red. The spec does not say that the free round's revision must follow the filtered text. | Opus | taken — criterion 3 binds the revision to the filtered text in both stage kinds | — |
| S-5 | MINOR | SPEC | base | `spec.md:23`, `spec.md:35`, `spec.md:46` against `decisions.md#Q-1` and `decisions.md:44`; `scripts/stage2.py:300`, `3816` | Q-1 records "no lens ever sees a raw research record again". The spec leaves two ways for that to happen. First, inline records in a legacy `research.md` still reach the prompt: `decisions.md:44` marks this "Open for the maintainer", but the spec states it as a settled non-goal and does not list it under Open decisions. Second, lens and free-round seats run with `read,grep,find,ls` in the worktree, and `research.md` names the sidecar path in its evidence reference line, so a seat can open the raw record itself. Neither the spec nor the decisions mention this second way, so nobody has decided whether criterion 1's prompt-only scope is enough for Q-1. | Opus | taken — both ways are named limits in Non-goals; the legacy one is the maintainer's answer Q-2 | — |
| S-6 | MINOR | SPEC | base | `spec.md:58` (Definition of Done); `docs/WORKFLOW.md:1342-1343`, `1437-1438`, `1958`, `2010-2011`; `docs/adr/0030-focused-review-with-a-shadow-period.md:79` | The Definition of Done says no document moves beyond the change artifacts. `docs/WORKFLOW.md` names only the paid review diff as leaving sidecars out, and it describes the free round as reading "the whole diff" and "the whole post-repair diff"; ADR 0030 decision 4 says the same. After this change those free-round statements are false and the sidecar sentence is incomplete. The spec does not say whether they stay as they are on purpose, so the builder must either leave false documentation or break the Definition of Done. | Opus | taken — Definition of Done names docs/WORKFLOW.md; ADR 0030 stays with the reason | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1670 files, 8049 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:aefac76d61e07b9795f428e005a80769edfa1436e89cff83da7f8f197bc3b132

Spec review commit: b2f5403bbebde3b9ca5030c7306f51816947a3fd

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-7 | MAJOR | SPEC | base | `spec.md:55` (Protected areas, "The saved `focused_input` stays as stored"), criteria 1 and 2, Non-goals; `decisions.md#Q-1`; `scripts/stage2.py:7602-7606`, `7772`, `18453-18455`; example `plans/changes/archive/2026-12-13-pi-pin-1-8-0/findings.md:1099` | The spec does not decide what happens when raw sidecar text returns to the lens input through the change's own `findings.md`. `focused_input` is part of the run state, and it is stored unfiltered. `release_block` writes the whole run state as one `Loop state:` line into `findings.md`. After a release and `release-loop --restart`, the next focused run diffs that file. The embedded records then stand inside the `findings.md` section, which is not a sidecar section. Criterion 1 therefore stays green, and criterion 2 requires the section to reach the prompts unchanged. The path is real: in the cited archived file, the second run's `focused_input` contains the first run's `focused_input`. For a change with about 96,000 record lines this is one JSON line. `review_diff_chunks` bounds by line count (4000), so it cannot split that line, and one part carries all records to every seat. That contradicts Q-1 ("no lens ever sees a raw research record again") and brings back the oversized input on the second run. Non-goals name two remaining ways a record can reach a lens (a legacy `research.md`, a seat's read tools) but not this one. The builder must decide whether a fresh run stores the filtered text, whether the release leaves the input out, or whether this is a named limit. | Opus | taken — criterion 1: a lens input the run takes is stored without sidecar sections; older states are a named limit | — |
| S-8 | MINOR | SPEC | base | `spec.md` Definition of Done, second item; `docs/how-it-works.md:107`, `prompts/04b-review-loop.md:31` | The Definition of Done names only `docs/WORKFLOW.md` as the document that moves, and explains only why ADR 0030 keeps "whole diff". Two other current texts say the focused run's free round goes "over the whole diff": `docs/how-it-works.md:107` and the phase text `prompts/04b-review-loop.md:31`. After this change that is no longer true for a change with sidecars. The spec does not say whether they move too or stay for the same reason as the ADR, so the builder must either widen the file list or leave the statements standing without a recorded reason. | Opus | taken — Definition of Done names docs/how-it-works.md and prompts/04b-review-loop.md | — |

Stage-2 call, 2026-12-13: spec-review · endpoint claude-code-plan · model claude-opus-5-5 · leak check clean over 1670 files, 8051 commits, 12 rules.
## Phase 2a — Opus 5.5, 2026-12-13

Spec fingerprint: sha256:60af29eabeb1cc53baf850473d3e50d66b9ee1cb14e1792aa55ffeeace8dccc3

Spec review commit: 9c426f1828c6563743768c7b5118fb96ee150d60

| ID | Severity | Dimension | Origin | Where | Finding | Reviewer | Status | Broke a test |
|---|---|---|---|---|---|---|---|---|
| S-9 | MINOR | SPEC | base | `spec.md` Terms ("sidecar section"), criteria 1 and 2 against Non-goals ("the paid review's input"); `scripts/stage2.py:8327-8341`, `8344-8359`; `scripts/research_records.py:40-43` | Terms defines a sidecar section by its path (`is_evidence_path`). Q-1 and the Problem section say the existing filter is applied, and that filter reads paths differently. `_diff_header_paths` cuts each header side at the first space and returns no path for a header git has quoted. Two inputs separate the definitions. (a) A file `research-evidence/<32 hex>.md copy.md` is not a sidecar name, but it is cut to `<32 hex>.md` and dropped, which is exactly criterion 2's refutation. (b) A real sidecar in a change folder whose name holds a space or a non-ASCII character is accepted by `is_evidence_path` but kept by the filter, so criterion 1 goes red. The header reader is shared with `paid_review_diff`, so correcting it there changes the paid review's input, which the Non-goals exclude. Reusing it unchanged leaves both criteria refutable. The spec does not say whether the path definition or the existing filter's behaviour decides, so the builder has to choose. | Opus | taken — [DETAIL] S-9 in spec.md: the existing filter decides, unchanged | — |
| S-10 | MINOR | SPEC | base | `spec.md` Definition of Done, second item (`prompts/04b-review-loop.md`) against Non-goals ("A note in the prompt about the removed sections"; "the paid review's input"); `scripts/stage2.py:18476-18478`, `18536-18546`, `3416-3419` | The Definition of Done requires `prompts/04b-review-loop.md` to say that the lens input leaves sidecar sections out. That file is also prompt text. A legacy paid stage (Flash swarm or ladder rung) sends the whole file as its prompt body, and the free round sends its "For the reviewer" section. A sentence at line 31, where the free round's whole diff is named, therefore enters every legacy paid prompt. A sentence in the reviewer section would also enter the free round's prompt. The Non-goals exclude such a note and say the paid review writes none. The spec does not say whether this descriptive sentence is exempt from that non-goal or where in the file it may stand, so the builder must break one of the two clauses or decide the exemption alone. | Opus | taken — [DETAIL] S-10 in spec.md: descriptive sentence outside the reviewer section | — |

Stage-2 call, 2026-12-13: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1693 files, 8055 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +5 -3
> - `docs/how-it-works.md` +2 -1
> - `plans/changes/lens-evidence-filter/plan.md` +4 -4
> - `prompts/04b-review-loop.md` +3 -1
> - `scripts/stage2.py` +21 -5
> - `tests/test_stage2.py` +241 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `scripts/stage2.py`.
> - Runner verification scope: full `make verify` ran (result: red) because the targeted coverage was not safe: a prompt changed
> - `make verify` exited 1
> The gates that blocked, each with its last lines:
> ── [pytest] $ python3 -m pytest tests/ -q -n auto
> [… 124 lines of this gate left out …]
> ........................................................................ [ 91%]
> ........................................................................ [ 91%]
> ........................................................................ [ 92%]
> ........................................................................ [ 93%]
> ........................................................................ [ 94%]
> ........................................................................ [ 94%]
> ........................................................................ [ 95%]
> ........................................................................ [ 96%]
> ........................................................................ [ 97%]
> ........................................................................ [ 97%]
> ........................................................................ [ 98%]
> ........................................................................ [ 99%]
> ...........................................................              [100%]
> =================================== FAILURES ===================================
> ___________________ test_repair_plan_names_the_changed_tests ___________________
> [gw3] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_repair_plan_names_the_changed_tests() -> None:
>         # L1-12. Planted fault: the plan's verification command names test files the change never touched and
>         # omits the ones that exercise the evidence sidecar.
>         plan = _archived_or_active_plan("research-synthesis").read_text(encoding="utf-8")
>         command = next(line for line in plan.splitlines() if "-m pytest" in line)
>         named = set(re.findall(r"tests/test_[a-z0-9_]+\.py", command))
>         marker = re.compile(r"research_records|research-evidence|evidence sidecar")
>         touching = {
>             f"tests/{path.name}"
>             for path in (REPO_ROOT / "tests").glob("test_*.py")
>             if marker.search(path.read_text(encoding="utf-8"))
>         }
> >       assert touching <= named, f"not in the verification command: {sorted(touching - named)}"
> E       AssertionError: not in the verification command: ['tests/test_stage2.py']
> E       assert {'tests/test_...warm.py', ...} <= {'tests/test_...ms_expiry.py'}
> E         
> E         Extra items in the left set:
> E         'tests/test_stage2.py'
>
> tests/test_research_synthesis.py:921: AssertionError
> =============================== warnings summary ===============================
> tests/test_agent_policy.py::test_noncommand_shell_syntax_abstains
>   <repo>/scripts/agent_policy.py:431: DeprecationWarning: invalid escape sequence '\q'
>     value = codecs.decode(match.group(1), "unicode_escape")
>
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[findings-no-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-record]
> tests/test_stage2.py::test_review_refuses_a_held_record_lock[no-findings-no-record]
>   /opt/homebrew/Cellar/python@3.12/3.12.15_1/Frameworks/Python.framework/Versions/3.12/lib/python3.12/multiprocessing/popen_fork.py:66: DeprecationWarning: This process (pid=50544) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     self.pid = os.fork()
>
> tests/test_stage2.py::test_a_failed_record_write_leaves_the_record_as_it_was
>   <repo>/tests/test_stage2.py:30392: DeprecationWarning: This process (pid=50539) is multi-threaded, use of fork() may lead to deadlocks in the child.
>     pid = os.fork()
>
> -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
> =========================== short test summary info ============================
> FAILED tests/test_research_synthesis.py::test_repair_plan_names_the_changed_tests
> 1 failed, 9617 passed, 17 skipped, 6 warnings in 1064.76s (0:17:44)
> ── [pytest] RED (block) — der Lauf ist rot.
>
> Standard error of the whole run, last lines:
> [… 147915 earlier lines left out …]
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
> tools/claude-code/README.md:48:81 error MD013/line-length Line length [Expected: 80; Actual: 133]
> tools/claude-code/README.md:49:81 error MD013/line-length Line length [Expected: 80; Actual: 272]
> tools/claude-code/README.md:50:81 error MD013/line-length Line length [Expected: 80; Actual: 165]
> tools/claude-code/README.md:73:81 error MD013/line-length Line length [Expected: 80; Actual: 95]
> tools/claude-code/README.md:123:81 error MD013/line-length Line length [Expected: 80; Actual: 96]
> tools/claude-code/README.md:127:81 error MD013/line-length Line length [Expected: 80; Actual: 107]
> tools/claude-code/README.md:175:81 error MD013/line-length Line length [Expected: 80; Actual: 159]
> tools/claude-code/README.md:196:81 error MD013/line-length Line length [Expected: 80; Actual: 118]
> tools/claude-code/README.md:205:1 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:5 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:205:9 error MD060/table-column-style Table column style [Table pipe is missing space to the right for style "compact"]
> tools/claude-code/README.md:205:13 error MD060/table-column-style Table column style [Table pipe is missing space to the left for style "compact"]
> tools/claude-code/README.md:206:81 error MD013/line-length Line length [Expected: 80; Actual: 112]
> tools/claude-code/README.md:207:81 error MD013/line-length Line length [Expected: 80; Actual: 89]
> tools/claude-code/README.md:208:81 error MD013/line-length Line length [Expected: 80; Actual: 88]
> tools/pi/README.md:65:81 error MD013/line-length Line length [Expected: 80; Actual: 97]
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/lens-evidence-filter/attempt-1-20261213T220209574979Z-689f0ef4.md
> ```

Stage-2 call, 2026-12-13: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1693 files, 8056 commits, 12 rules.

> Attempt 2 (codex) stopped the run with its own stop report; no further attempt started.
>
> Files the attempt changed: none.
>
> Diagnostics:
> ```text
> - the attempt stopped and reported why; the first 4 lines of its report:
> expected: Der akzeptierte Plan nennt alle nötigen Änderungen; kein weiterer Plan muss bearbeitet werden.
>
> found: Ein bestehender Test verlangt, dass der ältere Plan `research-synthesis` auch die neu berührte Datei `tests/test_stage2.py` nennt. Deshalb war die vollständige Prüfung des ersten Versuchs rot.
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/lens-evidence-filter/attempt-2-20261213T220209574979Z-689f0ef4.md
> - Runner format before post-run verification: ruff changed no file.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
> bringing up nodes...
> bringing up nodes...
>
> F.....                                                                   [100%]
> =================================== FAILURES ===================================
> ___________________ test_repair_plan_names_the_changed_tests ___________________
> [gw0] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
>     def test_repair_plan_names_the_changed_tests() -> None:
>         # L1-12. Planted fault: the plan's verification command names test files the change never touched and
>         # omits the ones that exercise the evidence sidecar.
>         plan = _archived_or_active_plan("research-synthesis").read_text(encoding="utf-8")
>         command = next(line for line in plan.splitlines() if "-m pytest" in line)
>         named = set(re.findall(r"tests/test_[a-z0-9_]+\.py", command))
>         marker = re.compile(r"research_records|research-evidence|evidence sidecar")
>         touching = {
>             f"tests/{path.name}"
>             for path in (REPO_ROOT / "tests").glob("test_*.py")
>             if marker.search(path.read_text(encoding="utf-8"))
>         }
> >       assert touching <= named, f"not in the verification command: {sorted(touching - named)}"
> E       AssertionError: not in the verification command: ['tests/test_stage2.py']
> E       assert {'tests/test_...warm.py', ...} <= {'tests/test_...ms_expiry.py'}
> E         
> E         Extra items in the left set:
> E         'tests/test_stage2.py'
>
> tests/test_research_synthesis.py:921: AssertionError
> =========================== short test summary info ============================
> FAILED tests/test_research_synthesis.py::test_repair_plan_names_the_changed_tests
> 1 failed, 5 passed in 10.15s
> - the edits are saved at refs/stage2/attempts/lens-evidence-filter/implement-attempt-2-20261213T222709305300Z; restore selected files with `git restore --source=refs/stage2/attempts/lens-evidence-filter/implement-attempt-2-20261213T222709305300Z --worktree -- <paths>`
> ```

Stage-2 call, 2026-12-13: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1693 files, 8058 commits, 12 rules.

Stage-2 call, 2026-12-14: implement · attempt 1 · route sonnet · endpoint claude-code-plan · model claude-sonnet-5-5 · leak check clean over 1693 files, 8060 commits, 12 rules.

> Attempt 1 (sonnet) failed its post-run checks.
>
> Files the attempt changed (lines added, removed):
> - `docs/WORKFLOW.md` +4 -2
> - `docs/how-it-works.md` +2 -1
> - `plans/changes/archive/2026-12-07-research-synthesis/plan.md` +2 -2
> - `plans/changes/lens-evidence-filter/plan.md` +4 -4
> - `scripts/stage2.py` +18 -5
> - `tests/test_stage2.py` +217 -0
>
> Diagnostics:
> ```text
> - Runner format before post-run verification: ruff changed `tests/test_stage2.py`.
> - Runner cheap checks before post-run verification: `.venv/bin/python3 -m pytest -q -n auto` exited 1
>   - leak check clean: 43 files, 4 commits, 1 rules, 1 prompt texts
> review-loop: round 1 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7167/popen-gw0/test_lens_input_drops_sidecar_0/state/coding-harness/stage2/demo@d68549d9/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 43 files, 4 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 43 files, 4 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> refused: two seats of one lens returned the same answer; the seats are not independent; the answers are not kept and the next call asks the seats again
> ___________ test_lens_stage_refuses_a_sidecar_only_diff[free-round] ____________
> [gw4] darwin -- Python 3.12.15 <repo>/.venv/bin/python3
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7167/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
> stage = 'free-round'
> capsys = <_pytest.capture.CaptureFixture object at 0x10891e000>
> monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10892a840>
>
>     @pytest.mark.parametrize("stage", ["taken", "saved", "free-round"])
>     def test_lens_stage_refuses_a_sidecar_only_diff(
>         world: World, stage: str, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
>     ) -> None:
>         """A lens input the filter empties refuses before any model call and records nothing (criterion 4).
>     
>         Planted fault: the seats are called with an empty diff and the stage is recorded as clean.
>         """
>         pin_review_policy(world.root / "model-endpoints.yaml")
>         if stage == "free-round":
>             _full_change(world)
> >           _run_every_lens(world)
>
> tests/test_stage2.py:42608: 
> _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
>
> world = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7167/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |')
>
>     def _run_every_lens(world: World) -> None:
>         for _ in stage2_review_policy.APPROVED_IDS:
>             world.script(pi=[{"stdout": rows(1)}, {"stdout": rows(1, "M")}])
> >           assert world.run("review-loop") == 0
> E           AssertionError: assert 2 == 0
> E            +  where 2 = run('review-loop')
> E            +    where run = World(root=PosixPath('/private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7167/popen-gw...---|---|---|---|---|---|---|\n| R1 | MAJOR | SPEC | criterion 1 | spec.md:1 | FB1 unique body | Opus 5.5 | open | — |').run
>
> tests/test_stage2.py:42488: AssertionError
> ----------------------------- Captured stdout call -----------------------------
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: round 1 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7167/popen-gw4/test_lens_stage_refuses_a_side0/state/coding-harness/stage2/demo@b8a1dd9a/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: returning mechanism: x1-mechanism (first seen in L1-1)
> review-loop: returning mechanism: m1-mechanism (first seen in L1-2)
> review-loop: round 2 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7167/popen-gw4/test_lens_stage_refuses_a_side0/state/coding-harness/stage2/demo@b8a1dd9a/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: returning mechanism: x1-mechanism (first seen in L1-1)
> review-loop: returning mechanism: m1-mechanism (first seen in L1-2)
> review-loop: round 3 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7167/popen-gw4/test_lens_stage_refuses_a_side0/state/coding-harness/stage2/demo@b8a1dd9a/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> review-loop: returning mechanism: x1-mechanism (first seen in L1-1)
> review-loop: returning mechanism: m1-mechanism (first seen in L1-2)
> review-loop: round 4 written to /private/var/folders/44/yc0m3m456b51nyzwyfjptgm40000gn/T/pytest-of-mikypiky/pytest-7167/popen-gw4/test_lens_stage_refuses_a_side0/state/coding-harness/stage2/demo@b8a1dd9a/loop.md: 2 rows from 2 of 2 members
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> INFO  (1):
>   - leak check clean: 35 files, 3 commits, 1 rules, 1 prompt texts
> ----------------------------- Captured stderr call -----------------------------
> refused: two seats of one lens returned the same answer; the seats are not independent; the answers are not kept and the next call asks the seats again
> =========================== short test summary info ============================
> FAILED tests/test_stage2.py::test_lens_input_drops_sidecar_sections - Asserti...
> FAILED tests/test_stage2.py::test_lens_stage_refuses_a_sidecar_only_diff[free-round]
> 2 failed, 4 passed in 7.86s
> - the attempt's protected answer is saved at <git-dir>/stage2/attempts/lens-evidence-filter/attempt-1-20261213T230305110120Z-be242228.md
> ```

Stage-2 call, 2026-12-14: implement · attempt 2 · route codex · endpoint openai-codex · model gpt-6.1-terra · reason first implement post-run check failed · leak check clean over 1693 files, 8061 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1698 files, 8064 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1698 files, 8068 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1698 files, 8070 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model muse-ember-1.1-free · leak check clean over 1698 files, 8071 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model subq-savant-1.4-free · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model hy4-flash · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-flash · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model glm-5.3-flash · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.8-flash · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model qwen3.7-plus · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3.1-flash · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: prepare-loop · endpoint opencode-go · model minimax-m3 · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model deepseek-v4.1-flash · leak check clean over 1698 files, 8072 commits, 12 rules.

Stage-2 call, 2026-12-14: review-loop · endpoint opencode-go · model mimo-v2.6-pro · leak check clean over 1698 files, 8072 commits, 12 rules.
