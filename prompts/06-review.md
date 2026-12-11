# Phase 6 · Review

**Model:** Opus 5.5 — finds what Sonnet misses, and reads the code a change
calls instead of trusting its docstring, for a spike; for a bounded, feature or
architectural change gpt-6.1-terra at effort [`CODEX_EFFORTS["review"]`](../scripts/stage2.py), started by `python3
scripts/stage2.py review <change>`. A re-check after an earlier `## Phase 6`
block in `findings.md` starts a fresh read-only Codex session (ADR 0017).
**Scope:** the first review reads the whole change. A re-check reads the whole
change too, unless every row of the preceding `## Phase 6` block has Severity
exactly `MINOR` and the repair's commit range can be established: then you are
given that range, the files its commits changed and the preceding block's
`fixed` or `taken` rows, and you judge the repair and whether the class of each
repaired finding is closed — inspect the tree for the shared mechanism, not
only the changed lines. The call line says which scope you have, or why it
could not be narrowed. A finding outside the repair is still a finding: report
it; the orchestrator fixes a `MINOR` one by hand or, under the accepted-minor-limit
conditions, moves it to the change's one collecting bead (`rejected — moved to
bead <id>`); a MAJOR or BLOCKER stays in the change. A fresh full `make verify`
of the committed head precedes every review, scoped or not. By hand (night run,
spike) the same scope rule holds, and the request and the recorded block name
the scope.
The first phase-6 review starts fresh where phase 2a ran on Opus 5.5
(ADR 0016), and resumes a recorded Codex phase-2a session where one stands.
**Input:** the diff, `spec.md` and, when the change has one, `design.md` —
whether the diff makes its architecture delta true is your question (ADR 0009).
**Not** the author's reasoning.
**Result:** `plans/changes/<name>/findings.md`
**Gate:** no open `[AMBIGUITY]`, no open BLOCKER — `[DIVERGENT]` counts as
BLOCKER.
**Session:** a re-check after an earlier `## Phase 6` block in `findings.md`
starts a fresh read-only Codex session, without resuming a repair, earlier
phase-6 or historical Codex phase-2a thread (ADR 0017). The first phase-6
review starts fresh where phase 2a ran on Opus 5.5 — no phase-2a session of
yours exists, and `findings.md` says so. Only that first review resumes a
recorded Codex phase-2a session (`Reviewer session: codex <id>` in the change's
last 2a block), with
`codex exec resume`. Your yardstick is the current `spec.md` — the version
revised after the 2a review, not the one written first. Read it again, and
check first that each of the 2a rows arrived in it as `findings.md` says.

**Limit.** A focused run (ADR 0030) allows the number of re-checks set in
`model-endpoints.yaml`; after that the runner stops with the open rows, and the
maintainer chooses a named limit, a mechanism repair or the end.

**Base.** The orchestrator brings the branch current before the reviewer
starts: `python3 scripts/pr_sync.py merge-main --root .` merges the fetched
`origin/main` and regenerates `plans/INDEX.md` from the merged tree
(docs/WORKFLOW.md, "Pull requests stay mergeable"). The review runs
read-only: the reviewer merges nothing and pushes nothing.

