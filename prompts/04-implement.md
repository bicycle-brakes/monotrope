# Phase 4 · Implement

**Model:** Sonnet 5.5 — a solid worker given a clear plan; through
`python3 scripts/stage2.py implement <change>` and its leak check
(`docs/WORKFLOW.md` §4). One fresh Codex session follows a failed post-run
check. When Stage 2 is off, run
`python3 scripts/stage2.py implement <change> --stage2-off <REASON>`; only
Sonnet 5.5 at effort `medium` (`claude-sonnet-5-5`) builds and the reason is
recorded. A leak-check BLOCK stops; it never falls back.
**Input:** `@plans/changes/<name>/plan.md @plans/changes/<name>/spec.md`
**Gate:** `make verify` green on the final head before phase 6; each runner
attempt passes the targeted check or, where that is unsafe, the full one.

You follow the plan. You read the spec to know what you are building against.
Under the Stage-2 runner an implement attempt has
file tools but no command tool (a Codex repair attempt may run tests and
`make verify`, never commit): write no entry under `## Time used`, because the
runner measures each completed attempt itself and writes a line marked
"measured by the runner" (a rejected attempt gets one too); the runner
runs the targeted check after an implement or a repair attempt (the whole
touched and import-linked test files and the gates the touched kinds of file
feed; the full `make verify` when the attempt touches shared infrastructure, would run `tests/test_stage2.py` whole, or meets another fallback of the runner's targeted selection (`targeted_selection` in `scripts/stage2.py`: for example a `conftest.py`, production code without a linked test, an unreadable link inventory)), and makes the local checkpoint commit. A
targeted red fails the attempt; the full check never overrides it. An
implement attempt that adds production code (a Python or shell file) no test
reaches is refused before any test runs: add the test that reaches it. One full
`make verify` runs on the final head before phase 6. In an ordinary Stage-1 session, you still run the commands
and commits this prompt assigns to you, and the interactive session reads its own
clock and logs its own spans, as the appetite rule below says.

**Run the cheap checks before you hand back.** These are ruff (`ruff check` and
`ruff format --check` on changed Python files) and selected tests. Implement owes
every ledger test. Repair owes its findings' proofs and written ledger entries;
missing unwritten entries are named but not owed. With a command tool, run the
standing ledger tests and leave the applicable checks green. On a file-only route,
the runner runs ruff, then pytest over changed or new test functions, standing
ledger tests and, on a retry, previously failed tests. Missing ledger IDs never
reach pytest. The first red check ends the attempt (bead coding-harness-5tyh).
`findings.md` is the runner's: an edit you make there is put back before the checks.
That edit is not part of your work, and on its own it never fails the attempt.

**The plan is the contract.** Where it no longer holds — a file does not exist,
an assumption does not carry, a test cannot be written that way — you **stop**
and report in four lines:

```
expected:   what the plan says
found:      what is actually there
relevant:   why this changes the solution
proposal:   how to continue
```

The plan is then revised, never silently overwritten. A deviation that lives
only in the code is no longer a deviation on the next reading — it is the plan.

**The appetite is a stop.** The plan's card names one (`Appetite:`). *Time used*
is the sum of the spans of the sessions that worked under this prompt on this
change. Read `date` when a session starts or work resumes, between steps, before
each commit and when it ends (at its stop, resumption line or "done:" line);
never estimate it or recall it. A break inside a session counts, and the session's
status message says so; the time between two sessions does not. A stop ends the span; work that
resumes starts a new one, even in the same chat. When a span ends the session
records it with `python3 scripts/harness.py time-log <change> --start
<YYYY-MM-DDTHH:MM:SSZ> --end <YYYY-MM-DDTHH:MM:SSZ> --seconds <n> --verb session
--attempt <n> --route orchestrator --model <model> --result <accepted|rejected>`
(the outcome the span actually had: `rejected` when it ended red, at a stop or a cut; the same
fixed record the runner writes, from the clock readings, never a guess) — a chat
does not survive `/clear`; a counted break is in the seconds and the session's
status message names it. A model running under the Stage-2 runner never calls
it: the runner logs its attempts itself. When a reading shows the time used
has reached the appetite, stop once, in the labels above and in this order.
The first stop is a checkpoint, not a question, by day and at night
(maintainer, 2026-10-30 and 2026-12-06: the appetite never parks a lane): the
session goes on with a doubled appetite, writes the extension under `## Time
used`, and the appetite question enters the 15:00 block for information only.
At twice the card's appetite the change is cut to a draft pull request that
lists the open findings; the maintainer decides at the merge. An open
`[DECISION]` is asked as that decision itself, in the protocol's form (the
recommendation, real alternatives, yes accepts; `docs/WORKFLOW.md`, The
question protocol). The block below is asked only when a second finding of one
mechanism needs a structural choice about the change itself (`docs/WORKFLOW.md`
§4):

