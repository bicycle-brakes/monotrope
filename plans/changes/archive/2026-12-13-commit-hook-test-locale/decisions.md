---
title: "Decisions — commit-hook-test-locale"
category: decisions
status: accepted
implementation_status: done
date: 2026-12-12
created: 2026-12-12
last_reviewed: 2026-12-13
updated: 2026-12-13
supersedes: null
superseded_by: null
bead: coding-harness-2mou
owner: Data Architect
provenance: ai-drafted-reviewed
tags: [decisions]
---

# Decisions — commit-hook-test-locale

## SKIP · interview

status: skipped
reason: bounded test bug with a fixed scope in the bead — three tests of `tests/test_commit_hook_stamp.py` compare git's English wording while the helper `_env` inherits the caller's locale; the bead names the fix (the helper pins the C locale for every git call). The maintainer made the timing- and environment-dependent tests rank 10 of night run 2026-12-11-a on 2026-12-11 ("Wackelige Tests reparieren"); no choice is left for an interview.

## Flash spec round — settled by the orchestrator (2026-12-12)

Twenty-two rows of the cheap first round (deepseek-v4.1-flash, five passes), all taken; they fall into four groups. Each settlement stays inside the bead's text; the Opus round reviews the result. Nothing here was run.

- **FS-1 · what the helper pins and who wins (F1-1, F2-2, F2-5, F4-4, F5-4):** `_env` sets `LC_ALL` to `C` and removes `LANGUAGE` from the environment it builds, before it applies the caller's `extra`. An inherited value therefore never reaches Git, and a value a test passes explicitly still wins, as for every other variable of that helper. `LANG` and the other `LC_*` variables stay as inherited; `LC_ALL` outranks them.
- **FS-2 · criteria that can go red on any machine (F1-2, F1-3, F2-1, F2-3, F3-1, F4-2, F4-3, F5-1, F5-2, F5-3, F1-5):** the criteria speak about the environment the helper returns, not about the language Git prints, so no installed locale or message catalogue is needed. One new test in `tests/test_commit_hook_stamp.py` sets `LC_ALL=de_DE.UTF-8`, `LANG=de_DE.UTF-8`, `LC_MESSAGES=de_DE.UTF-8` and `LANGUAGE=de` in the process environment (pytest's `monkeypatch`) and asserts that `_env()` returns `LC_ALL == "C"` and no `LANGUAGE`; a second assertion shows that `_env(LC_ALL="de_DE.UTF-8")` returns the passed value. The phrase "conflicting inherited locale settings" leaves the spec; those four values replace it. The criterion on Git's printed `Aborting` and the special run in the Definition of Done are dropped: the test replaces both.
- **FS-3 · the third failing test (F1-4, F2-4, F3-2, F4-1):** the criterion "its existing tests pass under those settings" is dropped. `test_commit_stamps_staged_held_documents` stays out of scope, as the non-goal says; if it is red in the full check for a reason other than the locale, the build stops and reports it instead of diagnosing it here. The Definition of Done keeps the ordinary green `make verify`.
- **FS-4 · scope and wording (F2-6, F3-3):** the change touches `_env` and adds the test of FS-2, nothing else. The installer launches without an explicit environment in `_install_hook` (line 173) and at lines 591, 806 and 1013 keep inheriting the session environment. The tracked-tool bootstrap and hook-install launches at lines 646 and 985 pass `_env` and receive its locale pin. The Problem section says "three assertions in two tests", as row F3-3 counts them (lines 779, 795 and 1045 after the test insertion; the original row cited lines 765, 781 and 1031); the interview-skip record above keeps its wording as dated history.