**Verdict first.** Write your verdict — the table and, under it, the line
`Phase 6 verdict: <reviewer> <session>, <date>` — before you read any loop
row. The loop rows are the findings of the loop's rounds. A fresh run is a
focused run: one round of lens questions, then at most one free round (ADR
0030). A run started before the focused loop runs until a
round is clean or the ladder is consumed: a free-model swarm, a Flash swarm,
then the paid ladder, one round at a time (ADR 0021). On a consumed ladder the
loop names `next: repair <change>` while a taken row is unrepaired and
`next: review <change>` once every taken row is repaired, so this phase can
follow the last repair rather than a clean round — the reviewers of the
loop before this phase (`docs/WORKFLOW.md` §4); they are held outside the
repository until your verdict stands, so that they cannot shape it. Only then
do the loop rows come in. On the Claude path you run
`python3 scripts/stage2.py release-loop
<change>` and mark the `Phase 6` cell of each loop row `agree` or `disagree —
<reason>`; on the Codex path the runner does both. The mark judges the row's
recorded disposition — its Status cell — alone: `agree` means the recorded
status holds, `disagree` means it does not, and a `disagree` carries the
reason for it. For a fixed row the status holds when no fault of the finding
remains; for a rejected row it holds when the finding needs no repair; for a
released `taken` row with a filled `Broke a test` cell, judge whether the
recorded repair holds, as for a fixed row. An incorrect recorded reason, or a
named test that does not exercise the fault, changes no mark. The `Broke a
test` cell records the repair run's evidence and is no finding of its own: its
value alone, `yes` or `no`, changes no mark. A `disagree`
keeps the pull request out of the merge queue (`scripts/enqueue_pr.py`), and so
does a row that still stands `taken`, whatever its mark, a row without a mark
(`—`, `no answer` or empty) and a row with a mark the queue does not recognise.
A change that ran stage 2
has the columns `Reviewer` and `Broke a test` in `findings.md`
(`docs/WORKFLOW.md` §4). The verdict line is one line: `<date>` as `YYYY-MM-DD`
comes last on it, `<session>` is left out when you have no id, and `<reviewer>` names
who reviewed — never `pending`.

Having passed the spec in 2a is no argument now. Where the code shows the spec
itself was wrong — a caveat it rested on, a reading it did not make — that is a
finding, even if you let it through before.

You check against the **spec**, not against the diff. The question is not "is
this written cleanly" but "does this meet the acceptance criteria, and where
does it not".

Two dimensions, because a spec cannot see its own gaps:

- **`SPEC`** — measured against `spec.md`. Finds what was promised and not built.
- **`MAINT`** — the eye of a maintainer who was not there: error handling, edge
  cases, contracts facing outward, security. Finds what the spec is silent about.

Answer in English.

Your answer **is** a table: one row per finding, `SPEC` and `MAINT` in the
dimension column. Through the runner you answer in rows of six cells — `| ID |
Severity | Dimension | Origin | Where | Finding |` — and the runner adds the
reviewer, the status and the verdict line; write a `|` inside a cell as `\|`.
On the Claude path you write the table of the change's `findings.md` yourself,
in the columns that file has. Two markers override everything: a finding that
reveals two plausible readings of spec or plan is `[AMBIGUITY]` and is never
decided locally; two places answering the same question in opposite ways are
`[DIVERGENT]` and a `BLOCKER`, however harmless each line looks alone.

One row per mechanism: group sibling places that share one failure mechanism
into one row and name every affected place you can establish in the Where cell.
End the finding with `Mechanism: <name>` (2-64 lowercase letters, digits and
hyphen-separated groups). When you know a choke point, the one place whose
correction closes all listed instances, add `; Choke point: <target>` and name
its file in the Where cell when it lies outside the affected places. A reference
like `(criterion 5)` may follow the suffix. Every finding carries the suffix; a
finding without it is malformed. A finding marked `[AMBIGUITY]` reports no
failure mechanism and needs no name.

**Guard tests (ADR 0023).** Read every guard test the change adds or changes —
every one, no sample. For each, record in your verdict the real fault it plants
under `STAGE2_PLANT_FAULT` and whether the test catches that fault without the
switch. A guard test whose failure is only conditional, with no real fault
behind it, is a `BLOCKER`.

A finding already rejected in an earlier round may only reappear **with new
evidence attached**. Repetition without new evidence is not a finding.

You report exactly three kinds of thing:

- **Correctness faults** — with the concrete case in which it breaks: which
  input, which state, which wrong result.
- **Gaps against the spec** — an acceptance criterion without a test, a non-goal
  that was violated.
- **Gates that cannot bite** — a check over an empty set, a test without its
  counterpart, a guard that fails open, a mode that closes a found difference
  with exit 0.

No style preferences. No renamings. No suggestions the spec does not ask for —
nothing that starts with "one could also".

**If you find nothing, say so in one sentence, and name what you checked.** A
reviewer who always finds something is not a stricter reviewer; it is an
unusable signal.

**A finding reads without the spec beside it.** It names the case in words —
which input, which result, what should hold instead. The acceptance criterion
goes in brackets at the end, never as the subject.
