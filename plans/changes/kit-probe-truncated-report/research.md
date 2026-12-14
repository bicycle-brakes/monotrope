---
title: "Research — kit-probe-truncated-report"
status: draft
implementation_status: none
date: 2026-12-14
last_reviewed: 2026-12-14
updated: 2026-12-14
supersedes: null
superseded_by: null
bead: coding-harness-lny3
owner: Data Architect
provenance: ai-drafted-reviewed
produced_by: {kind: llm-session, name: claude-code, version: "2026-12-14", model: "claude-haiku-5-5"}
review: {status: pending, approved_by: null, approved_at: null}
tags: [research]
---

# kit probe truncated report — Research

## Topic (bead coding-harness-lny3)

> scripts/kit/probe.py::_faelle checks that junit.xml exists, then calls ET.parse on it. If the pytest run is killed while writing, the ParseError leaves the probe as a traceback; pytest's return code and stderr are discarded too. The gate still fails, so nothing passes wrongly, but the CI log reads like a bug in the probe. Existed before change queue-test-red-in-probe; raised there in loop round 2 (2026-12-14) by deepseek-v4.1-flash (H2-1) and qwen3.8-flash (R2-2), rows not admitted by the runner because they name no line. Read in the code, not reproduced. Priority is the night session's default.

Stage-2 call, 2026-12-14: explore · attempt 1 · route haiku · endpoint claude-code-plan · model claude-haiku-5-5 · leak check clean over 1709 files, 8176 commits, 12 rules.

## Runner exploration — 2026-12-14

## Research: kit-probe-truncated-report

Scope: `scripts/kit/probe.py::_faelle` and the code around it, read in the worktree. Nothing was run: no probe, no pytest, no test. The bead's claim ("read in the code, not reproduced") is taken as the starting point and checked against the source below.

### What exists today

- **`scripts/kit/probe.py`, `_faelle(ziel)`**: runs pytest in the throwaway tree as a child process with `subprocess.run([sys.executable, "-m", "pytest", "tests/", "-q", "--tb=short", "-p", "no:cacheprovider", "--junit-xml=<ziel>/junit.xml"], cwd=ziel, capture_output=True, text=True, env=umgebung)`. The return value of that call is not assigned and not checked, so pytest's return code and its captured stderr are dropped.
- After the run, `_faelle` returns an empty `Cases` if `junit.xml` does not exist. If the file exists, it calls `ET.parse(bericht)` with no `try`/`except`. A file cut off mid-write makes that call raise the standard-library XML parse error, which is not caught anywhere in `_faelle`.
- The loop after the parse takes each `testcase` element, marks it as skipped, passed or red (`failure` or `error` child), and collects the text of red elements into `Cases.details` through `_cut`.
- **`Cases`** (`probe.py`, class `Cases`): a `dict[str, bool]` with an extra `details` attribute. This is the only result type that carries failure texts.
- **`fahre()`** (`probe.py`): makes a temp directory, calls `_baue(ziel)`, then `_faelle(ziel)`, and removes the directory in `finally`. Nothing catches an exception from `_faelle` here either, so it propagates.
- **`pruefe(faelle=None)`** (`probe.py`): if `fahre()` returns an empty map, it adds a BLOCK with the text "the probe collected not a single test case". An exception from `_faelle` is not turned into a finding; it reaches the caller.
- **`main`, `--messen` branch** (`probe.py`): calls `fahre()` directly and prints `# <n> red of <m>` with the `REIST_NICHT` lines. An exception from `fahre()` goes out as a traceback.
- **`_cut(text)`** (`probe.py`, `TEXT_HEAD = 500`, `TEXT_TAIL = 1500`): cuts one failure text in the middle, with a note. This is a different mechanism from the one the bead describes. It truncates failure texts, not the report file.
- The module comment above `BESITZER_FALL` says `_faelle` keys every case by its junit classname, a fact the bead does not mention.

### Where it lives