```text
expected:   the done-criterion of the card, and the mechanism that needs a
            structural choice
found:      what holds and what is open
relevant:   what the open part needs
proposal:   one of continue, cut, park or drop, with its reason, then the two
            strongest others and the number omitted (the question protocol)
```

- **continue** — the maintainer chooses the structure and the work goes on.
- **cut** — the done-criterion narrows to what already holds; only the work
  that makes that part pass its verification follows, and the stop and the
  pull request name what is cut as not-now.
- **park** — work stops and stays on its branch; the session ends with the
  resumption line. Never for the appetite alone.
- **drop** — the change is abandoned, and the reason goes into the handover.

While the stop waits, build nothing further; if the session must end first,
park. The appetite itself is never a reason to park: it doubles once by itself
and at twice its first value the change is cut to a draft pull request. Write
the answer under `## Time used`: the narrowed `Done when:` (it replaces the
card's line), or park or drop. A plan without a card has no appetite: run without
the stop, end the "done:" line with `of no appetite set`, and set none yourself.

**The last line says how the session ended.** When phase 4 ends, its last line
reads `done: <evidence> · <time used> of <appetite>`; the evidence names the
verification command, its result and the short commit — "done" without all
three is not done. A session that ends before that — at the appetite stop, the
four-line stop, a `[DECISION]` or the maintainer's stop — ends with
`Resume: when I start, I will <one action>`: one action, verb first, naming the
file, command or test it starts from. If the session writes a handover, that
line is the handover's "Next step".

**An ambiguous contract is not yours to settle.** "The plan is the contract"
governs deviations from an *unambiguous* one. Where the plan admits two
plausible readings, do not pick one: mark it `[DECISION]`, finish everything
that does not depend on the answer, then stop. Interpreting a contract is
intent, and intent belongs to a human — citing the contract does not authorise
choosing what it means, only following what it plainly says.

You write the test **with** the change, not after it — and for every test its
counterpart, which plants the fault and goes red.

**The ledger moves with the tests.** The commit that writes a test the
plan's `## Criterion ledger` names as not yet written removes `not yet
written` from its line. The commit that renames or removes a test a ledger
names changes that ledger line in the same commit, in an archived plan too.
The gate `criterion-ledger` turns `make verify` red on either one left behind.

**A foreign finding is taken on evidence.** Where a change ran stage 2, the
review loop's models and the phase-6 reviewer (Opus 5.5) report findings
(`docs/WORKFLOW.md` §4). A finding of either is taken
only when a test demonstrates it or the spec supports it; otherwise it is
rejected with its reason and stays in `findings.md` as a disagreement. This
holds in every repair round, so a finding about something the spec does not
cover needs a test, or it is rejected. `04b-review-loop.md` says how the loop
rows are decided and recorded.

**Repair.** The orchestrator decides taken or rejected and hands every taken
row to `python3 scripts/stage2.py repair <change>` — Codex (`gpt-6.1-terra`),
then a fresh Codex attempt and Sonnet 5.5 after failed post-run checks,
repairs them in one guarded call (ADR 0017). Codex may run tests and
`make verify` in its configured sandbox but never commits; the phase-6
re-check is a fresh read-only Opus 5.5 call. The model answers one fixed line per row:
`<ID>: fixed — tests/<path>::<function>`, or `<ID>: fixed — not a test —
<reason>` for a row taken as `taken — not a test`. A code row needs a test
that is red first — it fails on the baseline's code — and the runner runs
that proof itself, then writes each row's Status and ends in one checkpoint
commit. When the fault itself raises an exception, catch that specific
exception in the regression test body and fail with `assert` or
`pytest.fail` so the baseline failure states the test's expectation. A row the
orchestrator took as `taken — guard test — <reason>` is the
one exception (ADR 0023): its test changes only test code, plants its real
fault under `STAGE2_PLANT_FAULT`, and is proven red with the switch and green
without it on the attempt's code; the answer is `<ID>: fixed — guard test —
tests/<path>::<function>`. The first implementation never uses this form.