- Code: `scripts/kit/probe.py` (`_faelle`, `fahre`, `pruefe`, `main`, `Cases`, `_cut`).
- Tests: `tests/test_kit_probe.py`. Its helper `_cases` replaces `subprocess.run` with a fake that writes a well-formed `junit.xml` in one fixed shape. `test_probe_pytest_remains_serial` replaces `subprocess.run` and calls `_faelle` on an empty directory, asserting `{}`. `_child_environment` does the same for the environment. Grep of the file finds no test that writes a malformed or partial `junit.xml`, no test that sets a non-zero return code from the fake run, and no test that checks stderr.
- The probe is run as the acceptance gate `python3 scripts/kit/probe.py --strict`, listed in `decisions/gates.yaml` under the gate `leerprobe`, title "The kit probe holds over the tracked tree".
- The bead (coding-harness-lny3) and the change `plans/changes/kit-probe-truncated-report/research.md` hold the topic text. The text names two raisers from loop round 2 of `queue-test-red-in-probe`: H2-1 and R2-2. Their rows were not admitted by the runner, because they name no file and line.

### What is unclear

- **Which way the report can be cut.** The topic says a pytest run "killed while writing" leaves a `ParseError`. I did not check when pytest writes `junit.xml` (at session end, or incrementally) or whether a kill leaves a partial file, an absent file, or a complete one. Without that, it is not established that a partial file occurs at all. If the file is absent, `_faelle` returns an empty map and the probe reports "not a single test case", not a traceback. This is the main open question.
- **What the standard-library parse error is called and what it carries.** `ET.parse` on malformed XML raises the standard-library XML parse error. I did not confirm the exact class name or message against the installed Python version. Nothing in the repository catches or mentions it.
- **Whether "truncated" in the change name means the report file or the text.** The folder name says "truncated report". The bead describes a cut-off `junit.xml`. `_cut` already truncates failure texts in the output, so the name could be read either way. The research does not settle which one the change means.
- **The return code and stderr.** The bead says both are discarded. The code confirms that. I did not check whether a non-zero return code without a report (for example a collection crash before the junit writer opens the file) produces a different outcome from the one for a killed run.
- **Whether `probe.py` is itself in the copied kit mechanism.** `_baue` copies files listed by `nach_rolle()["mechanismus"]`. I did not read the classification to establish whether `scripts/kit/probe.py` and `tests/test_kit_probe.py` appear there.

### Which files a change would have to touch

Code paths this topic reads or would change, by file and symbol:

- `scripts/kit/probe.py`: `_faelle` (the run, the discarded result, the `ET.parse` call), and possibly `fahre` and `main` where an exception would surface.
- `tests/test_kit_probe.py`: the helper `_cases` and the fake `subprocess.run` pattern show the shape a test would need. No existing test covers a malformed report or a non-zero return code.

### Neighbours (for the `neighbours:` header)

The `research.md` skeleton has no `neighbours:` key, and the phase requires one. Candidates I found, by path:

- `plans/changes/archive/2026-12-13-kit-probe-red-cases/` (archived). Its `decisions.md` and `findings.md` cover the same probe, the child `PYTHON` environment and the test file. It has `spec.md`, `research.md` and `plan.md`.
- `plans/changes/queue-test-red-in-probe/` (not in `archive/`; its status I did not check). Its `research.md` names `_faelle` (keeps only the boolean, `fahre` removes the junit file). Its `findings.md` holds the row R5-3 about `_faelle`, which was admitted as a finding. Its `plan.md` contains the test `test_unexpected_failures_show_their_own_junit_details`.

No living spec in `plans/specs/` mentions the probe. `decisions/` has one match, the `leerprobe` gate in `decisions/gates.yaml`.

### Notes for whoever fills the file

- The skeleton's frontmatter says `provenance: human-written` and `owner: Data Architect`. Whoever fills the file with model output must set the provenance and add `produced_by:` and `review:` (per the note in the file itself). I did not edit the file.
