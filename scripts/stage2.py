#!/usr/bin/env python3
"""stage2.py - the one way this repository starts a foreign model.

**What this is.** Stage 2 lets a reviewer from another vendor read framework
content: the review loop (4b) runs on OpenCode Go through Pi, at the one
address the `model-endpoints.yaml` record admits (`stage2_go`), until a round
is clean - a
discovered free-model swarm first, the declared Flash swarm next, then one
declared paid model per round (ADR 0021); Codex drafts the spec, the design
and the plan (2, 2b and 3; GLM 5.3 after two failed Codex attempts);
Opus 5.5 reviews the spec (2a) and the change (6); Sonnet 5.5 implements
(phase 4, a fresh writable Codex session after a failed post-run check) and
Haiku 5.5 explores (phase 1) a `bounded` change or a `spike` without a Z.ai
credential (bead coding-harness-364q),
while a `feature` or `architectural` change explores through the research
swarm (ADR 0020 draft: a finder trio maps the sources; three repository
seats cover topics 1–8, three online seats plus selected Go free models
cover topics 9–11; fresh tool-free Opus 5.5 reconciles all eleven topics).
A declaration in `model-endpoints.yaml` stops nothing; this runner stands
between the rule and the call.

    python3 scripts/stage2.py prepare-explore <change> # report seat and free-model availability before phase 1
    python3 scripts/stage2.py explore      <change>   # the swarm or Haiku by class, phase 1
    python3 scripts/stage2.py draft        <change>   # Codex, phases 2, 2b and 3; GLM 5.3 after two failed attempts
    python3 scripts/stage2.py spec-review  <change>   # Opus 5.5, phase 2a; a Flash spec round before the first one
    python3 scripts/stage2.py --spec-review-inventory # which changes lack a current spec review (the morning inventory)
    python3 scripts/stage2.py implement    <change>   # Sonnet 5.5, then Codex after a failed check unless stopped, phase 4
    python3 scripts/stage2.py repair       <change>   # Codex, the taken findings; Sonnet 5.5 after two failed checks
    python3 scripts/stage2.py prepare-loop <change>   # availability report before a fresh phase-4b run
    python3 scripts/stage2.py review-loop  <change>   # one round, until clean or a consumed ladder names the next step
    python3 scripts/stage2.py triage       <change> 'L1-1=taken — not a test' 'The finding only strengthens a test.'   # record a decided loop row locally: no model, no proof mark
    # Triage refuses ordinary taken for test-only locations; use taken — not a test — <reason>.
    # A taken decision takes --origin base or --origin fix-r<N>, which sets the row's Origin cell too.
    # The Broke a test proof mark stays the runner's; triage supplies no repair evidence.
    python3 scripts/stage2.py release-loop <change>   # loop rows into findings.md
    python3 scripts/stage2.py release-loop <change> --restart --reason <text>   # maintainer only: a fresh run
    # ... --restart --supersedes <key> --reason <text>: archive another worktree's active record
    # (repeat --supersedes for every active key a refusal names) and restart fresh here.
    python3 scripts/stage2.py review       <change>   # Opus 5.5, phase 6; every call is fresh and read-only
    python3 scripts/stage2.py probe        <change>   # one call per free and paid member; each call is recorded in the change's findings
    python3 scripts/stage2.py session      <change>   # interactive Codex/Pi, a Terminal window

A fresh loop run and the probe check `tools/pi/pi --version` against `PI_VERSION` first;
any other answer refuses with exit 2 before the leak check and before any call.
A fresh loop run forces a live catalog refresh (`pi update --models`) before it
lists the models (`pi --list-models`) in the same fresh scratch directories; a
failed or timed-out refresh refuses instead of listing a stale cache.

`explore`, `implement` and `repair` accept `--stage2-off <REASON>`: the declared
Stage-1 route uses Haiku 5.5 or Sonnet 5.5. A leak refusal never falls back.
Implement lets the model edit but not run commands; before its post-run check the
runner applies ruff's safe fixes and its formatter to the changed Python files
under `scripts/` and `tests/`, runs the selected verification - the targeted
check for implement and repair, the admitted full `make verify` where a targeted
coverage is unsafe - checks the time log and
makes the one checkpoint commit. New production code without a reachable test
refuses an implement attempt before any test runs (bead coding-harness-0swp). A
failed attempt leaves its diagnostics and the files its model changed, quoted,
below its audit line in `findings.md`. `repair` takes every taken finding of
the loop record, the released blocks and the phase-6 tables to Codex in one
call (a fresh Codex attempt after a failed check, then Sonnet 5.5; a failed call
stops), proves each repair of code with a test that was red first, and marks the
rows `fixed` from the answer's fixed lines. The implement and repair post-run
checks are targeted when
their coverage can be determined safely - the whole touched and import-linked
test files, ruff
over the touched Python files and the local gates the file kinds need, outside the
verify admission - and the admitted full `make verify` otherwise; a targeted red
fails the attempt and never calls the full check to override it. The draft's
document check runs only the locally runnable document gates, outside the
admission. `review` (phase 6)
runs a fresh full `make verify` of the current head before it calls the reviewer,
and refuses a red, unstartable or timed-out check.
Codex runs in its configured `workspace-write` sandbox; the tests do not measure that
confinement.

`session` starts one interactive Pi or Codex session in a new macOS
Terminal window, inside the change's dedicated worktree
(`<main checkout>/.claude/worktrees/<change>`, attached branch, that directory
as the working one). It takes `--model <id>` - exactly as
`model-endpoints.yaml` lists it: a plain id on `openai-codex` runs the
official Codex CLI, a full `opencode-go/<model>` id runs the pinned Pi (the
id names the endpoint, not the program) with a runner-supplied policy
extension when `opencode-go` lists the bare `<model>` - and `--handover <path>`
for a file inside the worktree (default: the change's `handover.md`); its full text is the first
prompt. The declaration and the leak check run as for every call, the second
time immediately before the window opens, and one audit line goes into
`findings.md` as `dispatch pending.`, replaced afterwards by `accepted` or
`failed`. **Accepted means Terminal took the command**, not that the CLI
started, signed in or the model answered: what follows shows in the window.
The leak check covered this launch only - later edits, later prompts and a
model switched in the UI are not scanned, and the terminal permissions
confine nothing at the operating-system level; another model starts again
through this runner. `--model` and `--handover` belong to the session verb
alone, and `--stage2-off <REASON>` to explore, implement and repair.

**What every call carries** (before it starts, in this order):

1. the change named, and `plans/changes/<change>/` a directory; its phase
   artefact with a `bead` in its header;
2. an endpoint the declaration clears: present, the model listed, `framework`
   among what it may see, a residency other than `nicht-erklaert`;
3. the leak check (`scripts/leakcheck.py`), in this process, immediately before
   this call, over the change, the tree, the history and the call's own prompt;
4. one line in the phase's durable artefact naming the date, the verb, the
   endpoint, the model and the leak check's three numbers;
5. an empty standard input, and an environment the runner built from an
   allow-list - never the caller's. The one exception is the caller's selected
   Claude profile (`CLAUDE_CONFIG_DIR`): a subscription Claude call receives
   it, so the runner's Claude calls use the account the calling session chose
   (docs/WORKFLOW.md, "Stage 2").

**Reads: what each call can reach.** The Claude Code calls (explore, the
draft's GLM attempt, implement, spec-review, review and the Sonnet 5.5 fallback attempts) start in the worktree
with `--restricted` and no `--add-dir`; `claude --help` says `--restricted`
"confines the file tools to the working directories", so
`~/.config/cc-routing/secrets.env` is outside what those file tools reach.
That is the CLI's documented behaviour, not measured here. Codex's draft, implement and
repair attempts have command tools in the configured `workspace-write`
sandbox; a repair may run tests and `make verify` but must not commit or run
git commands that change the repository. Codex's draft, implement and repair
calls are not confined in their reads: only the prompt's request bounds them
to the worktree and the repository's git directory. **The paid review
loop's Pi calls are not among them, and they are not confined:** a round's
`read` reaches files outside the worktree (measured with Pi 1.1.0, research
§L), and the secrets file is among them; only the prompt's request bounds it -
to read nothing outside the worktree and the repository's git directory, a
request and not a lock. That
is the residual risk ADR 0007 accepted for its reviewers on 2026-09-30, which
ADR 0011 extends to the rungs. **The free swarm's calls are the exception:**
they get no tools at all (`--no-tools`, a scratch working directory) and their
prompt carries nothing but static instructions and bounded hunks of the
implementation diff (ADR 0021, decision 3). The loop's isolation flags (no
extensions, MCP
servers, skills, context files, prompt templates or themes; no approval; a
fresh agent directory and home per call) are configured on every call and
were measured once by hand on the pinned version; the suite starts no real
Pi, and the version pin (`require_pi`) is what ties the measurement to the
call. The phase-6 review calls are Claude Code calls with Read, Grep and Glob only; a draft's
Codex call runs in `workspace-write`, and the runner puts back what lands
outside the change folder. The swarm's free researcher contexts are a
different route: fresh scratch working directory, home and agent directory,
every discovery surface off, only the runner-owned research-tools extension
loaded, and no repository path in play - the offline capture on the pinned Pi
with synthetic private canaries, not this suite, is their isolation evidence
(ADR 0020 draft).

**The loop record** lives outside the worktree
(`${XDG_STATE_HOME:-~/.local/state}/coding-harness/stage2/<change>@<digest>/loop.md`):
the rounds' rows, the run's stage snapshot (`Loop state:`, the runner's own
line), and the orchestrator's decision on each row, until the phase-6
verdict is written and `release-loop` carries them into `findings.md`. The
release is the only thing that deletes the record, and it deletes nothing that
has not arrived: every loop row, and every other line of the record as it
stands, is in `findings.md` first. Not carried are only the record's own
furniture: its heading, its intro, the round headings, the tables' header and
separator, and the blank lines outside the reviewer's words. The reviewer's
words are carried exactly as they came - a heading, a code comment or a table
line with a loop id included; only a line of the round tables the runner wrote
that carries a loop id and cannot be read as a row refuses the release,
because the orchestrator has to decide that row. A round counts as completed
when at least one of its members succeeded and answered - with rows or with
"no finding"; an attempt in which every member failed is no round, consumes no
stage and is refused as a failed call.

Exit: 0 done, 1 a call or implementation post-check failed, 2 refused.
"""

from __future__ import annotations

import argparse
import ast
import contextlib
import contextvars
import datetime as dt
import fcntl
import functools
import hashlib
import io
import json
import os
import random
import re
import secrets
import shlex
import shutil
import signal
import stat
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
from collections import Counter
from collections.abc import Callable, Iterable, Iterator, Sequence
from dataclasses import dataclass, field
from pathlib import Path

import venv_guard  # noqa: F401
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_adr_answers  # noqa: E402
import check_criterion_ledger  # noqa: E402
import check_frontmatter_current  # noqa: E402
import check_interview_minimums  # noqa: E402
import check_question_context  # noqa: E402
import ci_gates  # noqa: E402
import findings_reader  # noqa: E402
import jobs  # noqa: E402
import leakcheck  # noqa: E402
import merge_guard  # noqa: E402
import model_admission  # noqa: E402
import next_step  # noqa: E402
import plans_registry  # noqa: E402
import research_records  # noqa: E402
import stage2_free  # noqa: E402
import stage2_go  # noqa: E402
import stage2_review_lenses  # noqa: E402
import stage2_review_policy  # noqa: E402
import time_records  # noqa: E402
import touch_map  # noqa: E402
import verify_duration  # noqa: E402
import verify_lock  # noqa: E402
import verify_run  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent

# (endpoint, model, effort) - what the declaration must clear and the call pins.
# The reviews have no fixed tuple: their model is the round's rung of the
# `opencode-go` entry's admitted `review_ladder` subgroup (the ladder, see `ladder`).
GLM_FLASH = ("glm-coding-plan", "glm-5.3-flash", "max")
# GLM 5.4 (5.3 until 2026-11-23; Z.ai launched 5.4, maintainer), not Flash — no glm-5.4-flash exists: the draft's fallback routes here (the repair did until ADR 0017), shared with stage2_runs.py.
GLM = ("glm-coding-plan", "glm-5.4", "max")
# The endpoints whose models a subscription carries until a declared end date: each listed model
# needs a dated, sourced `modelle_terms` record with `valid_until`, and no call runs after that UTC
# day (bead coding-harness-dcu3). `opencode-go` keeps its fuller paid-terms rule (`terms_problem`).
# Each endpoint maps to the subscription's name its expiry notice and refusal give (phase 6, F6-4a).
SUBSCRIPTION_TERMS_ENDPOINTS = model_admission.SUBSCRIPTION_TERMS_ENDPOINTS
# The Flash swarm of a run without an availability preparation (model-registry-admission, criterion 16).
FLASH_SIZE = model_admission.FLASH_SIZE
HAIKU = ("claude-code-plan", "claude-haiku-5-5", None)
SONNET = ("claude-code-plan", "claude-sonnet-5-5", "medium")
# Codex's reasoning effort, one entry per runner verb (bead coding-harness-yzk): draft runs
# at `high`, while implement and repair run at `medium`. The `review` entry is unused since 2026-12-15:
# phase 6 runs through `OPUS_REVIEW` and no Codex route. This mapping is the one place a later adjustment
# edits - the instructions link its entries and the tests read them. A call's verb selects the
# entry, retries included: the `codex-repair` route label names a retry of draft and repair and
# picks no policy of its own. `CODEX` keeps its endpoint identity with an empty effort slot;
# `run_codex` takes the effort from the caller's verb instead.
CODEX_EFFORTS = {"draft": "high", "repair": "medium", "review": "high", "implement": "medium"}
CODEX = ("openai-codex", "gpt-6.1-terra", None)
# The phase-6 reviewer: Opus 5.5 at effort high, read-only through the Claude route (routes-without-codex).
OPUS_REVIEW = ("claude-code-plan", "claude-opus-5-5", "high")
# Opus 5.5, the spec review (2a) since ADR 0016: the strongest review on the repository's highest-demand effort.
OPUS = ("claude-code-plan", "claude-opus-5-5", "xhigh")
# The change classes (check_interview_minimums.py's vocabulary). Explore routes on
# one: the swarm for the two large classes, the single explorer for the two small
# ones (ADR 0020 draft). Stated before the spec exists - explore-only `--class`
# or the headers of `research.md` and `spec.md` - and every available statement must agree.
CLASSES = ("spike", "bounded", "feature", "architectural")
SWARM_CLASSES = ("feature", "architectural")
# A new ADR file of a draft: four digits, a slug of lowercase letters, digits and hyphens. Counted against the
# merge base of the baseline and origin/main, so a second draft may edit the ADR the first one committed.
NEW_ADR = re.compile(r"docs/adr/\d{4}-[a-z0-9][a-z0-9-]*\.md")
# The plan card's lines, in the order the drafted plan.md must open with (spec, criterion 15).
CARD_LABELS = ("For you:", "Done when:", "Appetite:", "Not now:", "Pre-mortem:")
# The phase prompts a draft carries in full, in drafting order (spec, criterion 3).
DRAFT_PROMPTS = ("02-spec.md", "02b-design.md", "03-plan.md")
GLM_BASE_URL = "https://api.z.ai/api/anthropic"
OPENCODE = "opencode-go"
# The runner's own Pi (bead coding-harness-agx, ADR 0019): one repository-local
# install under `tools/pi/`, started only through its wrapper. The pin has one
# source - the manifest the wrapper enforces - and is read from it, so a moved
# pin cannot leave the runner checking a version it no longer ships. A missing
# or floating pin stops the import: without it the runner has no pin to check.
# The loop's isolation was first measured by hand on Pi 1.1.0 (research §L);
# the offline contract suite now measures the pinned install itself.
PI_TOOLS_DIR = REPO_ROOT / "tools" / "pi"
PI_WRAPPER = PI_TOOLS_DIR / "pi"
PI_MANIFEST = PI_TOOLS_DIR / "package.json"
PI_PACKAGE = "@earendil-works/pi-coding-agent"


def _pi_pin() -> str:
    """The exact Pi version `tools/pi/package.json` pins - anything else stops the runner."""
    try:
        manifest = json.loads(PI_MANIFEST.read_text(encoding="utf-8"))
        pin = manifest["dependencies"][PI_PACKAGE]
        exact = isinstance(pin, str) and re.fullmatch(r"\d+\.\d+\.\d+", pin) is not None
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, KeyError, TypeError):
        exact = False
    if not exact:
        raise SystemExit(
            f"stage2: {PI_MANIFEST} does not pin an exact {PI_PACKAGE} version; "
            "the runner has no pin to check (see tools/pi/README.md)."
        )
    return pin


PI_VERSION = _pi_pin()
PI_TOOLS = "read,grep,find,ls"
# A reviewer call that has not ended after this many minutes is stopped (spec, criterion 15);
# raised from 30 by the maintainer on 2026-10-24.
REVIEWER_MINUTES = 45
# The exit code of a loop that finished, told apart from the refusal's 2 (R-11 of the review-swarm review).
CLEAN_CODE = 3
# The exit code of an implement run that ended because an attempt left no work and reported why
# (bead coding-harness-b46l); 0, 1, 2 and 3 already have their meanings.
STOP_CODE = 4
# `pi --version` that has not ended after this many seconds is a Pi off the pin (spec, criterion 27).
PI_VERSION_SECONDS = 30

CODEX_ASK_RULE = (
    "Bash(codex *)",
    "codex typed directly skips the leak check and the declaration; the runner is the way in",
)

READ_REQUEST = "Read nothing outside this worktree and the repository's git directory."
# The reviewer's one instruction on the Origin cell (bead coding-harness-mwzv.14): the placeholder is
# the character `answer_block` writes for a row without a test mark. The sentence names no valid Origin,
# so a reviewer cannot hand the Origin check a value it would pass unseen.
ORIGIN_SENTENCE = "Write `—` in the Origin cell: the orchestrator sets the value when it decides the row."
ANSWER_FORMAT = (
    "Answer with table rows only: one row per finding, exactly six cells, no header and no other text -\n"
    "`| ID | Severity | Dimension | Origin | Where | Finding |`. Write a `|` inside a cell as `\\|`.\n"
    "The severity cell is free text (BLOCKER, MAJOR or MINOR is the convention); the orchestrator\n"
    "decides what is taken, so a word of your own is not a fault.\n"
    f"{ORIGIN_SENTENCE}\n"
    "The runner adds the reviewer, the status and the test mark. When there is no finding, answer exactly: No finding."
)
# The mechanism contract of the loop rounds and phase 6 (bead coding-harness-har2.1): one row per
# failure mechanism with every affected place the reviewer can establish, and the final
# `Mechanism:` suffix naming the shared cause. The spec review's answer format stays without it,
# so its exactly-once severity invariant and its contract are untouched (spec, criterion 7).
MECHANISM_ROW_INSTRUCTIONS = (
    "Group sibling places that share one failure mechanism into one row, and name every affected\n"
    "place you can establish in the Where cell. When you know a choke point - the one place whose\n"
    "correction closes all the listed instances - name it too, in the Where cell when it lies\n"
    "outside the affected places.\n"
    "End the finding cell with `Mechanism: <name>`: 2-64 lowercase letters, digits and\n"
    "hyphen-separated groups. When you know a choke point, follow the name with\n"
    "`; Choke point: <target>`. A reference like `(criterion 5)` may follow the suffix. Every\n"
    "finding carries the suffix; a finding without it is malformed. A finding marked `[AMBIGUITY]`\n"
    "reports no failure mechanism and needs no name."
)
# The asked-again call after a malformed answer (bead coding-harness-70rw): the
# sentence names what went wrong, the format instruction follows it again.
FORMAT_REMINDER = (
    "Your previous answer was not in the required format, so it could not be read as findings; answer once more."
)
# The one asked-again call of phase 6 after a verdict detected as German (bead coding-harness-tscc): a fresh
# call with no session, so its prompt carries this sentence, the first answer and the answer format itself.
LANGUAGE_REMINDER = (
    "Your previous verdict was not in English, so write the same findings again in English, in the same table form."
)
# The fixed German-detection heuristic of phase 6 (bead coding-harness-tscc): German function words, plus
# any word with ä, ö, ü or ß, among the words of the combined Finding cells outside quotations, backticks and
# code-like tokens. A verdict is German at GERMAN_MIN_WORDS such words and at least one in GERMAN_RATIO_DENOMINATOR
# of all words. An approximation, not a language classifier: it can miss short or mixed German prose.
GERMAN_WORDS = frozenset(
    """
    der die das den dem des ein eine einen einem einer eines und oder nicht ist sind wird werden wurde wurden
    bei mit nach von vom zum zur auf aus für über durch ohne gegen unter zwischen vor im beim ins
    kann können muss müssen soll sollte haben dass wenn dann auch aber als wie nur noch sich sie wir
    kein keine keinen dieser diese dieses diesem diesen weil damit jedoch sowie obwohl dadurch trotzdem
    stattdessen sondern bereits gibt gilt je
    """.split()
)
GERMAN_MIN_WORDS = 3
GERMAN_RATIO_DENOMINATOR = 8
_QUOTED_SPAN = re.compile(r"`[^`]*`|\"[^\"]*\"|“[^”]*”|„[^“]*“|«[^»]*»")
_CODE_LIKE_TOKEN = re.compile(r"/|\w\.\w|_|:\d+\W*$")
_LETTER_WORD = re.compile(r"[^\W\d_]+")
# Phase 6 alone records guard evidence beside its verdict (spec, criterion 9; ADR 0023): the
# six-cell findings format stands unchanged, and every guard test the change adds or changes
# gets one line of its own, separated from the verdict before the verdict is checked.
PHASE6_GUARD_EVIDENCE = (
    "Beside the findings or beside `No finding.`, record one evidence line for every guard test this "
    "change adds or changes - a test whose source names `STAGE2_PLANT_FAULT`:\n"
    "`Guard evidence: tests/<path>::<function> — fault: <description> — catches without switch: "
    "<yes|no and reason>`.\n"
    "An evidence line is not a finding row and never replaces one; findings keep their six cells."
)
PHASE6_GUARD_INSTRUCTION = (
    "Read every guard test the change adds or changes from the test's source and the implementation "
    "diff - every one, never a sample. Name the real fault the test plants under `STAGE2_PLANT_FAULT=1` "
    "in the fault description, and answer `yes`, or `no` with the reason, on whether the test would "
    "still catch that fault without the switch. The loop rows are withheld until your verdict stands, "
    "so no evidence may come from them. A test that only fails conditionally on the switch, planting "
    "no real fault in what it exercises, is a BLOCKER finding, however green its two runner runs are."
)
# A phase-6-specific answer instruction replaces, rather than contradicts, `ANSWER_FORMAT` for
# this call only (spec, criterion 9).
PHASE6_ANSWER_FORMAT = (
    ANSWER_FORMAT.replace(
        "no header and no other text", "no header; guard-evidence lines may stand beside the rows"
    ).replace(
        "When there is no finding, answer exactly: No finding.",
        "When there is no finding, write `No finding.` as the verdict; guard evidence stands beside it.",
    )
    + f"\n{PHASE6_GUARD_EVIDENCE}"
)
# Phase 6 carries the mechanism instructions inside its answer format: the verdict call reads one
# instruction block, and `PHASE6_ANSWER_FORMAT` stays the stored prefix of the composed one.
PHASE6_MECHANISM_ANSWER_FORMAT = f"{PHASE6_ANSWER_FORMAT}\n{MECHANISM_ROW_INSTRUCTIONS}"


# The spec review's answer instruction states the one severity set its reader takes (loop rows
# L2-1 and L2-6 of mandatory-spec-review): a word of the reviewer's own would fail the call.
def spec_review_answer_format(answer_format: str) -> str:
    severity = (
        "The severity cell is free text (BLOCKER, MAJOR or MINOR is the convention); the orchestrator\n"
        "decides what is taken, so a word of your own is not a fault.\n"
    )
    if answer_format.count(severity) != 1:
        raise ValueError("shared severity instruction must appear exactly once")
    return answer_format.replace(
        severity,
        "The severity cell is exactly BLOCKER, MAJOR or MINOR, or begins with the mark `[AMBIGUITY]`;\n"
        "any other severity makes the whole answer unreadable.\n",
    )


SPEC_REVIEW_ANSWER_FORMAT = spec_review_answer_format(ANSWER_FORMAT)
# One evidence line's whole form. A line that merely begins `Guard evidence:` is not
# evidence; phase 6 explicitly refuses malformed evidence even beside findings.
# The test is a node ID, optionally parametrized (`[<id>]`, never empty), written bare, wholly
# in paired backticks, or with only its file path in backticks; a suffix after a backticked node
# ID is refused. Only the verdict word is case-insensitive. After it a separator from
# `[,;:.!—–-]` (spaces allowed before a dash) is followed by mandatory whitespace and text;
# `yes` may also stand bare or end in `.` or `!`, and `no` needs a reason with a word character
# (spec phase6-guard-evidence, criteria 1, 2 and 4).
_GUARD_PATH = r"tests/[^\s:`]+\.py"
_GUARD_NAME = r"test_\w+(?:\[[^\]]+\])?"
_GUARD_SEPARATOR = r"(?:[,;:.!]|\s*[—–-])?\s+"
GUARD_EVIDENCE_LINE = re.compile(
    rf"^Guard evidence: (?P<test>`{_GUARD_PATH}::{_GUARD_NAME}`|`{_GUARD_PATH}`::{_GUARD_NAME}"
    rf"|{_GUARD_PATH}::{_GUARD_NAME})"
    r" — fault: (?P<fault>\S.*?)"
    rf" — catches without switch: (?P<catches>(?i:yes)(?:[.!]|{_GUARD_SEPARATOR}\S.*)?"
    rf"|(?i:no){_GUARD_SEPARATOR}(?=.*\w)\S.*)$"
)
MARK_FORMAT = (
    "For each loop row answer one line and nothing else: `<ID>: agree` or `<ID>: disagree — <reason>`. "
    "The mark judges the row's recorded disposition, its Status cell, alone: `agree` means the recorded "
    "status holds and `disagree` means it does not. For a fixed row the status holds when no fault of the "
    "finding remains; for a rejected row it holds when the finding needs no repair; for a released `taken` "
    "row with a filled `Broke a test` cell, judge whether the recorded repair holds, as for a fixed row. "
    "An incorrect recorded reason, or a named test that does not exercise the fault, changes no mark. "
    "The `Broke a test` cell records the repair run's evidence and is no finding of its own: its value "
    "alone, `yes` or `no`, changes no mark. "
    "A row that still stands `taken` keeps the change out of the merge queue whatever its mark, and so "
    "does a row without a mark or with a mark the queue does not recognise."
)
RAISING_FAULT_SENTENCE = (
    "When the fault itself raises an exception, catch that specific exception in the regression test body "
    "and fail with `assert` or `pytest.fail` so the baseline failure states the test's expectation."
)
REPAIR_ANSWER = (
    "Answer with one fixed line per taken row: `<ID>: fixed — tests/<path>::<function>`,\n"
    "`<ID>: fixed — guard test — tests/<path>::<function>` or `<ID>: fixed — not a test — <reason>`.\n"
    "Headings, fences and report prose around the fixed lines are\n"
    "ignored, but a colon line whose id looks like a finding id (`L1-2`, `F-12`) and names no taken row\n"
    "still fails. Letters-hyphen-digits ids count only for prefixes used by this change's row ids;\n"
    "`L<digits>-<digits>` always counts; the prefix `L` counts only when the change has a loop row.\n"
    "A colon line whose right side is a fixed status (`fixed — …`) also fails when its id names no\n"
    "taken row, whatever the id's shape. A taken row takes exactly one distinct fixed line: a repeated\n"
    "identical line counts once, and two different fixed lines for one row fail the attempt, so give\n"
    "each row's status once and leave the rest of the report as prose. Write a `|` inside a reason as `\\|`.\n"
    "An ordinary code row needs a test that fails on the baseline's code, which the runner runs; a row\n"
    "taken as `taken — guard test — <reason>` is answered with the guard form instead, and the runner\n"
    "requires a nonempty unquoted reason (a quoted or backticked reason is not authorisation) and\n"
    "proves its named test twice on the attempt's code - qualifying red with `STAGE2_PLANT_FAULT=1`,\n"
    "whose fault the test itself plants, then clean green without the switch; the planting branch stays\n"
    "in the kept test so the proof can be repeated. A finding that carries a mechanism name and\n"
    "lists two or more places in its Where cell needs anchors for every listed place: name them on\n"
    "one fixed line, comma-separated, and the runner needs at least one distinct failing case per\n"
    "listed place across the anchors on the baseline or planted run, every anchor proven, every\n"
    "selected case green on the fixed code. Only a row taken as\n"
    f"`taken — not a test — <reason>` may be answered `not a test`. {RAISING_FAULT_SENTENCE} Do not edit `findings.md`; findings.md is the runner's audit file, and an\n"
    "edit of it is restored before the checks, so the edit alone never fails the attempt. After every\n"
    "attempt the runner also restores `status` and `implementation_status` in the change's `spec.md`,\n"
    "optional `design.md` and `plan.md` to the values they had before the call, so never edit those\n"
    "fields; a repair whose remedy needs a lifecycle change is repaired by hand, not by an attempt.\n"
    "A hand repair\n"
    "is booked in the row's own Status as\n"
    "one of the three fixed statuses above; a Status that still begins `taken` while naming a fix\n"
    "(`; fixed by …`, `; fixed: …`, `; repaired by …`) refuses the repair before any call.\n"
    "Backtick-quoted markers do not count; an unquoted marker beside a backtick span still refuses the repair.\n"
    "The runner keeps every attempt's complete answer as protected local evidence and names the file in\n"
    "the attempt's diagnostics, where a rejected answer can be read again."
)
REPAIR_VERIFICATION = (
    "The runner runs the targeted check for repair, using full `make verify` as fallback when targeted "
    "coverage is unsafe, and makes the one commit. A fresh full `make verify` runs before phase 6. "
)
# The Codex attempts (ADR 0017): Codex has command tools in its configured sandbox, so it is told what it may run.
REPAIR_FORMAT = (
    "Repair only the taken rows below. You may run tests and `make verify`; write no entry under\n"
    "`## Time used` in `plan.md`, the runner measures the attempt and writes it. Do not commit and run no\n"
    "git command that changes the repository. " + REPAIR_VERIFICATION + REPAIR_ANSWER
)
# The Sonnet attempt keeps the file-tools sentence it always had.
REPAIR_FORMAT_FILE_TOOLS = (
    "Repair only the taken rows below, with the available file tools; you cannot run commands. Write no\n"
    "entry under `## Time used` in `plan.md`, the runner measures the attempt and writes it. "
    + REPAIR_VERIFICATION
    + REPAIR_ANSWER
)
# What a draft may write and what the runner takes back; `<change>` is filled in (spec, criterion 3).
DRAFT_RULES = (
    "Write, in `plans/changes/<change>/`, `spec.md`, `design.md` when `prompts/02b-design.md` asks for one,\n"
    "and `plan.md`, as the three prompts above say and in the form of the files under `templates/`. An ADR\n"
    "draft, when one is due, is exactly one new file `docs/adr/<NNNN>-<slug>.md`, numbered after the highest\n"
    "file there. Change nothing else: the runner puts back every changed path outside the change folder\n"
    "except the one new ADR draft, and the change's `decisions.md`. If `findings.md` holds phase-2a\n"
    "rows whose Status is `open`, work each into\n"
    '`spec.md` as `prompts/02-spec.md`, "After the spec review", says, write its Status in `findings.md`,\n'
    'and bring `design.md` and `plan.md` into line. A `[DECISION]` goes into the spec\'s "Open decisions"\n'
    "in the form `prompts/02-spec.md` gives. Never write an answer for the maintainer, never record an ADR\n"
    "answer, and never change a class, a criterion or a decision to make a gate green. `plan.md` opens with\n"
    "the card and holds a `## Time used` section, empty until phase 4. Do not commit and run no git command\n"
    "that changes the repository: the runner runs `make verify` and makes the one commit."
)

# The environment a foreign program gets: these, when set, then the call's own.
ENV_ALLOW = (
    "PATH",
    "HOME",
    "USER",
    "LOGNAME",
    "SHELL",
    "TMPDIR",
    "LANG",
    "LC_ALL",
    "LC_CTYPE",
    "TERM",
    "TZ",
    "CODEX_HOME",
)
GLM_MODEL_VARIABLES = (
    "ANTHROPIC_MODEL",
    "ANTHROPIC_DEFAULT_OPUS_MODEL",
    "ANTHROPIC_DEFAULT_SONNET_MODEL",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL",
    "ANTHROPIC_SMALL_FAST_MODEL",
    "CLAUDE_CODE_SUBAGENT_MODEL",
)
# Claude Code knows no GLM id, so it warns at every start and assumes a 200k context window
# (bead coding-harness-6th). Per the Claude Code docs, naming the window ends the warning (not yet
# seen in a live start); it stays at the assumed 200k,
# because no Z.ai source read on 2026-10-16 states the Coding Plan's window, and a window set
# above the real one would overflow instead of compacting.
GLM_CONTEXT_TOKENS = "200000"

# The runner's working directory at startup: a relative `CLAUDE_CONFIG_DIR`
# resolves against this one directory, once, so a child's own scratch working
# directory can never select a different profile (bead coding-harness-m77s).
STARTUP_CWD = Path.cwd()

ROW_COLUMNS = ["ID", "Severity", "Dimension", "Origin", "Where", "Finding", "Reviewer", "Status", "Broke a test"]
RELEASED_COLUMNS = [*ROW_COLUMNS, "Phase 6"]

# The loop ends on a clean round, on the repair brake or on spent stages - never
# on a round count (ADR 0021). The run's stage snapshot travels as the record's
# own `Loop state:` line and, after a release, as the released block's own line;
# it is never read from the reviewers' words.
STATE_KEY = "Loop state: "
STATE_LINE = re.compile(r"^Loop state: (\{.*\})[ \t]*$", re.M)
# The maintainer's restart of a completed loop (ADR 0021, restart amendment): the runner's own line in
# findings.md, at a line start - a quoted copy is a reviewer's or an attempt's words, not a restart.
RESTART_LINE = re.compile(r"^Loop restarted: (\d{4}-\d{2}-\d{2}) after round (\d+) — (.+)$", re.M)
# A supersession restart's fixed clause (bead coding-harness-e82i): the accounting line's tail begins
# `superseded record`, so a plain restart beside it is never counted as superseded rounds, a release
# tells a supersession restart from a plain one, and the clause cannot be quoted into meaning - the
# line is matched at a start of a line, as RESTART_LINE's is.
SUPERSEDED_CLAUSE = "superseded record"
SUPERSEDED_RESTART_LINE = re.compile(
    r"^Loop restarted: (\d{4}-\d{2}-\d{2}) after round (\d+) — " + re.escape(SUPERSEDED_CLAUSE) + r" (.+)$",
    re.M,
)
# The archive of superseded records lives beside the records, outside every worktree; the accounting
# line names it in this state-relative form, so no machine's absolute path lands in findings.md.
ARCHIVE_DIR_NAME = "stage2-superseded"
# The neutral state root uses shell syntax to name the reader's own state home.
FINDINGS_STATE_FORM = "${XDG_STATE_HOME:-~/.local/state}"
ARCHIVE_PATH_FORM = FINDINGS_STATE_FORM + "/coding-harness/" + ARCHIVE_DIR_NAME
# A staged archive carries its manifest before its first move: the complete key set and the
# superseding worktree key, what a retry matches before it moves or accounts anything.
MANIFEST_NAME = "superseded-keys.json"
STAGING_PREFIX = ".staging-"
# The Zen provider, which the free rule may never select.
ZEN = "opencode"
# `pi update --models` and `--list-models` share one fresh scratch directory and
# this timeout; a refresh that has not ended inside it refuses the run (criterion 5).
PI_DISCOVERY_SECONDS = 120
# Every runner-written Pi settings file uses this one definition.
PI_AGENT_SETTINGS = {"retry": {"enabled": False}, "compaction": {"enabled": False}}
# Bounds of the implementation diff a free call may see: per file and in total,
# so no whole source file travels (criterion 3).
FREE_DIFF_MAX_LINES = 400
FREE_DIFF_MAX_TOTAL = 2000
# A paid member reads the whole change, but not without end: over this bound the prompt carries a cut
# marker and the round says so. The bound stays as a limit on cost and on how much one member can
# attend to (R-15 of the review-swarm review), not as a guard against summaries: the runner's Pi
# agent settings disable automatic compaction, so an oversized context now fails the member
# (`CallFailed`) instead of ending in a summary it answers on. The pinned Pi 1.9.0 evidence is
# `tests/test_pi_contract.py::test_real_context_overflow_fails_without_compaction`; the historical
# `docs/research/2026-11-03-pi-context-overflow.md` measured Pi 1.2.0.
REVIEW_DIFF_MAX_LINES = 4000
# A `git diff` whose `a/` and `b/` headers are parsed pins them: a user's `diff.noprefix`, `diff.mnemonicPrefix`,
# `diff.srcPrefix` or `diff.dstPrefix` would otherwise leave the headers without a path, and a filter on it fails open.
DIFF_PREFIX_FLAGS = ("--src-prefix=a/", "--dst-prefix=b/")

SEVERITIES = {"BLOCKER", "MAJOR", "MINOR"}

# `Phase 6 verdict: <reviewer> <session>, <date>` - the reviewer may be several words, the session may be
# missing, and a space or a full stop after the date does not matter (repair round 1, F-4). `pending` names
# nobody who reviewed, so a line that starts with it is no verdict (repair round 2).
VERDICT_LINE = re.compile(
    r"^Phase 6 verdict:[ \t]+(?!(?i:pending)\b)\S[^\n]*?,[ \t]*\d{4}-\d{2}-\d{2}[ \t]*\.?[ \t]*$", re.M
)
VERDICT_START = re.compile(r"^phase 6 verdict\b[^\n]*$", re.M | re.I)
# The runner's own line in each new phase-6 block: the full id of the commit that block reviewed.
REVIEWED_COMMIT_KEY = "Reviewed commit: "
ROUNDS_LINE = re.compile(r"^Rounds run: (\d+)\s*$", re.M)
CUT_ROUNDS_LINE = re.compile(r"^Cut rounds: (\d+(?:, \d+)*)\s*$", re.M)
ROUND_HEADING = re.compile(r"^## Round \d+ — \S+,", re.M)
RELEASE_HEADING = "## Phase 4b — loop rows, released"
# The runner's own sentence, matched as a whole line: a reviewer's table cell may quote it, and a
# substring search cut the block there and left the loop unreadable (R-3 of the review-swarm review).
KEPT_FROM = re.compile(r"^Kept from the loop record:[ \t]*$", re.M)
NO_LOOP_LINE = "Loop rows: none — the loop did not run for this change."
# Readers of findings.md match these at the start of a line only: a failed attempt's block quotes its
# lines with `>`, so quoted gate output can hold them without being taken for the runner's own (criterion 11).
RELEASE_LINE = re.compile("^" + re.escape(RELEASE_HEADING), re.M)
NO_LOOP = re.compile("^" + re.escape(NO_LOOP_LINE) + r"[ \t]*$", re.M)
# The release block's own line: the digest of the record it released. A release-loop whose record has
# the digest of the last released block appends nothing again (DL-A-3 of the deep review).
RELEASE_END = "<!-- End of released loop record -->"
DIGEST_KEY = "Record digest: "
DIGEST_LINE = re.compile(r"^Record digest: (sha256:[0-9a-f]{64})[ \t]*$", re.M)
# The runner's line before every review-loop member call, and its line after a review-loop call that
# wrote such lines and then no round. A no-round marker accounts only for that attempt's call count;
# any other call after the last release/restart needs its record (DL-A-6 of the deep review).
LOOP_AUDIT_LINE = re.compile(r"^Stage-2 call, \d{4}-\d{2}-\d{2}: review-loop · ", re.M)
NO_ROUND_KEY = "Loop attempt: "
NO_ROUND_LINE = re.compile(r"^Loop attempt: \d{4}-\d{2}-\d{2} — no round was written\b", re.M)
# Bounds of a failed attempt's block: a gate line and a file entry keep their first characters…
QUOTE_LINE_CHARS = 500
# …and the file list keeps its first entries (spec, criteria 13 and 14).
ATTEMPT_FILES = 40
LOOP_ID = re.compile(r"L\d+-\d+")
# Non-loop finding shapes count only for prefixes already used by the change's rows.
# Loop identifiers always count; an unrelated colon label remains report prose.
FINDING_ID = re.compile(r"([A-Za-z]+)-[0-9]+")
NOT_ROWS_NOTE = "The answer was not only six-cell rows; what is not one is kept below as it came."
# The runner's line before a member's kept words, naming the member (DL-B-3 of the loop's deep review).
FROM_LINE = re.compile(r"From [A-Za-z0-9][A-Za-z0-9._:/-]*:")
# A fixed line's test, in the form of ADR 0013's criterion ledger: a file `tests/…/test_*.py`, a function
# `test_…`. A `.` or `..` path segment would climb out of `tests/`; `fixed_status` refuses it as the
# ledger's gate does (`check_criterion_ledger.py`).
FIXED_TEST = re.compile(r"^tests/(?P<file>[^|\s]+\.py)::(?P<function>test_\w+)$")
# The switch a guard test plants its fault under (ADR 0023): the runner adds it
# to the planted launch's own environment alone, after the caller's environment
# is filtered away, and the verification gate refuses its presence anywhere else.
GUARD_SWITCH = "STAGE2_PLANT_FAULT"
# A red-first pytest run that has not ended after this many minutes is stopped (spec, criterion 18).
RED_FIRST_MINUTES = 10
# The runner-owned probe of a red-first run: written into the temporary checkout as a file and
# loaded with `-p`, never installed and never part of the attempted tests. It records what pytest
# actually did, so an exit code alone can no longer read a missing dependency's fixture error as a
# test failure (bead coding-harness-omp).
RED_PROBE_NAME = "stage2_red_probe"
RED_PROBE_SOURCE = '''"""The red-first outcome probe of scripts/stage2.py: it records what pytest actually did.

Loaded with `-p`, it writes one JSON record the runner reads back. The environment names the private
report path, the fresh invocation token and the requested selector. The record holds the selected
node ids, one entry per setup, call and teardown phase - the final outcome after pytest's own
wrappers, the expected-result markers and whether a failing call raised an AssertionError or
pytest's own failed outcome -, the collection failures and the session's completion and exit status.
"""

import json
import os

import pytest

_REPORT = os.environ.get("STAGE2_RED_REPORT", "")
_TOKEN = os.environ.get("STAGE2_RED_TOKEN", "")
_SELECTOR = os.environ.get("STAGE2_RED_SELECTOR", "")
_RECORD = {
    "schema": 1,
    "token": _TOKEN,
    "selector": _SELECTOR,
    "collection_errors": [],
    "selected": [],
    "phases": [],
    "session": None,
}


def _write() -> None:
    """The record so far, rewritten in place; a killed run leaves the phases it reached."""
    if not _REPORT:
        return
    try:
        with open(_REPORT, "w", encoding="utf-8") as handle:
            json.dump(_RECORD, handle)
    except OSError:
        pass


def pytest_collectreport(report):
    if report.failed:
        _RECORD["collection_errors"].append(report.nodeid)


def pytest_collection_finish(session):
    _RECORD["selected"] = [item.nodeid for item in session.items]
    _write()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """One phase outcome, read after pytest's own wrappers so the xfail conversion is visible."""
    outcome = yield
    report = outcome.get_result()
    raised = getattr(call.excinfo, "value", None)
    _RECORD["phases"].append(
        {
            "nodeid": item.nodeid,
            "phase": report.when,
            "outcome": report.outcome,
            "assertion": bool(report.failed and isinstance(raised, AssertionError)),
            "pytest_failed": bool(report.failed and isinstance(raised, pytest.fail.Exception)),
            "exception": type(raised).__name__ if raised is not None else None,
            "expected": bool(item.get_closest_marker("xfail"))
            or bool(getattr(report, "wasxfail", False))
            or bool(getattr(report, "skipped_by_mark", False)),
        }
    )
    _write()


def pytest_sessionfinish(session, exitstatus):
    _RECORD["session"] = {"finished": True, "exitstatus": int(exitstatus)}
    _write()
'''

RECORD_HEADING = "# Loop record — "
RECORD_INTRO = (
    "Write `Status` (`taken — <test or criterion>`, `taken — guard test — <reason>`, "
    "`taken — not a test — <reason>` or `rejected — <reason>`) for every row below.\n"
    "For a taken row also write `Broke a test` (`yes`, `no` or "
    "`yes — guard test — tests/<path>::<function>` after both guard proof legs pass) "
    "— before the next round or the release; "
    "a row the repair marked `fixed` needs the mark too."
)

_PIPE = re.compile(r"(?<!\\)\|")


class CleanStop(Exception):
    """The loop has finished: the last round was clean. Not a refusal, and told apart by its exit code.

    Automation that reads only the exit status could not tell a finished loop from a refused one while
    both were 2 (R-11 of the review-swarm review). `main` returns `CLEAN_CODE` for this.
    """


class StopReported(Exception):
    """An implement attempt left no work and reported why in a complete stop report: exit 4.

    Not a failure and not a refusal: the run starts no further attempt and makes no checkpoint, and
    `main` reports it on standard error with the prefix `stopped:` (bead coding-harness-b46l).
    """


class Refused(Exception):
    """The runner refuses before any call: exit 2."""


class CallFailed(Exception):
    """A call ended without a usable answer: exit 1."""

    def __init__(self, message: str, *, partial_answer: str = "", receipts_text: str = "") -> None:
        super().__init__(message)
        self.partial_answer = partial_answer
        self.receipts_text = receipts_text


class NotStarted(CallFailed):
    """A reviewer that never started: the round's deadline had passed before its launch (DL-B-10)."""


class CheckpointRolledBack(CallFailed):
    """The commit guard refused the attempt and ran its baseline restore."""


class CheckpointStampRefused(CheckpointRolledBack):
    """The checkpoint refused because a stamp refresh or its attempt-scoped check failed.

    A document the runner must stamp but cannot make current (not valid UTF-8, no frontmatter,
    two `updated:` lines), a linked or outside path, or a red rerun of the attempt's stamps rolls
    the checkpoint back like any other refusal (stamp-day-source, AC 5 and 7-10). The attempt is
    saved under its local ref, and the work and draft loops rewrite its persisted time line to
    rejected (criterion 9); a caller without an attempt gets the plain rollback without either.
    """


class RestorationRefused(Refused):
    """A recovery would act through a parent outside the worktree, or one that cannot be resolved.

    The maintainer's decided stop (bead coding-harness-10w): the recovery batch stays unwritten,
    no other attempt, fallback model or checkpoint follows, and time or findings are not persisted
    after it - the explicit exception to ordinary time persistence. `main` reports it on standard
    error, exit 2, except that a propagating model-call failure remains visible and keeps
    its own exit code.
    """

    exit_code = 2


class StepTimedOut(CallFailed):
    """A started program ran into its time limit and its whole process group was killed (R-20)."""


class CallTimedOut(StepTimedOut):
    """A covered model call reached its configured limit: it names the verb and the effective minutes.

    The recorders (the timeout line, a draft's attempt block) and the failed-call paths read the
    two attributes, so a timeout never has to be told from another failure by its text.
    """

    def __init__(self, message: str, verb: str, minutes: int) -> None:
        super().__init__(message)
        self.verb = verb
        self.minutes = minutes


class MalformedAnswer(CallFailed):
    """A review answer with no six-cell row that is not exactly `No finding.`; it carries the answer.

    The swarm's member fails with it as today, and the round asks the member once
    more with the format reminder (bead coding-harness-70rw); the answer rides
    along so the record can quote the first attempt. The phase-6 verdict check
    keeps its plain `CallFailed` - a malformed verdict is out of scope.
    """

    def __init__(self, answer: str) -> None:
        empty = "the answer is empty; " if not answer.strip() else ""
        super().__init__(f"malformed finding output: {empty}expected six-cell findings or exactly 'No finding.'")
        self.answer = answer


@dataclass(frozen=True)
class ClockReading:
    """One instant of the runner's time, in its domains.

    `monotonic` is the seconds value every duration is measured in, `utc` the
    wall clock of UTC boundaries (terms expiry, audit and token stamps),
    `local_date` the local calendar date of document stamps, and `local_offset`
    that date's UTC offset, so a checkpoint can record its commit with the same
    offset its stamps were read in. A consumer reads the whole reading at once
    and never touches the machine clocks itself, so a wall-clock step cannot
    bend a duration and a timezone boundary cannot swap a terms date for a
    stamp date. The offset defaults to UTC for readings a test builds without
    one; the real boundary derives all four domains from a single read.
    """

    monotonic: float
    utc: dt.datetime
    local_date: dt.date
    local_offset: dt.timedelta = dt.timedelta(0)


def clock_now() -> ClockReading:
    """The one time boundary of this module (a seam for tests).

    Every current monotonic reading, wall clock, calendar date and local
    offset the runner obtains flows through here, and the source guard admits
    raw acquisition in this body alone - no caller or line is exempt. One raw
    read feeds the whole reading: the UTC instant, and the process time zone
    applied to that same instant for the local date and offset (stamp-day-source
    S-13), so a midnight between two reads cannot split what one instant means.
    """
    utc = dt.datetime.now(dt.UTC)
    local = utc.astimezone()
    return ClockReading(
        monotonic=time.monotonic(),
        utc=utc,
        local_date=local.date(),
        local_offset=local.utcoffset() or dt.timedelta(0),
    )


def today() -> str:
    """The local calendar date of this run, as an ISO string."""
    return clock_now().local_date.isoformat()


# ---------------------------------------------------------------------------
# Secrets, environment, the foreign call
# ---------------------------------------------------------------------------


def secrets_path() -> Path:
    """The secrets file. Read at call time, never at import."""
    named = os.environ.get("CC_SECRETS")
    return Path(named) if named else Path.home() / ".config" / "cc-routing" / "secrets.env"


def _secret_entries() -> list[tuple[str, str]]:
    """The (name, value) pairs of the secrets file, in file order: `KEY=value` or `export KEY=value`, quotes stripped, nothing evaluated."""
    try:
        text = secrets_path().read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []
    entries = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].lstrip()
        key, sep, value = line.partition("=")
        if sep:
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            entries.append((key.strip(), value))
    return entries


def read_secret(name: str) -> str | None:
    """`KEY=value` or `export KEY=value`, quotes stripped, nothing evaluated."""
    for key, value in _secret_entries():
        if key == name:
            return value or None
    return None


# Credential-named entries are scrubbed whatever their length; other values must be long
# enough to distinguish them from ordinary flags (DL-B-4 of the loop's deep review).
CREDENTIAL_NAME = re.compile(
    r"(?:^|_)(?:AUTH|APIKEY|API_KEY|BEARER|PASS|PAT|KEY|TOKEN|SECRET|PASSWORD|PASSWD|CREDENTIALS?)(?:_|$)",
    re.I,
)


def secret_values() -> list[str]:
    """Credentials longest first: credential-named entries, and every value of FRAGMENT or more characters.

    Short values under other names (flags such as `OTHER=1`) would replace ordinary text.
    """
    values = {
        value for key, value in _secret_entries() if value and (CREDENTIAL_NAME.search(key) or len(value) >= FRAGMENT)
    }
    return sorted(values, key=lambda value: (-len(value), value))


FRAGMENT = 8


@functools.lru_cache(maxsize=8)
def _fragment_pattern(secret: str, binary: bool) -> re.Pattern:
    """Every window of FRAGMENT characters of the secret (the whole secret if it is shorter), as one regex.

    The windows sit in a lookahead so that overlapping hits are all reported; the scanner then
    merges them, which expands a match to the whole run of the secret that the text carries.
    """
    windows = {secret[i : i + FRAGMENT] for i in range(max(len(secret) - FRAGMENT, 0) + 1)}
    alternatives = "|".join(re.escape(w) for w in sorted(windows, key=len, reverse=True))
    return re.compile((b"(?=(%b))" % alternatives.encode()) if binary else f"(?=({alternatives}))")


def credential_spans(data: str | bytes, secret: str) -> list[tuple[int, int]]:
    """The merged (start, end) runs of `data` that are the secret or any 8-character fragment of it."""
    pattern = _fragment_pattern(secret, isinstance(data, bytes))
    spans: list[tuple[int, int]] = []
    for match in pattern.finditer(data):
        start, end = match.start(1), match.end(1)
        if spans and start <= spans[-1][1]:
            spans[-1] = (spans[-1][0], max(end, spans[-1][1]))
        else:
            spans.append((start, end))
    return spans


def replace_credential(data: str | bytes, secret: str) -> str | bytes:
    """`data` with every run of the secret or of an 8-character fragment of it replaced by [credential]."""
    mark: str | bytes = b"[credential]" if isinstance(data, bytes) else "[credential]"
    out, last = [], 0
    for start, end in credential_spans(data, secret):
        out += [data[last:start], mark]
        last = end
    out.append(data[last:])
    return (b"" if isinstance(data, bytes) else "").join(out)


def scrub(text: str, secret: str | list[str] | tuple[str, ...] | None) -> str:
    """Replace the credential, whole or in any fragment of 8 or more characters, in everything printed or written.

    `secret` may be several credentials (`secret_values()`): each is replaced in turn.
    """
    for one in [secret] if isinstance(secret, str) else secret or []:
        if one:
            text = replace_credential(text, one)
    return text


def protect_diagnostics(text: str, key: str | None = None) -> str:
    """`text` as failed-check diagnostics may be published: secret-rule matches redacted, the key scrubbed.

    Every secret rule of the active denylist is read now, on every route - a keyless Codex or Stage-1 route
    included. A match is replaced in place by `[<rule name>]` (the name already starts `secret:`); the spans
    are found in the original text, overlapping ones merge with credential spans into one marker run, and the
    replacement keeps the line breaks it covered, so a traceback keeps its shape. Known credentials are
    protected with their credential marker. Every rule reads the original text, before any replacement,
    in full and line by line to preserve multiline and anchored matches; a match wholly inside the known
    credential is left to the credential marker. Non-secret rules refuse first
    - redaction must not hide a blocking rule - and so does a denylist that cannot be read, or
    text that still matches a secret rule after the replacement. A refusal names a rule or a reason and a
    line, never a value.
    """
    return _protect_diagnostics(text, key)[0]


def _rule_spans(
    pattern: re.Pattern, text: str, credentials: list[tuple[int, int]], *, include_empty: bool = False
) -> list[tuple[int, int]]:
    """Matches of `pattern` as offsets of `text`, except those wholly inside a credential.

    Whole-text matches retain multiline rules; per-line matches mirror the leak check, including ^ and $
    without an inline multiline flag. Advancing from each match's start retains overlapping alternatives.
    Empty matches are retained for blocking checks only; they have no secret text to replace.
    """
    segments = [(0, text)]
    offset = 0
    for line in text.split("\n"):
        segments.append((offset, line))
        offset += len(line) + 1
    found: list[tuple[int, int]] = []
    for offset, segment in segments:
        position = 0
        while position <= len(segment):
            match = pattern.search(segment, position)
            if match is None:
                break
            if include_empty or match.end() > match.start():
                start, end = offset + match.start(), offset + match.end()
                # Credential spans are half-open: an empty match at the end belongs to
                # the following text, so it must still trigger a blocking rule.
                if not any(left <= start < right and end <= right for left, right in credentials):
                    found.append((start, end))
            position = match.start() + 1
    return found


def _protect_diagnostics(text: str, key: str | None, split_at: int | None = None) -> tuple[str, int | None]:
    """Protect a complete diagnostic while mapping an optional stream boundary."""
    if not text:
        return text, split_at
    credentials = credential_spans(text, key) if key else []
    rules, problem = leakcheck.read_denylist(leakcheck.default_denylist())
    if problem:
        raise Refused(f"the failed-check diagnostics cannot be checked: {problem}")
    # Every rule reads the original text, before any replacement: a credential replaced first would cut a
    # match that reaches past it (F-4 and F-5 of #215). A match wholly inside a known credential is the
    # credential's, and keeps its marker; every other non-secret match refuses before anything is replaced.
    for rule in rules:
        if rule.secret:
            continue
        for start, _end in _rule_spans(rule.pattern, text, credentials, include_empty=True):
            number = text.count("\n", 0, start) + 1
            raise Refused(
                f"the failed-check diagnostics match rule '{rule.name}' at line {number}; the call does not start."
            )
    spans: list[list] = [[start, end, ["credential"]] for start, end in credentials]
    for rule in rules:
        if rule.secret:
            spans += [[start, end, [rule.name]] for start, end in _rule_spans(rule.pattern, text, credentials)]
    spans.sort(key=lambda span: (span[0], span[1]))
    merged: list[list] = []
    for start, end, names in spans:
        if merged and start < merged[-1][1]:
            merged[-1][1] = max(end, merged[-1][1])
            merged[-1][2] += [name for name in names if name not in merged[-1][2]]
        else:
            merged.append([start, end, list(names)])
    order = {rule.name: index for index, rule in enumerate(rules)}
    order["credential"] = -1
    out, last = [], 0
    safe_boundary = None
    for start, end, names in merged:
        marks = "".join(f"[{name}]" for name in sorted(names, key=order.__getitem__))
        if split_at is not None and safe_boundary is None and split_at < end:
            prefix_length = sum(map(len, out))
            if split_at <= start:
                safe_boundary = prefix_length + split_at - last
            else:
                safe_boundary = prefix_length + start - last + len(marks) + text.count("\n", start, split_at)
        out += [text[last:start], marks, "\n" * text.count("\n", start, end)]
        last = end
    if split_at is not None and safe_boundary is None:
        safe_boundary = sum(map(len, out)) + split_at - last
    out.append(text[last:])
    safe = scrub("".join(out), key)
    for rule in rules:
        if rule.secret and (rule.pattern.search(safe) or any(rule.pattern.search(line) for line in safe.split("\n"))):
            raise Refused(f"the failed-check diagnostics still match rule '{rule.name}' after redaction.")
    return safe, safe_boundary


def protect_files(files: list[str] | str, key: str | None = None) -> list[str] | str:
    """The entries of `attempt_files`, or the reason it could not measure, through `protect_diagnostics`."""
    if isinstance(files, str):
        return protect_diagnostics(files, key)
    return [protect_diagnostics(entry, key) for entry in files]


def foreign_env(own: dict[str, str]) -> dict[str, str]:
    """The allow-list from the caller's environment, then the call's own variables."""
    env = {name: os.environ[name] for name in ENV_ALLOW if name in os.environ}
    env.update(own)
    return env


def glm_env(key: str, config_dir: Path, model: str) -> dict[str, str]:
    own = {
        "ANTHROPIC_BASE_URL": GLM_BASE_URL,
        "ANTHROPIC_AUTH_TOKEN": key,
        "ANTHROPIC_API_KEY": key,
        "CLAUDE_CONFIG_DIR": str(config_dir),
        "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
        "CLAUDE_CODE_MAX_CONTEXT_TOKENS": GLM_CONTEXT_TOKENS,
    }
    own.update({name: model for name in GLM_MODEL_VARIABLES})
    return foreign_env(own)


def caller_claude_profile() -> Path | None:
    """The caller's selected Claude profile: absolute, or None without one.

    `CLAUDE_CONFIG_DIR` names the profile of the session that started this runner. Every
    subscription Claude call the runner starts receives it, so the runner's Claude calls run
    on the account the calling session chose and share its usage limit. An unset or empty
    value selects no profile, and none is passed. A leading `~` is expanded. A relative value is
    resolved against the runner's startup working directory - once, here, never inside a child,
    whose own scratch working directory would otherwise select a different profile (bead
    coding-harness-m77s). A path that is not an existing directory is refused by name.
    """
    raw = os.environ.get("CLAUDE_CONFIG_DIR", "")
    if not raw:
        return None
    profile = (STARTUP_CWD / Path(raw).expanduser()).resolve()
    if not profile.is_dir():
        raise Refused(
            f"CLAUDE_CONFIG_DIR selects the Claude profile {profile}, which is not an existing directory; "
            "no subscription Claude call starts on it. Name an existing profile directory or unset the variable."
        )
    return profile


def subscription_claude_env() -> dict[str, str]:
    """The environment of one subscription Claude call: the allow-list plus the selected profile.

    The one shared builder for the keyless work routes, the research swarm's Claude seats and
    the availability probe; a keyed GLM call keeps its own empty temporary configuration
    directory (`glm_env`), and every other child stays without the caller's profile.
    """
    profile = caller_claude_profile()
    return foreign_env({} if profile is None else {"CLAUDE_CONFIG_DIR": str(profile)})


# The process groups of the timed programs running now: an interrupted or terminated runner kills
# them before it exits, because their own sessions keep a terminal's Ctrl-C from reaching them
# (DL-B-5 of the loop's deep review).
_LIVE_GROUPS: set[int] = set()
_LIVE_LOCK = threading.RLock()
_LAUNCH_STOPPED = threading.Event()
# After a timeout kill, how long collecting the output may wait for a descendant that left the
# group and still holds a pipe (DL-B-6).
KILL_DRAIN_SECONDS = 5


def kill_live() -> int:
    """Kill the process group of every timed program still running; return how many were signalled."""
    _LAUNCH_STOPPED.set()
    with _LIVE_LOCK:
        groups = sorted(_LIVE_GROUPS)
    for group in groups:
        with contextlib.suppress(OSError):
            os.killpg(group, signal.SIGKILL)
    return len(groups)


# The trapped signals besides SIGINT: each stops the run like SIGTERM, so a closed terminal
# (SIGHUP) or Ctrl-\ (SIGQUIT) cleans the running groups before the admission is released.
TERMINATING_SIGNALS = (signal.SIGTERM, signal.SIGHUP, signal.SIGQUIT)


class Terminated(Exception):
    """The runner received SIGTERM, SIGHUP or SIGQUIT: the running programs are killed and the
    run stops (exit 128 plus the signal number, 143 for SIGTERM)."""

    def __init__(self, signum: int = signal.SIGTERM) -> None:
        super().__init__(signal.Signals(signum).name)
        self.signum = signum


@contextlib.contextmanager
def defer_launch_signals():
    """On the main thread, deliver cancellation only after Popen's child is registered.

    Blocking signals with pthread_sigmask would pass the blocked mask to the child. Temporary
    handlers defer Python's exceptions instead; workers are already protected by _LIVE_LOCK,
    since Python delivers their signals on the main thread.
    """
    if threading.current_thread() is not threading.main_thread():
        yield
        return
    pending = []
    previous = {}
    try:
        for signum in (signal.SIGINT, *TERMINATING_SIGNALS):
            previous[signum] = signal.signal(signum, lambda received, _frame: pending.append(received))
        yield
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
        for signum in pending:
            signal.raise_signal(signum)


def _lock_fds(owned: tuple[int, ...] | None) -> tuple[int, ...]:
    """The descriptors a local check's children inherit to keep the admission's ownership alive."""
    return () if owned is None else tuple(owned)


def launch(
    command: list[str],
    root: Path,
    env: dict[str, str],
    secret: str | list[str] | None = None,
    timeout: float | None = None,
    limit: str | None = None,
    deadline: float | None = None,
    pass_fds: tuple[int, ...] = (),
) -> subprocess.CompletedProcess:
    """Start a foreign program: empty standard input, the worktree as its directory.

    With a `timeout` the program leads a process group of its own, and a timeout kills the whole
    group: a hung `make verify` leaves no shell, pytest or worker behind to write into the worktree
    after the run stopped (O188-4 of the #188 review). The group is registered while it runs, so an
    interrupted runner kills it too (`kill_live`), and the drain after a kill is bounded by
    `KILL_DRAIN_SECONDS`: a descendant that left the group is abandoned, not waited for.
    `pass_fds` hands descriptors — a verification admission's lock — to the child, so ownership
    outlives this process for exactly as long as the child and its own children run.
    """
    try:
        if timeout is None and deadline is None:
            return subprocess.run(
                command,
                cwd=root,
                env=env,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                errors="replace",
                check=False,
                pass_fds=pass_fds,
            )
        process = None
        try:
            with _LIVE_LOCK:
                if _LAUNCH_STOPPED.is_set():
                    raise NotStarted("the runner was interrupted; no program starts")
                with defer_launch_signals():
                    # Admission and waiting for the launch lock use the same round budget.
                    # Recheck at process creation so a late replacement is never consumed.
                    if deadline is not None:
                        left = remaining(deadline)
                        timeout = left if timeout is None else min(timeout, left)
                    process = subprocess.Popen(
                        command,
                        cwd=root,
                        env=env,
                        stdin=subprocess.DEVNULL,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE,
                        text=True,
                        errors="replace",
                        start_new_session=True,
                        pass_fds=pass_fds,
                    )
                    _LIVE_GROUPS.add(process.pid)
                    # Under a detached job the group joins the job's record, so `jobs.py stop` reaches it.
                    jobs.register_group(process.pid)
            # Cancellation may have arrived while Popen was starting in a worker.
            if _LAUNCH_STOPPED.is_set():
                raise NotStarted("the runner was interrupted during launch")
            stdout, stderr = process.communicate(timeout=timeout)
            # A grandchild that kept running after the command exited would outlive an admission
            # released around this call; the group is ended before returning (review row F6-5).
            verify_lock.end_lingering_group(process.pid)
        except BaseException:
            if process is None:
                raise
            # Kill before unregistering and before any Popen cleanup could wait for a live child.
            with contextlib.suppress(OSError):
                os.killpg(process.pid, signal.SIGKILL)
            with contextlib.suppress(subprocess.TimeoutExpired):
                process.communicate(timeout=KILL_DRAIN_SECONDS)
            raise
        finally:
            if process is not None:
                for pipe in (process.stdout, process.stderr):
                    if pipe is not None:
                        pipe.close()
                with _LIVE_LOCK:
                    _LIVE_GROUPS.discard(process.pid)
        return subprocess.CompletedProcess(command, process.returncode, stdout, stderr)
    except subprocess.TimeoutExpired as error:
        what = limit or f"the reviewer time limit after {REVIEWER_MINUTES:g} minutes"
        raise StepTimedOut(f"{command[0]} was stopped by {what}") from error
    except OSError as error:
        raise CallFailed(f"{command[0]} could not be started: {scrub(str(error), secret)}") from error


def last_error_line(done: subprocess.CompletedProcess, secret: str | list[str] | None = None) -> str:
    """The last non-empty line of the program's standard error, scrubbed and bounded; empty when there is none."""
    lines = [line.strip() for line in (done.stderr or "").splitlines() if line.strip()]
    if not lines:
        return ""
    return scrub(lines[-1], secret)[:200]


def fail(
    program: str,
    done: subprocess.CompletedProcess,
    reason: str,
    secret: str | list[str] | None = None,
    label: str | None = None,
) -> CallFailed:
    """Print the last lines of the program's standard error, scrubbed; return the exception to raise.

    The reason names the last line of the standard error beside the exit
    ("Model is unavailable"), so a failed swarm member says why in the loop
    record. A `label` (a swarm member's model id) prefixes every printed line,
    because the members' tails interleave on one stream (Q-13).
    """
    tail = "\n".join((done.stderr or "").splitlines()[-40:])
    if tail:
        printed = scrub(tail, secret)
        if label:
            printed = "\n".join(f"{label}: {line}" for line in printed.splitlines())
        print(printed, file=sys.stderr)
    last = last_error_line(done, secret)
    detail = f" ({last})" if last else ""
    return CallFailed(f"{program} call failed: {reason}{detail}")


def failed_with_answer_file(error: CallFailed, answer_file: Path) -> CallFailed:
    """A failed Codex call keeps whatever its answer file already held, as its partial answer.

    The repair evidence saves a failed call's available output too (bead coding-harness-hgvp); the
    message and the failure class stay as `fail` built them, so failure classification and the retry
    behavior are unchanged.
    """
    with contextlib.suppress(OSError, UnicodeDecodeError):
        error.partial_answer = answer_file.read_text(encoding="utf-8")
    return error


# ---------------------------------------------------------------------------
# Tables and findings.md
# ---------------------------------------------------------------------------


def split_row(line: str) -> list[str] | None:
    """The cells of a table line, or None when the line is not one."""
    stripped = line.strip()
    if len(stripped) < 2 or not (stripped.startswith("|") and stripped.endswith("|")):
        return None
    return [cell.strip() for cell in _PIPE.split(stripped[1:-1])]


def loose_table_line(line: str) -> bool:
    """Whether a line is a table line missing an edge pipe: six or more cells once optional edge pipes are removed.

    `split_row` needs both edge pipes; a row that lost one would read as prose and could hide an open
    ambiguity, so the spec-review readers treat such a line as unreadable.
    """
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    return len(_PIPE.split(stripped)) >= 6


def row_like_loose_line(line: str) -> bool:
    """A loose table line that looks like a finding row: its second cell is a severity or it ends with a pipe.

    Prose that quotes a shell pipeline or a regex alternation has many pipes but no severity cell and no
    closing pipe; the call-time reader must not take it for a malformed row.
    """
    if not loose_table_line(line):
        return False
    stripped = line.strip()
    ends_with_pipe = stripped.endswith("|") and not stripped.endswith("\\|")
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    cells = [cell.strip() for cell in _PIPE.split(stripped)]
    return ends_with_pipe or (len(cells) > 1 and bool(review_severity(cells[1])))


def _furniture(cells: list[str]) -> bool:
    """The header or the separator of a table.

    A header is known by its first cell `ID`, or by the column names after it, whatever its first cell
    (`#`, `No.`): such a line is no finding (DL-B-11 of the loop's deep review).
    """
    named = [cell.lower() for cell in cells[1:6]] == [column.lower() for column in ROW_COLUMNS[1:6]]
    return cells[0].lower() == "id" or named or all(re.fullmatch(r":?-+:?", cell) for cell in cells)


def review_severity(cell: str) -> bool:
    """Whether a spec-review row's Severity cell is one the review reader knows (spec terms).

    BLOCKER, MAJOR or MINOR, or the `[AMBIGUITY]` mark. This one test serves the call-time answer
    and the stored block alike, so no answer is written that the stored reader then rejects.
    """
    stripped = cell.strip()
    return stripped.upper() in SEVERITIES or stripped.startswith("[AMBIGUITY]")


def parse_rows(answer: str, *, notes: list[str] | None = None, ambiguity: bool = False) -> tuple[list[list[str]], str]:
    """The six-cell rows of an answer and the text that is not a row.

    Six cells are known. A line of more cells that starts like a row (its second cell is a severity) holds a
    `|` inside its last cell - a shell pipe, a regular expression - and that cell takes the rest, each
    pipe escaped; when a caller passes `notes`, that widening is named once per row, because an unescaped
    `|` before the finding moves the columns instead (R-25 of the review-swarm review). A decorative line of
    empty cells is no row and no text: it is dropped. Anything else that is a table line but no row stays
    in the text, as it came. With `ambiguity`, over-wide rows are rejected instead of folded
    (the spec-review reader).
    """
    rows: list[list[str]] = []
    rest: list[str] = []
    for line in answer.splitlines():
        cells = split_row(line)
        if cells is None:
            if line.strip():
                rest.append(line)
        elif _furniture(cells) or not any(cell.strip() for cell in cells):
            continue
        elif len(cells) == 6:
            rows.append(cells)
        elif len(cells) > 6 and not ambiguity and cells[1].upper() in SEVERITIES:
            rows.append([*cells[:5], " \\| ".join(cells[5:])])
            if notes is not None:
                notes.append(cells[0])
        else:
            rest.append(line)
    return rows, "\n".join(rest)


def split_guard_evidence(answer: str) -> tuple[list[str], str]:
    """Separate the phase-6 guard-evidence lines from the verdict text they stand beside.

    A line is evidence only in its whole stripped form; a line that merely begins
    `Guard evidence:` stays in the verdict text, where phase 6 refuses it explicitly.
    The evidence is carried on verbatim by the caller, which keeps the full
    answer in its block; only the verdict check reads the rest (spec, criterion 9).
    """
    evidence: list[str] = []
    rest: list[str] = []
    for line in answer.splitlines():
        (evidence if GUARD_EVIDENCE_LINE.fullmatch(line.strip()) else rest).append(line.strip())
    return evidence, "\n".join(rest)


# --- The mechanism contract (spec review-mechanism, criteria 1-9) ---------------------------
# A finding names the shared cause of its listed places in one final suffix, and a repair proves
# every place the Where cell lists. The suffix rides inside the six-cell Finding cell, so the
# findings reader, the release identity and the historical rows keep their form (criterion 7).

MECHANISM_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
AMBIGUITY_MARK = "[AMBIGUITY]"
# The final suffix's tail: the raw name, the optional choke point after `; Choke point:`, and at
# most one trailing parenthesized or square-bracketed reference before an optional full stop.
_MECHANISM_TAIL = re.compile(
    r"Mechanism:\s*(?P<name>[^;|]*?)"
    r"(?:\s*;\s*Choke point:\s*(?P<choke>[^;|]*?))?"
    r"(?:\s*(?P<ref>\([^)|]*\)|\[[^]|]*\]))?"
    r"\s*[.]?\s*$"
)


def normalize_mechanism(raw: str) -> str:
    """The normalized mechanism name (spec, criterion 4): surrounding whitespace and backticks and
    trailing punctuation stripped, letters lowercased, and every run of whitespace, underscores or
    hyphens collapsed to one hyphen."""
    text = raw.strip().strip("`").strip()
    text = re.sub(r"[^\w\s]+$", "", text).rstrip("_").strip().lower()
    return re.sub(r"[\s_-]+", "-", text).strip("-")


def _mechanism_name_problem(name: str) -> str | None:
    """Why a normalized name is no mechanism name: empty, longer than 64 characters, or malformed."""
    if not (2 <= len(name) <= 64):
        return f"`{name}` is {len(name)} characters long; a mechanism name has 2-64"
    if not MECHANISM_NAME.fullmatch(name):
        return f"`{name}` is no normalized mechanism name (lowercase letters, digits and hyphens only)"
    return None


def mechanism_suffix(finding: str) -> tuple[str, str | None] | None:
    """The finding's final mechanism suffix as `(normalized name, choke point)`, or None without one.

    The last `Mechanism:` outside quotation marks and backtick spans is the suffix; an earlier
    quoted label never replaces it (spec, criterion 3). The name is normalized before it is
    validated (decisions.md#Q-2, S-18). The choke point keeps its text: 1-120 characters without
    `;` or `|`; at most one trailing parenthesized or square-bracketed reference follows the
    suffix, and one trailing full stop is dropped.
    """
    # Preserve the distinction between escaped cell content and a raw table delimiter.
    escaped_pipe = "\ue000"
    finding = finding.replace(r"\|", escaped_pipe)
    final_span = re.search(r"`(Mechanism:[^`]+)`\s*[.]?\s*$", finding)
    if final_span:
        finding = finding[: final_span.start()] + final_span.group(1) + finding[final_span.end() :]
    masked = _QUOTED_SPAN.sub(lambda match: " " * len(match.group(0)), finding)
    start = masked.rfind("Mechanism:")
    if start < 0:
        return None
    match = _MECHANISM_TAIL.match(finding, start)
    if match is None:
        return None
    choke = match.group("choke")
    if choke is not None and not choke.strip() and match.group("ref"):
        choke = match.group("ref")  # a bracketed text right after the marker is the target, not a reference
    # The marker decides, not the truthiness of the capture: a `; Choke point:` with an empty
    # target stays an empty target, so the length check refuses it (spec, criterion 3).
    return normalize_mechanism(match.group("name").replace(escaped_pipe, "|")), (
        choke.strip().replace(escaped_pipe, "|") if choke is not None else None
    )


def mechanism_exempt(cells: list[str], header: tuple[str, ...] | None = None) -> bool:
    """Whether a row reports no failure mechanism and needs no name: an ambiguity finding.

    The Severity cell begins with the ambiguity mark or `AMBIGUITY`, or the Finding
    cell begins with the mark after optional whitespace (decisions.md#Q-5, Q-8) - the runner's
    existing open-ambiguity detection, applied to the exemption.
    """
    severity = cells[1].strip().lower()
    finding = findings_reader.finding_cell(cells, header).lstrip().lower()
    return (
        severity.startswith("ambiguity")
        or severity.startswith(AMBIGUITY_MARK.lower())
        or finding.startswith(AMBIGUITY_MARK.lower())
    )


def mechanism_problem(cells: list[str]) -> str | None:
    """Why a finding row breaks the mechanism contract, or None when it conforms.

    Every new finding ends in a normalized mechanism name; a row without the suffix, or with an
    empty, overlong or malformed name or choke-point target, is malformed (spec, criteria 3 and
    9). An exempt ambiguity row needs nothing.
    """
    if mechanism_exempt(cells):
        return None
    suffix = mechanism_suffix(cells[5])
    if suffix is None:
        return f"{cells[0]}: the finding carries no final `Mechanism: <name>` suffix"
    name, choke = suffix
    problem = _mechanism_name_problem(name)
    if problem:
        return f"{cells[0]}: {problem}"
    if choke is not None and not (1 <= len(choke) <= 120):
        return f"{cells[0]}: the choke-point target is {len(choke)} characters; it has 1-120 without `;` or `|`"
    return None


def mechanism_of_row(cells: list[str]) -> str | None:
    """The row's normalized mechanism name, or None when the row carries none it can be held to."""
    suffix = mechanism_suffix(cells[5])
    if suffix is None or _mechanism_name_problem(suffix[0]) is not None:
        return None
    return suffix[0]


def mechanism_history(text: str) -> list[tuple[str, str]]:
    """`(id, normalized name)` of every named finding row of findings.md, in document order.

    The released loop rows and the phase-6 rows are read under their headings the way
    `findings_rows` reads them; a row without a normalized name is left out (spec, criterion 8).
    """
    history: list[tuple[str, str]] = []
    kind = ""
    for line in text.splitlines():
        if line.startswith("## "):
            kind = ""
            if line.startswith(RELEASE_HEADING):
                kind = "released"
            elif line.startswith("## Phase 6"):
                kind = "phase-6"
            continue
        if kind == "released" and KEPT_FROM.match(line):
            kind = ""  # what follows is the reviewers' words, carried as they came, not rows
            continue
        if not kind:
            continue
        cells = split_row(line)
        if not cells or _furniture(cells):
            continue
        wide = len(cells) == len(RELEASED_COLUMNS) and LOOP_ID.fullmatch(cells[0])
        if (kind == "released" and wide) or (kind == "phase-6" and len(cells) == len(ROW_COLUMNS)):
            name = mechanism_of_row(cells)
            if name:
                history.append((cells[0], name))
    return history


def record_mechanism_history(record: str) -> list[tuple[str, str]]:
    """`(id, normalized name)` of every named row of the loop record, in round order (criterion 8)."""
    history: list[tuple[str, str]] = []
    for cells in record_rows(record):
        name = mechanism_of_row(cells)
        if name:
            history.append((cells[0], name))
    return history


def returning_mechanism_notices(rows: list[list[str]], findings_text: str, record: str | None) -> list[str]:
    """`returning mechanism: <slug> (first seen in <ID>)` for every mechanism seen in this change before.

    The sources in order: the released loop rows and the phase-6 rows of findings.md in document
    order, then the loop record's earlier rounds in round order (spec, criterion 8). The earliest
    recorded finding names the return; a row without a normalized name is never compared.
    """
    seen: dict[str, str] = {}
    for row_id, name in [*mechanism_history(findings_text), *record_mechanism_history(record or "")]:
        seen.setdefault(name, row_id)
    notices: list[str] = []
    reported: set[str] = set()
    for cells in rows:
        if mechanism_exempt(cells):
            continue
        name = mechanism_of_row(cells)
        if name and name in seen and name not in reported:
            reported.add(name)
            notices.append(f"returning mechanism: {name} (first seen in {seen[name]})")
    return notices


def render_table(columns: list[str], rows: list[list[str]]) -> str:
    """A Markdown table; an unescaped `|` in a cell is escaped, so a cell never moves the columns (DL-B-7)."""
    lines = ["| " + " | ".join(columns) + " |", "|" + "|".join("---" for _ in columns) + "|"]
    lines += ["| " + " | ".join(_PIPE.sub(r"\\|", cell) for cell in row) + " |" for row in rows]
    return "\n".join(lines)


def append(path: Path, text: str) -> None:
    """Add a block at the end, separated by one blank line, and stamp `updated:` - in one atomic replacement.

    The earlier bytes stay exactly as they were (CRLF, lone CR, anything not LF; deep review RS-1-8): the new
    content is built from the file's bytes, never from text read with universal newlines. The appended and
    stamped result goes to a temporary file in the same directory, is flushed to disk and then replaces the
    file in one step, so a crash, a kill or a full disk leaves either the old file or the new one, never a
    truncated one (deep review RS-2-6).
    """
    existing = path.read_bytes() if path.exists() else b""
    addition = text.rstrip().encode("utf-8") + b"\n"
    separator = (b"" if existing.endswith(b"\n") else b"\n") + b"\n"
    joined = existing + separator + addition if existing else addition
    try:
        decoded = joined.decode("utf-8")
    except UnicodeDecodeError:
        stamped = joined  # a header that is not UTF-8 is never rewritten (check_frontmatter_current.stamp)
    else:
        stamped = check_frontmatter_current.stamped(decoded, clock_now().local_date).encode("utf-8")
    write_atomic(path, stamped)


def write_atomic(path: Path, data: bytes) -> None:
    """Replace ``path`` with ``data``: temporary file, fsync, rename, directory fsync; the mode is kept."""
    try:
        mode = path.stat().st_mode & 0o7777
    except FileNotFoundError:
        path.write_bytes(data)  # nothing earlier to lose; the process umask applies as for any new file
        return
    handle, name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    temporary = Path(name)
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        temporary.chmod(mode)
        temporary.replace(path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise
    directory = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


RESEARCH_TITLE = re.compile(r"(?m)^#[ \t][^\n]*\n")
RESEARCH_OPENING_END = re.compile(r"(?m)^(?:#{2,}[ \t]|Stage-2 call,|<!--\s*/?research-swarm/v2)")


def _header_field_spans(block: str, key: str) -> list[tuple[int, int]]:
    """Use YAML's decoded key and source marks, preserving unrelated header bytes."""
    node = yaml.compose(block)
    spans = []
    for key_node, value in node.value:
        if key_node.value == key:
            start = block.rfind("\n", 0, key_node.start_mark.index) + 1
            end = value.end_mark.index
            # A block mapping's end mark includes its final line ending; keep that separator.
            while end > start and block[end - 1] in "\r\n":
                end -= 1
            spans.append((start, end))
    return spans


def research_visible_text(text: str) -> str:
    """Mask Markdown fenced code (including unclosed fences) without moving source offsets.

    CommonMark permits up to three leading spaces and a closing fence at least as long
    as the opener. Keeping line endings makes this useful for both evidence and edits.
    """
    marker = None
    width = 0
    visible = []
    for line in text.splitlines(keepends=True):
        content = line.rstrip("\r\n")
        if marker is None:
            opening = re.fullmatch(r" {0,3}(`{3,}|~{3,})(.*)", content)
            if opening and not (opening[1][0] == "`" and "`" in opening[2]):
                marker, width = opening[1][0], len(opening[1])
            else:
                visible.append(line)
                continue
        else:
            closing = re.fullmatch(r" {0,3}([`~]+)[ \t]*", content)
            if closing and set(closing[1]) == {marker} and len(closing[1]) >= width:
                marker = None
        visible.append("".join(char if char in "\r\n" else " " for char in line))
    return "".join(visible)


def skeleton_notices() -> list[str]:
    """The two generated opening notices of a research skeleton, derived from the template itself.

    They are read from `scripts/new_change.py` at call time, so the removal patterns cannot drift from
    what the skeleton actually writes. The template's first line is the title heading and stays.
    """
    import new_change

    body = new_change.BODY_TEMPLATE.split("\n", 1)[1].strip("\n")
    return [part.strip("\n") for part in re.split(r"\n[ \t]*\n+", body) if part.strip()]


def _notice_pattern(notice: str) -> re.Pattern[str]:
    """An exact opening notice at line start, including its own trailing line endings."""
    lines = [re.escape(line) for line in notice.split("\n")]
    return re.compile(r"(?m)^" + r"\r?\n".join(lines) + r"(?:\r?\n){1,2}")


def research_opening_notices(text: str, body_start: int) -> list[str]:
    """Generated notices still present before the research's first section or runner audit.

    The active-file census shares the publisher's exact notice patterns, so authored mentions
    below the opening cannot be mistaken for an unfilled skeleton.
    """
    title = RESEARCH_TITLE.search(text, body_start)
    start = title.end() if title else body_start
    visible = research_visible_text(text[body_start:])
    visible = text[:body_start] + visible
    boundary = RESEARCH_OPENING_END.search(visible, start)
    opening = visible[start : boundary.start() if boundary else len(text)]
    return [notice for notice in skeleton_notices() if _notice_pattern(notice).search(opening)]


def _without_skeleton_opening(text: str, body_start: int) -> str:
    """The body's opening region without its generated notices; everything below the first section stays.

    The region reaches from the title heading to the first section boundary (a `##` heading, the audit
    call line or a swarm envelope); only notices inside it are removed, and only when one matched does
    an all-blank leftover collapse.
    """
    title = RESEARCH_TITLE.search(text, body_start)
    if title is None or text[body_start : title.start()].strip():
        raise Refused("research publication requires an opening title heading after the frontmatter")
    region_start = title.end()
    visible = text[:body_start] + research_visible_text(text[body_start:])
    boundary = RESEARCH_OPENING_END.search(visible, region_start)
    region_end = boundary.start() if boundary else len(text)
    region = text[region_start:region_end]
    spans = []
    for notice in skeleton_notices():
        match = _notice_pattern(notice).search(visible[region_start:region_end])
        if match:
            spans.append(match.span())
    for start, end in sorted(spans, reverse=True):
        region = region[:start] + region[end:]
    removed = bool(spans)
    if removed and not region.strip():
        # Nothing authored is left: keep the one blank line between the title and what follows.
        region = ("\r\n" if "\r\n" in text[region_start:region_end] else "\n") if boundary else ""
    return text[:region_start] + region + text[region_end:]


RESEARCH_PROGRAMS = {"claude-code", "codex", "pi", "stage2-research-swarm"}


def research_producers(value, *, program_hint=None) -> list[dict]:
    """Retain evidence-backed contributors, separating legacy model/date spellings.

    A model name alone never establishes a program: only publication evidence may
    supply that program. Unknown or ambiguous historical attribution is refused.
    """
    if value is None:
        return []
    records = value if isinstance(value, list) else [value]
    if not records:
        raise ValueError("empty producer list")
    result = []
    for record in records:
        if not isinstance(record, dict) or record.get("kind") != "llm-session":
            raise ValueError("invalid historical producer")
        name = record.get("name")
        name = "claude-code" if name == "Claude Code" else name
        version = str(record.get("version", ""))
        days = re.findall(r"\d{4}-\d{2}-\d{2}", version)
        if len(days) != 1:
            raise ValueError("no unique historical producer date")
        try:
            dt.date.fromisoformat(days[0])
        except ValueError as error:
            raise ValueError("invalid historical producer date") from error
        legacy = version.replace(days[0], "").strip(" ,")
        models = record.get("model")
        if not isinstance(name, str) or name not in RESEARCH_PROGRAMS:
            if name == "glm-5.3-flash" and program_hint in RESEARCH_PROGRAMS:
                models, name = name, program_hint
            else:
                raise ValueError("no program evidence for historical producer")
        if legacy and not legacy.startswith("stage-2 explore"):
            if models and models != legacy:
                raise ValueError("conflicting historical model evidence")
            models = legacy
        if models is not None and (not isinstance(models, str) or not models.strip()):
            raise ValueError("invalid historical model evidence")
        for model in re.split(r" and ", models) if models else [None]:
            entry = dict(record, name=name, version=days[0])
            if model:
                entry["model"] = model
            if entry not in result:
                result.append(entry)
    return result


def research_header_producers(raw_header: str, *, body="") -> list[dict]:
    """Read every owned producer span without silently losing duplicate-key evidence."""
    node = yaml.compose(raw_header)
    if not isinstance(node, yaml.MappingNode):
        raise ValueError("research header is not a mapping")

    def unique(value):
        if isinstance(value, yaml.MappingNode):
            keys = [key.value for key, _ in value.value]
            if len(keys) != len(set(keys)):
                raise ValueError("duplicate historical producer keys")
            for _, child in value.value:
                unique(child)
        elif isinstance(value, yaml.SequenceNode):
            for child in value.value:
                unique(child)

    # Only historical accepted publications can establish a legacy model-only producer's
    # program. The program making this new publication says nothing about earlier work.
    visible = research_visible_text(body)
    programs: dict[str, set[str]] = {}
    for answer in re.finditer(r"(?m)^## Runner exploration — (\d{4}-\d{2}-\d{2})[ \t]*\r?\n\s*\S", visible):
        calls = list(
            re.finditer(
                r"(?m)^Stage-2 call, (\d{4}-\d{2}-\d{2}): explore ·[^\r\n]*?endpoint ([\w-]+)",
                visible[: answer.start()],
            )
        )
        if calls and calls[-1][1] == answer[1]:
            programs.setdefault(answer[1], set()).add(producer_for((calls[-1][2], "", None)))

    records = []
    for key, value in node.value:
        if key.value == "produced_by":
            unique(value)
            loaded = yaml.safe_load(yaml.serialize(value))
            if loaded == []:
                raise ValueError("empty producer list")
            for entry in loaded if isinstance(loaded, list) else [loaded]:
                days = (
                    re.findall(r"\d{4}-\d{2}-\d{2}", str(entry.get("version", ""))) if isinstance(entry, dict) else []
                )
                evidence = programs.get(days[0], set()) if len(days) == 1 else set()
                hint = next(iter(evidence)) if len(evidence) == 1 else None
                for record in research_producers(entry, program_hint=hint):
                    if record not in records:
                        records.append(record)
    return records


def research_producer_field(records: list[dict]) -> str:
    """Render only the owned field; unrelated header bytes never pass through YAML."""

    def inline(record):
        # Quoting dates keeps them scalar strings, as the publication contract requires.
        return (
            "{"
            + ", ".join(
                f"{key}: {json.dumps(value) if key in {'version', 'model'} else value}" for key, value in record.items()
            )
            + "}"
        )

    if len(records) == 1:
        return "produced_by: " + inline(records[0])
    return "produced_by: [" + ", ".join(inline(record) for record in records) + "]"


def research_publication(existing: bytes, *, producer: str, day: str, model: str | None = None) -> bytes:
    """The research bytes as a model publication must look: truthful provenance, no skeleton notices.

    The header's `provenance`, `produced_by`, `review` and `updated` fields are corrected in place —
    a complete span (inline or block mapping) is replaced, further occurrences are dropped, and a
    missing field is inserted before `tags:` or at the header's end — and the generated opening
    paragraph and blockquote are removed. Everything else keeps its bytes: unrelated fields, authored
    prose, audit lines, envelopes and the file's line-ending style. Undecodable bytes, missing
    frontmatter and a missing title heading are refused before publication.
    """
    try:
        text = existing.decode("utf-8")
    except UnicodeDecodeError as error:
        raise Refused("research publication refused: research is not UTF-8") from error
    header = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if header is None:
        raise Refused("research publication requires frontmatter")
    start, end = header.span(1)
    block = text[start:end]
    eol = "\r\n" if "\r\n" in block else "\n"
    try:
        # Alias nodes reuse the anchor's source marks, even for mapping keys.
        # Refuse the mechanism throughout the header before deriving any edit span.
        # YAML tokens distinguish real anchors/aliases from quoted text and comments.
        for token in yaml.scan(block):
            if isinstance(token, yaml.tokens.AnchorToken | yaml.tokens.AliasToken):
                kind = "anchor" if isinstance(token, yaml.tokens.AnchorToken) else "alias"
                raise Refused(f"research publication refused: YAML {kind} {token.value!r} in header")
        metadata = yaml.safe_load(block)
        if not isinstance(metadata, dict):
            raise ValueError("header is not a mapping")
        records = research_header_producers(block, body=text[header.end() :])
    except (ValueError, yaml.YAMLError) as error:
        raise Refused(f"research publication refused: {error}") from error
    contribution = {"kind": "llm-session", "name": producer, "version": day}
    if model:
        contribution["model"] = model
    if contribution not in records:
        records.append(contribution)
    fields = {
        "provenance": "provenance: ai-drafted-reviewed",
        "produced_by": research_producer_field(records),
        "review": "review: {status: pending, approved_by: null, approved_at: null}",
        "updated": f"updated: {day}",
    }
    edits: list[tuple[int, int, str]] = []
    inserted: list[str] = []
    for key, replacement in fields.items():
        matches = _header_field_spans(block, key)
        if not matches:
            inserted.append(replacement)
            continue
        first = matches[0]
        edits.append((*first, replacement))
        for extra in matches[1:]:
            drop_end = extra[1]
            follow = block[drop_end : drop_end + 2]
            if follow == "\r\n":
                drop_end += 2
            elif follow[:1] in ("\n", "\r"):
                drop_end += 1
            edits.append((extra[0], drop_end, ""))
    edits.sort(key=lambda edit: edit[0])
    pieces: list[str] = []
    position = 0
    for edit_start, edit_end, replacement in edits:
        pieces.append(block[position:edit_start])
        pieces.append(replacement)
        position = edit_end
    pieces.append(block[position:])
    corrected = "".join(pieces)
    if inserted:
        tags = re.search(r"(?m)^tags:[^\r\n]*", corrected)
        if tags is not None:
            tags_at = tags.start()
            corrected = corrected[:tags_at] + eol.join(inserted) + eol + corrected[tags_at:]
        else:
            corrected = eol.join([corrected, *inserted])
    # Validate the complete prepared header before it can reach the atomic writer.
    try:
        # Compose checks YAML syntax/aliases without constructing the private brief's
        # deliberate 0000-00-00 date sentinel as a Python calendar date.
        yaml.compose(corrected)
    except yaml.YAMLError as error:
        raise Refused(f"research publication refused: corrected header is invalid YAML: {error}") from error
    shifted = text[:start] + corrected + text[end:]
    return _without_skeleton_opening(shifted, header.end() + len(corrected) - len(block)).encode("utf-8")


def publish_research(path: Path, prepared: bytes, text: str) -> None:
    """Write the prepared research bytes with the publication's record appended, in one atomic replacement.

    The prepared bytes already carry the corrected header and the removed skeleton notices; this adds the
    runner's own record after them, stamps `updated:` like any research append and replaces the file once
    through `write_atomic`. A resumed swarm retains its stored producer day while `updated:` records
    this publication's day. A failure before or during the replacement leaves the previous bytes intact.
    """
    addition = text.rstrip().encode("utf-8") + b"\n"
    separator = (b"" if prepared.endswith(b"\n") else b"\n") + b"\n"
    joined = prepared + separator + addition
    try:
        decoded = joined.decode("utf-8")
    except UnicodeDecodeError:
        stamped = joined  # a header that is not UTF-8 is never rewritten (check_frontmatter_current.stamp)
    else:
        stamped = check_frontmatter_current.stamped(decoded, dt.date.fromisoformat(today())).encode("utf-8")
    write_atomic(path, stamped)


def stamp_updated(path: Path) -> None:
    """A file with a header is one the runner has just changed: its `updated:` says today (gate `frontmatter-current`).

    The stamp edits that one line. A file without a header, like the loop record, is left as it is.
    """
    check_frontmatter_current.stamp(path, clock_now().local_date)


def answer_parts(rows: list[list[str]], answer: str, reviewer: str, table: str) -> list[str]:
    """What follows a heading: the table, or a true statement about why there is none, then what is not a row.

    "No finding" is said only of an answer that has no table line at all. A table the parser cannot read as
    six-cell rows is a finding somebody has to read, so it is passed through and said to be one.
    """
    rest = parse_rows(answer)[1]
    if rows:
        parts = [table]
    elif any(split_row(line) is not None for line in rest.splitlines()):
        parts = [f"{reviewer} answered in table lines that are not six-cell rows; they are kept as they came."]
    else:
        parts = [f"{reviewer} reported no finding."]
    kept = rest if rows else answer
    if kept.strip():
        parts.append(f"{NOT_ROWS_NOTE}\n\n{quote_reviewer(kept.strip())}")
    return parts


def answer_block(rows: list[list[str]], answer: str, reviewer: str) -> str:
    """The block of a reviewer's answer: its rows with the reviewer, `open` and no test mark."""
    table = render_table(ROW_COLUMNS, [[*row, reviewer, "open", "—"] for row in rows])
    return "\n\n".join(answer_parts(rows, answer, reviewer, table))


# ---------------------------------------------------------------------------
# Preconditions every call meets
# ---------------------------------------------------------------------------


@dataclass
class Context:
    root: Path
    change: str
    folder: Path
    bead: str
    models_store: dict | None = None
    go_admission: Callable[[Path, str], str | None] | None = None
    # The Go purpose subgroup this context's calls are admitted for.
    purpose: str = "review_ladder"

    @property
    def findings(self) -> Path:
        return self.folder / "findings.md"

    @property
    def research(self) -> Path:
        return self.folder / "research.md"

    @property
    def plan(self) -> Path:
        return self.folder / "plan.md"


def entry_problem(root: Path, endpoint: str) -> str | None:
    """Why the declaration does not clear this endpoint for any model, or None.

    The entry-level half of `declaration_problem`, checked before the free
    discovery starts: a broken declaration starts no foreign program, the
    catalog calls included.
    """
    data = model_admission.read(root)
    if isinstance(data, str):
        return data
    found = model_admission.endpoint_of(data, endpoint)
    if found is None:
        return f"model-endpoints.yaml declares no endpoint {endpoint}"
    if endpoint == OPENCODE:
        listed = found.get("modelle_terms")
        if not isinstance(listed, dict) or not listed:
            return f"the endpoint {endpoint} lists no model"
    elif not isinstance(found.get("modelle"), list) or not found["modelle"]:
        return f"the endpoint {endpoint} lists no model"
    allowed = found.get("darf_sehen")
    if not isinstance(allowed, list) or "framework" not in allowed:
        return f"the endpoint {endpoint} may not see framework content"
    residency = found.get("residenz")
    if not isinstance(residency, str) or not residency.strip() or residency == "nicht-erklaert":
        return f"the endpoint {endpoint} states no data residency"
    return None


def excluded_problem(root: Path, model: str) -> str | None:
    """Why `ausgeschlossen` in `model-endpoints.yaml` denies this model, or None (R-4 of the review-swarm review).

    The list was prose the runner never read: a denied provider's new free id would have reviewed diffs
    without a decision. One predicate (`stage2_swarm.exclusion_problem`), read by the free class, the paid
    declaration and every research path, with each research role checking its own data class (PR #208).
    """
    data = model_admission.read(root)
    if isinstance(data, str):
        return data
    return model_admission.exclusion_problem(data, model)


def declaration_problem(root: Path, endpoint: str, model: str, purpose: str = "review_ladder") -> str | None:
    """Why the declaration does not clear this endpoint and model for framework content, or None.

    For the `opencode-go` endpoint a model is also refused while its data terms
    are unread or its declaration records a dated skip (ADR 0021, decision 5):
    no paid or interactive call runs on unread terms. For a subscription
    endpoint (`SUBSCRIPTION_TERMS_ENDPOINTS`, the Z.ai plan) a model is refused
    without a dated, sourced record or after its `valid_until` day (bead
    coding-harness-dcu3). The decision is `model_admission.decide`; on
    `opencode-go` the model must be a member of the requested `purpose`.
    """
    return model_admission.decide(
        model_admission.read(root), endpoint, model, purpose=purpose, terms=True, today=terms_today
    )


def public_declaration_problem(root: Path, endpoint: str, model: str) -> str | None:
    """Why the declaration does not clear this endpoint and model for public-web data, or None.

    The endpoint must be cleared for `public-web` and nothing else, the model
    must be listed and the residency stated, as for every data class.
    """
    return model_admission.decide(
        model_admission.read(root), endpoint, model, data_class="public-web", public_only=True
    )


def _artefact_bead(path: Path) -> str | None:
    """The `bead` of one change artefact's header."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    match = re.match(r"---\n(.*?)\n---", text, re.S)
    if not match:
        return None
    try:
        header = yaml.safe_load(match.group(1))
    except yaml.YAMLError:
        return None
    bead = header.get("bead") if isinstance(header, dict) else None
    return str(bead) if bead else None


def _spec_bead(spec: Path) -> str | None:
    """Compatibility name for the spec header reader used by older tests."""
    return _artefact_bead(spec)


def folder_of(root: Path, change: str) -> Path:
    if not change or "/" in change or change in {".", ".."}:
        raise Refused("Name the change: a single folder name under plans/changes/.")
    folder = root / "plans" / "changes" / change
    if not folder.is_dir():
        raise Refused(f"plans/changes/{change}/ does not exist.")
    return folder


def preflight(
    root: Path,
    change: str,
    endpoint: tuple[str, str, str | None],
    bead_file: str = "spec.md",
    required: tuple[str, ...] = (),
    admission_problem: Callable[[Path, str], str | None] | None = None,
    purpose: str = "review_ladder",
) -> Context:
    """The refusals that precede everything else: change, artefacts and declaration.

    `admission_problem` replaces the individual declaration for the free class:
    it receives the root and the model id and returns a problem or None (ADR
    0021, decision 3). Every other call keeps the strict declaration.
    """
    folder = folder_of(root, change)
    bead = _artefact_bead(folder / bead_file)
    if bead is None:
        raise Refused(f"plans/changes/{change}/{bead_file} has no bead in its header; the runner cannot name the work.")
    for name in required:
        path = folder / name
        try:
            path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            raise Refused(f"plans/changes/{change}/{name} cannot be read.") from error
    problem = (
        admission_problem(root, endpoint[1])
        if admission_problem is not None
        else declaration_problem(root, endpoint[0], endpoint[1], purpose)
    )
    if problem:
        raise Refused(problem)
    return Context(root, change, folder, bead, go_admission=admission_problem, purpose=purpose)


def findings_header(ctx: Context, producer: str) -> str:
    day = today()
    return (
        "---\n"
        f'title: "Findings — {ctx.change}"\n'
        "category: findings\n"
        "status: draft\n"
        "implementation_status: none\n"
        f"date: {day}\n"
        f"created: {day}\n"
        f"last_reviewed: {day}\n"
        f"updated: {day}\n"
        "supersedes: null\n"
        "superseded_by: null\n"
        f"bead: {ctx.bead}\n"
        "owner: Data Architect\n"
        "provenance: ai-drafted-reviewed\n"
        f'produced_by: {{kind: llm-session, name: {producer}, version: "{day}"}}\n'
        "review: {status: pending, approved_by: null, approved_at: null}\n"
        "tags: [findings, stage-2]\n"
        "---\n\n"
        f"# Findings — {ctx.change}\n"
    )


def producer_for(endpoint: tuple[str, str, str | None]) -> str:
    """The header's producer names the program: codex, claude-code, pi (spec, criterion 29).

    The GLM endpoints run as Claude Code against Z.ai, so their producer is `claude-code`
    too; `pi` stays the producer of an endpoint nothing here names.
    """
    producers = {"openai-codex": "codex", "claude-code-plan": "claude-code", "glm-coding-plan": "claude-code"}
    return producers.get(endpoint[0], "pi")


class AdmissionRefused(Refused):
    """Only the declaration refused this model; a replacement may be skipped."""


def checked_prompt(
    ctx: Context,
    endpoint: tuple[str, str, str | None],
    prompt: str,
    admission_problem: Callable[[Path, str], str | None] | None = None,
):
    """Check the admission and exact prompt immediately before one call.

    `admission_problem`, when given, replaces the individual declaration (the
    free class, ADR 0021 decision 3); the leak check is mandatory either way.
    A subscription endpoint's expiry notice prints first (bead coding-harness-dcu3).
    """
    subscription_terms_warnings(ctx.root, endpoint[0], endpoint[1])
    problem = (
        admission_problem(ctx.root, endpoint[1])
        if admission_problem is not None
        else declaration_problem(ctx.root, endpoint[0], endpoint[1], ctx.purpose)
    )
    if problem:
        raise AdmissionRefused(problem)
    result = leakcheck.check(ctx.change, leakcheck.default_denylist(), ctx.root, [("prompt", prompt)])
    print(result.verdict.render())
    if result.verdict.exit_code() != 0:
        raise Refused("the leak check is not clean; the call does not start.")
    # A scan can cross UTC midnight: an earlier admission cannot authorize
    # dispatch after expiry, including retry and replacement calls.
    problem = (
        admission_problem(ctx.root, endpoint[1])
        if admission_problem is not None
        else declaration_problem(ctx.root, endpoint[0], endpoint[1], ctx.purpose)
    )
    if problem:
        raise Refused(problem)
    return result


def call_line(verb: str, endpoint: tuple[str, str, str | None], result, reason: str | None = None) -> str:
    """The one audit line of one checked call."""
    why = f" · reason {reason}" if reason else ""
    return (
        f"Stage-2 call, {today()}: {verb} · endpoint {endpoint[0]} · model {endpoint[1]}{why} · "
        f"leak check clean over {result.files} files, {result.commits} commits, {result.rules} rules."
    )


def begin_call(
    ctx: Context,
    verb: str,
    endpoint: tuple[str, str, str | None],
    prompt: str,
    admission_problem: Callable[[Path, str], str | None] | None = None,
    reason: str | None = None,
) -> None:
    """The admission, the leak check and the call line - for this one call, immediately before it."""
    result = checked_prompt(ctx, endpoint, prompt, admission_problem)
    if not ctx.findings.exists():
        ctx.findings.write_text(findings_header(ctx, producer_for(endpoint)), encoding="utf-8")
    append(ctx.findings, call_line(verb, endpoint, result, reason))


def begin_work_call(
    ctx: Context,
    verb: str,
    endpoint: tuple[str, str, str | None],
    prompt: str,
    attempt: int,
    route: str,
    destination: Path,
    reason: str | None = None,
) -> None:
    """Check and record one explore/implement attempt in its phase artefact."""
    result = checked_prompt(ctx, endpoint, prompt)
    if destination == ctx.findings and not destination.exists():
        destination.write_text(findings_header(ctx, producer_for(endpoint)), encoding="utf-8")
    why = f" · reason {reason}" if reason else ""
    append(
        destination,
        f"Stage-2 call, {today()}: {verb} · attempt {attempt} · route {route} · "
        f"endpoint {endpoint[0]} · model {endpoint[1]}{why} · leak check clean over "
        f"{result.files} files, {result.commits} commits, {result.rules} rules.",
    )


def phase_prompt(root: Path, prompt_file: str, change: str, extra: str = "", answer_format: str = ANSWER_FORMAT) -> str:
    """The phase prompt in full, the change's name, the answer format, and the read request last."""
    body = (root / "prompts" / prompt_file).read_text(encoding="utf-8")
    parts = [body.rstrip(), f"---\n\nChange under review: {change} (plans/changes/{change}/)."]
    if extra:
        parts.append(extra)
    parts += [answer_format, READ_REQUEST]
    return "\n\n".join(parts)


def prompt_input(path: Path, inputs: dict[Path, bytes] | None = None) -> str:
    """Read a prompt dependency once into the run's snapshot, keeping its bytes for restoration."""
    if inputs is None:
        return path.read_text(encoding="utf-8")
    if path not in inputs:
        inputs[path] = path.read_bytes()
    return inputs[path].decode("utf-8")


def work_prompt(
    root: Path, prompt_file: str, change: str, extra: str = "", inputs: dict[Path, bytes] | None = None
) -> str:
    """A work phase, the repository rules and its inputs, without review row instructions."""
    body = prompt_input(root / "prompts" / prompt_file, inputs)
    rules = prompt_input(root / "AGENTS.md", inputs)
    parts = [
        body.rstrip(),
        f"---\n\nChange: {change} (`plans/changes/{change}/`).",
        f"## Repository agent rules\n\n{rules.rstrip()}",
    ]
    if extra:
        parts.append(extra)
    parts.append(READ_REQUEST)
    return "\n\n".join(parts)


# ---------------------------------------------------------------------------
# The reviews - one launch path for every reviewer call
# ---------------------------------------------------------------------------


def endpoint_entry(root: Path) -> dict:
    """The `opencode-go` entry of `model-endpoints.yaml`, read fresh at call time."""
    try:
        data = yaml.safe_load((root / "model-endpoints.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        raise Refused("model-endpoints.yaml cannot be read") from None
    entry = next((e for e in data.get("endpunkte") or [] if isinstance(e, dict) and e.get("name") == OPENCODE), None)
    if entry is None:
        raise Refused(f"model-endpoints.yaml declares no endpoint {OPENCODE}")
    return entry


def _terms(entry: dict, model: str) -> dict:
    """The model's record in `modelle_terms`, or an empty dict without one."""
    return model_admission.terms_record(entry, model)


def terms_today() -> dt.date:
    """The UTC calendar date terms expiry is judged against (a seam for tests).

    Terms are a UTC boundary (spec, terms): the local calendar date never
    decides admission, so tests pin this seam alone and leave the runner's
    accounting clocks live.
    """
    return clock_now().utc.date()


def terms_problem(entry: dict, model: str) -> str | None:
    """Why the paid model's data terms are unread or no longer valid, or None when it is admitted.

    A dated, sourced reading must explicitly rule out training and carry a
    usable end date `valid_until`, valid through that UTC day; the following day
    the reading is expired (bead coding-harness-abra). A dated skip keeps the
    model out and names its reason for the handover (ADR 0021, decision 5).
    The declared dates rule: the runner never infers, extends or renews one.
    """
    return model_admission.terms_problem(entry, model, terms_today)


def subscription_terms_problem(entry: dict, model: str) -> str | None:
    """Why a subscription endpoint's model may not be called on its declared terms, or None.

    The record states when the subscription that carries the model ends - a
    dated, sourced reading with a quoted `valid_until`, valid through that UTC
    day - not a retention or training reading, so only the reading and the
    expiry part of `terms_problem` bind (bead coding-harness-dcu3). A missing
    record refuses: the endpoint is in `SUBSCRIPTION_TERMS_ENDPOINTS`, so silence
    admits nothing.
    """
    return model_admission.subscription_terms_problem(entry, model, terms_today)


def subscription_terms_warnings(root: Path, endpoint: str, model: str) -> list[str]:
    """Print and retain the expiry notice of one subscription endpoint's model; empty for every other endpoint.

    The Go routes print theirs at `dispatch_go`; this is the notice of the Z.ai
    route left (the draft fallback), shown before each call. Explore and
    implement no longer run on the subscription, so expired terms neither print a warning nor
    refuse a call there (bead coding-harness-364q). An unreadable declaration
    warns nothing here - the declaration check refuses it.
    """
    if endpoint not in SUBSCRIPTION_TERMS_ENDPOINTS:
        return []
    try:
        data = yaml.safe_load((root / "model-endpoints.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return []
    found = next((e for e in data.get("endpunkte") or [] if isinstance(e, dict) and e.get("name") == endpoint), None)
    if found is None:
        return []
    subscription = SUBSCRIPTION_TERMS_ENDPOINTS[endpoint]
    warnings = terms_warnings(
        {**found, "modelle": [model]},
        notice=f"the {subscription} subscription for {{model}} ends on {{expiry}} ({{left}} left)",
    )
    retain_terms_warnings(warnings)
    for warning in warnings:
        print(f"Terms warning: {warning}")
    return warnings


TERMS_WARNING_DAYS = 7
_terms_warning_evidence: contextvars.ContextVar[list[str] | None] = contextvars.ContextVar(
    "terms_warning_evidence", default=None
)


@contextlib.contextmanager
def capture_terms_warnings() -> Iterator[list[str]]:
    """Collect one operation's warnings, restoring the caller's scope even on refusal."""
    warnings: list[str] = []
    token = _terms_warning_evidence.set(warnings)
    try:
        yield warnings
    finally:
        _terms_warning_evidence.reset(token)


def retain_terms_warnings(warnings: list[str]) -> list[str]:
    """Keep each emitted warning in order, including changing day counts during probes."""
    evidence = _terms_warning_evidence.get()
    if evidence is None:
        return warnings
    evidence.extend(warning for warning in warnings if warning not in evidence)
    return evidence


_address_notice_evidence: contextvars.ContextVar[list[str] | None] = contextvars.ContextVar(
    "address_notice_evidence", default=None
)


@contextlib.contextmanager
def capture_address_notices() -> Iterator[list[str]]:
    """Collect a round's notices across concurrent members, retries and replacements."""
    notices: list[str] = []
    token = _address_notice_evidence.set(notices)
    try:
        yield notices
    finally:
        _address_notice_evidence.reset(token)


def retain_address_notices(notices: list[str]) -> list[str]:
    """Keep assessed path-move and unrecorded-wire-api notices for durable evidence."""
    evidence = _address_notice_evidence.get()
    if evidence is None:
        return notices
    evidence.extend(notice for notice in notices if notice not in evidence)
    return evidence


def terms_warnings(entry: dict, notice: str | None = None) -> list[str]:
    """The declared paid models whose reading expires within seven UTC days, declared order.

    Every declared record warns on a valid date inside the window, a skipped
    record included: a warning is advance notice, never admission ([DETAIL],
    2026-10-26). An expired date warns not — that is a skip with its reason —
    and an unusable one warns not either, for it refuses admission outright.
    `notice`, when given, is the line with `{model}`, `{expiry}` and `{left}`
    fields (a subscription's end); without it the paid-terms wording stands.
    """
    today = terms_today()
    warnings = []
    for model in dict.fromkeys(model_admission.declared_ids(entry)):
        expiry, _why = model_admission.valid_until(_terms(entry, model))
        if expiry is None:
            continue
        days = (expiry - today).days
        if 0 <= days <= TERMS_WARNING_DAYS:
            left = "1 day" if days == 1 else f"{days} days"
            if notice is not None:
                warnings.append(notice.format(model=model, expiry=expiry.isoformat(), left=left))
            else:
                warnings.append(f"the data terms of {model} expire on {expiry.isoformat()} ({left} left)")
    return warnings


def dispatch_go(
    root: Path, model: str, send: Callable, *args, admission=None, destination=None, configuration=None, **kwargs
):
    """The final shared Go send boundary, independent of tools, retries and saved admission.

    Only a caller's checked discovered-free admission can replace paid terms.
    A declared paid record always keeps its terms check, even with that callback.
    All command construction and leak scans precede this function.

    `destination` is the caller's checked effective definition. The boundary
    re-assesses it against the address policy read fresh from the held
    declaration (criterion 6): an earlier selection, a saved overlay, a
    receipt, a resumed round, a replacement or a retry never dispatches a
    destination the current record refuses. A same-host path move is announced
    here once more; a foreign destination is refused before the send. The
    caller supplies the models.json or checked-model.json that its launch
    consumes; its selected API and explicit base must match the assessment.
    """
    if destination is None:
        raise Refused(f"the launch of {model} carries no checked destination; no model request starts.")
    try:
        policy = stage2_go.load_address_policy(root)
    except stage2_go.RecordUnusable as error:
        raise Refused(f"the Go address record is unusable: {error}") from None
    verdict = stage2_go.assess(policy, model, destination)
    if verdict.notice:
        retain_address_notices([verdict.notice])
        print(f"Address notice: {verdict.notice}")
    if verdict.problem:
        raise Refused(verdict.problem)
    entry = endpoint_entry(root)
    paid = model in model_admission.declared_ids(entry)
    if paid or admission is None:
        # One model's notice: an unnamed entry reads exactly the `modelle` given here.
        warnings = terms_warnings({"modelle": [model], "modelle_terms": entry.get("modelle_terms")})
        retain_terms_warnings(warnings)
        for warning in warnings:
            print(f"Terms warning: {warning}")
        problem = terms_problem(entry, model)
    else:
        problem = admission(root, model)
    if problem:
        raise Refused(problem)
    # Check the artifact Pi actually consumes, not just the caller's earlier assessment.
    # Never echo its contents: a mismatched URL can carry credentials.
    try:
        if configuration is None:
            raise ValueError("missing configuration")
        content = json.loads(Path(configuration).read_text(encoding="utf-8"))
        if Path(configuration).name == "checked-model.json":
            actual = content.get("model") if content.get("provider") == OPENCODE else None
        else:
            actual = stage2_go.definition_of(content.get("providers"), OPENCODE, model)
        if not isinstance(actual, dict) or actual.get("id") != model:
            raise ValueError("missing or ambiguous model")
        if any(actual.get(field) != verdict.definition.get(field) for field in ("api", "baseUrl")):
            raise ValueError("destination mismatch")
        checked = stage2_go.assess(policy, model, actual)
        if not checked.admitted:
            raise ValueError("refused destination")
    except (OSError, UnicodeDecodeError, ValueError, TypeError, AttributeError):
        raise Refused(
            f"the sending configuration of {model} does not match its checked destination; no request starts."
        ) from None
    return send(*args, **kwargs)


def request_value(entry: dict, model: str) -> float | None:
    """The model's declared cost value `anfragen_5h` (requests per 5 hours, more is cheaper), or None when absent or unusable."""
    return model_admission.request_value(entry, model)


def ordered_models(entry: dict, models: list[str]) -> list[str]:
    """The models cheapest first: `anfragen_5h` descending, ties by id, a model without the value last (Q-13).

    The declared order does not count.
    """
    return model_admission.ordered_models(entry, models)


def unvalued_models(entry: dict, models: list[str]) -> list[str]:
    """The models that declare no usable `anfragen_5h`; they order last and are named, never dropped silently."""
    return [model for model in ordered_models(entry, models) if request_value(entry, model) is None]


def unread_catalog_ids(entry: dict, free_state: dict) -> list[str]:
    """Non-free ids of the run's fresh overlay that have no `modelle_terms` record, sorted.

    A notice only: such an id is never admitted. A paid model still needs a
    dated terms reading and an `anfragen_5h` in the declaration (Q-13).
    """
    rule = free_state.get("rule") or {}
    suffix = rule.get("id_suffix") or ""
    terms = entry.get("modelle_terms")
    terms = terms if isinstance(terms, dict) else {}
    free = set(free_state.get("selected") or [])
    return sorted(
        model
        for model in free_state.get("overlay") or []
        if model not in free and not (suffix and model.endswith(suffix)) and model not in terms
    )


def cheapest_notice(entry: dict, ladder_ids: list[str], flash: list[str]) -> str | None:
    """A notice when a run's Flash swarm is not the three admitted models with the highest `anfragen_5h`, else None.

    A notice, not a refusal: a snapshot or a reachability result may differ, and
    the runner never changes it.
    """
    cheapest = [model for model in ladder_ids if request_value(entry, model) is not None][:3]
    if set(flash) == set(cheapest):
        return None
    return (
        f"the Flash swarm [{', '.join(flash)}] differs from the three cheapest admitted models "
        f"[{', '.join(cheapest)}] by anfragen_5h; the run's swarm stays"
    )


def ladder(root: Path) -> list[str]:
    """The eligible paid models of the `opencode-go` entry, cheapest first: each is one later round.

    The order is the runner's: `anfragen_5h` descending, ties by id, a model
    without the value last (Q-13). A model the list does not hold is no id in
    the code: adding or replacing one is a pull request that touches
    `model-endpoints.yaml` and nothing else (spec, criterion 5). A model whose
    data terms were not read is not eligible: it is skipped, and the skip is
    named (ADR 0021, decision 5).
    """
    entry = endpoint_entry(root)
    eligible = [model for model in review_members(root, entry) if paid_problem(root, entry, model) is None]
    return ordered_models(entry, eligible)


def review_members(root: Path, entry: dict) -> list[str]:
    """The declared `review_ladder` members, skipped records included; unusable purpose tags refuse."""
    data = model_admission.read(root)
    problem = data if isinstance(data, str) else model_admission.purpose_problem(data)
    if problem:
        raise Refused(problem)
    try:
        return model_admission.members(entry, "review_ladder")
    except model_admission.DeclarationError as error:
        raise Refused(str(error)) from None


def paid_problem(root: Path, entry: dict, model: str) -> str | None:
    """Why a declared paid model is not eligible: an `ausgeschlossen` entry naming it (DL-B-2), or its terms."""
    return model_admission.decide(
        model_admission.read(root),
        OPENCODE,
        model,
        entry=entry,
        membership=None,
        terms=True,
        today=terms_today,
        clearance=False,
        residency=False,
    )


def skipped_models(root: Path) -> list[str]:
    """The declared paid models that are not eligible, each named with its reason (ADR 0021, decision 5)."""
    entry = endpoint_entry(root)
    named = []
    # The ladder and the Flash subgroup are both paid stages (review-fewer-rounds Q-47); since
    # model-registry-admission both derive from the purposes in `modelle_terms`.
    try:
        flash = model_admission.members(entry, "flash")
    except model_admission.DeclarationError as error:
        raise Refused(str(error)) from None
    for model in dict.fromkeys([*review_members(root, entry), *flash]):
        problem = paid_problem(root, entry, model)
        if problem is not None:
            named.append(f"{model} ({problem})")
    return named


# ---------------------------------------------------------------------------
# The free stage: rule, admission, live discovery, the bounded diff
# ---------------------------------------------------------------------------


def free_rule_problems(entry: dict) -> list[str]:
    """Everything that makes the entry's `free_stage` rule unusable; shared with the declaration test.

    The provider must equal the Go launch provider and must not be Zen: the free
    class never reaches a Zen id, whatever a rule says. The rule needs a suffix
    or an include list to select from, exceptions carry id, date and reason,
    and the input is the implementation diff and nothing else.
    """
    return model_admission.free_rule_problems(entry)


def free_rule(root: Path) -> dict:
    """The `free_stage` rule of the declaration, refused when it is not usable."""
    entry = endpoint_entry(root)
    problems = free_rule_problems(entry)
    if problems:
        raise Refused("; ".join(problems) + ".")
    return entry["free_stage"]


def free_admission_problem(root: Path, model: str, selected: list[str]) -> str | None:
    """Why the free class does not admit this call, or None (spec, criterion 7).

    The class is bound to this run's live discovery: the id must be in the
    selection the forced refresh produced, under the configured provider. A
    paid model is refused by name, a Zen or guessed id by absence. The paid and
    session paths keep the strict individual declaration; the endpoint must
    itself stay clearable (framework, residency).
    """
    entry = endpoint_entry(root)
    problems = free_rule_problems(entry)
    if problems:
        return "; ".join(problems)
    if model in model_admission.free_policy(entry["free_stage"]).exclude:
        return f"{model} is excluded by the free selection policy"
    if model not in selected:
        return f"the model {model} is not in this run's discovered free selection"
    # Exclusion, paid admission, clearance and residency are the shared decision's, read from the
    # declaration as it stands now, never from the frozen selection.
    return model_admission.decide(model_admission.read(root), OPENCODE, model, membership="free")


def parse_catalog(output: str) -> list[dict]:
    """The provider/model rows of `pi --list-models`, in catalog order.

    The table's columns are whitespace-separated and the ids hold no space; the
    header row is dropped. Output without one model row is malformed and
    refuses - it never becomes an empty selection that launches a call
    (spec, criterion 5).
    """
    lines = [line.split() for line in output.splitlines() if line.strip()]
    if not lines or "provider" not in lines[0] or "model" not in lines[0]:
        raise Refused("`pi --list-models` printed no model table header; catalog parse failed.")
    header = lines[0]
    if len(set(header)) != len(header):
        raise Refused("`pi --list-models` model table has duplicate columns; catalog parse failed.")
    provider, model = header.index("provider"), header.index("model")
    rows = []
    for number, parts in enumerate(lines[1:], 2):
        if len(parts) != len(header):
            raise Refused(f"`pi --list-models` model table parse failed at line {number}: wrong column count.")
        rows.append({"provider": parts[provider], "model": parts[model]})
    if not rows:
        raise Refused("`pi --list-models` printed no model table rows; the free stage cannot be filled.")
    return rows


MODEL_ID = stage2_free.MODEL_ID


def free_policy(rule: dict) -> stage2_free.Policy:
    """The review loop's `free_stage` rule as the shared free policy: its includes add to the suffix's ids."""
    return model_admission.free_policy(rule)


def free_selection(
    root: Path,
    rule: dict,
    catalog: list[dict],
    fresh: set[str],
    definitions: dict[str, object] | None = None,
    policy: stage2_go.AddressPolicy | None = None,
) -> stage2_free.Result:
    """The free members and drops of the fresh catalog, decided by the shared selection (DL-B-2, DL-B-7).

    A candidate is an id of the rule's provider that its suffix or include would select. An id outside
    `MODEL_ID` is dropped, and so is one an `ausgeschlossen` entry names or one the central list
    holds: a shipped catalog id can carry the free suffix and still be a paid model, and the
    declaration leaves that id out, not the whole stage (bead coding-harness-vku6). The paid and
    exclusion check is the one research uses as well (bead coding-harness-wb40).
    """
    paid = model_admission.declared_ids(endpoint_entry(root))
    candidates = [
        stage2_free.Candidate(row["provider"], row["model"], (definitions or {}).get(row["model"])) for row in catalog
    ]
    return stage2_free.select(
        candidates,
        free_policy(rule),
        fresh=fresh,
        paid=paid,
        exclusion=lambda model: excluded_problem(root, model),
        address=policy,
    )


def free_drops(root: Path, rule: dict, catalog: list[dict], fresh: set[str]) -> dict[str, str]:
    """The free candidates of the fresh catalog that are not selected, each with its reason (DL-B-2, DL-B-7)."""
    return free_selection(root, rule, catalog, fresh).dropped


def select_free(rule: dict, catalog: list[dict], *, root: Path) -> list[str]:
    """Compatibility selection using the explicitly named repository's paid and exclusion vetoes."""
    return free_selection(root, rule, catalog, {row["model"] for row in catalog}).selected


def overlay_store(agent: Path, provider: str) -> dict:
    """The provider's complete refreshed definitions, in Pi's `models-store.json` format.

    Pi 1.2.0 (`core/remote-catalog-provider.js`, `core/models-store.js`)
    persists the forced refresh's pi.dev catalog there under the provider id,
    as `{models, lastModified, etag, checkedAt}`. `pi --list-models` lists the
    overlay merged with Pi's shipped baseline (`mergeModels`), which keeps
    baseline ids that pi.dev no longer lists; only the persisted overlay says
    what the fresh catalog holds (Q-13). A missing or unreadable store refuses.
    """
    path = agent / "models-store.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        raise Refused(
            f"the forced catalog refresh left no readable {path.name}; the fresh overlay cannot be told "
            "from Pi's shipped list, so the free stage is not entered."
        ) from None
    entry = data.get(provider) if isinstance(data, dict) else None
    models = entry.get("models") if isinstance(entry, dict) else None
    if not isinstance(models, list):
        raise Refused(f"the refreshed {path.name} holds no catalog for {provider}; the free stage is not entered.")
    return {provider: entry}


def overlay_ids(agent: Path, provider: str) -> set[str]:
    """Ids in the refreshed provider overlay; definitions are retained by discovery."""
    return {
        str(model["id"])
        for model in overlay_store(agent, provider)[provider]["models"]
        if isinstance(model, dict) and model.get("id")
    }


# The catalog fields a model definition may carry into Pi's active configuration (RS-3-3 of the
# research-swarm review): `samplingParams` is merged into the request body and could name another
# model than `--model` and the audit line; `headers`, `compat` and every other field are dropped.
# `baseUrl` crosses assessed (DL-B-8, closed by go-access-point): the one address record in
# `model-endpoints.yaml` (`stage2_go`) admits it — a different path on the admitted host runs on
# with a notice, any other destination is dropped here and refused before any model request.
OVERLAY_FIELDS = ("id", "name", "api", "baseUrl", "reasoning", "input", "contextWindow", "maxTokens", "cost")


def activate_overlay(
    agent: Path, store: dict, policy: stage2_go.AddressPolicy
) -> tuple[dict[str, list[str]], list[str]]:
    """Activate fetched definitions through Pi's explicit model configuration.

    Returns the fields dropped per id and the address notices of same-host
    path moves and unrecorded wire apis. Pi 1.2.0 restores its remote cache
    only for server dates newer than its shipped catalog. A successful fresh
    retrieval need not carry such a date. Keep models-store.json as retrieval
    evidence and use models.json's
    model definitions to activate that exact catalog independently of cache
    age. Only the fields of `OVERLAY_FIELDS` cross, never provider auth
    configuration, request-body parameters or headers; the fetched store is
    never mutated (the retrieval evidence and persisted run snapshot). An
    `opencode-go` definition whose destination the address policy refuses is
    dropped and named — it never reaches Pi's active configuration.
    """
    providers = {}
    dropped: dict[str, list[str]] = {}
    notices: list[str] = []
    for provider, entry in store.items():
        models = []
        for position, definition in enumerate(entry.get("models", []), 1):
            label = f"{provider} definition {position}"
            if not isinstance(definition, dict):
                dropped[label] = ["not a model object"]
                continue
            if provider == stage2_go.PROVIDER:
                verdict = stage2_go.assess(policy, str(definition.get("id") or label), definition)
                if not verdict.admitted:
                    dropped[str(definition.get("id") or label)] = [verdict.problem]
                    continue
                if verdict.notice:
                    notices.append(verdict.notice)
                definition = verdict.definition
            model = {name: definition[name] for name in OVERLAY_FIELDS if name in definition}
            # A `provider` equal to the store's key says nothing the key does not: it crosses unnamed;
            # any other value would route the definition elsewhere and is dropped.
            if definition.get("provider") == provider:
                model["provider"] = provider
            extra = sorted(
                str(name)
                for name in definition
                if name not in OVERLAY_FIELDS and not (name == "provider" and definition[name] == provider)
            )
            if not model:
                dropped[label] = [*extra, "no allowed fields"]
                continue
            if extra:
                dropped[str(definition.get("id") or label)] = extra
            ident = definition.get("id")
            if not isinstance(ident, str) or not MODEL_ID.fullmatch(ident):
                dropped.setdefault(str(ident) if ident is not None else label, ["not a plain model id"])
                continue
            models.append(model)
        if models:
            providers[provider] = {"models": models}
    (agent / "models.json").write_text(json.dumps({"providers": providers}), encoding="utf-8")
    return dropped, notices


def check_overlay(agent: Path, home: Path, model: str | None = None, *, policy: stage2_go.AddressPolicy) -> None:
    """Refuse before any call if pinned Pi rejects or broadens the filtered configuration.

    Pi can report a configuration error yet resolve a model from its unfiltered remote cache.
    Exercise its real offline resolver, without credentials, and check both the error and the
    resolved definitions. Before Pi sees the file, its `opencode-go` rows are
    assessed against the address policy once more: the activated configuration
    carries checked bases alone. The fetched store stays untouched as evidence.
    """
    activated = json.loads((agent / "models.json").read_text(encoding="utf-8"))
    for definition in (activated.get("providers") or {}).get(stage2_go.PROVIDER, {}).get("models", []):
        verdict = stage2_go.assess(policy, str(definition.get("id")), definition)
        if not verdict.admitted:
            raise Refused(
                f"the activated configuration of {definition.get('id')} fails the address policy: "
                f"{verdict.problem}; no listing or reviewer starts."
            )
    runtime = REPO_ROOT / "tools/pi/node_modules/@earendil-works/pi-coding-agent/dist/core/model-runtime.js"
    script = r"""
import { readFileSync } from 'node:fs';
import { isDeepStrictEqual } from 'node:util';
globalThis.fetch = async () => { throw new Error('overlay validation forbids network'); };
try {
    const { ModelRuntime } = await import(process.argv[1]);
    const path = process.argv[2];
    const config = JSON.parse(readFileSync(path, 'utf8'));
    const runtime = await ModelRuntime.create({
        credentials: { async read() {}, async list() { return []; } },
        modelsPath: path, refreshOnCreate: false,
    });
    const result = await runtime.refresh({ allowNetwork: false });
    if (runtime.getError() || result.errors.size) throw new Error('Pi rejected the configuration');
    const allowed = new Set(JSON.parse(process.argv[3]).concat(['provider']));
    let selected = !process.argv[4];
    for (const [provider, entry] of Object.entries(config.providers)) {
        for (const definition of entry.models) {
            const resolved = runtime.getModel(provider, definition.id);
            if (!resolved) throw new Error('Pi did not resolve a configured model');
            if (resolved.provider !== provider) throw new Error('Pi changed the provider');
            for (const [field, value] of Object.entries(resolved)) {
                // Pi adds the chat discriminator itself; it is not a request parameter.
                if (field === 'type' && value === 'chat') continue;
                if (value !== undefined && !allowed.has(field)) throw new Error('Pi restored a dropped field');
            }
            for (const [field, value] of Object.entries(definition)) {
                if (!isDeepStrictEqual(resolved[field], value)) throw new Error('Pi changed a configured field');
            }
            if (provider === 'opencode-go' && definition.id === process.argv[4]) selected = true;
        }
    }
    if (!selected) throw new Error('the requested model is absent from the filtered configuration');
} catch {
    // Do not print untrusted catalog data or a path that might carry a credential.
    console.error('Pi overlay validation failed');
    process.exitCode = 1;
}
"""
    try:
        done = launch(
            [
                "node",
                "--input-type=module",
                "-e",
                script,
                runtime.as_uri(),
                str(agent / "models.json"),
                json.dumps(OVERLAY_FIELDS),
                model or "",
            ],
            agent,
            foreign_env({"HOME": str(home), "PI_CODING_AGENT_DIR": str(agent), "PI_OFFLINE": "1"}),
            timeout=PI_DISCOVERY_SECONDS,
            limit="the offline overlay validation limit",
        )
    except CallFailed:
        raise Refused("Pi overlay validation could not complete; no listing or reviewer starts.") from None
    if done.returncode:
        raise Refused("Pi overlay validation failed; no listing or reviewer starts.")


def dropped_notice(dropped: dict[str, str]) -> str:
    """Name rejected ids as visible text, without terminal controls or table delimiters."""

    def visible(value: str) -> str:
        return "".join(
            f"\\x{ord(char):02x}" if ord(char) < 32 or 127 <= ord(char) <= 159 else char for char in value
        ).replace("|", "\\|")

    return "; ".join(f"{visible(model)} ({visible(reason)})" for model, reason in dropped.items())


def discover_free(root: Path, *, allow_empty: bool = False) -> dict:
    """The free stage's members, from a forced live catalog refresh this run owns.

    One fresh scratch HOME and agent directory serve both commands: first the
    forced refresh (`pi update --models`), then the listing there. When the
    refresh fails or runs over its limit, the run refuses - a cached catalog is
    never listed (spec, criterion 5). The check time, the source, the Pi
    version, the rule and both lists are pinned into the run state. The
    catalog is a live intermediary: this proves which catalog was read, not
    what OpenCode Go actually bills for the call.
    """
    rule = free_rule(root)
    # The one address record, read fresh before anything is activated: without
    # it the free stage fails closed, and no literal origin stands in (Q-1).
    try:
        policy = stage2_go.load_address_policy(root)
    except stage2_go.RecordUnusable as error:
        raise Refused(f"the Go address record is unusable: {error}") from None
    key = reviewer_key()
    with tempfile.TemporaryDirectory(prefix="stage2-free-") as tmp:
        scratch = Path(tmp)
        agent = scratch / "agent"
        agent.mkdir()
        (agent / "settings.json").write_text(json.dumps(PI_AGENT_SETTINGS), encoding="utf-8")
        home = scratch / "home"
        home.mkdir()
        env = foreign_env({"HOME": str(home), "PI_CODING_AGENT_DIR": str(agent), "OPENCODE_API_KEY": key})
        limit = f"the catalog refresh's limit of {PI_DISCOVERY_SECONDS} seconds"
        try:
            refresh = launch(
                [str(PI_WRAPPER), "update", "--models"], scratch, env, timeout=PI_DISCOVERY_SECONDS, limit=limit
            )
        except CallFailed as error:
            raise Refused(
                f"the live catalog refresh did not end within {PI_DISCOVERY_SECONDS} seconds; "
                f"no stale cache is listed. ({error})"
            ) from None
        if refresh.returncode != 0:
            raise Refused(
                f"`{PI_WRAPPER} update --models` ended {refresh.returncode}; the free stage is not filled "
                "from a stale cache."
            )
        store = overlay_store(agent, rule["provider"])
        stripped, notices = activate_overlay(agent, store, policy)
        if stripped:
            listing = dropped_notice({model: ", ".join(fields) for model, fields in sorted(stripped.items())})
            print(f"review-loop: catalog fields not activated: {listing}", file=sys.stderr)
        for notice in notices:
            print(f"Address notice: {notice}", file=sys.stderr)
        fresh = {
            str(model["id"])
            for model in store.get(rule["provider"], {}).get("models", [])
            if isinstance(model, dict) and model.get("id")
        }
        invalid = {model for model in fresh if not MODEL_ID.fullmatch(model)}
        if invalid:
            # Pi restores its remote cache before listing. Use a separate, validated cache for
            # that command; the fetched store and the snapshot remain unchanged as evidence.
            listing_agent = scratch / "listing-agent"
            listing_agent.mkdir()
            (listing_agent / "settings.json").write_bytes((agent / "settings.json").read_bytes())
            safe_store = {
                provider: {
                    **entry,
                    "models": [
                        model
                        for model in entry.get("models", [])
                        if isinstance(model, dict)
                        and isinstance(model.get("id"), str)
                        and MODEL_ID.fullmatch(model["id"])
                    ],
                }
                for provider, entry in store.items()
            }
            (listing_agent / "models-store.json").write_text(json.dumps(safe_store), encoding="utf-8")
            activate_overlay(listing_agent, safe_store, policy)
            env = {**env, "PI_CODING_AGENT_DIR": str(listing_agent)}
        check_overlay(Path(env["PI_CODING_AGENT_DIR"]), home, policy=policy)
        try:
            listing = launch(
                [str(PI_WRAPPER), "--list-models"], scratch, env, timeout=PI_DISCOVERY_SECONDS, limit=limit
            )
        except CallFailed as error:
            raise Refused(
                f"the model listing did not end within {PI_DISCOVERY_SECONDS} seconds; the free stage is not entered. ({error})"
            ) from None
    if listing.returncode != 0:
        raise Refused(f"`{PI_WRAPPER} --list-models` ended {listing.returncode}; the free stage stays unentered.")
    catalog = parse_catalog(listing.stdout or "")
    # Only ids the fresh overlay carries: an id that only Pi's shipped list holds is not selected (Q-13).
    definitions: dict[str, object] = {}
    for definition in store.get(rule["provider"], {}).get("models", []):
        if isinstance(definition, dict) and isinstance(definition.get("id"), str):
            definitions.setdefault(definition["id"], definition)
    chosen = free_selection(
        root,
        rule,
        [*catalog, *({"provider": rule["provider"], "model": model} for model in sorted(invalid))],
        fresh,
        definitions,
        policy,
    )
    dropped = dict(chosen.dropped)
    # Only assessed definitions become selectable: a fresh catalog row whose
    # destination the record refuses is named as a drop and never reaches a
    # launch, however the rule filters (criterion 5). The shared selection assessed the free
    # candidates; the other rows of the store are named here as before.
    for definition in store.get(rule["provider"], {}).get("models", []):
        if not isinstance(definition, dict) or not isinstance(definition.get("id"), str):
            continue
        verdict = stage2_go.assess(policy, definition["id"], definition)
        if not verdict.admitted:
            dropped.setdefault(definition["id"], verdict.problem)
    selected = [model for model in chosen.selected if model not in dropped]
    if dropped:
        print(f"review-loop: free ids dropped: {dropped_notice(dropped)}", file=sys.stderr)
    if not selected and not allow_empty:
        raise Refused("the live catalog holds no free model for the configured rule; the free stage is not entered.")
    return {
        "checked_at": utc_now().isoformat(timespec="seconds"),
        "source": "pi.dev",
        "pi_version": PI_VERSION,
        "rule": json.loads(json.dumps(rule)),
        "catalog": catalog,
        "selected": selected,
        "dropped": dropped,
        "notices": notices,
        "overlay": sorted(fresh),
        "models_store": store,
        "billing": "not measured: pi.dev is a live catalog, not a billing statement",
    }


# The free diff sees source and test code only, never dependency or generated
# trees, binary files, documentation, plans, declarations or locks (criterion 3).
FREE_DIFF_SKIP_PARTS = {"node_modules", ".venv", "venv", "dist", "build", "__pycache__", ".git", ".beads"}
FREE_DIFF_TEXT_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".lock", ".txt", ".cfg", ".ini", ".toml"}


def _looks_binary(path: Path) -> bool:
    try:
        with path.open("rb") as handle:
            return b"\0" in handle.read(8192)
    except OSError:
        return True


def _free_candidate(root: Path, rel: str, base: str | None = None) -> bool:
    """Whether a changed file may enter the free diff: source and test code only.

    Python in `scripts/` and `tests/`, and executable source under `tools/`.
    Symlinks, dependency and generated trees, binary files, documentation,
    plans, declarations and locks never pass (criterion 3).
    """
    path = Path(rel)
    parts = path.parts
    if not parts or path.is_absolute() or ".." in parts:
        return False
    if any(part in FREE_DIFF_SKIP_PARTS for part in parts):
        return False
    full = root / path
    if any((root / parent).is_symlink() for parent in [path, *path.parents]):
        return False
    executable = os.access(full, os.X_OK)
    if full.exists():
        if not full.is_file() or _looks_binary(full):
            return False
    else:
        if base is None:
            return False
        # Deleted source is classified by its merge-base blob and mode.
        tree = _git_output(root, "ls-tree", base, "--", rel)
        if not tree or tree.split()[0] not in {"100644", "100755"}:
            return False
        try:
            blob = run_git(root, "show", f"{base}:{rel}")
        except subprocess.TimeoutExpired as error:
            raise Refused(f"git show did not finish within {GIT_SECONDS // 60} minutes") from error
        if b"\0" in blob.stdout:
            return False
        executable = tree.split()[0] == "100755"
    if parts[0] == "scripts":
        return path.suffix == ".py"
    if parts[0] == "tests":
        return path.suffix == ".py"
    if parts[0] == "tools":
        try:
            return executable and path.suffix not in FREE_DIFF_TEXT_SUFFIXES
        except OSError:
            return False
    return False


def _merge_base(root: Path) -> str:
    """The merge base with origin/main, refused when there is none."""
    done = run_git(root, "merge-base", "HEAD", "origin/main", text=True, timeout=None)
    base = done.stdout.strip()
    if not base:
        raise Refused("there is no merge base with origin/main; the diff cannot be built. " + done.diagnostic)
    return base


def _bound_hunks(rel: str, piece: str) -> str:
    """One file's diff, cut at the per-file bound with a naming marker."""
    lines = piece.splitlines()
    if len(lines) <= FREE_DIFF_MAX_LINES:
        return "\n".join(lines)
    kept = "\n".join(lines[:FREE_DIFF_MAX_LINES])
    return f"{kept}\n## (the diff of {rel} was cut at {FREE_DIFF_MAX_LINES} lines)"


def bounded_review_diff(diff: str) -> tuple[str, str | None]:
    """The prompt's diff, cut at `REVIEW_DIFF_MAX_LINES`, and what the cut left out.

    The caller writes the second half into the round record: a clean answer over a cut diff is not a
    clean answer about the change, and the record must say which of the two it was. The free round is
    bounded too (R-12 of the review-swarm review): it carries its own selected diff (the implementation
    diff, not the full change diff), and an uncapped prompt would read as a limit that is none.
    """
    # Split on "\n" only, as git counts: `splitlines()` also splits on CR and form feed, which inflates the
    # count and rewrites the kept part's line ends (O191-4).
    lines = diff.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if len(lines) <= REVIEW_DIFF_MAX_LINES:
        return diff, None
    note = f"the change diff was cut at {REVIEW_DIFF_MAX_LINES} of {len(lines)} lines"
    return "\n".join([*lines[:REVIEW_DIFF_MAX_LINES], f"## ({note}; the rest is not carried)"]), note


def diff_header_path(line: str) -> str | None:
    """Decode a unified diff's old or new file header, including Git C quoting."""
    if not line.startswith(("+++ ", "--- ")):
        return None
    value = line[4:]
    if value.startswith('"'):
        try:
            value = ast.literal_eval(value).encode("latin-1").decode("utf-8")
        except (ValueError, SyntaxError, UnicodeError):
            raise ValueError(f"cannot parse diff path: {line}") from None
    return value[2:] if value.startswith(("a/", "b/")) else None


def review_diff_chunks(diff: str) -> tuple[list[dict], list[str]]:
    """The whole diff in bounded chunks for a focused or free-round seat, and every unit it must cover.

    Nothing is cut (criterion 17 and the spec's chunk detail): each chunk holds at most
    `REVIEW_DIFF_MAX_LINES` lines, whole files are packed together where they fit, and a file
    longer than the bound is split into numbered pieces whose continuations name the file's
    header. Each chunk lists the units (a file, or one piece of a split file) it carries; the
    second half lists every unit of the diff, so `chunk_coverage_problems` can prove that a
    seat's chunks covered the whole diff exactly once. A diff within the bound is one chunk,
    carried unchanged.
    """
    lines = diff.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    bound = REVIEW_DIFF_MAX_LINES
    sections: list[tuple[str, list[str]]] = []
    for line in lines:
        if line.startswith("diff --git ") or not sections:
            path = line.rsplit(" b/", 1)[-1] if line.startswith("diff --git ") else "(preamble)"
            sections.append((path, [line]))
        else:
            sections[-1][1].append(line)
            if line.startswith("+++ ") or (line.startswith("--- ") and sections[-1][0].startswith("diff --git ")):
                path = diff_header_path(line)
                if path is not None:
                    sections[-1] = (path, sections[-1][1])
    pieces: list[tuple[str, list[str]]] = []
    for path, body in sections:
        if len(body) <= bound:
            pieces.append((path, body))
            continue
        step = max(1, bound - 1)
        count = -(-len(body) // step)
        for index in range(count):
            unit = f"{path} (piece {index + 1} of {count})"
            piece = body[index * step : (index + 1) * step]
            if index:
                piece = [f"## ({unit}, continued from: {body[0]})", *piece]
            pieces.append((unit, piece))
    units = [unit for unit, _piece in pieces]
    if len(lines) <= bound:
        return [{"text": diff, "units": units}], units
    chunks: list[dict] = []
    current: list[str] = []
    current_units: list[str] = []
    for unit, piece in pieces:
        if current and len(current) + len(piece) > bound:
            chunks.append({"text": "\n".join(current), "units": current_units})
            current, current_units = [], []
        current.extend(piece)
        current_units.append(unit)
    if current:
        chunks.append({"text": "\n".join(current), "units": current_units})
    return chunks, units


def free_diff(root: Path) -> tuple[str, str | None]:
    """The implementation diff the free swarm reviews, and what its own bounds cut from it.

    The same merge base as `change_diff`, uncommitted and untracked files
    included (criterion 3). Every file passes `_free_candidate`; each file's
    hunks are bounded and the whole diff is, so no whole source file travels.
    The second half names every cut, or is None: the round records it, because
    a clean answer over a cut diff is no clean round (DL-A-1 of the deep review).
    """
    base = _merge_base(root)
    flags = ["--no-color", "--no-ext-diff", "--no-textconv", *DIFF_PREFIX_FLAGS]
    changed = [name for name in _git_output(root, "diff", "--name-only", "-z", base).split("\0") if name]
    untracked = [
        name for name in _git_output(root, "ls-files", "-z", "--others", "--exclude-standard").split("\0") if name
    ]
    untracked_set = set(untracked)
    names: list[str] = []
    seen: set[str] = set()
    for rel in [*changed, *untracked]:
        if rel not in seen:
            seen.add(rel)
            if _free_candidate(root, rel, base):
                names.append(rel)
    parts: list[str] = []
    cuts: list[str] = []
    total = 0
    for index, rel in enumerate(names):
        if rel in untracked_set:
            piece = _git_output(root, "diff", *flags, "--no-index", "--", "/dev/null", rel, allow={1: r""})
        else:
            piece = _git_output(root, "diff", *flags, base, "--", rel)
        bounded = _bound_hunks(rel, piece)
        if not bounded.strip():
            continue
        if len(piece.splitlines()) > FREE_DIFF_MAX_LINES:
            cuts.append(f"the free diff of {rel} was cut at {FREE_DIFF_MAX_LINES} lines")
        parts.append(bounded)
        total += bounded.count("\n")
        if total >= FREE_DIFF_MAX_TOTAL and index < len(names) - 1:
            parts.append(
                f"(the implementation diff was cut at {FREE_DIFF_MAX_TOTAL} lines; later files are not carried)"
            )
            cuts.append(f"the free diff was cut at {FREE_DIFF_MAX_TOTAL} lines; later files are not carried")
            break
    return "\n".join(parts), "; ".join(cuts) or None


# The free reviewer's static instructions: what it reviews and how it answers.
# Deliberately no READ_REQUEST and no repository-reading sentence - the call has
# no tools and its only input is the diff below (criterion 3).
FREE_REVIEW_BODY = (
    "You are one member of a parallel reviewer swarm; the round's other members review the same diff.\n"
    "Your only input is the implementation diff below. You have no tools and read nothing else: do not ask\n"
    "for files, context or the repository - answer from the diff alone.\n"
    "\n"
    "Report findings a reader of the diff alone can support:\n"
    "- a defect the change would put into the tree (correctness, security, credential exposure);\n"
    "- a test the change breaks, or a behavior change without the test that holds it;\n"
    "- a contradiction between the changed lines themselves.\n"
    "Report nothing you would need the rest of the repository to confirm."
)


def focused_review_requirements(policy: dict) -> str:
    """The per-call evidence check and frozen per-seat answer cap."""
    return (
        "Every row is in English. No customer name, schema, entity or figure appears in a row. "
        "Each finding explains what is wrong and where without the spec beside it. "
        "Use dimensions SPEC and MAINT and severities BLOCKER, MAJOR and MINOR.\n"
        f"{stage2_review_lenses.SELF_CHECK_SENTENCE}\n"
        f"{stage2_review_lenses.LOCATION_SENTENCE}\n"
        f"Report at most {policy['finding_cap']} MINOR rows; MAJOR and BLOCKER rows are exempt."
    )


def focused_free_review_body(body: str) -> str:
    """Use reviewer rules without the legacy free swarm's source-only input rule."""
    reviewer = body.split("## For the reviewer", 1)[-1].split("## For the orchestrator", 1)[0]
    return reviewer + "\nRead the whole change diff supplied below, including non-source files."


def free_round_prompt(head: str, diff: str) -> str:
    """The free round's prompt; the review and the availability probe of a free model build it alike."""
    return "\n\n".join(
        [FREE_REVIEW_BODY, head, MECHANISM_ROW_INSTRUCTIONS, ANSWER_FORMAT, f"## The implementation diff\n\n{diff}"]
    )


def loop_round_prompt(body: str, head: str, diff: str) -> str:
    """A paid round's prompt: the loop body, the round head, the mechanism instructions, the format, the diff.

    The request comes before the diff and again after it: a long diff would bury it.
    """
    return "\n\n".join(
        [
            body.rstrip(),
            head,
            MECHANISM_ROW_INSTRUCTIONS,
            ANSWER_FORMAT,
            READ_REQUEST,
            f"## The diff\n\n{diff}",
            READ_REQUEST,
        ]
    )


FREE_PROBE_HEAD = "Availability probe only. Reply with OK. Do not review the diff and do not request tools."


def free_probe_prompt(root: Path) -> str | None:
    """A free model's availability probe: the real free-round prompt over the bounded free diff, asking for OK.

    None without a free diff: the free stage is skipped then, so there is nothing to probe at real size.
    """
    diff, _cut = free_diff(root)
    if not diff.strip():
        return None
    return free_round_prompt(FREE_PROBE_HEAD, bounded_review_diff(diff)[0])


def reviewer_key() -> str:
    """The OpenCode Go key, read from the secrets file at call time. Never an argument."""
    key = read_secret("OPENCODE_GO_KEY")
    if key is None:
        raise Refused(f"OPENCODE_GO_KEY is not in the secrets file {secrets_path()}.")
    return key


def thread_id(stdout: str) -> str | None:
    """The `thread_id` of the first JSON line of type `thread.started`."""
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "thread.started" and event.get("thread_id"):
            return str(event["thread_id"])
    return None


# The time limits of the covered model calls, in whole minutes per verb (change
# runner-call-time-limits). `model-endpoints.yaml` may override each in its top-level
# `call_limits` mapping; an absent or null block or key takes the default. Spec review keeps its
# own `spec_review.call_limit_minutes` and never reads this mapping.
CALL_LIMIT_DEFAULTS = {"explore": 30, "draft": 30, "review": 30, "implement": 60, "repair": 60}
CALL_LIMIT_MAXIMUM = 1440
# The covered call being made, set around exactly one model call: `run_work_model` (which has no
# verb of its own) and `run_codex` read the verb and the effective minutes from it.
_ACTIVE_CALL_LIMIT: contextvars.ContextVar[tuple[str, int] | None] = contextvars.ContextVar(
    "stage2_call_limit", default=None
)


def call_limits(root: Path) -> dict[str, int]:
    """The effective whole-minute limit of every covered verb, validated as a whole.

    The whole mapping is checked on every read: a block that is not a mapping is refused as
    `call_limits`; an unknown key and a value that is not an integer from 1 through 1440 (a
    boolean never is one) are each refused as `call_limits.<key>`, every offending entry named,
    sorted by key. The refusal comes before any call line is written or any model starts.
    """
    try:
        data = yaml.safe_load((root / "model-endpoints.yaml").read_text(encoding="utf-8"))
        if data is None:
            data = {}
    except (OSError, UnicodeDecodeError, yaml.YAMLError) as error:
        raise Refused(f"model-endpoints.yaml cannot be read ({error}).") from error
    if not isinstance(data, dict):
        raise Refused("model-endpoints.yaml is not a field mapping; repair it.")
    limits = dict(CALL_LIMIT_DEFAULTS)
    block = data.get("call_limits")
    if block is None:
        return limits
    if not isinstance(block, dict):
        raise Refused("`call_limits` in model-endpoints.yaml is not a mapping of verbs to whole minutes; repair it.")
    bad: list[str] = []
    for key in sorted(block, key=str):
        value = block[key]
        if key not in CALL_LIMIT_DEFAULTS:
            bad.append(f"`call_limits.{key}`")
        elif value is None:
            continue
        elif not isinstance(value, int) or isinstance(value, bool) or not 1 <= value <= CALL_LIMIT_MAXIMUM:
            bad.append(f"`call_limits.{key}`")
        else:
            limits[key] = value
    if bad:
        raise Refused(
            f"model-endpoints.yaml has invalid call limit settings: {', '.join(bad)}; a key is one of "
            f"{', '.join(CALL_LIMIT_DEFAULTS)} and its value a whole number of minutes from 1 through "
            f"{CALL_LIMIT_MAXIMUM}; no call starts."
        )
    return limits


def call_limit(root: Path, verb: str) -> int:
    """The effective minutes of one covered verb; refuses on any invalid `call_limits` entry."""
    if verb not in CALL_LIMIT_DEFAULTS:
        raise Refused(f"Unknown call_limits verb: {verb}.")
    return call_limits(root)[verb]


@contextlib.contextmanager
def call_scope(verb: str, minutes: int) -> Iterator[None]:
    """Make `verb` and `minutes` the limit of the one model call made inside."""
    token = _ACTIVE_CALL_LIMIT.set((verb, minutes))
    try:
        yield
    finally:
        _ACTIVE_CALL_LIMIT.reset(token)


TIMEOUT_LINE_FORMAT = "Stage-2 timeout, {date}: {label} · route {route} · {minutes} minutes"


def timeout_line(label: str, route: str, minutes: int) -> str:
    """The runner's record of a timed-out covered call, written as the record after its call line.

    It never begins `Stage-2 call`, so no reader of call lines counts it as another call.
    """
    return TIMEOUT_LINE_FORMAT.format(date=today(), label=label, route=route, minutes=minutes)


def record_timeout(destination: Path, label: str, route: str, error: CallTimedOut) -> None:
    """Append the timeout line of `error` to the artefact that carries the call's call line."""
    append(destination, timeout_line(label, route, error.minutes))


@contextlib.contextmanager
def covered_call(root: Path, destination: Path, label: str, route: str, verb: str, minutes: int) -> Iterator[None]:
    """One covered call under its limit; a timeout leaves its line in `destination` and then propagates."""
    before = destination.read_bytes()
    try:
        with call_scope(verb, minutes):
            yield
    except CallTimedOut as error:
        try:
            refuse_unsafe_recovery(root, destination)
        except RestorationRefused:
            # A draft can replace its change folder with a link. Detach that link
            # without following it so the trusted call record still has a home.
            if verb == "draft" and destination.parent.is_symlink():
                refuse_unsafe_recovery(root, destination.parent)
                destination.parent.unlink()
                destination.parent.mkdir()
                destination.write_bytes(before)
                record_timeout(destination, label, route, error)
            raise
        restore_timeout_prefix(root, destination, before)
        record_timeout(destination, label, route, error)
        raise


def restore_timeout_prefix(root: Path, destination: Path, before: bytes) -> None:
    """Keep appended text only when the trusted prefix and a safe leaf remain intact."""
    try:
        intact = (
            not destination.is_symlink()
            and destination.is_file()
            and destination.stat().st_nlink == 1
            and destination.read_bytes().startswith(before)
        )
    except OSError:
        intact = False
    if not intact:
        restore_work_input(root, destination, before)


def timed_launch(
    command: list[str],
    root: Path,
    env: dict[str, str],
    secret: str | None,
    verb: str,
    minutes: int,
) -> subprocess.CompletedProcess:
    """`launch` under the verb's limit; a timeout is re-raised as `CallTimedOut` naming verb and minutes."""
    try:
        return launch(
            command,
            root,
            env,
            secret,
            timeout=minutes * 60.0,
            limit=f"the {verb} call limit of {minutes} minutes",
        )
    except StepTimedOut as error:
        raise CallTimedOut(str(error), verb, minutes) from error


def run_codex(
    ctx: Context,
    prompt: str,
    resume: str | None = None,
    writable: bool = False,
    *,
    verb: str,
    secret: str | None = None,
) -> tuple[str, str]:
    """One Codex call, first or resumed, pinned the same way. Returns (answer, thread id).

    A review reads in the CLI's `read-only` sandbox; a draft or an implement
    attempt writes in `workspace-write`. For a draft, the runner puts back
    what lands outside the change folder. No call takes a bypass flag (spec, criterion 1).
    The reasoning effort is the caller verb's entry of `CODEX_EFFORTS`, passed
    explicitly on every argv, a resumed call included; that a resumed thread
    actually runs at that effort inside Codex is not asserted (bead
    coding-harness-yzk, Q-6). Only the verbs `CODEX_EFFORTS` names may carry
    a Codex route (draft, repair, implement; phase 6 has none since 2026-12-15
    and its entry is unused); any other verb stops with a `KeyError` before
    the call.
    """
    _, model, _ = CODEX
    effort = CODEX_EFFORTS[verb]
    # The caller's scope fixes the minutes its call line and timeout record carry; a call made
    # outside any scope reads the configuration itself, so no Codex call is ever unbounded.
    active = _ACTIVE_CALL_LIMIT.get()
    minutes = active[1] if active is not None and active[0] == verb else call_limit(ctx.root, verb)
    with tempfile.TemporaryDirectory(prefix="stage2-") as tmp:
        answer_file = Path(tmp) / "answer.md"
        command = ["codex", "exec"]
        if resume:
            command += ["resume", resume]
        command += [
            "--json",
            "-m",
            model,
            "-c",
            f'model_reasoning_effort="{effort}"',
            "-c",
            f'sandbox_mode="{"workspace-write" if writable else "read-only"}"',
            "--disable",
            "hooks",
            "--disable",
            "memories",
            "-o",
            str(answer_file),
            prompt,
        ]
        done = timed_launch(command, ctx.root, foreign_env({}), secret, verb, minutes)
        thread = thread_id(done.stdout or "")
        if done.returncode != 0:
            raise failed_with_answer_file(fail("codex", done, f"exit {done.returncode}", secret), answer_file)
        if thread is None:
            raise failed_with_answer_file(fail("codex", done, "no thread.started event", secret), answer_file)
        try:
            answer = answer_file.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            raise fail("codex", done, "no answer file", secret) from error
    return answer, thread


def require_pi() -> None:
    """Refuse unless the repository wrapper prints exactly the pinned version (spec, criterion 27).

    The wrapper is the one path to Pi (ADR 0019): it refuses a missing,
    mismatched or unusable local install before any model request, and this
    check ties its answer to the manifest pin. Runs before the prompt check,
    the call line and any call, in a scratch directory with no key: a Pi off
    the pin sends nothing. The session verb calls it after its argument and
    handover checks.
    """
    with tempfile.TemporaryDirectory(prefix="stage2-") as tmp:
        env = foreign_env({"HOME": tmp, "PI_CODING_AGENT_DIR": tmp})
        try:
            done = launch(
                [str(PI_WRAPPER), "--version"],
                Path(tmp),
                env,
                timeout=PI_VERSION_SECONDS,
                limit=f"the version check's limit of {PI_VERSION_SECONDS} seconds",
            )
        except CallFailed as error:
            raise Refused(
                f"{PI_WRAPPER} could not be checked ({error}); it is not the pinned {PI_VERSION}; no call starts."
            ) from None
    said = (done.stdout or "").strip()
    if done.returncode != 0:
        # The wrapper's own refusal names the defect; its last lines travel with this one.
        tail = "\n".join((done.stderr or "").splitlines()[-5:])
        detail = f": {tail}" if tail else ""
        raise Refused(
            f"{PI_WRAPPER} --version ended {done.returncode}; it is not the pinned {PI_VERSION}; "
            f"no call starts{detail}."
        )
    if said != PI_VERSION:
        raise Refused(f"pi {said or 'printed nothing'} is not the pinned {PI_VERSION}; no call starts.")


def remaining(deadline: float | None) -> float:
    """The seconds this call may still take: the round's deadline, else `REVIEWER_MINUTES` (R-8).

    An expired deadline fails before launch. Granting each late replacement one extra second would
    let a round grow with the remaining ladder instead of sharing one time budget.
    """
    if deadline is None:
        return REVIEWER_MINUTES * 60
    seconds = deadline - monotonic_now()
    if seconds <= 0:
        raise NotStarted("the round time limit expired; no further reviewer starts")
    return seconds


def run_reviewer(
    ctx: Context,
    model: str,
    prompt: str,
    key: str,
    *,
    free: bool = False,
    timeout_seconds: int | None = None,
    task: str | None = None,
    deadline: float | None = None,
) -> str:
    """One reviewer call through Pi with this run's refreshed OpenCode Go definitions.

    The launch is the measured set (spec, criterion 8), started through the
    repository wrapper (ADR 0019): the rung's id under the `opencode-go`
    provider, thinking `max` (Pi clamps it per model), the read-only tools,
    every discovery switched off, no session, retries off. Each call gets its
    own scratch directory: a `HOME`, an agent directory whose settings set retries and turn compaction off
    and the run's refreshed provider definitions, and the prompt file. The key reaches Pi as
    `OPENCODE_API_KEY` only. Returns the scrubbed answer. A call that has not
    ended after `REVIEWER_MINUTES` is stopped (criterion 15).

    A free call (`free=True`, ADR 0021 decision 3) gets `--no-tools` instead of
    the read tools and starts in its scratch directory, not the worktree: its
    only input is the prompt it is given.
    """
    with tempfile.TemporaryDirectory(prefix="stage2-") as tmp:
        scratch = Path(tmp)
        agent = scratch / "agent"
        agent.mkdir()
        (agent / "settings.json").write_text(json.dumps(PI_AGENT_SETTINGS), encoding="utf-8")
        # The launch resolves and assesses its model offline, against the one
        # address record read fresh from the held declaration. Without the
        # run's refreshed definitions there is no checked destination, and no
        # unchecked launch stands in for one (criterion 2).
        try:
            policy = stage2_go.load_address_policy(ctx.root)
        except stage2_go.RecordUnusable as error:
            raise Refused(f"the Go address record is unusable: {error}") from None
        store = getattr(ctx, "models_store", None)
        if store is None:
            raise Refused(
                f"no refreshed provider definitions accompany the reviewer call for {model}; "
                "its destination cannot be assessed and the call does not start."
            )
        (agent / "models-store.json").write_text(json.dumps(store), encoding="utf-8")
        _dropped, notices = activate_overlay(agent, store, policy)
        retain_address_notices(notices)
        for notice in notices:
            print(f"Address notice: {notice}", file=sys.stderr)
        home = scratch / "home"
        home.mkdir()
        check_overlay(agent, home, model, policy=policy)
        row = stage2_go.definition_of(store, stage2_go.PROVIDER, model)
        if row is None:
            raise Refused(f"the refreshed definitions of {model} are missing or duplicated; no reviewer starts.")
        assessment = stage2_go.assess(policy, model, row)
        if not assessment.admitted:
            raise Refused(assessment.problem)
        prompt_file = scratch / "review-prompt.md"
        prompt_file.write_text(prompt, encoding="utf-8")
        command = [
            str(PI_WRAPPER),
            "--print",
            "--no-session",
            "--no-approve",
            "--no-extensions",
            "--no-mcp",
            "--no-skills",
            "--no-context-files",
            "--no-prompt-templates",
            "--no-themes",
            "--offline",
            *(["--no-tools"] if free else ["--tools", PI_TOOLS]),
            "--thinking",
            "max",
            "--model",
            f"{OPENCODE}/{model}",
            "--append-system-prompt",
            str(prompt_file),
            task or f"Review the change {ctx.change} as the appended instructions say.",
        ]
        env = foreign_env({"HOME": str(home), "PI_CODING_AGENT_DIR": str(agent), "OPENCODE_API_KEY": key})
        # Every key of the secrets file is scrubbed, not the OpenCode key alone: a member with read
        # tools can quote the GLM key from the same file (DL-B-4 of the loop's deep review).
        secrets = [key, *(value for value in secret_values() if value != key)]
        if timeout_seconds:
            seconds: float = timeout_seconds
            limit = f"the availability probe limit of {timeout_seconds} seconds"
        elif deadline is None:
            seconds = remaining(None)
            limit = f"the reviewer time limit of {REVIEWER_MINUTES:g} minutes"
        else:
            # The round's one deadline, not a fresh member limit: a late replacement gets what is left (DL-B-14).
            seconds = remaining(deadline)
            limit = (
                f"the round time limit of {REVIEWER_MINUTES:g} minutes ({seconds:.0f} seconds were left for this call)"
            )
        done = dispatch_go(
            ctx.root,
            model,
            launch,
            command,
            scratch if free else ctx.root,
            env,
            secrets,
            admission=getattr(ctx, "go_admission", None),
            destination=assessment.definition,
            configuration=agent / "models.json",
            timeout=seconds,
            limit=limit,
            **({"deadline": deadline} if deadline is not None else {}),
        )
        if done.returncode != 0:
            raise fail("pi", done, f"exit {done.returncode}", secrets, model)
        answer = scrub(done.stdout or "", secrets)
        if not answer.strip():
            # A successful empty response is malformed too: the round owes it its format retry.
            raise MalformedAnswer(answer)
    return answer


def run_swarm(
    ctx: Context,
    members: list[str],
    prompts: dict[str, str],
    key: str,
    *,
    free: bool,
    deadline: float | None = None,
) -> dict[str, str | Exception]:
    """Every member called concurrently, each in its own scratch directories; only the parent writes.

    The answers come back per member: the scrubbed answer, or the exception
    that failed the member (a nonzero exit, a timeout, an empty answer). A
    member's failure never discards another member's answer (criterion 4).
    Without parsed findings, only the explicit no-finding response succeeds;
    an answer with neither raises `MalformedAnswer`, which carries the answer
    for the round's asked-again call and its record.

    `deadline` is the round's one deadline (`monotonic_now()` seconds): members and every
    replacement share it, so a round cannot outlast `REVIEWER_MINUTES` by summing its members'
    limits (R-8 of the review-swarm review).
    """
    answers: dict[str, str | Exception] = {}

    def one(member: str) -> None:
        try:
            answer = run_reviewer(ctx, member, prompts[member], key, free=free, deadline=deadline)
            rows, _rest = parse_rows(answer)
            # No arbitrary prose (including a refusal or context-limit error)
            # can certify a clean round. Commentary beside findings is kept.
            if not rows and answer.strip() != "No finding.":
                raise MalformedAnswer(answer)
            # The mechanism contract rides the format contract (spec, criterion 9): a finding
            # without its normalized name is malformed and takes the round's one format retry.
            problem = next((found for row in rows if (found := mechanism_problem(row))), None)
            if problem:
                print(f"review-loop: {problem}", file=sys.stderr)
                raise MalformedAnswer(answer)
            answers[member] = answer
        except Exception as error:  # noqa: BLE001 - a member's failure is recorded, not raised, here
            answers[member] = error

    # Each worker has its own context, sharing this operation's warning list.
    # New threads otherwise lose the dispatch evidence captured by the parent.
    threads = [
        threading.Thread(target=contextvars.copy_context().run, args=(one, member), name=f"stage2-swarm-{member}")
        for member in members
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    # A dispatch-time admission refusal is not a failed answer to replace or
    # overlook beside another member's success. It aborts without a round.
    for outcome in answers.values():
        if isinstance(outcome, Refused):
            raise outcome
    return answers


def _last_release(text: str) -> int:
    """The start of the last line the release block begins on, -1 without one.

    The heading is matched at the start of a line: a failed attempt's block quotes it with `>`, and a
    quoted heading is not the block's beginning (criterion 12).
    """
    matches = list(RELEASE_LINE.finditer(text))
    return matches[-1].start() if matches else -1


def _last_restart(text: str) -> int:
    """The start of the last restart line, -1 without one."""
    matches = list(RESTART_LINE.finditer(text))
    return matches[-1].start() if matches else -1


def record_digest(record: str) -> str:
    """The digest a release block carries of the record it released."""
    return "sha256:" + hashlib.sha256(record.encode("utf-8")).hexdigest()


def released_digest(text: str) -> str | None:
    """The record digest the last released block carries, read from the runner's own lines only."""
    start = _last_release(text)
    if start < 0:
        return None
    block = text[start:]
    cut = KEPT_FROM.search(block)
    match = DIGEST_LINE.search(block[: cut.start()] if cut else block)
    return match.group(1) if match else None


def record_identity(record: str, *, include_origin: bool = False, origins: dict[str, str] | None = None) -> str:
    """Identify rounds without mutable cells; include Origin only to match older releases."""
    rounds = [line for line in record.splitlines() if ROUND_HEADING.match(line)]
    rows = [row[:7] if include_origin else row[:3] + row[4:7] for row in record_rows(record)]
    if include_origin and origins is not None:
        for row in rows:
            row[3] = origins.get(row[0], row[3])
    return record_digest(json.dumps([rounds, rows], sort_keys=True))


def released_identity(text: str) -> str | None:
    start = _last_release(text)
    if start < 0:
        return None
    block = text[start:]
    cut = KEPT_FROM.search(block)
    match = re.search(r"^Record identity: (sha256:[0-9a-f]{64})[ \t]*$", block[: cut.start()] if cut else block, re.M)
    return match.group(1) if match else None


def matches_released_identity(record: str, text: str) -> bool:
    """Match a crash leftover, allowing corrected Origins under the earlier identity formula.

    Older blocks hashed Origin. Reconstruct that formula with the Origins retained in the last
    released block; all immutable cells and round headings must still match its recorded identity.
    """
    identity = released_identity(text)
    if identity is None:
        return False
    released, _ = findings_rows(text[_last_release(text) :])
    origins = {row[0]: row[3] for row in released}
    return identity in (
        record_identity(record),
        record_identity(record, include_origin=True),
        record_identity(record, include_origin=True, origins=origins),
    )


def worktree_digests(root: Path) -> list[str]:
    """The 8-character record digests of every worktree `git worktree list` names for this root.

    The listing is this repository's, including worktrees whose directories are missing.
    """
    try:
        listing = _git_output(root, "worktree", "list", "--porcelain")
    except Refused as error:
        raise Refused(f"worktree discovery failed: {error}") from error
    digests: list[str] = []
    for line in listing.splitlines():
        if not line.startswith("worktree "):
            continue
        path = Path(line[len("worktree ") :]).resolve()
        digest = record_key("", path).rsplit("@", 1)[1]
        if digest not in digests:
            digests.append(digest)
    return digests


def record_keys_of_worktrees(change: str, root: Path) -> list[str]:
    """Every listed worktree's record key for this change, sorted, this worktree's own included."""
    return sorted({f"{change}@{digest}" for digest in worktree_digests(root)})


def other_record_keys(change: str, root: Path) -> list[str]:
    """The active record keys of this change under this repository's other worktrees, sorted.

    A key is active when its record's `loop.md` stands in the current state directory: an emptied
    directory after a release, and the research siblings a release leaves, are no record. The key of
    this worktree, of a removed worktree and of another repository is never derived, so it is never
    named, and no record's contents are read here - existence is all discovery needs.
    """
    current = record_key(change, root)
    keys = []
    for key in record_keys_of_worktrees(change, root):
        if key != current and (record_base() / key / "loop.md").exists():
            keys.append(key)
    return keys


def classified_foreign_records(change: str, root: Path) -> tuple[list[str], list[str]]:
    """Classify records only while holding their normal locks."""
    readable, unreadable = [], []
    for key in other_record_keys(change, root):
        with holding_key(key):
            directory = record_base() / key
            try:
                if directory.is_symlink() or (directory / "loop.md").is_symlink():
                    raise OSError("symlinked record")
                (directory / "loop.md").read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                unreadable.append(key)
            else:
                readable.append(key)
    return readable, unreadable


def foreign_record_refusal(change: str, root: Path) -> str:
    """The sentence a no-record refusal appends while another worktree holds this change's record.

    No other behavior changes: the record stays the other worktree's (criterion 9), and only the
    explicit supersession command adopts its history.
    """
    try:
        keys = other_record_keys(change, root)
    except Refused as error:
        return f" worktree discovery failed: {str(error).removeprefix('worktree discovery failed: ')}"
    if not keys:
        return ""
    quoted = ", ".join(f"`{key}`" for key in keys)
    return (
        f" Active loop records for {change} also stand under other worktree keys {quoted}; "
        f"`release-loop {change} --restart --supersedes <key> --reason <text>` (repeat `--supersedes` "
        "for every active key) archives such a record and restarts the loop in this worktree."
    )


def pending_audit_calls(text: str) -> int:
    """How many review-loop audit calls since the last release or restart no round accounts for (DL-A-6).

    A failed attempt accounts only for its own calls, never an earlier completed round. Old uncounted
    markers cannot establish which calls failed, so they keep everything pending.
    """
    since = max(_last_release(text), _last_restart(text))
    pending = 0
    for line in text[since + 1 :].splitlines():
        if LOOP_AUDIT_LINE.match(line):
            pending += 1
        elif NO_ROUND_LINE.match(line):
            count = re.search(r"; audit calls: (\d+)$", line)
            if count and int(count.group(1)):
                pending = max(0, pending - int(count.group(1)))
    return pending


def lost_record_refusal(change: str, root: Path, text: str) -> str | None:
    """Refuse unaccounted calls after the last release/restart when their record is missing.

    Each no-round marker accounts for exactly its failed attempt's audit calls (DL-A-6). While the
    record stands active under another worktree key of this repository, the refusal names every such
    key and the supersession that archives it (bead coding-harness-e82i, criterion 1).
    """
    if not pending_audit_calls(text):
        return None
    return (
        f"findings.md shows review-loop calls after the last release, but there is no loop record at "
        f"{record_dir(change, root) / 'loop.md'}; the loop ran and its record is lost or under another "
        "state directory (XDG_STATE_HOME). Nothing is released or run, and no stage is retired; the maintainer decides."
        + foreign_record_refusal(change, root)
    )


def restart_floor(findings_text: str) -> int:
    """The round the last restart follows, 0 without one: the stops read only the rounds after it."""
    matches = list(RESTART_LINE.finditer(findings_text))
    return int(matches[-1].group(2)) if matches else 0


def restarted_fresh(record: str | None, findings_text: str) -> bool:
    """Whether the last restart stands after the last release with no record: the next run is fresh.

    A restarted run that completed a round has a record, and after its own release a block that follows
    the restart line and carries the new snapshot - from then on the run continues as any other.
    """
    matches = list(RESTART_LINE.finditer(findings_text))
    return record is None and bool(matches) and matches[-1].start() > _last_release(findings_text)


def superseded_release_refusal(change: str, text: str) -> str | None:
    """Why a release after a supersession restart but before its first fresh round writes nothing.

    The superseded run is archived, never released, and this worktree has no rows of its own yet
    (bead coding-harness-e82i, criterion 10). A plain restart keeps its existing release behavior:
    its line carries no `superseded record` clause.
    """
    superseded = list(SUPERSEDED_RESTART_LINE.finditer(text))
    if superseded and superseded[-1].start() == _last_restart(text) and superseded[-1].start() > _last_release(text):
        return (
            f"{change} was restarted by superseding another worktree's archived record; no round has run "
            "here since, so there is nothing to release; run review-loop first. Nothing is written."
        )
    return None


def findings_rows(text: str) -> tuple[list[list[str]], list[list[str]]]:
    """The released loop rows (ten cells) and the phase-6 rows (nine cells) of findings.md, any status.

    Every released block and every phase-6 table is read. Section by section, a line that begins `## `
    opens the next: under a heading that begins RELEASE_HEADING, the ten-cell lines with a loop id, up
    to `Kept from the loop record:`; under a heading that begins `## Phase 6`, the nine-cell lines that
    are not furniture. Any `## ` line ends a section, and a line starting with `>` is never a row
    (`split_row` already returns None for it).
    """
    released: list[list[str]] = []
    phase6: list[list[str]] = []
    kind = ""
    for line in text.splitlines():
        if line.startswith("## "):
            kind = ""
            if line.startswith(RELEASE_HEADING):
                kind = "released"
            elif line.startswith("## Phase 6"):
                kind = "phase-6"
            continue
        if kind == "released" and KEPT_FROM.match(line):
            kind = ""  # what follows is the reviewers' words, carried as they came, not rows
            continue
        if not kind:
            continue
        cells = split_row(line)
        if not cells or _furniture(cells):
            continue
        wide = len(cells) == len(RELEASED_COLUMNS) and LOOP_ID.fullmatch(cells[0])
        if (kind == "released" and wide) or (kind == "phase-6" and len(cells) == len(ROW_COLUMNS)):
            (released if kind == "released" else phase6).append(cells)
    return released, phase6


@dataclass
class ResolvedFindingRow:
    """A current finding and its source line, retained by the one resolver for status writes."""

    place: str
    cells: list[str]
    line: int


def resolve_finding_rows(record: str | None, findings_text: str) -> list[ResolvedFindingRow]:
    """Current rows by ID: the last table wins; the active record follows findings history.

    Repeated IDs across tables are history. Duplicates within a table refuse when
    either row is taken; decided duplicates in passive history produce a notice.
    Both repair selection and its Origin check use this resolver;
    the shared parsers retain their other callers' historical scopes.
    """
    current: dict[str, ResolvedFindingRow] = {}
    for source, text in (("findings", findings_text), ("record", record or "")):
        heading = ""
        seen: dict[str, list[str]] = {}
        lines = _record_lines(text) if source == "record" else [(line, False) for line in text.split("\n")]
        for index, (line, reviewer) in enumerate(lines):
            if line.startswith("## "):
                heading = line
            if source == "findings" and KEPT_FROM.match(line):
                heading = ""
            cells = split_row(line) if not reviewer else None
            if not cells:
                seen.clear()
                continue
            if _furniture(cells):
                if not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                    seen.clear()  # a new table header, even without a blank line
                continue
            if source == "record":
                rows = [("record", row) for row in record_rows(line)]
            else:
                # The row is already split on physical newlines. Reviewer prose may contain
                # Unicode separators that splitlines() would mistake for additional source lines.
                wide = len(cells) == len(RELEASED_COLUMNS) and LOOP_ID.fullmatch(cells[0])
                rows = []
                if heading.startswith(RELEASE_HEADING) and wide:
                    rows = [("released", cells)]
                elif heading.startswith("## Phase 6") and len(cells) == len(ROW_COLUMNS):
                    rows = [("phase-6", cells)]
            if not rows:
                seen.clear()  # a non-finding row ends the preceding finding table
            for place, row in rows:
                file = "loop.md" if source == "record" else "findings.md"
                if row[0] in seen:
                    if any(item[7].lower().startswith("taken") for item in (seen[row[0]], row)):
                        raise Refused(
                            f"several rows in one table carry the same id ({row[0]}, {file}); mend the rows first."
                        )
                    status = (
                        "decided"
                        if all(item[7].lower().startswith(("fixed", "rejected")) for item in (seen[row[0]], row))
                        else "undecided"
                    )
                    scope = "record" if source == "record" else "history"
                    print(
                        f"notice: duplicate {status} id {row[0]} in one table ({file}); "
                        f"latest row in {scope} used for resolution.",
                        file=sys.stderr,
                    )
                seen[row[0]] = row
                previous = current.pop(row[0], None)
                if source == "record" and previous is not None and previous.place != "record":
                    print(
                        f"notice: {row[0]} in findings.md is shadowed by the live row in loop.md; "
                        "findings copy left unchanged; any outstanding released copy stays outstanding "
                        "until the next release-loop rewrites the block from the record.",
                        file=sys.stderr,
                    )
                current[row[0]] = ResolvedFindingRow(place, row, index)
    return sorted(current.values(), key=lambda item: item.place != "record")


def repair_targets(
    ctx: Context,
    record: str | None,
    findings_text: str | None = None,
    *,
    resolved: list[ResolvedFindingRow] | None = None,
) -> tuple[list[tuple[str, list[str]]], list[str]]:
    """Taken current rows with their places, and the current undecided IDs that hold repair.

    The resolver chooses one current row per finding ID across findings tables and the active
    record. Only those rows enter the batch or hold the verb: a current record or phase-6 row whose
    Status begins none of `taken`, `rejected` and `fixed` waits. Superseded rows stay history.
    """
    taken: list[tuple[str, list[str]]] = []
    waiting: list[str] = []
    if resolved is None:
        text = findings_text
        if text is None:
            text = ctx.findings.read_text(encoding="utf-8") if ctx.findings.exists() else ""
        resolved = resolve_finding_rows(record, text)
    for item in resolved:
        place, row = item.place, item.cells
        status = row[7].lower()
        if status.startswith("taken"):
            taken.append((place, row))
        elif place in {"record", "phase-6"} and not status.startswith(("rejected", "fixed")):
            waiting.append(row[0])
    return taken, waiting


# A taken Status that names a fix in a legacy hand-written form needs clarification before repair.
# Quoted marker examples are not completion claims. Match unquoted markers without regard to case,
# as every Status read here is (bead coding-harness-ugi).
LEGACY_FIXED = ("; fixed by", "; fixed:", "; repaired by")


def legacy_completed(status: str) -> bool:
    """Whether a Status still begins `taken` while naming a fix in one of the three legacy forms."""
    lowered = re.sub(r"`+[^`]*`+", "", status).lower()
    return any(marker in lowered for marker in LEGACY_FIXED)


# ---------------------------------------------------------------------------
# The mandatory spec review (bead coding-harness-ttic)
# ---------------------------------------------------------------------------


# The day the fingerprint rule took hold, fixed in code: an undigested block (one without a
# `Spec fingerprint:` line) qualifies only when its heading day lies strictly before this day,
# and only while it is current against the last committed spec change (spec criteria 11 and 12).
# It is the day the fingerprinting runner reached main (PR #432, merged 2026-11-23): reviews the
# runner wrote before that day could not carry a fingerprint (bead coding-harness-8b0u).
LEGACY_SPEC_REVIEW_DAY = dt.date(2026, 11, 23)
# A spec's body bytes: everything after the front matter header. The fingerprint and the legacy
# currency compare exactly these bytes, so a front-matter-only edit never invalidates a review
# and a body edit always does.
FRONT_MATTER = re.compile(rb"\A---[ \t]*\r?\n.*?\r?\n---[ \t]*(?:\r?\n|\Z)", re.S)
FINGERPRINT_LINE = re.compile(r"^Spec fingerprint: (sha256:[0-9a-f]{64})$", re.M)
REVIEW_COMMIT_LINE = re.compile(r"^Spec review commit: ([0-9a-f]{40})$", re.M)
PHASE2A_DAY = re.compile(r"^## Phase 2a — .+, (\d{4}-\d{2}-\d{2})$")
# The runner call line a qualifying block carries directly above its heading (spec terms).
SPEC_AUDIT_LINE = re.compile(
    r"Stage-2 call, \d{4}-\d{2}-\d{2}: spec-review(?: · attempt [1-9]\d* · route [a-z0-9-]+)?"
    r" · endpoint (?P<endpoint>[a-z0-9-]+) · model (?P<model>[A-Za-z0-9_./:+-]+)(?: · reason [^\r\n]+)?"
    r" · leak check clean over \d+ files, \d+ commits, \d+ rules\."
)
NO_FINDING_ANSWER = "No finding."
# An Opus call that follows a fallback review stands for the fallback's round, not for a new one.
RECHECK_MARKER = "Opus re-check of the fallback review, same round"


def spec_body_of(data: bytes) -> bytes:
    """The spec's body bytes: everything after the front matter header."""
    return FRONT_MATTER.sub(b"", data, count=1)


def spec_body_bytes(spec: Path) -> bytes:
    """The spec file's body bytes, read fresh."""
    return spec_body_of(spec.read_bytes())


def spec_body_fingerprint(spec: Path) -> str:
    """The SHA-256 fingerprint of the spec's body bytes, as a review block records it."""
    return "sha256:" + hashlib.sha256(spec_body_bytes(spec)).hexdigest()


def spec_review_prompt(root: Path, change: str, body: bytes) -> str:
    """The 2a prompt carrying exactly the spec body the review must read (spec criterion 10)."""
    try:
        decoded = body.decode("utf-8")
    except UnicodeDecodeError as error:
        raise Refused(f"plans/changes/{change}/spec.md cannot be read as UTF-8 ({error}).") from error
    extra = "## The spec body under review\n\n" + decoded
    return phase_prompt(root, "02a-spec-review.md", change, extra, answer_format=SPEC_REVIEW_ANSWER_FORMAT)


def spec_review_call_config(root: Path) -> dict:
    """The centrally configured spec-review call settings (spec criteria 13 and 15).

    Defaults: a 30-minute call limit, a 30-second pause before the single retry, and no
    fallback model - the fallback runs only when declared. The top-level `spec_review:`
    block of `model-endpoints.yaml` overrides each in one place: `call_limit_minutes` (the
    call limit in minutes), `pause_seconds` (the retry pause), `fallback_endpoint` (the
    fallback reviews through the runner's own Pi) and `fallback_model`. The model is read
    at call time, so a later configuration change never invalidates a written block: the
    block records the model declared when it was written.
    """
    settings: dict = {
        "timeout_seconds": 30 * 60,
        "pause_seconds": 30,
        "fallback_endpoint": OPENCODE,
        "fallback_model": None,
    }
    try:
        data = yaml.safe_load((root / "model-endpoints.yaml").read_text(encoding="utf-8"))
        if data is None:
            data = {}
    except (OSError, UnicodeDecodeError, yaml.YAMLError) as error:
        raise Refused(f"model-endpoints.yaml cannot be read ({error}).") from error
    if not isinstance(data, dict):
        raise Refused("model-endpoints.yaml is not a field mapping; repair it.")
    block = data.get("spec_review")
    if block is None:
        return settings
    if not isinstance(block, dict):
        raise Refused("the `spec_review:` block of model-endpoints.yaml is not a field mapping; repair it.")
    minutes = block.get("call_limit_minutes")
    if minutes is not None and (not isinstance(minutes, int) or isinstance(minutes, bool) or minutes <= 0):
        raise Refused("spec_review's `call_limit_minutes` must be a positive whole number of minutes.")
    if minutes is not None:
        settings["timeout_seconds"] = minutes * 60
    seconds = block.get("pause_seconds")
    if seconds is not None and (not isinstance(seconds, int) or isinstance(seconds, bool) or seconds < 0):
        raise Refused("spec_review's `pause_seconds` must be a whole number of seconds.")
    if seconds is not None:
        settings["pause_seconds"] = seconds
    endpoint = block.get("fallback_endpoint")
    if endpoint is not None:
        if not isinstance(endpoint, str) or not endpoint.strip():
            raise Refused("spec_review's `fallback_endpoint` must name an endpoint.")
        if endpoint.strip() != OPENCODE:
            raise Refused(f"spec_review's `fallback_endpoint` must be {OPENCODE}.")
        settings["fallback_endpoint"] = endpoint.strip()
    model = block.get("fallback_model")
    if model is not None:
        if not isinstance(model, str) or not model.strip():
            raise Refused("spec_review's `fallback_model` must name a model id.")
        settings["fallback_model"] = model.strip()
    return settings


@dataclass(frozen=True)
class SpecReviewBlock:
    """One `## Phase 2a` block of findings.md, read back for qualification and admission."""

    heading: str
    audit: str | None
    rows: list[dict[str, str]]
    rest: str
    fingerprint: str | None
    commit: str | None
    table_readable: bool
    clean: bool
    bad_row: str | None = None

    @property
    def heading_day(self) -> str | None:
        found = PHASE2A_DAY.match(self.heading)
        return found.group(1) if found else None

    @property
    def audit_matches(self) -> bool:
        """The audit line names spec-review and the same model as the heading (spec terms)."""
        if self.audit is None:
            return False
        found = SPEC_AUDIT_LINE.fullmatch(self.audit)
        if found is None:
            return False
        model = found.group("model")
        if self.heading.startswith("## Phase 2a — Opus 5.5"):
            return model == OPUS[1]
        if self.heading.startswith("## Phase 2a — fallback "):
            named = self.heading[len("## Phase 2a — fallback ") :].rsplit(",", 1)[0].strip()
            named = named.removesuffix(f" ({RECHECK_MARKER})")
            return named == model
        return False

    @property
    def is_fallback(self) -> bool:
        return self.heading.startswith("## Phase 2a — fallback ")

    @property
    def is_recheck(self) -> bool:
        return RECHECK_MARKER in self.heading

    @property
    def readable_answer(self) -> bool:
        return self.table_readable and (bool(self.rows) or self.clean)


def _stored_rows(body_text: str) -> tuple[list[dict[str, str]], str | None]:
    """Read review rows without joining cells; one malformed table line spoils the block."""
    rows: list[dict[str, str]] = []
    width: int | None = None
    for line in body_text.splitlines():
        cells = split_row(line)
        if cells is None:
            quoted = line.lstrip().startswith(">")
            if line.strip().startswith("|") or (not quoted and loose_table_line(line)):
                return [], line.strip()[:80]
            continue
        if _furniture(cells):
            if cells[0].lower() == "id" or [c.lower() for c in cells[1:6]] == [c.lower() for c in ROW_COLUMNS[1:6]]:
                width = len(cells)
            elif width is not None and len(cells) != width:
                return [], line.strip()[:80]
            continue
        if width is not None and len(cells) != width or len(cells) not in (6, 9):
            return [], line.strip()[:80]
        if not review_severity(cells[1]):
            return [], line.strip()[:80]
        rows.append(
            {
                "id": cells[0],
                "severity": cells[1],
                "finding": cells[5],
                "status": cells[7] if len(cells) == 9 else "open",
            }
        )
    return rows, None


def spec_review_blocks(text: str) -> list[SpecReviewBlock]:
    """Every `## Phase 2a` block of findings.md, in file order (spec terms).

    The matching audit line must be the nearest non-blank line above the heading. The block is clean when it says no finding was
    reported beside the quoted exact answer; anything else without rows is prose and does not
    qualify.
    """
    blocks: list[SpecReviewBlock] = []
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.startswith("## Phase 2a"):
            continue
        audit = None
        preceding = next((item for item in reversed(lines[:index]) if item.strip()), "")
        if preceding.startswith("Stage-2 call, "):
            audit = preceding.strip()
        body: list[str] = []
        for following in lines[index + 1 :]:
            if following.startswith(("## ", "Stage-2 call, ")):
                break
            body.append(following)
        body_text = "\n".join(body).strip()
        rows, bad_row = _stored_rows(body_text)
        found = FINGERPRINT_LINE.search(body_text)
        commit = REVIEW_COMMIT_LINE.search(body_text)
        clean = (
            not rows
            and NOT_ROWS_NOTE in body_text
            and any(quoted.strip() == "> No finding." for quoted in body_text.splitlines())
        )
        blocks.append(
            SpecReviewBlock(
                heading=line,
                audit=audit,
                rows=rows,
                rest=body_text,
                fingerprint=found.group(1) if found else None,
                commit=commit.group(1) if commit else None,
                table_readable=bad_row is None,
                clean=clean,
                bad_row=bad_row,
            )
        )
    return blocks


def open_ambiguity_rows(block: SpecReviewBlock) -> list[str]:
    """The IDs of the block's open ambiguity rows (spec terms).

    A row is open when its Status begins `open`; an answer quoted beside it does not close
    it. The mark may sit in the Severity or the Finding cell.
    """
    return [
        row["id"]
        for row in block.rows
        if (row["severity"].startswith("[AMBIGUITY]") or row["finding"].startswith("[AMBIGUITY]"))
        and row["status"].lower().startswith("open")
    ]


def review_rounds(blocks: list[SpecReviewBlock]) -> int:
    """How many spec-review rounds have run, from the qualifying blocks (spec criteria 3 and 17).

    A fallback and its Opus re-check stand for one round: the re-check replaces the fallback's
    review, so it adds no round of its own.
    """
    rounds = 0
    awaiting_recheck = False
    for block in blocks:
        if block.is_recheck and awaiting_recheck:
            awaiting_recheck = block.is_fallback
            continue
        rounds += 1
        awaiting_recheck = block.is_fallback
    return rounds


# The detail-answer exception (bead coding-harness-fyf8): from the second spec-review round, an
# Opus review stays current when the only body changes after it are one-line `[DETAIL] <row id>:
# <answer>` entries for its MINOR and `[AMBIGUITY]` rows, added in the Open decisions section.
DETAIL_MARK = "[DETAIL]"
OPEN_DECISIONS_HEADING = "## Open decisions"
NONE_OPEN_LINE = "None open."
# An eligible answer names one reviewer-assigned row id, then a colon and a nonempty answer;
# the content after the colon is not judged (spec terms).
DETAIL_ANSWER_LINE = re.compile(r"^\[DETAIL\] (?P<row>[^:\s]+): (?P<text>\S.*)$")
DETAIL_ELIGIBLE_SEVERITIES = ("MINOR", "[AMBIGUITY]")


@dataclass(frozen=True)
class OpenDecisionsSection:
    """A spec body's Open decisions section, read back for the detail-answer exception."""

    lines: list[str]
    before: str = ""
    after: str = ""
    readable: bool = False


def open_decisions_section(text: str) -> OpenDecisionsSection:
    """The body's Open decisions section: its lines, the text before and after it (spec terms).

    The section starts at the line `## Open decisions` and ends at the next line beginning
    `## ` or at the end of the body, both read outside fenced code blocks; the heading line
    itself belongs to the section. Zero or several unfenced headings make the section
    unreadable, and a fenced example heading never counts (spec criterion 5).
    """
    lines = text.splitlines(keepends=True)
    headings: list[int] = []
    ends: dict[int, int] = {}
    fence = ""
    current: int | None = None
    for index, line in enumerate(lines):
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence):
                fence = ""
            continue
        if stripped.startswith(("```", "~~~")):
            fence = stripped[0] * (len(stripped) - len(stripped.lstrip(stripped[0])))
            continue
        if line.startswith("## "):
            if current is not None:
                ends[current] = index
                current = None
            if line.rstrip("\r\n") == OPEN_DECISIONS_HEADING:
                headings.append(index)
                current = index
    if len(headings) != 1:
        return OpenDecisionsSection(lines=[])
    start = headings[0]
    end = ends.get(start, len(lines))
    return OpenDecisionsSection(
        lines=lines[start:end],
        before="".join(lines[:start]),
        after="".join(lines[end:]),
        readable=True,
    )


def _line_text(line: str) -> str:
    """A line's text without its terminator, so a trailing-newline-only difference is no line change."""
    return line.rstrip("\r\n")


def detail_answer_row(line: str) -> str | None:
    """The row id an eligible detail-answer line names, or None (spec terms).

    The form is one line, `[DETAIL] <row id>: <answer and reason>`, the answer nonempty and
    unjudged; the row id is whatever the reviewer assigned (round-two review S-9), `R-1`
    included.
    """
    found = DETAIL_ANSWER_LINE.fullmatch(_line_text(line))
    return found.group("row") if found else None


def eligible_detail_row(block: SpecReviewBlock, row_id: str) -> dict[str, str] | None:
    """The review row a detail answer may settle, or None (spec criteria 4 and 9).

    The id must occur exactly once among the block's rows, and that row's Severity cell must
    be exactly `MINOR` or `[AMBIGUITY]`: a MAJOR or BLOCKER row stays under the existing rules
    even when its Finding begins with the `[AMBIGUITY]` mark (round-one review S-9).
    """
    matches = [row for row in block.rows if row["id"] == row_id]
    if len(matches) != 1 or matches[0]["severity"].strip() not in DETAIL_ELIGIBLE_SEVERITIES:
        return None
    return matches[0]


def _git_bytes(root: Path, *args: str) -> bytes:
    """A git command's stdout as the exact bytes (a committed spec body is read one way, never decoded)."""
    try:
        out = run_git(root, *args, text=False).stdout
    except subprocess.TimeoutExpired as error:
        raise Refused(f"git {args[0]} did not finish within {GIT_SECONDS // 60} minutes") from error
    return out if isinstance(out, bytes) else os.fsencode(out)


def spec_body_versions(root: Path, change: str) -> list[tuple[int, bytes]]:
    """The committed spec bodies, oldest first, each with the committer timestamp that introduced it.

    Consecutive commits that leave the body bytes alone (front-matter-only edits) form one version.
    """
    path = f"plans/changes/{change}/spec.md"
    lines = _git_output(root, "log", "--format=%H %ct", "--", path).splitlines()
    versions: list[tuple[int, bytes]] = []
    for line in reversed(lines):
        commit, timestamp = line.split()
        body = spec_body_of(_git_bytes(root, "show", f"{commit}:{path}"))
        if not versions or versions[-1][1] != body:
            versions.append((int(timestamp), body))
    return versions


def spec_last_commit_day(root: Path, change: str) -> dt.date | None:
    """The UTC committer day of the latest committed spec body change."""
    versions = spec_body_versions(root, change)
    if not versions:
        return None
    return dt.datetime.fromtimestamp(versions[-1][0], dt.UTC).date()


def spec_body_history_after_review(root: Path, change: str, block: SpecReviewBlock, disk: bytes) -> list[bytes] | None:
    """The committed spec bodies from the reviewed one through the body on disk, oldest first, or None.

    The first entry is the body the review's fingerprint names, the last the body on disk;
    consecutive commits that leave the body bytes alone are dropped, so one entry more than
    the reviewed body is one body change. None when the block carries no fingerprint or the
    reviewed body stands in no commit in this history - a rebase or a squash merge may have
    dropped it, and a spec never committed stays refused with "commit the spec" (L4-1). The
    detail-answer exception needs this history and leaves the existing rules in force when it
    cannot be established (spec criterion 5).
    """
    path = f"plans/changes/{change}/spec.md"

    def digest(body: bytes) -> str:
        return "sha256:" + hashlib.sha256(body).hexdigest()

    if block.fingerprint is None:
        return None
    try:
        # An unchanged body needs no ancestry, but it must stand in committed history: a spec never
        # committed stays refused with "commit the spec" (L4-1).
        if block.fingerprint == digest(disk):
            return [disk] if spec_body_versions(root, change) else None
        body: bytes | None = None
        commits: list[str] = []
        if block.commit is not None:
            # A commit that is not an object here (rebased away, or never real) falls through to
            # the history search below instead of ending the count (R6-2).
            try:
                ancestor = run_git(root, "merge-base", "--is-ancestor", block.commit, "HEAD", allow={1: ""})
            except Refused:
                ancestor = None
            if ancestor is not None and ancestor.returncode == 0:
                shown = spec_body_of(_git_bytes(root, "show", f"{block.commit}:{path}"))
                if digest(shown) == block.fingerprint:
                    body = shown
                    commits = _git_output(
                        root, "rev-list", "--reverse", f"{block.commit}..HEAD", "--", path
                    ).splitlines()
        if body is None:
            history = _git_output(root, "log", "--reverse", "--format=%H", "--", path).splitlines()
            for index in range(len(history) - 1, -1, -1):
                candidate = spec_body_of(_git_bytes(root, "show", f"{history[index]}:{path}"))
                if digest(candidate) == block.fingerprint:
                    body = candidate
                    commits = history[index + 1 :]
                    break
        if body is None:
            return None
        bodies = [body]
        for commit in commits:
            next_body = spec_body_of(_git_bytes(root, "show", f"{commit}:{path}"))
            if next_body != bodies[-1]:
                bodies.append(next_body)
        if disk != bodies[-1]:
            bodies.append(disk)
        return bodies
    except (Refused, ValueError):
        return None


def body_edits_after_review(root: Path, change: str, block: SpecReviewBlock, disk: bytes) -> int | None:
    """Count body changes after the review, including an uncommitted final draft, or None when unmeasurable.

    A fingerprinted review is counted over the body history
    `spec_body_history_after_review` establishes: the reviewed commit is the base when it is an
    ancestor of HEAD and holds the fingerprinted body, and otherwise the newest committed
    version in history with that fingerprint is. A legacy review (no fingerprint) counts the
    committed body versions after the first whose UTC committer day follows its heading day,
    plus an uncommitted body change.
    """
    if block.fingerprint is not None:
        bodies = spec_body_history_after_review(root, change, block, disk)
        return None if bodies is None else len(bodies) - 1
    try:
        day = block.heading_day
        written = dt.date.fromisoformat(day) if day else None
        if written is None:
            return None
        versions = spec_body_versions(root, change)
        if not versions:
            return None
        after = sum(dt.datetime.fromtimestamp(stamp, dt.UTC).date() > written for stamp, _body in versions[1:])
        return after + (versions[-1][1] != disk)
    except (Refused, ValueError):
        return None


def detail_body_transition(
    prev: str, nxt: str, block: SpecReviewBlock, prior_answer: bool = False
) -> tuple[bool, bool, set[str]]:
    """Classify one body-version transition for the detail-answer exception (spec criteria 1, 3, 10).

    Returns `(detail_only, exception_clean, eligible)`. `detail_only`: the change adds only
    blank lines and lines beginning `[DETAIL]` (criterion 3's tolerance) and removes nothing.
    `exception_clean`: the change adds only blank lines and eligible detail answers on top of
    the reviewed lines kept in order, and removes only `None open.`, and only when the first
    answer arrives (criterion 10). `eligible`: the row ids of the answers this transition adds
    that the newest block allows. Outside the Open decisions sections the bodies must be
    exactly equal; when either section of the pair cannot be read, the whole bodies are
    compared instead.
    """
    prev_section = open_decisions_section(prev)
    next_section = open_decisions_section(nxt)
    bounded = prev_section.readable and next_section.readable
    if bounded and (prev_section.before, prev_section.after) != (next_section.before, next_section.after):
        return False, False, set()
    prev_lines = prev_section.lines if bounded else prev.splitlines(keepends=True)
    next_lines = next_section.lines if bounded else nxt.splitlines(keepends=True)
    prev_contents = [_line_text(line) for line in prev_lines]
    removed_placeholder: list[str] = []
    if NONE_OPEN_LINE not in [_line_text(line) for line in next_lines]:
        removed_placeholder = [line for line in prev_contents if line == NONE_OPEN_LINE]
        prev_contents = [line for line in prev_contents if line != NONE_OPEN_LINE]
    added: list[str] = []
    kept = 0
    for line in next_lines:
        content = _line_text(line)
        if kept < len(prev_contents) and content == prev_contents[kept]:
            kept += 1
        else:
            added.append(content)
    removed = removed_placeholder + prev_contents[kept:]
    eligible = {
        row_id
        for content in added
        if (row_id := detail_answer_row(content)) is not None and eligible_detail_row(block, row_id) is not None
    }
    detail_only = all(not content.strip() or content.startswith(DETAIL_MARK) for content in added) and not removed
    placeholder_gone = bool(removed) and all(content == NONE_OPEN_LINE for content in removed) and not prior_answer
    answers_clean = all(
        not content.strip() or ((answer_row := detail_answer_row(content)) is not None and answer_row in eligible)
        for content in added
    )
    exception_clean = (answers_clean and not removed) or (placeholder_gone and answers_clean and bool(eligible))
    return detail_only, exception_clean, eligible


@dataclass(frozen=True)
class DetailOutcome:
    """What the detail-answer exception makes of the body versions after the newest review."""

    applies: bool = False
    released: frozenset[str] = frozenset()
    restricted: bool = False


def detail_outcome(newest: SpecReviewBlock, rounds: int, bodies: list[bytes] | None) -> DetailOutcome:
    """The detail-answer exception's read of the body history after the newest qualifying review.

    The exception runs only for an Opus review - an Opus re-check included, a fallback block
    never (criterion 9) - from the second round (criterion 6), on a fingerprinted review whose
    reviewed body and both Open decisions sections can be established (criterion 5); anything
    else leaves the existing admission rules in force. It admits (criterion 1) when at least
    one eligible answer was added and every version transition since the review is
    exception-clean, and then releases the open ambiguity rows with a matching answer
    (criterion 2). A `[DETAIL]` line added to a readable current section arms criterion 3 even
    when no answer is eligible; the outcome then reports `restricted` when any version also
    changed in another way.
    """
    if rounds < 2 or newest.is_fallback or newest.fingerprint is None:
        return DetailOutcome()
    if bodies is None or len(bodies) < 2:
        return DetailOutcome()
    try:
        texts = [body.decode("utf-8") for body in bodies]
    except UnicodeDecodeError:
        return DetailOutcome()
    reviewed_section = open_decisions_section(texts[0])
    current_section = open_decisions_section(texts[-1])
    detail_added = False
    if current_section.readable:
        prior = [_line_text(line) for line in reviewed_section.lines]
        if not reviewed_section.readable:
            prior = [_line_text(line) for line in texts[0].splitlines(keepends=True)]
        prior_counts = Counter(prior)
        current_counts = Counter(_line_text(line) for line in current_section.lines)
        detail_added = any(
            line.startswith(DETAIL_MARK) and count > prior_counts[line] for line, count in current_counts.items()
        )
    exception_clean = newest.fingerprint is not None and reviewed_section.readable and current_section.readable
    detail_only = True
    eligible: set[str] = set()
    # Adjacent pairs: the second sequence is intentionally one shorter, so the pairing is
    # strict=False (an explicit argument, as the lint requires) and never raises here.
    for prev, nxt in zip(texts, texts[1:], strict=False):
        transition_only, transition_clean, added_ids = detail_body_transition(prev, nxt, newest, bool(eligible))
        detail_only = detail_only and (transition_only or transition_clean)
        exception_clean = exception_clean and transition_clean
        eligible |= added_ids
    released = frozenset(eligible & set(open_ambiguity_rows(newest))) if exception_clean else frozenset()
    return DetailOutcome(
        applies=exception_clean and bool(eligible),
        released=released,
        restricted=detail_added and not detail_only,
    )


def legacy_currency_problem(root: Path, change: str, day: dt.date) -> str | None:
    """Why a legacy (undigested) spec-review block is no longer current, or None (spec criterion 12).

    Its heading day must not predate the last committed spec-change day (the committer date
    in UTC), and the spec body on disk must still be the committed body: an uncommitted body
    edit makes the review stale, a front-matter-only edit does not.
    """
    committed = spec_last_commit_day(root, change)
    if committed is None:
        return "the spec has no committed change the review could be measured against"
    if day < committed:
        return f"it predates the spec's last committed change of {committed.isoformat()}"
    try:
        disk = spec_body_bytes(root / "plans" / "changes" / change / "spec.md")
    except (OSError, UnicodeDecodeError) as error:
        return f"the spec body cannot be read ({error})"
    head = spec_body_of(_git_bytes(root, "show", f"HEAD:plans/changes/{change}/spec.md"))
    if disk != head:
        return "the spec body changed on disk without a commit after it"
    return None


def qualifying_reviews(text: str) -> tuple[list[SpecReviewBlock], str]:
    """The change's qualifying spec-review blocks, in findings order, and the blocks left out.

    Qualifying (spec terms): an Opus 5.5 or declared-fallback block with readable rows or the
    exact `No finding.` answer, its matching runner call line directly above the heading, and
    - written on or after the fixed rule day - the `Spec fingerprint:` line. An undigested
    block qualifies only from before that day. Currency is no part of qualifying: every
    qualifying block counts as a round, and `review_staleness` decides only whether the newest
    one admits implement.
    """
    kept: list[SpecReviewBlock] = []
    left_out: list[str] = []
    for block in spec_review_blocks(text):
        day = block.heading_day
        named = day or "an undated block"
        if not block.audit_matches:
            left_out.append(f"{named} has no matching runner call line directly above its heading")
            continue
        if not block.readable_answer:
            left_out.append(
                f"{named} is no readable review (rows or the exact `No finding.` answer)"
                + (f"; unreadable row: {block.bad_row}" if block.bad_row else "")
            )
            continue
        if block.fingerprint is None:
            if day is None:
                left_out.append(f"{named} carries no fingerprint and no day")
                continue
            try:
                written = dt.date.fromisoformat(day)
            except ValueError:
                left_out.append(f"{named} has an unreadable day")
                continue
            if written >= LEGACY_SPEC_REVIEW_DAY:
                left_out.append(f"the block of {day} was written on or after the fingerprint rule and carries none")
                continue
        kept.append(block)
    return kept, "; ".join(left_out)


def review_staleness(root: Path, change: str, block: SpecReviewBlock, current: str) -> str | None:
    """Why a qualifying block no longer stands for the spec as it is, or None (spec criteria 11 and 12).

    A fingerprinted block is stale when its digest is not the body on disk; an undigested legacy
    block is measured against the last committed spec change and the disk body.
    """
    if block.fingerprint is not None:
        if block.fingerprint == current:
            return None
        return (
            f"it names {block.fingerprint} and the spec body on disk hashes to {current}; "
            "the spec body changed after the review"
        )
    day = block.heading_day
    try:
        written = dt.date.fromisoformat(day) if day else None
    except ValueError:
        written = None
    if written is None:
        return "it carries no fingerprint and no readable day"
    return legacy_currency_problem(root, change, written)


@dataclass(frozen=True)
class ReviewAdmission:
    """The outcome of the spec-review admission one change faces before a model starts."""

    klass: str | None = None
    class_problem: str | None = None
    review_problem: str | None = None
    left_out: str = ""
    rounds: int = 0
    recheck: bool = False


def review_admission(root: Path, change: str) -> ReviewAdmission:
    """Why the change may not start a model yet, or the admission that lets it (spec criteria 4-9, 18-19).

    One check for every implement route and for the morning inventory: the class must be
    stated and agreeing, a spike stands outside the review rule, and a bounded, feature or
    architectural change needs a qualifying, current spec review with no open ambiguity -
    after three rounds a changed spec body is admitted on the review it has, an open
    ambiguity never is. From the second round, eligible `[DETAIL]` answers in the Open
    decisions section keep an Opus review current and settle their open ambiguity rows (the
    detail-answer exception). A previously implemented change faces the same check again. A
    change whose class is refused is measured for its review as well, so the inventory lists
    it in every group whose check it fails; implement names the class first.
    """
    try:
        klass = declared_class(root, change, None)
    except Refused as error:
        part = _review_part(root, change, None)
        return ReviewAdmission(
            class_problem=str(error),
            review_problem=part.review_problem,
            left_out=part.left_out,
            rounds=part.rounds,
            recheck=part.recheck,
        )
    if klass == "spike":
        return ReviewAdmission(klass=klass)
    return _review_part(root, change, klass)


def _review_part(root: Path, change: str, klass: str | None) -> ReviewAdmission:
    """The review half of the admission, for a change that is no spike.

    From the second round, eligible `[DETAIL]` answers added in the spec's Open decisions
    section keep an Opus review current and settle their open ambiguity rows - the
    detail-answer exception (bead coding-harness-fyf8). A `[DETAIL]` line that accompanies
    any other body edit refuses the review, the final draft after round three included.
    """
    folder = root / "plans" / "changes" / change
    findings = folder / "findings.md"
    try:
        text = findings.read_text(encoding="utf-8") if findings.exists() else ""
    except (OSError, UnicodeDecodeError) as error:
        return ReviewAdmission(
            klass=klass, review_problem=f"plans/changes/{change}/findings.md cannot be read ({error})."
        )
    try:
        disk = spec_body_bytes(folder / "spec.md")
    except (OSError, UnicodeDecodeError) as error:
        return ReviewAdmission(klass=klass, review_problem=f"plans/changes/{change}/spec.md cannot be read ({error}).")
    current = "sha256:" + hashlib.sha256(disk).hexdigest()
    kept, left_out = qualifying_reviews(text)
    if not kept:
        detail = f" The blocks read were left out: {left_out}." if left_out else ""
        return ReviewAdmission(
            klass=klass,
            left_out=left_out,
            review_problem=(
                f"no qualifying spec review exists for {change}: run `python3 scripts/stage2.py spec-review "
                f"{change}` first - a review qualifies as an Opus 5.5 or declared-fallback block with readable "
                f"rows or the exact `No finding.` answer and its matching runner call line directly above it.{detail}"
            ),
        )
    newest = kept[-1]
    rounds = review_rounds(kept)
    stale = review_staleness(root, change, newest, current)
    bodies = spec_body_history_after_review(root, change, newest, disk) if newest.fingerprint is not None else None
    edits = (
        (None if bodies is None else len(bodies) - 1)
        if newest.fingerprint is not None
        else body_edits_after_review(root, change, newest, disk)
    )
    if newest.fingerprint is not None and edits is None:
        return ReviewAdmission(
            klass=klass,
            left_out=left_out,
            rounds=rounds,
            review_problem="the spec review is stale: its reviewed fingerprint or commit is in no commit in this history; "
            "commit the spec, then rerun spec-review.",
        )
    recheck = stale is None and newest.is_fallback
    can_run = review_round_open(root, change, rounds, recheck)
    round_remedy = (
        f"Run `python3 scripts/stage2.py spec-review {change}` for the free Opus re-check of the same round; "
        "no further-round authorization is needed."
        if recheck
        else next_round_remedy(root, change, rounds)
    )
    answers = detail_outcome(newest, rounds, bodies)
    ambiguity = next(
        (
            row
            for row in open_ambiguity_rows(newest)
            if row not in answers.released and (can_run or not ambiguity_settled(root, change, row))
        ),
        None,
    )
    if ambiguity is not None:
        if can_run:
            remedy = (
                next_round_remedy(root, change, rounds)
                if rounds >= 3 and not recheck
                else (round_remedy if recheck else "settle the row and review the spec again before a model starts.")
            )
        else:
            remedy = (
                f"round {rounds + 1} is not released, so the maintainer settles the row in decisions.md with a "
                f"question headed `Q-<n> · Ambiguity {ambiguity}`, a non-empty `asked` and `answer`, "
                "`status: answered` and `answered_by: maintainer`, or authorizes that round with a question "
                f"headed {round_record_headings(rounds)} and an answer beginning `authorized`, or the change "
                "is re-sliced."
            )
        return ReviewAdmission(
            klass=klass,
            left_out=left_out,
            rounds=rounds,
            recheck=recheck,
            review_problem=(
                f"the newest qualifying spec review of {change} still has the open ambiguity row {ambiguity}; {remedy}"
            ),
        )
    if rounds >= 3:
        blocker = next(
            (
                row["id"]
                for row in newest.rows
                if row["severity"].strip().upper() == "BLOCKER" and row["status"].lower().startswith("open")
            ),
            None,
        )
        if blocker:
            return ReviewAdmission(
                klass=klass,
                left_out=left_out,
                rounds=rounds,
                recheck=recheck,
                review_problem=(
                    f"the newest qualifying spec review of {change} has open BLOCKER row {blocker} "
                    f"after {rounds} spec-review rounds. {round_remedy}"
                ),
            )
    if answers.restricted and not answers.applies:
        return ReviewAdmission(
            klass=klass,
            left_out=left_out,
            rounds=rounds,
            recheck=recheck,
            review_problem=(
                f"the newest qualifying spec review of {change} is stale: a `[DETAIL]` answer was added after "
                "the review and the spec body changed in another way too; detail answers admit no other edit, "
                "not even the final draft after the third round. "
                + (
                    f"Run `python3 scripts/stage2.py spec-review {change}` again first ({rounds} spec-review "
                    "rounds have run)."
                    if rounds < 3
                    else round_remedy
                )
            ),
        )
    if stale is not None and not answers.applies:
        edits = edits if rounds >= 3 else None
        if edits is None or edits > 1:
            if edits is None and rounds >= 3:
                remedy = (
                    f"the reviewed fingerprint is in no commit for plans/changes/{change}/spec.md; "
                    if newest.fingerprint is not None
                    else "the committed spec body versions after the review cannot be counted; "
                ) + "commit the spec, then rerun spec-review."
            elif rounds < 3:
                remedy = (
                    f"Run `python3 scripts/stage2.py spec-review {change}` again first ({rounds} spec-review "
                    "rounds have run)."
                )
            else:
                remedy = f"The final draft after the third round admits one spec body edit only. {round_remedy}"
            try:
                section_readable = open_decisions_section(disk.decode("utf-8")).readable
                section_notice = (
                    " The Open decisions section is unreadable; check its heading and duplicates."
                    if not section_readable
                    else ""
                )
            except UnicodeDecodeError:
                section_notice = " The spec body is unreadable: it is not UTF-8."
            return ReviewAdmission(
                klass=klass,
                left_out=left_out,
                rounds=rounds,
                recheck=recheck,
                review_problem=f"the newest qualifying spec review of {change} is stale: {stale}.{section_notice} {remedy}",
            )
    return ReviewAdmission(klass=klass, left_out=left_out, rounds=rounds, recheck=recheck)


def readable_review(answer: str) -> list[list[str]]:
    """The rows of a readable spec-review answer; `CallFailed` on anything else (spec terms).

    Readable: six-cell rows, or the exact answer `No finding.` Prose, a refusal, a failed
    call, or one table line the reader cannot take as a row is not. The same reader (the
    `review_severity` test and strict cell count) judges the
    answer here and the stored block later, so an answer that is written is an answer that reads
    back: a row whose Severity is anything else, or a table line that is no row, fails the call.
    """
    for line in answer.splitlines():
        cells = split_row(line)
        if (line.strip().startswith("|") and (cells is None or len(cells) != 6)) or (
            cells is None and row_like_loose_line(line)
        ):
            raise CallFailed(f"the answer holds a table line that is no six-cell finding row: {line.strip()[:80]}")
    rows, rest = parse_rows(answer, ambiguity=True)
    loose = [line for line in rest.splitlines() if split_row(line) is not None]
    if loose:
        raise CallFailed(f"the answer holds a table line that is no six-cell finding row: {loose[0].strip()[:80]}")
    odd = [row[0] for row in rows if not review_severity(row[1])]
    if odd:
        raise CallFailed(
            f"the answer's row {odd[0]} has a Severity that is none of BLOCKER, MAJOR, MINOR or an `[AMBIGUITY]` mark"
        )
    if rows:
        return rows
    if answer.strip() == NO_FINDING_ANSWER and not any(split_row(line) is not None for line in rest.splitlines()):
        return []
    raise CallFailed("the answer is neither six-cell findings nor exactly `No finding.`")


def pause(seconds: int) -> None:
    """The configured wait between a failed spec-review call and its single retry.

    The wait happens inside `threading`'s own frames, the way the runner's step
    timeouts wait inside `subprocess`'s: the runner acquires no clock reading
    here, and the clock boundary (`clock_now`) stays the only reader.
    """
    threading.Event().wait(seconds)


FOURTH_ROUND_TITLE = re.compile(r"fourth spec-review round\b", re.I)
FURTHER_ROUND_TITLE = re.compile(r"further spec-review round ([1-9][0-9]*)", re.I)
ROUND_GRANT = re.compile(r"[\"'`\s]*authori[sz]ed\b", re.I)


def round_authorized(root: Path, change: str, number: int) -> bool:
    """Whether the maintainer's answer in decisions.md releases review round `number`, four or later.

    Only a question of this change counts, answered by the maintainer (the interview reader's own
    selection, `maintainer_answers`) with an answer that begins `authorized`. Its title is the whole
    `Further spec-review round <number>`; for round four `Fourth spec-review round` counts too. Each
    record releases the one round it names. A note that merely quotes the rule, or an answer that
    declines, releases nothing; no wording elsewhere in the file counts.
    """
    try:
        text = (root / "plans" / "changes" / change / "decisions.md").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    for record in check_interview_minimums.maintainer_answers(text):
        numbered = FURTHER_ROUND_TITLE.fullmatch(record["title"])
        named = (numbered is not None and numbered.group(1) == str(number)) or (
            number == 4 and FOURTH_ROUND_TITLE.match(record["title"]) is not None
        )
        if named and ROUND_GRANT.match(record["answer"]):
            return True
    return False


def review_round_open(root: Path, change: str, rounds: int, recheck: bool) -> bool:
    """Whether the `spec-review` verb may run another round: the one rule the verb and the admission share."""
    return recheck or rounds < 3 or round_authorized(root, change, rounds + 1)


def round_record_headings(rounds: int) -> str:
    """The headings that release the round after `rounds`; round four has two."""
    numbered = f"`Q-<n> · Further spec-review round {rounds + 1}`"
    return f"`Q-<n> · Fourth spec-review round` or {numbered}" if rounds == 3 else numbered


def next_round_remedy(root: Path, change: str, rounds: int) -> str:
    """The remedy of an admission refusal once three or more rounds have run."""
    if round_authorized(root, change, rounds + 1):
        return (
            f"Run `python3 scripts/stage2.py spec-review {change}` again first: round {rounds + 1} is released "
            f"and {rounds} spec-review rounds have run."
        )
    return (
        f"The maintainer authorizes round {rounds + 1} in decisions.md with a question headed "
        f"{round_record_headings(rounds)} and an answer beginning `authorized`, or the change is re-sliced."
    )


def ambiguity_settled(root: Path, change: str, row_id: str) -> bool:
    """Whether the maintainer settled an open ambiguity row in decisions.md (spec criterion 7, Q-10).

    Only a question of this change counts, headed `Q-<n> · Ambiguity <row id>` and answered by the
    maintainer. The admission reads it only when no further review round can run, so a review the
    verb would refuse is never demanded.
    """
    try:
        text = (root / "plans" / "changes" / change / "decisions.md").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    heading = re.compile(rf"Ambiguity {re.escape(row_id)}")
    return any(
        heading.fullmatch(record["title"]) and record.get("answer", "").strip()
        for record in check_interview_minimums.maintainer_answers(text)
    )


def write_review_block(
    ctx: Context,
    endpoint: tuple[str, str, str | None],
    result: object,
    heading: str,
    fingerprint: str | None,
    commit: str,
    rows: list[list[str]],
    answer: str,
    reviewer: str,
) -> None:
    """The runner's own spec-review evidence: audit line and block in one append.

    One append puts the audit line directly above the heading, where the block's qualification
    reads it; a failed call writes nothing, so no audit line stands without its block.
    """
    if not ctx.findings.exists():
        ctx.findings.write_text(findings_header(ctx, producer_for(endpoint)), encoding="utf-8")
    parts = [f"{call_line('spec-review', endpoint, result)}\n{heading}"]
    if fingerprint is not None:
        parts.append(f"Spec fingerprint: {fingerprint}")
    parts.append(f"Spec review commit: {commit}")
    parts.append(answer_block(rows, answer, reviewer))
    append(ctx.findings, "\n\n".join(parts))


def require_committed_review_spec(root: Path, change: str) -> None:
    """Refuse a review whenever its spec differs from the committed version."""
    spec_path = f"plans/changes/{change}/spec.md"
    tracked_at_head = _git_bytes(root, "ls-tree", "--name-only", "HEAD", "--", spec_path)
    staged = _git_bytes(root, "diff", "--cached", "--name-only", "HEAD", "--", spec_path)
    try:
        disk = (root / spec_path).read_bytes()
    except OSError as error:
        raise Refused(f"{spec_path} cannot be read ({error}).") from error
    if not tracked_at_head or staged or disk != _git_bytes(root, "show", f"HEAD:{spec_path}"):
        raise Refused(f"{spec_path} differs from HEAD; commit the spec, then rerun spec-review.")


def run_fallback_review(
    ctx: Context, config: dict, opus_failure: CallFailed
) -> tuple[bytes, str, list[list[str]], str, tuple[str, str, str | None], object]:
    """The declared fallback review through Pi, after the Opus route failed twice (spec criteria 13-15).

    The leak check runs first and a BLOCK still refuses - no fallback call starts. The
    fallback reads the spec body fresh at its own call start, and the body on disk must still
    be those bytes when the call ends. A failed or unreadable fallback fails the whole call.
    """
    if config["fallback_model"] is None:
        raise CallFailed(
            f"the Opus review produced no readable review ({opus_failure}); no fallback model is declared "
            "in model-endpoints.yaml's `spec_review` block, so no fallback call starts."
        )
    endpoint = (str(config["fallback_endpoint"]), str(config["fallback_model"]), None)
    if endpoint[0] != OPENCODE:
        raise CallFailed(
            f"the spec review's fallback endpoint must be {OPENCODE}, where the runner's Pi reviews; "
            f"{endpoint[0]} is not."
        )
    problem = declaration_problem(ctx.root, endpoint[0], endpoint[1], "spec_review_fallback")
    if problem is not None:
        raise CallFailed(f"the fallback review is not admitted on its declared terms: {problem}")
    ctx.purpose = "spec_review_fallback"
    require_committed_review_spec(ctx.root, ctx.change)
    commit = _git_output(ctx.root, "rev-parse", "HEAD").strip()
    body = spec_body_bytes(ctx.folder / "spec.md")
    if body != spec_body_of(_git_bytes(ctx.root, "show", f"{commit}:plans/changes/{ctx.change}/spec.md")):
        raise CallFailed("the spec changed while the review snapshot was read.")
    prompt = spec_review_prompt(ctx.root, ctx.change, body)
    result = checked_prompt(ctx, endpoint, prompt)
    require_pi()
    discovery = discover_free(ctx.root, allow_empty=True)
    ctx.models_store = discovery.get("models_store")
    require_committed_review_spec(ctx.root, ctx.change)
    try:
        answer = run_reviewer(
            ctx,
            endpoint[1],
            prompt,
            reviewer_key(),
            free=False,
            timeout_seconds=int(config["timeout_seconds"]),
        )
    except CallFailed as error:
        raise CallFailed(
            f"the Opus review produced no readable review ({opus_failure}) and the fallback review "
            f"failed too ({error})."
        ) from error
    rows = readable_review(answer)
    if spec_body_bytes(ctx.folder / "spec.md") != body:
        raise CallFailed(
            "the spec body changed during the fallback review; no block is written for bytes the reviewer did not read."
        )
    return body, commit, rows, answer, endpoint, result


# ---------------------------------------------------------------------------
# The Flash spec round before the first Opus review (bead coding-harness-1ajx)
# ---------------------------------------------------------------------------

# Never a `## Phase 2a` heading: the round counter, the review admission and the detail-answer
# exception read only those, so the Flash round consumes none of the three Opus rounds.
FLASH_HEADING = "## Flash spec round"
# The runner's own state of one round, one JSON line directly in its block; reviewer words are
# quoted with `>` and so can never forge it.
FLASH_RECORD_KEY = "Flash round record: "
FLASH_FREE_LABEL = "role-free"
FLASH_SKIPS_BEFORE_OPUS = 2
FLASH_DETAIL_LINES = (
    re.compile(r"^\[DETAIL\] (?P<row>F\d+-\d+): \S"),
    re.compile(r"^- \*\*\[DETAIL\] (?P<row>F\d+-\d+):\*\* \S"),
)


@dataclass(frozen=True)
class FlashRole:
    """One declared pass of the Flash spec round; the role-free pass has no text."""

    label: str
    text: str | None


def first_round_declaration(root: Path) -> tuple[str, list[FlashRole]]:
    """The model and the passes `spec_review.first_round` of `model-endpoints.yaml` declares.

    Read only on a call that would start a Flash round, and refused before any model call when it
    is missing, malformed, names no role, holds a named role without text, holds anything but
    exactly one `free: true` entry, or names a model OpenCode Go does not admit on its terms.
    """
    where = "model-endpoints.yaml's `spec_review.first_round` declaration"
    try:
        data = yaml.safe_load((root / "model-endpoints.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, UnicodeDecodeError, yaml.YAMLError) as error:
        raise Refused(f"{where} cannot be read ({error}).") from error
    block = data.get("spec_review") if isinstance(data, dict) else None
    first = block.get("first_round") if isinstance(block, dict) else None
    if first is None:
        raise Refused(f"{where} is missing; the Flash spec round cannot start.")
    if not isinstance(first, dict) or set(first) - {"endpoint", "model", "roles"}:
        raise Refused(f"{where} is malformed: it takes `model`, `roles` and optionally `endpoint`.")
    if first.get("endpoint", OPENCODE) != OPENCODE:
        raise Refused(f"{where} is refused: its `endpoint` must be {OPENCODE}.")
    model = first.get("model")
    if not isinstance(model, str) or not model.strip():
        raise Refused(f"{where} is malformed: `model` must name a model id.")
    entries = first.get("roles")
    if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
        raise Refused(f"{where} is malformed: `roles` must be a list of entries.")
    roles: list[FlashRole] = []
    for position, entry in enumerate(entries, 1):
        free = entry.get("free", False)
        if not isinstance(free, bool):
            raise Refused(f"{where} is malformed: entry {position} has a `free` that is neither true nor false.")
        if free:
            if set(entry) != {"free"}:
                raise Refused(f"{where} is malformed: the `free: true` entry {position} takes no name and no text.")
            roles.append(FlashRole(FLASH_FREE_LABEL, None))
            continue
        name, text = entry.get("name"), entry.get("text")
        if not isinstance(name, str) or not name.strip() or any(mark in name for mark in "|\r\n"):
            raise Refused(f"{where} is malformed: entry {position} has no usable role name.")
        name = name.strip()
        if name == FLASH_FREE_LABEL or any(role.label == name for role in roles):
            raise Refused(f"{where} is malformed: the role name {name} is reserved or used twice.")
        if set(entry) - {"name", "text", "free"}:
            raise Refused(f"{where} is malformed: the role {name} has an unknown field.")
        if not isinstance(text, str) or not text.strip():
            raise Refused(f"{where} is malformed: the role {name} has no role text.")
        roles.append(FlashRole(name, text.strip()))
    if not any(role.text is not None for role in roles):
        raise Refused(f"{where} is refused: it has no named roles.")
    if sum(role.text is None for role in roles) != 1:
        raise Refused(f"{where} is refused: exactly one entry marked `free: true` is required.")
    model = model.strip()
    problem = declaration_problem(root, OPENCODE, model)
    if problem:
        raise Refused(f"{where} names a model that is not admitted: {problem}")
    return model, roles


def flash_prompt(root: Path, change: str, spec_text: str, role: FlashRole) -> str:
    """The 2a prompt, then the pass's role text if it has one, then the whole spec file."""
    parts = [
        "## Flash pass contract\n\nThis is a Flash pass through OpenCode Go, not the Opus review. "
        "For Flash rows, record reasoned [DETAIL] answers in decisions.md, never in the spec body."
    ]
    if role.text is not None:
        parts.append(f"## Your reviewer role\n\n{role.text}")
    folder = f"plans/changes/{change}"
    parts.append(
        f"## Sources to read with your read-only tools\n\n`{folder}/decisions.md`, `{folder}/research.md`, "
        "every ADR file the spec's `adr_files` names and every spec its `neighbours` names."
    )
    parts.append("## The spec under review (the whole file)\n\n" + spec_text)
    return phase_prompt(root, "02a-spec-review.md", change, "\n\n".join(parts), answer_format=SPEC_REVIEW_ANSWER_FORMAT)


def flash_blocks(text: str) -> list[tuple[dict, list[str]]]:
    """Every Flash block of findings.md as (record, body lines), in file order.

    A block whose record line is missing or does not have the written shape refuses: the round's
    state is never guessed.
    """
    lines = text.splitlines()
    blocks: list[tuple[dict, list[str]]] = []
    for index, line in enumerate(lines):
        if not line.startswith(FLASH_HEADING):
            continue
        body: list[str] = []
        for following in lines[index + 1 :]:
            if following.startswith(("## ", "Stage-2 call, ")):
                break
            body.append(following)
        stored = next((item for item in body if item.startswith(FLASH_RECORD_KEY)), "")
        try:
            record = json.loads(stored[len(FLASH_RECORD_KEY) :])
        except ValueError:
            record = None
        if not (
            isinstance(record, dict)
            and record.get("outcome") in ("completed", "skipped")
            and isinstance(record.get("fingerprint"), str)
            and isinstance(record.get("rows"), list)
            and all(isinstance(row, str) for row in record["rows"])
        ):
            raise Refused("findings.md holds a Flash spec round block without a readable record line; repair it.")
        blocks.append((record, body))
    return blocks


def flash_detail_rows(ctx: Context) -> set[str]:
    """The Flash row ids decisions.md answers with a one-line `[DETAIL]` entry."""
    try:
        text = (ctx.folder / "decisions.md").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return set()
    return {
        found.group("row")
        for line in text.splitlines()
        for pattern in FLASH_DETAIL_LINES
        if (found := pattern.match(line))
    }


def require_flash_settled(ctx: Context, record: dict, body: list[str], fingerprint: str) -> None:
    """Refuse Opus while a Flash row is untriaged, or a taken one stands on the unchanged spec body."""
    cells_by_id: dict[str, list[list[str]]] = {}
    for line in body:
        cells = split_row(line)
        if cells is not None and len(cells) == len(ROW_COLUMNS):
            cells_by_id.setdefault(cells[0], []).append(cells)
    details = flash_detail_rows(ctx)
    untriaged: list[str] = []
    taken: list[str] = []
    for row_id in record["rows"]:
        found = cells_by_id.get(row_id, [])
        if len(found) != 1:
            untriaged.append(row_id)
            continue
        severity, status = found[0][1], found[0][7]
        parsed = findings_reader.parse_status(status)
        kind = findings_reader.STATUS_CELL.fullmatch(status.strip())
        if parsed.known and kind and kind.group("kind").lower() == "taken":
            taken.append(row_id)
        elif (
            parsed.known and kind and kind.group("kind").lower() == "rejected" and kind.group("detail").strip(" —–-\t")
        ):
            continue
        elif not (status.lower() == "open" and severity in DETAIL_ELIGIBLE_SEVERITIES and row_id in details):
            untriaged.append(row_id)
    problems = []
    if untriaged:
        problems.append(f"untriaged rows: {', '.join(untriaged)}")
    if taken and record["fingerprint"] == fingerprint:
        problems.append(f"taken rows not repaired (the spec body is unchanged since the round): {', '.join(taken)}")
    if problems:
        raise Refused(
            f"the Flash spec round of {ctx.change} is not settled, so Opus does not start; {'; '.join(problems)}."
        )


def flash_reason(ctx: Context, error: object) -> str:
    """A failure as one short findings line, without this machine's local roots."""
    return " ".join(neutralize_findings_paths(str(error), ctx.root).split())[:300]


def run_flash_pass(
    ctx: Context,
    endpoint: tuple[str, str, str | None],
    prompt: str,
    admitted: object,
    key: str,
    limit: int,
    checking: threading.Lock,
) -> dict:
    """One pass: one retry after a failed call, one format reminder after an unreadable answer.

    A repeat prompt is checked when it is sent; a refusal there fails this pass alone.
    """
    outcome: dict = {"calls": [admitted], "rows": None, "rest": "", "reason": None}
    current = prompt
    retried = reminded = False
    while True:
        problem = declaration_problem(ctx.root, endpoint[0], endpoint[1])
        if problem:
            if retried or reminded:
                outcome["reason"] = f"the repeat call was refused: {flash_reason(ctx, problem)}"
                return outcome
            raise AdmissionRefused(problem)
        unreadable = failed = None
        try:
            answer = run_reviewer(ctx, endpoint[1], current, key, free=False, timeout_seconds=limit)
            try:
                outcome["rows"] = readable_review(answer)
                outcome["rest"] = parse_rows(answer, ambiguity=True)[1] if outcome["rows"] else ""
                return outcome
            except CallFailed as error:
                unreadable = error
        except MalformedAnswer as error:
            unreadable = error
        except Refused:
            raise
        except Exception as error:  # noqa: BLE001 - a pass's failure is recorded beside the others' answers
            failed = error
        problem = flash_reason(ctx, unreadable or failed)
        if unreadable is not None and not reminded:
            reminded = True
            current = "\n\n".join([prompt, FORMAT_REMINDER, SPEC_REVIEW_ANSWER_FORMAT])
        elif failed is not None and not retried:
            retried = True
        else:
            outcome["reason"] = problem
            return outcome
        try:
            with checking:
                outcome["calls"].append(checked_prompt(ctx, endpoint, current))
        except Exception as error:  # noqa: BLE001 - this pass alone fails, the others keep their rows
            outcome["reason"] = f"{problem}; the repeat call was refused: {flash_reason(ctx, error)}"
            return outcome


def run_flash_round(ctx: Context, config: dict, body: bytes, earlier_skips: int) -> bool:
    """Run the declared passes in parallel and record them; True when Opus starts in this call.

    The declaration and every pass prompt are checked before any pass starts, so a leak-check
    BLOCK leaves no call, no record and no skip behind.
    """
    model, roles = first_round_declaration(ctx.root)
    endpoint = (OPENCODE, model, None)
    require_committed_review_spec(ctx.root, ctx.change)
    try:
        spec_text = (ctx.folder / "spec.md").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(f"plans/changes/{ctx.change}/spec.md cannot be read ({error}).") from error
    prompts = [flash_prompt(ctx.root, ctx.change, spec_text, role) for role in roles]
    admitted = [checked_prompt(ctx, endpoint, prompt) for prompt in prompts]
    require_pi()
    key = reviewer_key()
    unavailable = ""
    for _attempt in range(2):
        try:
            ctx.models_store = discover_free(ctx.root, allow_empty=True).get("models_store")
            unavailable = ""
            break
        except (Refused, CallFailed) as error:
            unavailable = f"the live catalog could not be read: {flash_reason(ctx, error)}"
    if not unavailable:
        store = ctx.models_store
        provider = store.get(OPENCODE) if isinstance(store, dict) else None
        models = provider.get("models") if isinstance(provider, dict) else None
        if isinstance(models, list) and not any(isinstance(row, dict) and row.get("id") == model for row in models):
            unavailable = f"the configured model {model} is missing from the refreshed catalog"
    require_committed_review_spec(ctx.root, ctx.change)
    outcomes: list[dict]
    if unavailable:
        outcomes = [{"calls": [receipt], "rows": None, "rest": "", "reason": unavailable} for receipt in admitted]
    else:
        results = [
            {"calls": [receipt], "rows": None, "rest": "", "reason": "the pass did not return"} for receipt in admitted
        ]
        checking = threading.Lock()
        limit = int(config["timeout_seconds"])
        refusals: list[Refused] = []

        def one(index: int) -> None:
            try:
                results[index] = run_flash_pass(ctx, endpoint, prompts[index], admitted[index], key, limit, checking)
            except Refused as error:
                refusals.append(error)

        threads = [
            threading.Thread(
                target=contextvars.copy_context().run, args=(one, index), name=f"stage2-flash-{index}", daemon=True
            )
            for index in range(len(roles))
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        if refusals:
            raise refusals[0]
        outcomes = list(results)
    if spec_body_bytes(ctx.folder / "spec.md") != body:
        raise CallFailed("the spec body changed during the Flash spec round; no record is written.")
    return write_flash_block(ctx, endpoint, body, roles, outcomes, earlier_skips)


def write_flash_block(
    ctx: Context,
    endpoint: tuple[str, str, str | None],
    body: bytes,
    roles: list[FlashRole],
    outcomes: list[dict],
    earlier_skips: int,
) -> bool:
    """Append the round's call lines and block in one write, and print the next step."""
    table: list[list[str]] = []
    passes: list[dict] = []
    summary: list[str] = []
    kept: list[str] = []
    for number, (role, outcome) in enumerate(zip(roles, outcomes, strict=True), 1):
        found = outcome["rows"]
        answered = found is not None
        passes.append({"pass": number, "role": role.label, "answered": answered, "reason": outcome["reason"]})
        if not answered:
            summary.append(f"- pass {number} ({role.label}): failed — {outcome['reason']}")
            continue
        summary.append(f"- pass {number} ({role.label}): {len(found)} rows")
        table += [
            [
                f"F{number}-{n}",
                row[1],
                "SPEC",
                row[3],
                row[4],
                f"{row[5]} (pass: {role.label})",
                endpoint[1],
                "open",
                "—",
            ]
            for n, row in enumerate(found, 1)
        ]
        if outcome["rest"].strip():
            kept.append(f"From pass {number} ({role.label}):\n\n{quote_reviewer(outcome['rest'].strip())}")
    skipped = not any(item["answered"] for item in passes)
    opus_may_start = skipped and earlier_skips + 1 >= FLASH_SKIPS_BEFORE_OPUS
    record = {
        "outcome": "skipped" if skipped else "completed",
        "model": endpoint[1],
        "fingerprint": "sha256:" + hashlib.sha256(body).hexdigest(),
        "rows": [row[0] for row in table],
        "passes": passes,
        "opus_may_start_without_round": opus_may_start,
    }
    parts: list[str] = []
    calls = "\n".join(call_line("spec-review", endpoint, call) for item in outcomes for call in item["calls"])
    heading = f"{FLASH_HEADING} — {endpoint[1]}, {today()}"
    parts.append(f"{calls}\n\n{heading}" if calls else heading)
    parts.append(FLASH_RECORD_KEY + json.dumps(record, sort_keys=True))
    parts.append("\n".join(summary))
    if table:
        parts.append(render_table(ROW_COLUMNS, table))
    if kept:
        parts.append("\n\n".join([NOT_ROWS_NOTE, *kept]))
    if skipped:
        reasons = "; ".join(f"pass {item['pass']}: {item['reason']}" for item in passes)
        parts.append(f"Skipped: no pass answered ({reasons}).")
    if opus_may_start:
        parts.append("Two consecutive Flash rounds were skipped: Opus may start without a Flash round.")
    if not ctx.findings.exists():
        ctx.findings.write_text(findings_header(ctx, producer_for(endpoint)), encoding="utf-8")
    append(ctx.findings, "\n\n".join(parts))
    print(f"spec-review: the Flash spec round is {record['outcome']} with {len(table)} rows.")
    if table:
        print(f"next: decide the Flash rows of {ctx.change} in findings.md, then spec-review {ctx.change}")
        return False
    if skipped and not opus_may_start:
        print(f"next: spec-review {ctx.change}")
        return False
    return True


def first_round_gate(ctx: Context, config: dict, findings_text: str, kept: list[SpecReviewBlock], body: bytes) -> bool:
    """Whether Opus may start now, running the Flash spec round first when it is due.

    A qualifying phase-2a block, a fallback awaiting its re-check included, ends the matter. A
    completed round never runs again and holds Opus until its rows are settled; a skipped round
    is retried once, and after two skips Opus starts without one.
    """
    if kept:
        return True
    blocks = flash_blocks(findings_text)
    completed = [(record, lines) for record, lines in blocks if record["outcome"] == "completed"]
    if completed:
        require_flash_settled(ctx, *completed[-1], "sha256:" + hashlib.sha256(body).hexdigest())
        return True
    if len(blocks) >= FLASH_SKIPS_BEFORE_OPUS:
        return True
    return run_flash_round(ctx, config, body, len(blocks))


def spec_review(root: Path, change: str) -> None:
    """Phase 2a: Opus 5.5 in a fresh context reads the spec (ADR 0016, bead coding-harness-ttic).

    Before the first Opus review the Flash spec round runs once (`first_round_gate`, bead
    coding-harness-1ajx).

    The prompt carries exactly the spec body under review, and the block records its SHA-256;
    the body on disk must still be those bytes when the call ends. A call that fails, runs
    over the configured limit, or answers unreadably is retried once after the configured
    pause; then the declared fallback reviews through Pi, its leak check first. A fallback
    review is re-checked by Opus in the same round on the next call; every round beyond the
    third runs only when decisions.md records the maintainer's authorization for it.
    """
    ctx = preflight(root, change, OPUS)
    require_committed_review_spec(root, change)
    config = spec_review_call_config(root)
    try:
        findings_text = ctx.findings.read_text(encoding="utf-8") if ctx.findings.exists() else ""
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(f"plans/changes/{change}/findings.md cannot be read ({error}).") from error
    kept, _left_out = qualifying_reviews(findings_text)
    rounds = review_rounds(kept)
    recheck = False
    if kept:
        newest = kept[-1]
        try:
            current = spec_body_fingerprint(ctx.folder / "spec.md")
        except (OSError, UnicodeDecodeError) as error:
            raise Refused(f"plans/changes/{change}/spec.md cannot be read ({error}).") from error
        recheck = review_staleness(root, change, newest, current) is None and newest.is_fallback
    if not review_round_open(root, change, rounds, recheck):
        raise Refused(
            f"{rounds} spec-review rounds have run for {change}; round {rounds + 1} runs only when "
            f"plans/changes/{change}/decisions.md holds a question headed {round_record_headings(rounds)}, "
            "with non-empty `asked` and `answer`, `status: answered` and `answered_by: maintainer`; "
            "the answer begins `authorized`; otherwise the change is re-sliced."
        )
    spec = ctx.folder / "spec.md"
    commit = _git_output(root, "rev-parse", "HEAD").strip()
    try:
        body = spec_body_bytes(spec)
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(f"plans/changes/{change}/spec.md cannot be read ({error}).") from error
    if body != spec_body_of(_git_bytes(root, "show", f"{commit}:plans/changes/{change}/spec.md")):
        raise CallFailed("the spec changed while the review snapshot was read.")
    prompt = spec_review_prompt(root, change, body)
    if not first_round_gate(ctx, config, findings_text, kept, body):
        return
    fingerprint = "sha256:" + hashlib.sha256(body).hexdigest()
    limit = f"the spec review's limit of {config['timeout_seconds'] // 60:g} minutes"
    result = checked_prompt(ctx, OPUS, prompt)
    failure: CallFailed | None = None
    rows: list[list[str]] = []
    answer = ""
    require_committed_review_spec(root, change)
    try:
        answer = run_work_model(
            ctx, prompt, OPUS, writable=False, verb="spec-review", timeout=float(config["timeout_seconds"]), limit=limit
        )
        rows = readable_review(answer)
    except CallFailed as error:
        failure = error
    if failure is not None:
        print(
            f"spec-review: the Opus call produced no readable review ({failure}); "
            f"one retry follows after {config['pause_seconds']} seconds."
        )
        pause(int(config["pause_seconds"]))
        result = checked_prompt(ctx, OPUS, prompt)
        require_committed_review_spec(root, change)
        try:
            answer = run_work_model(
                ctx,
                prompt,
                OPUS,
                writable=False,
                verb="spec-review",
                timeout=float(config["timeout_seconds"]),
                limit=limit,
            )
            rows = readable_review(answer)
            failure = None
        except CallFailed as retry_error:
            body, commit, rows, answer, fallback_endpoint, fallback_result = run_fallback_review(
                ctx, config, retry_error
            )
            fingerprint = "sha256:" + hashlib.sha256(body).hexdigest()
            marker = f" ({RECHECK_MARKER})" if recheck else ""
            heading = f"## Phase 2a — fallback {config['fallback_model']}{marker}, {today()}"
            write_review_block(
                ctx,
                fallback_endpoint,
                fallback_result,
                heading,
                fingerprint,
                commit,
                rows,
                answer,
                str(config["fallback_model"]),
            )
            print(f"spec-review: the fallback review is appended to {ctx.findings.relative_to(root)}")
            return
    if spec_body_bytes(spec) != body:
        raise CallFailed(
            "the spec body changed during the review; no block is written for bytes the reviewer did not read."
        )
    heading = f"## Phase 2a — Opus 5.5, {today()}"
    if recheck:
        heading = f"## Phase 2a — Opus 5.5 ({RECHECK_MARKER}), {today()}"
    write_review_block(ctx, OPUS, result, heading, fingerprint, commit, rows, answer, "Opus")
    print(f"spec-review: {len(rows)} rows appended to {ctx.findings.relative_to(root)}")
    admission = review_admission(root, change)
    if admission.class_problem is None and admission.review_problem is None:
        publish_next_step(root, change, "implement", "spec-review")
        print(f"next: implement {change}")


def spec_review_inventory(root: Path) -> int:
    """`--spec-review-inventory`: the morning inventory of missing spec reviews (spec criteria 16-17).

    Every non-archived change folder with a `spec.md` - implemented changes included - is
    measured with the same admission implement faces. Groups: changes whose class is missing,
    invalid or disagreeing; changes failing the review check, the three-round exception
    applied; and changes whose newest current qualifying review is a fallback, named for an
    Opus re-check in the next day session - the re-check replaces the fallback review in the
    same round. Spikes and folders without a spec stand outside. A change that cannot be read
    is reported, never silently omitted: any error while measuring one change - a git launch
    failure included - names that change in a group of its own, and the list goes on (review row L4-2).
    """
    base = root / "plans" / "changes"
    class_refused: list[str] = []
    review_refused: list[str] = []
    rechecks: list[str] = []
    unmeasured: list[str] = []
    folders = []
    if base.is_dir():
        folders = sorted(entry for entry in base.iterdir() if entry.is_dir() and entry.name != "archive")
    for folder in folders:
        name = folder.name
        if not (folder / "spec.md").is_file():
            continue
        try:
            admission = review_admission(root, name)
        except Exception as error:  # noqa: BLE001 - one change's failure is reported, the list goes on
            unmeasured.append(f"{name} ({type(error).__name__}: {error})")
            continue
        if admission.class_problem is not None:
            class_refused.append(f"{name} ({admission.class_problem})")
        if admission.review_problem is not None:
            review_refused.append(f"{name} ({admission.review_problem})")
        if admission.recheck:
            rechecks.append(name)
    print("Spec-review inventory — changes without a current spec review:")
    if class_refused:
        print("\nClass refused (missing, invalid or disagreeing):")
        print("\n".join(f"- {line}" for line in class_refused))
    if review_refused:
        print("\nReview missing, unreadable, stale or ambiguous:")
        print("\n".join(f"- {line}" for line in review_refused))
    if rechecks:
        print("\nFallback review to re-check with Opus in the next day session (same round):")
        print("\n".join(f"- {line}" for line in rechecks))
    if unmeasured:
        print("\nNot measured (an error while measuring the change):")
        print("\n".join(f"- {line}" for line in unmeasured))
    if not (class_refused or review_refused or rechecks or unmeasured):
        print("\nNone. Every change with a spec holds a current qualifying review.")
    return 0


def phase6_call_id() -> str:
    """A random id for one verdict or language-retry call; it names the call, never a resumable session."""
    return secrets.token_hex(6)


def rejected_review_block(answer: str, call_id: str) -> str:
    """The evidence of a phase-6 answer that is neither six-cell findings nor exactly `No finding.`.

    The block stands beside the authoritative phase-6 records, never inside them: its heading does
    not start `## Phase 6`, so the next review is no re-check because of it, and the runner writes
    no verdict line and no no-finding claim of its own here. The answer stands quoted, so control
    text it carries - a verdict line, a heading, table rows - stays the reviewer's words; an empty
    answer is said so plainly. Nothing was released: the loop record stands for the next attempt.
    """
    kept = quote_reviewer(answer) if answer.strip() else "The answer was empty or whitespace only."
    return "\n\n".join(
        [
            f"## Rejected phase-6 answer — Opus 5.5, {today()}",
            "The review call's answer was neither six-cell findings nor exactly `No finding.`; no verdict "
            f"was recorded and nothing was released (call id: {call_id}). The answer, as it came:",
            kept,
        ]
    )


def german_score(text: str) -> tuple[int, int]:
    """(German-looking words, all words) of `text`, after the exclusions of the phase-6 language check.

    Paired backticks and double quotation marks (`"…"`, `“…”`, `„…“`, `«…»`) are removed first; then every
    whitespace-delimited token with a slash, a dot between word characters, an underscore or a `:line`
    suffix. Single quotes and apostrophes are no delimiters. A word counts when it is a listed German
    function word (an all-capitals token never is) or contains ä, ö, ü or ß.
    """
    german = total = 0
    for chunk in _QUOTED_SPAN.sub(" ", text).split():
        if _CODE_LIKE_TOKEN.search(chunk):
            continue
        for word in _LETTER_WORD.findall(chunk):
            total += 1
            lowered = word.lower()
            listed = lowered in GERMAN_WORDS and not (len(word) > 1 and word.isupper())
            if listed or any(letter in lowered for letter in "äöüß"):
                german += 1
    return german, total


def german_verdict(rows: list[list[str]]) -> bool:
    """Whether the combined Finding cells (the sixth) of a valid verdict's rows are detected as German.

    One score per answer. A verdict without finding rows, `No finding.` included, is never German.
    """
    german, total = german_score(" ".join(row[5] for row in rows))
    return german >= GERMAN_MIN_WORDS and german * GERMAN_RATIO_DENOMINATOR >= total


def phase6_rows(answer: str) -> list[list[str]] | None:
    """The six-cell rows of a valid phase-6 answer (`[]` for exactly `No finding.`), or None when it is malformed.

    Guard-evidence lines travel beside the verdict and never instead of it (spec, criterion 9); a line
    that merely begins `Guard evidence:` is malformed evidence and refuses the answer.
    """
    _evidence, verdict_text = split_guard_evidence(answer)
    if any(line.strip().startswith("Guard evidence:") for line in verdict_text.splitlines()):
        return None
    rows, _ = parse_rows(verdict_text)
    if rows or verdict_text.strip() == "No finding.":
        return rows
    return None


def one_line(error: object) -> str:
    """A failure's text as one short line, safe to stand in a verdict block."""
    return " ".join(str(error).split())[:300]


def language_replacement(
    ctx: Context, answer: str, rows: list[list[str]], call_id: str, notices: list[str]
) -> tuple[str, list[list[str]], str, str | None]:
    """The one replacement of a verdict detected as German: (answer, rows, call id, the replaced call's id).

    The first answer is saved as protected local evidence before any replacement call; a save failure asks
    for none and keeps the first verdict with a notice. The replacement is one fresh read-only call that
    carries the first answer and the answer format, through its own leak check and audit line
    (`review (language retry)`); a leak-check block (`Refused`) is not caught here, so the review stops
    with no fallback verdict and no release. A valid replacement is recorded unchanged, its findings never
    compared with the first answer's; a malformed (also one breaking the mechanism contract) or failed one
    leaves the first verdict and call id standing, with a notice. The last item is the first call id only
    when the replacement stands.
    """
    try:
        # The token pairs the verdict call's id with the UTC stamp of the one clock boundary (`clock_now`;
        # a direct clock read here fails the runtime clock guard), so the exclusively created evidence
        # file never collides with an earlier save for this change.
        saved = save_answer_evidence(
            ctx.root,
            ctx.change,
            f"phase6-language-{call_id}-{clock_now().utc.strftime('%Y-%m-%dT%H-%M-%SZ')}",
            1,
            answer,
            None,
        )
    except (CallFailed, Refused) as error:
        notices.append(
            "Language notice: the first verdict was detected as non-English, but its answer could not be saved as "
            f"protected evidence ({one_line(neutralize_findings_paths(str(error), ctx.root))}), so no replacement was asked for and the first verdict stands."
        )
        return answer, rows, call_id, None
    minutes = call_limit(ctx.root, "review")
    retry_prompt = "\n\n".join(
        [LANGUAGE_REMINDER, f"The previous verdict:\n\n{answer}", PHASE6_MECHANISM_ANSWER_FORMAT, READ_REQUEST]
    )
    retry_id = phase6_call_id()
    begin_call(ctx, "review (language retry)", OPUS_REVIEW, retry_prompt)
    try:
        with covered_call(ctx.root, ctx.findings, "review (language retry)", OPUS_REVIEW[0], "review", minutes):
            reply = run_work_model(ctx, retry_prompt, OPUS_REVIEW, writable=False, verb="review", allow_empty=True)
    except CallFailed as error:
        notices.append(
            f"Language notice: the first verdict was detected as non-English; the replacement call {retry_id} failed "
            f"({one_line(neutralize_findings_paths(str(error), ctx.root))}), so the first verdict stands. The first answer is kept as protected local "
            f"evidence at `{saved}`."
        )
        return answer, rows, call_id, None
    replacement = phase6_rows(reply)
    if replacement is None or any(mechanism_problem(row) for row in replacement):
        notices.append(
            "Language notice: the first verdict was detected as non-English; the replacement was malformed "
            "(neither six-cell findings with a `Mechanism:` suffix nor exactly `No finding.`), so the first verdict "
            f"stands. The first answer is kept as protected local evidence at `{saved}`. The malformed replacement "
            f"came from call {retry_id}; the first verdict's call {call_id} is used."
        )
        return answer, rows, call_id, None
    notices.append(
        "Language notice: the first verdict was detected as German and is replaced by this one; the first "
        f"answer is kept as protected local evidence at `{saved}` (not quoted here)."
    )
    if german_verdict(replacement):
        notices.append("Language notice: this replacement was kept although it was detected as non-English.")
    return reply, replacement, retry_id, call_id


def review_audit_only(before: bytes, after: bytes) -> bool:
    """Admit runner call lines and timeout lines under any heading, comparing all remaining input bytes.

    Remove each record's blank separator with it and permit append's current-date
    header stamp. All other bytes, including reviewer sessions and verdicts,
    remain review inputs and must match HEAD.
    """

    call = re.compile(
        rb"\n\nStage-2 call, \d{4}-\d{2}-\d{2}: [a-z][a-z0-9-]*(?: \((?:loop marks|language retry)\))?"
        rb"(?: \xc2\xb7 attempt [1-9]\d* \xc2\xb7 route [a-z0-9-]+)?"
        rb" \xc2\xb7 endpoint [a-z0-9-]+ \xc2\xb7 model [A-Za-z0-9_./:+-]+(?: \xc2\xb7 reason [^\r\n]+)?"
        rb" \xc2\xb7 leak check clean over \d+ files, \d+ commits, \d+ rules\.(?=\n|$)"
    )
    # A timed-out covered call's own record, written right after its call line (`timeout_line`).
    timeout_shape = re.escape(TIMEOUT_LINE_FORMAT)
    for placeholder, pattern in {
        "date": r"\d{4}-\d{2}-\d{2}",
        "label": r"(?:explore|draft|implement|repair|review(?: \((?:loop marks|language retry)\))?)",
        "route": r"[a-z0-9-]+",
        "minutes": r"[1-9]\d*",
    }.items():
        timeout_shape = timeout_shape.replace(re.escape("{" + placeholder + "}"), pattern)
    timeout = re.compile(rb"\n\n" + timeout_shape.encode("utf-8") + rb"(?=\n|$)")
    old_records = Counter(match.group() for match in timeout.finditer(before))
    new_records = Counter(match.group() for match in timeout.finditer(after))
    if old_records - new_records:
        return False
    clean_before = timeout.sub(b"", call.sub(b"", before))
    clean_after = timeout.sub(b"", call.sub(b"", after))
    if clean_before == clean_after:
        return True
    try:
        stamped = check_frontmatter_current.stamped(clean_before.decode("utf-8"), clock_now().local_date).encode(
            "utf-8"
        )
    except UnicodeDecodeError:
        return False
    return stamped == clean_after


def review_tree_standing(
    root: Path, change: str, env: dict[str, str] | None = None
) -> tuple[str, list[str], tuple[bytes, bytes] | None]:
    head = _git_output(root, "rev-parse", "HEAD", env=env).strip()
    dirty = sorted(path.as_posix() for path in changed_paths(root, env=env))
    audit = None
    name = f"plans/changes/{change}/findings.md"
    path = root / name
    entries = _git_output(root, "ls-files", "--stage", "--", name, env=env)
    if (
        name in dirty
        and entries.startswith("100644 ")
        and path.is_file()
        and not path.is_symlink()
        and not path.stat().st_mode & 0o111
    ):
        committed = _git_bytes(root, "show", f"{head}:{name}", env=env)
        indexed = _git_bytes(root, "show", f":{name}", env=env)
        content = path.read_bytes()
        if all(review_audit_only(committed, body) for body in (indexed, content)):
            dirty.remove(name)
            audit = (indexed, content)
    return head, dirty, audit


def require_fresh_full_verification(root: Path, change: str) -> str:
    """Phase 6's boundary: a fresh green full `make verify` of the current head, before any reviewer call.

    Returns the full commit id of the head that was checked: the commit the reviewer reads, which the
    verdict block records as its `Reviewed commit:` line (plans/changes/enqueue-pr, criterion 13).

    A repair's targeted check never stands for it (bead coding-harness-gxwg). The tree must be the
    committed head, except runner call audit lines and their current-date header stamp in
    this change's `findings.md` outside byte-identical phase-6 blocks. Review reads its phase and
    session markers before the runner writes any audit. The head, index and tree must be the same
    after the check as before.
    The check runs on every phase-6 invocation, a re-check included, and leaves no receipt: it
    measures the head being reviewed.
    A dirty tree or a changed head or tree refuses; a red, unstartable or timed-out check fails the call.
    """
    env = runner_env(
        foreign_env(
            {
                "GIT_CONFIG_COUNT": "1",
                "GIT_CONFIG_KEY_0": "commit.gpgsign",
                "GIT_CONFIG_VALUE_0": "false",
            }
        ),
        root,
    )

    try:
        head, dirty, audit = review_tree_standing(root, change, env)
    except (Refused, OSError) as error:
        raise Refused(f"the current head could not be read for the full check before phase 6 ({error})") from error
    if dirty:
        listing = ", ".join(f"`{path}`" for path in dirty[:20])
        raise Refused(
            f"phase 6 reviews a committed tree for `{change}`, and these paths differ from HEAD: {listing}; commit or put "
            "them back, then run review again. No reviewer was called."
        )
    problems = full_verify(root, env, None, change)
    try:
        after = review_tree_standing(root, change, env)
    except (Refused, OSError) as error:
        raise Refused(f"the head could not be read after the full check before phase 6 ({error})") from error
    if after != (head, dirty, audit):
        raise CallFailed(
            f"the head or the tree changed while the full check before phase 6 ran (HEAD {head[:12]}); "
            "no reviewer was called. Run review again."
        )
    if problems:
        raise CallFailed(
            "the full `make verify` before phase 6 did not pass; no reviewer was called:\n" + "\n".join(problems)
        )
    print(f"review: full `make verify` green on {head[:12]} before the reviewer starts")
    return head


PHASE6_HEADING = re.compile(r"^## Phase 6", re.M)
# The budget route a phase-6 re-check spent, written into its verdict block: findings.md keeps
# every spent route, so a lost budget store cannot make a spent authorization valid again (criterion 15).
PHASE6_ROUTE_KEY = "Phase 6 budget route: "
PHASE6_ROUTE_LINE = re.compile(
    r"^Phase 6 budget route: (?:(ordinary re-check)|(night exception)|"
    r"authorization (\S+) · mechanism (.+?) · repair revision (\S+))[ \t]*$",
    re.M,
)


def phase6_route_line(*, night: bool, authorization: dict | None) -> str:
    """The verdict block's line naming the budget route a re-check spent."""
    if authorization is not None:
        mechanism = " ".join(str(authorization["mechanism"]).split())
        return (
            f"{PHASE6_ROUTE_KEY}authorization {authorization['id']} · mechanism {mechanism} · "
            f"repair revision {authorization['repair_revision']}"
        )
    return f"{PHASE6_ROUTE_KEY}{'night exception' if night else 'ordinary re-check'}"


def _phase6_verdicts(path: Path) -> int:
    """How many phase-6 verdict headings findings.md holds; an unreadable file holds none."""
    try:
        return len(PHASE6_HEADING.findall(path.read_text(encoding="utf-8")))
    except (OSError, UnicodeDecodeError):
        return 0


def _phase6_run(record: str | None, text: str) -> dict | None:
    """The focused run phase 6 reviews: the record's `lenses_run`, else the last release's; None for a legacy run."""
    if record is not None and STATE_KEY not in record:
        return None  # the record predates the stages; every other unreadable state refuses instead of lifting the limit
    state = read_state(record, text)
    lenses_run = (state or {}).get("lenses_run")
    if lenses_run is not None and not isinstance(lenses_run, dict):
        raise Refused("the run's focused state is unreadable; the phase-6 re-check limit cannot be checked.")
    return lenses_run


def phase6_budget(
    root: Path, change: str, record: str | None, text: str, policy: dict | None
) -> tuple[str, dict, int] | None:
    """The focused run's phase-6 budget: (run identity, budget, ordinary re-checks), or None for a legacy run.

    The store beside the record is the budget once the first review wrote it; it
    survives the release that removes the record (criterion 15). A store of an
    earlier run does not apply. Without a store of this run the budget is seeded
    from the run's Loop state; when the record is released already, the store was
    lost, and the seed is raised to the re-checks findings.md shows after the
    release - each verdict's recorded budget route (ordinary, night, or the
    authorization it spent, which stays spent), and a verdict without a route
    line as an ordinary re-check first, beyond them as the spent night
    exception - so a lost store never resets the budget. The ordinary budget is
    the run's frozen `phase6_rechecks`, else the central declaration's.
    """
    lenses_run = _phase6_run(record, text)
    if lenses_run is None:
        return None
    frozen = lenses_run.get("frozen_policy")
    ordinary = frozen.get("phase6_rechecks") if isinstance(frozen, dict) else None
    if not isinstance(ordinary, int) or isinstance(ordinary, bool):
        if policy is None:
            return None
        ordinary = policy["phase6_rechecks"]
    run = stage2_review_lenses.run_identity(lenses_run)
    directory = record_dir(change, root)
    try:
        store = stage2_review_lenses.load_phase6_store(directory)
    except ValueError as error:
        raise Refused(
            f"the phase-6 budget store is broken ({error}); no reviewer was called. The maintainer decides; the "
            "store is never reset by the runner."
        ) from None
    if store is not None and store["run"] == run:
        return run, store["phase6"], ordinary
    phase6 = stage2_review_lenses.seeded_phase6(lenses_run)
    release_at = _last_release(text)
    if record is None and release_at >= 0:
        shown = len(PHASE6_HEADING.findall(text, release_at))
        if shown:
            print(
                f"review: the phase-6 budget store of this run is missing; {shown} re-check(s) after the release "
                "are counted as spent",
                file=sys.stderr,
            )
        routes = PHASE6_ROUTE_LINE.findall(text, release_at)
        nights = sum(1 for route in routes if route[1])
        spent = [route[2:] for route in routes if route[2]]
        plain = max(0, shown - nights - len(spent))
        phase6["rechecks_used"] = max(phase6["rechecks_used"], min(plain, ordinary))
        if nights or plain > ordinary:
            phase6["night_used"] = True
        for ident, mechanism, revision in spent:
            known = next((item for item in phase6["authorizations"] if item["id"] == ident), None)
            if known is not None:
                known["used"] = True
            else:
                phase6["authorizations"].append(
                    {"id": ident, "mechanism": mechanism, "repair_revision": revision, "used": True}
                )
    return run, phase6, ordinary


def save_phase6_budget(root: Path, change: str, run: str, phase6: dict, record: str | None, text: str) -> None:
    """Write the run's phase-6 budget to its store and, while the record stands, into its Loop state too."""
    try:
        stage2_review_lenses.save_phase6_store(record_dir(change, root), run, phase6)
    except (OSError, ValueError) as error:
        raise CallFailed(f"the phase-6 budget could not be saved ({error}); no verdict was recorded.") from error
    if record is None:
        return
    state = read_state(record, text)
    if isinstance(state, dict) and isinstance(state.get("lenses_run"), dict):
        state["lenses_run"]["phase6"] = phase6
        persist_run_state(change, state, root)


def unresolved_phase6_ids(text: str) -> list[str]:
    """The ids of the last phase-6 verdict's rows that are neither fixed nor rejected."""
    heads = list(PHASE6_HEADING.finditer(text))
    if not heads:
        return []
    _released, rows = findings_rows(text[heads[-1].start() :])
    return [row[0] for row in rows if not row[7].strip().lower().startswith(("fixed", "rejected"))]


def record_phase6_exception(
    root: Path,
    change: str,
    *,
    mechanism: str,
    repair_revision: str,
    authorization_id: str | None = None,
    rows: list[str] | None = None,
) -> None:
    """Record one phase-6 exception in the run's saved budget (criterion 15).

    With `authorization_id`: the maintainer's explicit choice of a mechanism
    repair, valid for one re-check of exactly that repair revision. Without it:
    the night exception's evidence, one repaired mechanism linked to every
    unresolved row of the last verdict. The revision is resolved to its commit;
    the write holds the record's lock and goes to the store `review` reads.
    """
    folder = folder_of(root, change)
    with holding_record(change, root):
        record = read_record(change, root)
        findings = folder / "findings.md"
        text = findings.read_text(encoding="utf-8") if findings.exists() else ""
        try:
            policy = stage2_review_policy.load_policy(root)
        except stage2_review_policy.PolicyRefused as error:
            raise Refused(f"the central review declaration is invalid: {error}") from None
        budget = phase6_budget(root, change, record, text, policy)
        if budget is None:
            raise Refused(f"`{change}` has no focused run whose phase-6 budget an exception could extend.")
        if not PHASE6_HEADING.search(text):
            raise Refused("phase 6 has not reviewed this run yet; an exception extends the re-checks after it.")
        try:
            resolved = _git_output(root, "rev-parse", "--verify", "--quiet", f"{repair_revision}^{{commit}}").strip()
        except Refused:
            resolved = ""
        if not resolved:
            raise Refused(f"the repair revision `{repair_revision}` names no commit of this repository.")
        run, phase6, _ordinary = budget
        try:
            if authorization_id is not None:
                stage2_review_lenses.add_authorization({"phase6": phase6}, authorization_id, mechanism, resolved)
            else:
                stage2_review_lenses.record_night_evidence(
                    {"phase6": phase6}, mechanism, resolved, rows or [], unresolved_phase6_ids(text)
                )
        except ValueError as error:
            raise Refused(str(error)) from None
        save_phase6_budget(root, change, run, phase6, record, text)
    kind = f"authorization {authorization_id}" if authorization_id is not None else "night evidence"
    print(f"{kind} recorded for {change}: mechanism {mechanism}, repair revision {resolved[:12]}")


WHOLE_CHANGE_SCOPE = "Scope of this review: the whole change."


@dataclass(frozen=True)
class ReviewScope:
    """What one phase-6 call reads: the instruction for the reviewer and the note for its call line."""

    instruction: str = WHOLE_CHANGE_SCOPE
    note: str | None = None  # None on a first review, which has no scope to explain
    span: str | None = None  # the repair's commit range of a scoped re-check; None reads the whole change


class WholeChange(Exception):
    """Why a re-check cannot be narrowed to its repair."""


def _preceding_phase6_block(text: str) -> tuple[str, list[list[str]], int]:
    """(reviewed commit, rows, heading line) of the newest phase-6 block, read by the strict grammar.

    The heading grammar is the findings reader's. When the newest line that begins `## Phase 6` is
    not that block's heading, or a row or the reviewed commit cannot be read, nothing is narrowed.
    """
    lines = list(findings_reader.scan(text))
    headings = [
        line.position
        for line in lines
        if line.kind == "heading" and not line.setext and findings_reader.heading_kind(line.heading) == "phase6"
    ]
    by_prefix = [
        number
        for number, raw in enumerate(findings_reader.physical_lines(text), start=1)
        if raw.startswith("## Phase 6")
    ]
    if not headings or by_prefix[-1:] != headings[-1:]:
        raise WholeChange("the newest `## Phase 6` line is not a heading of the form `## Phase 6 — <who>, <date>`")
    start = headings[-1]
    end = next(
        (line.position for line in lines if line.position > start and line.kind in ("kept", "heading")), len(lines) + 1
    )
    section = "\n".join(findings_reader.physical_lines(text)[start - 1 : end - 1])
    parsed = findings_reader.parse_findings(section, change="", path="findings.md")
    if parsed.gaps:
        raise WholeChange("a row of the preceding phase-6 block cannot be read")
    records = parsed.blocks[0].rows
    rows = [record.cells for record in records]
    if not rows:
        raise WholeChange("the preceding phase-6 block has no finding row")
    serious = [
        record.cells[0]
        for record in records
        if record.cells[1] != "MINOR" or mechanism_exempt(record.cells, record.header)
    ]
    if serious:
        raise WholeChange(
            f"the preceding round has a row that is not exactly MINOR or is an ambiguity: {', '.join(serious)}"
        )
    commit_line = re.compile(rf"{re.escape(REVIEWED_COMMIT_KEY)}([0-9a-f]{{40}})[ \t]*")
    reviewed = [
        match.group(1) for line in lines if start < line.position < end and (match := commit_line.fullmatch(line.raw))
    ]
    if len(reviewed) != 1:
        raise WholeChange("the preceding phase-6 block has no single readable `Reviewed commit:` line")
    return reviewed[0], rows, start


def _disputed_loop_rows(text: str, after: int) -> list[str]:
    """The released marks belonging to the preceding phase-6 verdict."""
    lines = list(findings_reader.scan(text))
    end = next(
        (
            line.position
            for line in lines
            if line.position > after and line.kind == "heading" and (line.heading or "").startswith("## Phase 6")
        ),
        len(findings_reader.physical_lines(text)) + 1,
    )
    section = "\n".join(findings_reader.physical_lines(text)[after : end - 1])
    parsed = findings_reader.parse_findings(section, change="", path="findings.md")
    if parsed.gaps:
        raise WholeChange("released loop rows cannot be read completely")
    latest: dict[str, str] = {}
    for block in parsed.blocks:
        if block.kind == "released":
            for row in block.rows:
                latest[row.cells[0]] = row.cells[-1]
    return [row for row, mark in latest.items() if mark.strip().lower().startswith("disagree")]


def _repair_files(root: Path, change: str, reviewed: str, head: str) -> list[str]:
    """The files of the non-merge commits on HEAD's first-parent chain after the reviewed commit.

    A merge stays out only when the admission command accepts it as a clean merge of main
    (`enqueue_pr.commit_problems`), measured against `refs/remotes/origin/main` as it stands.
    """
    import enqueue_pr

    chain = _git_output(root, "rev-list", "--first-parent", head).split()
    if reviewed not in chain:
        raise WholeChange(f"the reviewed commit {reviewed[:12]} is not on HEAD's first-parent chain")
    files: set[str] = set()
    for commit in chain[: chain.index(reviewed)]:
        parents = _git_output(root, "rev-list", "--parents", "-n", "1", commit).split()[1:]
        if len(parents) == 1:
            options = ("-r", "--no-commit-id", "--no-renames", "--name-only", "-z")
            raw = _git_bytes(root, "diff-tree", *options, parents[0], commit)
            files.update(os.fsdecode(path) for path in raw.split(b"\0") if path)
            continue
        try:
            main = _git_output(root, "rev-parse", "--verify", "refs/remotes/origin/main^{commit}").strip()
            problems = enqueue_pr.commit_problems(root, commit, parents, change, main)
        except enqueue_pr.Unreadable as error:
            raise WholeChange(f"merge {commit[:12]} could not be judged ({one_line(error)})") from error
        if problems:
            raise WholeChange(problems[0])
    return sorted(files)


_UNPRINTABLE_IN_PATH = re.compile(r"[\x00-\x1f\x7f  \ud800-\udfff]")


def path_label(path: str) -> str:
    """A path as a file list carries it: whole and unchanged, only line-breaking or unencodable characters escaped."""
    return _UNPRINTABLE_IN_PATH.sub(lambda found: found[0].encode("unicode_escape").decode("ascii"), path)


def review_scope(root: Path, change: str, text: str, head: str) -> ReviewScope:
    """What this phase-6 call reads; `review` is the one caller (plans/changes/review-scoped-recheck).

    A re-check narrows to the repair only when every row of the preceding block is exactly MINOR and
    the repair can be established from the record and the history. Every doubt reads the whole change
    and says why; nothing is refused.
    """
    if not any(line.startswith("## Phase 6") for line in text.splitlines()):
        return ReviewScope()
    try:
        reviewed, rows, heading = _preceding_phase6_block(text)
        disputed = _disputed_loop_rows(text, heading)
        if disputed:
            raise WholeChange(f"the preceding verdict disagrees with released loop rows: {', '.join(disputed)}")
        files = _repair_files(root, change, reviewed, head)
        yardstick = {f"plans/changes/{change}/{name}" for name in ("spec.md", "design.md")}
        if changed := sorted(yardstick.intersection(files)):
            raise WholeChange(f"the repair changes {', '.join(changed)}")
    except (WholeChange, Refused, OSError) as error:
        why = one_line(neutralize_findings_paths(str(error), root))
        return ReviewScope(note=f"whole change, the re-check could not be narrowed: {why}")
    span = f"{reviewed}..{head}"
    # The two lists differ on purpose: `listed` goes into the call line, the audit record of every file the
    # repair changed; `shown` goes into the prompt, where a research evidence sidecar never stands, by its
    # diff or by its name.
    listed = ", ".join(f"`{path_label(path)}`" for path in files) or "none"
    prompted = [path for path in files if not research_records.is_evidence_path(path)]
    shown = ", ".join(f"`{path_label(path)}`" for path in prompted) or "none"
    addressed = []
    for cells in rows:
        status = findings_reader.normalized_status(findings_reader.status_cell(cells) or "")
        if status.startswith(("fixed", "taken")):
            addressed.append("| " + " | ".join(cells) + " |")
    table = "\n".join(addressed) or "none"
    instruction = "\n\n".join(
        [
            "Scope of this re-check: the repair only, not the whole change. The repair commits' diffs given under "
            "`## The diff` replace the whole diff named as input above as the input of the verdict.",
            f"Commit range: `{span}`. The non-merge commits on its first-parent chain are given under "
            "`## The diff`, each as its commit id and its diff; read them and the tree as it stands.",
            f"Files the repair changed: {shown}",
            "The preceding round's rows that this repair addressed. For each, judge whether its class is "
            f"closed: every place that shares its mechanism, not only the place named.\n{table}",
            "One part stays whole-change: the guard-test instruction below covers every guard test of the change, "
            "and reads the whole-change diff given for it under `## The diff`.",
        ]
    )
    return ReviewScope(instruction, f"scoped re-check of {span}; files: {listed}", span)


def phase6_diff(root: Path, scope: ReviewScope) -> str:
    """The diff a phase-6 call carries in its prompt, uncut and without research evidence sidecars.

    A whole-change review reads the diff against the merge base. A scoped re-check reads each repair
    commit as its id and diff alone (no author, date or message), then the names of the files the whole
    change touches and the whole-change diff the guard-test duty reads.
    """
    whole = drop_evidence_files(change_diff(root, renames=False))
    if scope.span is None:
        return whole
    parts = []
    commits = _git_output(root, "rev-list", "--first-parent", "--no-merges", "--reverse", scope.span).split()
    options = ("-p", "-r", "--no-commit-id", "--no-renames", "--no-color", "--no-ext-diff", "--no-textconv")
    options += DIFF_PREFIX_FLAGS
    for commit in commits:
        diff = drop_evidence_files(_git_output(root, "diff-tree", *options, commit))
        parts.append(f"Commit {commit}\n\n{diff}")
    paths: set[str] = set()
    for section in re.split(r"(?m)^diff --git ", whole)[1:]:
        paths.update(_diff_header_paths(section.split("\n", 1)[0]))
    listing = "\n".join(f"- `{path_label(path)}`" for path in sorted(paths))
    parts.append(f"Files the whole change touches:\n{listing}")
    parts.append(f"Whole-change diff, for the guard-test duty only:\n\n{whole}")
    return "\n\n".join(parts)


def review(root: Path, change: str, *, night: bool = False, authorization: str | None = None) -> None:
    """Phase 6: a fresh full check first, then the verdict, then release and mark the loop rows.

    The full `make verify` of the current head must pass before the reviewer is called
    (`require_fresh_full_verification`). The first phase-6 review and a re-check after an earlier
    `## Phase 6` block are each one fresh read-only Opus 5.5 call with Read, Grep and Glob through the
    Claude route: no phase-6 call resumes a session. The loop marks are one more
    fresh call that carries the recorded verdict. A valid verdict detected as German gets one fresh
    replacement call (`language_replacement`). What the call reads, the whole change or the repair
    only, is `review_scope`'s answer; the prompt carries the diff (`phase6_diff`) and the call line
    records the scope for every re-check.

    A focused run bounds its re-checks: the configured ordinary budget, the
    run's single night exception (`--night`, one evidenced repaired mechanism),
    and single-use maintainer authorizations (`--authorization`). The guard
    refuses before any call; the route is booked before the call, stays spent
    when no verdict follows, and is named in the verdict block, so neither a crash
    after the verdict nor a lost store grants one more re-check (criterion 15).
    """
    ctx = preflight(root, change, OPUS_REVIEW)
    # A missing Claude profile refuses before the full verification and before any call line.
    caller_claude_profile()
    record = read_record(change, root)
    if record is not None:
        refusal = undecided_refusal(record_rows(record), "decide them first")
        if refusal:
            raise Refused(refusal)
    text = ctx.findings.read_text(encoding="utf-8") if ctx.findings.exists() else ""
    refusal = origin_refusal(record, text) or final_repair_refusal(record, text)
    if refusal:
        raise Refused(refusal)
    recheck = any(line.startswith("## Phase 6") for line in text.splitlines())
    policy = None
    try:
        policy = stage2_review_policy.load_policy(root)
    except stage2_review_policy.PolicyRefused as error:
        # A first phase-6 review has no budget to check; a re-check on a broken
        # declaration refuses before any call (criterion 5).
        if recheck:
            raise Refused(f"the central review declaration is invalid; no re-check is started: {error}") from None
    # The focused run's budget: the store beside the record, which outlives the
    # release of the first review (criterion 15). None for a legacy run.
    budget = phase6_budget(root, change, record, text, policy)
    if (night or authorization is not None) and not (recheck and budget is not None):
        raise Refused(
            "--night and --authorization spend a focused run's phase-6 exception on a re-check; this review has "
            "no such budget to spend. No reviewer was called."
        )
    budget_head: str | None = None
    if recheck and budget is not None:
        phase6, ordinary = budget[1], budget[2]
        budget_head = _git_output(root, "rev-parse", "HEAD").strip()
        refusal = stage2_review_lenses.phase6_refusal(
            {"phase6": phase6},
            {"phase6_rechecks": ordinary},
            night=night,
            authorization_id=authorization,
            revision=budget_head,
        )
        if refusal:
            raise Refused(f"the phase-6 re-check budget refuses this call: {refusal}")
    # An invalid call limit refuses before the full verification, not after it.
    call_limit(root, "review")
    reviewed = require_fresh_full_verification(root, change)
    if budget_head is not None and reviewed != budget_head:
        raise CallFailed(
            f"the head moved from {budget_head[:12]} to {reviewed[:12]} after the re-check budget was checked; "
            "no reviewer was called. Run review again."
        )
    scope = review_scope(root, change, text, reviewed)
    diff = phase6_diff(root, scope)
    prompt = phase_prompt(
        root,
        "06-review.md",
        change,
        "\n\n".join(
            ["Write only your verdict now.", scope.instruction, PHASE6_GUARD_INSTRUCTION, f"## The diff\n\n{diff}"]
        ),
        answer_format=PHASE6_MECHANISM_ANSWER_FORMAT,
    )
    # The re-check is booked before the call and its verdict: a crash after the
    # verdict was written can never leave the budget unspent (criterion 15).
    route_line: str | None = None
    if budget is not None:
        run, phase6, ordinary = budget
        if recheck:
            ordinary_left = phase6["rechecks_used"] < ordinary
            if ordinary_left and (night or authorization is not None):
                print("review: the ordinary re-check budget covers this re-check; the exception stays unspent")
            spend_night = night and not ordinary_left
            spend_authorization = None if ordinary_left else authorization
            stage2_review_lenses.record_phase6_review(
                {"phase6": phase6}, night=spend_night, authorization_id=spend_authorization
            )
            spent = next((item for item in phase6["authorizations"] if item["id"] == spend_authorization), None)
            route_line = phase6_route_line(night=spend_night, authorization=spent)
        # The first review spends nothing and writes the store, so the release
        # that follows cannot reset it.
        save_phase6_budget(root, change, run, phase6, record, text)
    verdict = _review_verdict(root, ctx, change, prompt, recheck, reviewed, route_line, text, record, scope.note)

    released = release(root, change)
    if not released:
        return
    listing = "\n".join(
        f"- {r[0]} [{r[1]}, {r[2]}] {r[4]}: {r[5]} | Status: {r[7]} | Broke a test: {r[8]}" for r in released
    )
    marks_prompt = "\n\n".join(
        [
            MARK_FORMAT,
            "The verdict below stands and is not changed.",
            f"The verdict:\n\n{verdict}",
            scope.instruction,
            f"## The diff\n\n{diff}",
            f"The loop rows:\n{listing}",
            READ_REQUEST,
        ]
    )
    minutes = call_limit(root, "review")
    begin_call(ctx, "review (loop marks)", OPUS_REVIEW, marks_prompt)
    with covered_call(ctx.root, ctx.findings, "review (loop marks)", OPUS_REVIEW[0], "review", minutes):
        answer = run_work_model(ctx, marks_prompt, OPUS_REVIEW, writable=False, verb="review", allow_empty=True)
    marks = parse_marks(answer)
    fill_marks(ctx.findings, [r[0] for r in released], marks)
    print(f"review: {len(marks)} of {len(released)} loop rows marked")


def _review_verdict(
    root: Path,
    ctx: Context,
    change: str,
    prompt: str,
    recheck: bool,
    reviewed: str,
    route_line: str | None,
    text: str,
    record: str | None,
    scope_note: str | None = None,
) -> str:
    """The phase-6 call and its verdict block; returns the recorded answer. Raises when no verdict was written.

    `scope_note` is `review_scope`'s note: printed and written into the call line of a re-check.
    """
    if scope_note:
        print(f"review: {scope_note}")
    minutes = call_limit(root, "review")
    call_id = phase6_call_id()
    begin_call(ctx, "review", OPUS_REVIEW, prompt, reason=scope_note)
    with covered_call(ctx.root, ctx.findings, "review", OPUS_REVIEW[0], "review", minutes):
        answer = run_work_model(ctx, prompt, OPUS_REVIEW, writable=False, verb="review", allow_empty=True)
    # The verdict accepts only what a loop round's answer may say (the swarm's rule, at the verdict
    # boundary): six-cell findings, or exactly `No finding.`. Guard-evidence lines travel beside
    # them and never instead of them (spec, criterion 9); `answer_block` below keeps the full
    # original answer, so the evidence stands verbatim before the verdict line. An empty, refused
    # or malformed answer records no verdict, releases nothing, and stands as rejected evidence
    # for the next attempt.
    rows = phase6_rows(answer)
    if rows is None:
        append(ctx.findings, rejected_review_block(answer, call_id))
        raise CallFailed("malformed finding output: expected six-cell findings or exactly 'No finding.'")
    # A valid verdict detected as German gets one fresh replacement call before anything is
    # recorded or released (bead coding-harness-tscc).
    notices: list[str] = []
    replaced_id: str | None = None
    if german_verdict(rows):
        answer, rows, call_id, replaced_id = language_replacement(ctx, answer, rows, call_id, notices)
    # The replacement is held to the same contract as the first answer; a malformed verdict is
    # refused without a retry (spec, criterion 9), its text kept as rejected evidence.
    problem = next((found for row in rows if (found := mechanism_problem(row))), None)
    if problem is not None:
        append(ctx.findings, rejected_review_block(answer, call_id))
        raise CallFailed(f"malformed finding output: {problem}")
    returning = returning_mechanism_notices(rows, text, record)
    notices.extend(returning)
    for notice in returning:
        print(f"review: {notice}")
    try:
        current_head, dirty, _ = review_tree_standing(root, change)
        untracked = set(_git_output(root, "ls-files", "--others", "--exclude-standard", "-z").split("\0"))
        dirty = [name for name in dirty if name not in untracked]
    except (Refused, OSError) as error:
        raise CallFailed(f"the checkout could not be read after the reviewer call ({error})") from error
    if current_head != reviewed or dirty:
        raise CallFailed("the head or working tree changed during phase 6 review; no verdict was recorded")
    notice_roots = findings_root_markers(root) if notices else []
    block = "\n\n".join(
        [
            f"## Phase 6 — Opus 5.5, {today()}",
            # The reviewer's own verdict stays verbatim (findings-no-abs-paths, criterion 11); the
            # runner's notices carry saved-evidence locators and go out in the neutral forms.
            answer_block(rows, answer, "Opus"),
            *(neutralize_findings_paths(notice, root, notice_roots) for notice in notices),
            # The commit this verdict reviewed, the head the fresh full check measured; the
            # admission command (`scripts/enqueue_pr.py`) reads it back (enqueue-pr, criterion 13).
            f"{REVIEWED_COMMIT_KEY}{reviewed}",
            # The budget route this re-check spent stands in findings.md as well (criterion 15).
            *([route_line] if route_line else []),
            f"Phase 6 verdict: opus {call_id}, {today()}",
        ]
    )
    reasons = ["an earlier ## Phase 6 block makes this a re-check" if recheck else "no phase-6 call resumes a session"]
    if replaced_id is not None:
        reasons.append(f"the language retry replaced call {replaced_id}")
    block += f"\nReviewer session: opus {call_id} — a fresh session reviewed: {'; '.join(reasons)}"
    append(ctx.findings, block)
    print(f"review: verdict appended to {ctx.findings.relative_to(root)}; call opus {call_id}")
    return answer.strip()


def parse_marks(answer: str) -> dict[str, str]:
    """`<ID>: agree` or `<ID>: disagree — <reason>`, one line per loop row."""
    marks: dict[str, str] = {}
    pattern = re.compile(r"^\W*(L\d+-\d+)\W*:\s*(agree|disagree)\b[\s—–:-]*(.*?)\s*$", re.I)
    for line in answer.splitlines():
        match = pattern.match(line.strip())
        if not match or match.group(1) in marks:
            continue
        verdict, reason = match.group(2).lower(), match.group(3).replace("|", "\\|")
        marks[match.group(1)] = f"disagree — {reason}" if verdict == "disagree" and reason else verdict
    return marks


def fill_marks(findings: Path, ids: list[str], marks: dict[str, str]) -> None:
    """Fill the `Phase 6` cell of each released row, in the block `release` wrote and nowhere else."""
    text = findings.read_text(encoding="utf-8")
    start = _last_release(text)
    head, tail = text[:start], text[start:]
    lines = []
    for line in tail.split("\n"):
        cells = split_row(line)
        if cells and len(cells) == len(RELEASED_COLUMNS) and cells[0] in ids:
            cells[-1] = marks.get(cells[0], "no answer")
            line = "| " + " | ".join(cells) + " |"
        lines.append(line)
    findings.write_text(head + "\n".join(lines), encoding="utf-8")
    stamp_updated(findings)


# ---------------------------------------------------------------------------
# The loop record, release, and the round
# ---------------------------------------------------------------------------


def record_base() -> Path:
    """The directory the loop records live under, read at call time."""
    state = os.environ.get("XDG_STATE_HOME")
    return (Path(state) if state else Path.home() / ".local" / "state") / "coding-harness" / "stage2"


def record_key(change: str, root: Path) -> str:
    """The record's name: the change and a digest of the resolved repository root.

    Two worktrees may hold the same change folder, and one `release-loop` must not delete the
    other's record or hand it another's state (R-2 of the review-swarm review).
    """
    return f"{change}@{hashlib.sha256(str(root.resolve()).encode('utf-8')).hexdigest()[:8]}"


def record_dir(change: str, root: Path) -> Path:
    """Outside the worktree and outside the git directory. A record under the old key stays where it is."""
    return record_base() / record_key(change, root)


def lock_path(change: str, root: Path) -> Path:
    """The lock beside the record, not inside it: `release-loop` removes the record's directory."""
    return record_base() / f"{record_key(change, root)}.lock"


@contextlib.contextmanager
def holding_key(key: str) -> Iterator[None]:
    """One runner per loop record at a time (R-14 of the review-swarm review), by the record's key.

    Two runners that both read `consumed: []` pay the same members and number the same round twice,
    and the doubled ids then block `repair`. The lock is advisory, held by the open descriptor, and
    a descriptor dies with its process - so a crashed run leaves no lock behind to break the next.
    Supersession holds its own and every selected worktree's lock in one deterministic order, so it
    cannot bypass a normal user of either record (bead coding-harness-e82i, criterion 6).
    """
    path = record_base() / f"{key}.lock"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+") as handle:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise Refused(f"another run holds the loop record `{key}`; one runner at a time") from error
        try:
            yield
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


@contextlib.contextmanager
def holding_record(change: str, root: Path) -> Iterator[None]:
    """The record lock of this worktree's own key."""
    with holding_key(record_key(change, root)):
        yield


@contextlib.contextmanager
def holding_supersession(change: str, root: Path) -> Iterator[None]:
    """Serialize release and supersession across this repository's worktrees."""
    common = os.fsdecode(run_git(root, "rev-parse", "--git-common-dir").stdout).strip()
    common_path = (root / common).resolve()
    digest = hashlib.sha256(str(common_path).encode("utf-8")).hexdigest()[:16]
    path = record_base() / f"supersession-{digest}-{change}.lock"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+") as handle:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            handle.seek(0)
            holder = handle.read().strip() or "unknown worktree"
            raise Refused(f"supersession lock for {change} is held by {holder}; nothing is changed") from error
        try:
            handle.seek(0)
            handle.truncate()
            handle.write(record_key(change, root))
            handle.flush()
            yield
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def read_record(change: str, root: Path) -> str | None:
    path = record_dir(change, root) / "loop.md"
    try:
        if not path.exists():
            return None
        with path.open(encoding="utf-8", newline="") as stream:
            return stream.read()
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(f"the loop record {path} cannot be read.") from error


def _record_lines(record: str) -> list[tuple[str, bool]]:
    """Each line of the record, and whether it is the reviewer's words - not the runner's or the orchestrator's.

    The runner writes a round as its heading, then a table or one statement and, when the answer was not
    only six-cell rows, the note `NOT_ROWS_NOTE` and the rest of the answer as it came. The lines after the
    note, up to the next round heading, are the reviewer's; every other line is the record's own. A line
    of the reviewer is quoted when written, so it cannot become a round heading.
    """
    lines = []
    reviewer = False
    for line in record.splitlines():
        if ROUND_HEADING.match(line):
            reviewer = False
        elif reviewer and FROM_LINE.fullmatch(line):
            # Every reviewer line is quoted, so an unquoted `From <member>:` is the runner's: it closes one
            # member's words and names the next member's (DL-B-3).
            reviewer = False
        elif not reviewer and line.strip() == NOT_ROWS_NOTE:
            lines.append((line, False))
            reviewer = True
            continue
        lines.append((line, reviewer))
    return lines


def marks_a_test(cell: str) -> bool:
    """Whether a `Broke a test` cell says yes or no, a reason after it allowed (bead coding-harness-ll5).

    `yes — <reason>` and `no — <reason>` stand as well as the bare words; only the leading word is
    evaluated, the reason stays in the record for the reader.
    """
    return bool(re.match(r"(yes|no)\b", cell.strip(), re.I))


def record_rows(record: str, *, strict: bool = False) -> list[list[str]]:
    """The loop rows of the record: every table line of its own whose first cell is a loop id.

    Only the record's own lines are read, never the reviewer's words, which are carried as they came: a
    table line the reviewer wrote is not a row the orchestrator has to decide, whatever its first cell says.

    Nine cells are known. A `|` the orchestrator typed into `Status` makes a tenth; the cells between the
    reviewer and the last one are that reason, each pipe escaped. A line with a loop id and fewer cells
    than a row has is not skipped, which would let the release delete it with the record: it is refused,
    by its id. Triage uses `strict` to refuse any non-nine-cell row before editing;
    the compatibility reader for other verbs still accepts typed Status pipes.
    """
    rows = []
    in_table = False
    for line, reviewer in _record_lines(record):
        if reviewer:
            in_table = False
            continue
        cells = split_row(line)
        if strict:
            # Check table syntax before filtering loop IDs: split_row deliberately returns None
            # for missing boundary pipes, which must never hide a damaged runner-owned row.
            first = _PIPE.split(line.strip().lstrip("|"), maxsplit=1)[0].strip()
            table_line = (
                line.lstrip().startswith("|")
                or (in_table and bool(line.strip()))
                or ("|" in line and (LOOP_ID.fullmatch(first) or first == ROW_COLUMNS[0]))
            )
            in_table = bool(table_line)
            if table_line and (cells is None or len(cells) != len(ROW_COLUMNS)):
                count = "missing boundary pipe" if cells is None else f"{len(cells)} cells"
                raise Refused(
                    f"the loop record has a malformed loop row/table line ({count}; "
                    f"{len(ROW_COLUMNS)} cells are needed); mend it, nothing has been written."
                )
        if not cells or not LOOP_ID.fullmatch(cells[0]):
            continue
        if len(cells) < len(ROW_COLUMNS) or (strict and len(cells) != len(ROW_COLUMNS)):
            raise Refused(
                f"the loop record has a line for {cells[0]} that is not a loop row "
                f"({len(cells)} cells; {len(ROW_COLUMNS)} are needed); mend it, nothing has been deleted."
            )
        if (
            len(cells) > len(ROW_COLUMNS)
            and cells[7].strip().lower().startswith(("taken", "fixed"))
            and not marks_a_test(cells[-1])
        ):
            # A cell was inserted before the mark: the joined Status still begins `taken`/`fixed`, and
            # the last cell is no longer `Broke a test`. A Status that carries an escaped-or-typed `|`
            # with a valid mark in the last cell is a legitimate row and stays one (the review of
            # PR #194); only a row whose last cell is no mark has moved the mark out of its column.
            raise Refused(
                f"the loop record has a line for {cells[0]} with {len(cells)} cells whose Status cell "
                f"starts `{cells[7].strip()}` and whose last cell `{cells[-1].strip()}` is no "
                "`Broke a test` mark: the mark has moved out of its column; mend it, nothing has been deleted."
            )
        rows.append([*cells[:7], " \\| ".join(cells[7:-1]), cells[-1]])
    return rows


def undecided(rows: list[list[str]]) -> list[str]:
    """Rows whose Status begins none of `taken`, `fixed` and `rejected`, or such a row without `yes` or `no`.

    A fixed row is decided when its `Broke a test` is filled like a taken one: the orchestrator writes
    the mark after the repair, before the next round or the release (spec, criterion 25).
    """
    waiting = []
    for row in rows:
        status, broke = row[7].lower(), row[8].lower()
        decided = status.startswith("rejected") or (status.startswith(("taken", "fixed")) and marks_a_test(broke))
        if not decided:
            waiting.append(row[0])
    return waiting


def taken_awaiting_refusal(rows: list[list[str]], consequence: str) -> str | None:
    """Raise the refusal for every waiting row except a taken one without its `Broke a test` mark.

    That row is decided and only awaits its repair. Its own refusal is returned, not raised, so the
    caller holds the loop with it unless a consumed ladder names `repair` instead (next-step rule).
    Returns None when no such row waits.
    """
    unmarked = {row[0] for row in rows if row[7].lower().startswith("taken") and not marks_a_test(row[8])}
    full = undecided_refusal(rows, consequence)
    if undecided_refusal([row for row in rows if row[0] not in unmarked], consequence):
        # Another waiting row holds the loop anyway: the refusal names every waiting row, as before.
        raise Refused(full or "")
    return full if unmarked else None


def undecided_refusal(rows: list[list[str]], consequence: str) -> str | None:
    """The refusal that holds the verbs while a row of the record waits, or None when none does.

    An undecided row gets the consequence the caller names. A fixed row whose `Broke a test` is
    neither `yes` nor `no` is decided already: what it waits for is the mark the orchestrator writes
    from the repair run's evidence, so the refusal names that mark instead of asking for a decision
    the row carries (spec, criterion 25).
    """
    waiting = undecided(rows)
    if not waiting:
        return None
    fixed = {row[0] for row in rows if row[7].lower().startswith("fixed")}
    plain = [ident for ident in waiting if ident not in fixed]
    unmarked = [ident for ident in waiting if ident in fixed]
    parts: list[str] = []
    if plain:
        # The values a row may carry are named with the refusal (bead coding-harness-ll5).
        parts.append(
            f"the loop record has undecided rows ({', '.join(plain)}); {consequence} "
            "(`taken — <reason>`, `fixed — <anchor>` or `rejected — <reason>`, and `Broke a test` "
            "`yes`, `no`, `yes — <reason>` or `no — <reason>`)"
        )
    if unmarked:
        parts.append(
            f"the loop record has fixed rows without their `Broke a test` mark ({', '.join(unmarked)}); "
            "write `yes`, `no`, `yes — <reason>` or `no — <reason>` from the repair run's evidence first"
        )
    return "; ".join(parts) + "."


# ---------------------------------------------------------------------------
# Rounds, stops and the run's stage snapshot
# ---------------------------------------------------------------------------


ROUND_ID = re.compile(r"L(\d+)-\d+")


def round_rows(rows: list[list[str]], round_number: int) -> list[list[str]]:
    """The rows of one round, by their `L<n>-` id prefix."""
    prefix = f"L{round_number}-"
    return [row for row in rows if row[0].startswith(prefix)]


def accepted_row(row: list[str]) -> bool:
    """`taken` or `fixed`: a repair preserves the fact that the review accepted the finding (criterion 11).

    A row the repair has marked `fixed` counts like the taken one it was, so repairing a round's row
    neither cleans that round nor cancels the next one (ADR 0017 decision 6, as amended by ADR 0021
    decision 7; ADR 0015's three-round reading is superseded).
    """
    return row[7].lower().startswith(("taken", "fixed"))


# The orchestrator, not a reviewer, sets a decided finding's provenance (bead coding-harness-ywbh): `base`
# for a finding no repair caused, `fix-r<N>` for one that repair round N caused. The repair brake reads it.
ORIGIN_VALUE = re.compile(r"base|fix-r[1-9][0-9]*")
# The one sentence both Origin refusals carry (bead coding-harness-mwzv.14): which command sets the cell,
# and which cells stay a hand edit. The placeholders are literal.
ORIGIN_TRIAGE_HINT = (
    "For a taken row of the loop record, set the cell with "
    "`python3 scripts/stage2.py triage <change> '<row>=<status>' '<reason>' --origin <value>`; "
    "correct any other row's cell (a phase-6 row in `findings.md`, a fixed or marked loop row) by hand."
)


def origin_refusal(
    record: str | None, findings_text: str, *, resolved: list[ResolvedFindingRow] | None = None
) -> str | None:
    """The refusal that holds a verb while an accepted row carries no valid Origin, or None.

    Accepted (`taken` or `fixed`) rows in the loop record and phase-6 table are checked. Released
    history was checked before release and is never re-checked; legacy rows need no backfill.
    A rejected or undecided row needs no provenance.
    Repair supplies its resolved rows, so superseded rows in either source remain exempt.
    The vocabulary is checked, never the causality; the diagnostic names each row, its place and the
    values the orchestrator may write.
    """
    # A re-check supersedes earlier phase-6 blocks, even when the newest block has no rows.
    # Do not change findings_rows: repair targeting and the brake still read their full history.
    heads = list(re.finditer(r"^## Phase 6[^\n]*$", findings_text, re.M))
    if resolved is None:
        _released, phase6 = findings_rows(findings_text[heads[-1].start() :] if heads else "")
        places = (
            ("loop record", record_rows(record) if record is not None else []),
            ("phase-6 table", phase6),
        )
    else:
        # Repair admits only current rows. Retain the shared check's newest-block scope,
        # but never let a superseded row in that block or in the record hold repair.
        newest_line = findings_text.count("\n", 0, heads[-1].start()) if heads else None
        places = (
            ("loop record", [item.cells for item in resolved if item.place == "record"]),
            (
                "phase-6 table",
                [
                    item.cells
                    for item in resolved
                    if item.place == "phase-6" and newest_line is not None and item.line > newest_line
                ],
            ),
        )
    found = [
        f"{row[0]} ({place}, Origin `{row[3]}`)"
        for place, rows in places
        for row in rows
        if accepted_row(row) and not ORIGIN_VALUE.fullmatch(row[3])
    ]
    if not found:
        return None
    return (
        f"accepted rows carry an invalid Origin: {'; '.join(found)}. The orchestrator sets it when it decides "
        "a row: `base` for a finding no repair caused, or `fix-r<N>` (N a positive whole number without a "
        f"leading zero) for a finding that repair round N caused. {ORIGIN_TRIAGE_HINT} "
        "The reviewer's answer stays as it is. Nothing is called, released, repaired or removed."
    )


def target_origin_refusal(
    record: str | None, findings_text: str, *, resolved: list[ResolvedFindingRow] | None = None
) -> str | None:
    """Check only current taken rows, naming their ID and file without back-computing locations."""
    found: list[str] = []
    for item in resolved if resolved is not None else resolve_finding_rows(record, findings_text):
        place, row = item.place, item.cells
        if not row[7].lower().startswith("taken"):
            continue
        origin = row[3].strip()
        if not ORIGIN_VALUE.fullmatch(origin):
            file = "loop.md" if place == "record" else "findings.md"
            found.append(f"{row[0]} ({file}, Origin `{origin}`)")
    if not found:
        return None
    return (
        f"selected repair rows carry an invalid Origin: {'; '.join(found)}. The orchestrator sets it when it "
        "decides a row: `base` for a finding no repair caused, or `fix-r<N>` (N a positive whole number without "
        f"a leading zero) for a finding that repair round N caused. {ORIGIN_TRIAGE_HINT} "
        "The reviewer's answer stays as it is. Nothing is called or repaired."
    )


CUT_LINE = "The diff was cut:"


def cut_rounds(record: str | None) -> list[int]:
    """The numbers of the record's rounds whose diff was cut, in record order.

    A round is bounded by the existing ROUND_HEADING grammar: an incomplete
    heading stays content of the valid round it stands in, or of the preamble, and a record without
    a valid heading keeps its cut marker as bare content, reported for no round.
    """
    if not record:
        return []
    heads = list(ROUND_HEADING.finditer(record))
    if not heads:
        return []
    ends = [head.start() for head in heads[1:]] + [len(record)]
    return [
        int(head.group().split()[2])
        for head, end in zip(heads, ends, strict=True)
        if any(line.startswith(CUT_LINE) for line in record[head.start() : end].splitlines())
    ]


def released_cut_rounds(findings_text: str) -> set[int]:
    """The rounds that every released block of findings.md carries as cut."""
    found: set[int] = set()
    own = False
    for line in findings_text.splitlines():
        if line.startswith("## "):
            own = line.startswith(RELEASE_HEADING)
        elif KEPT_FROM.match(line):
            own = False
        elif own and (match := CUT_ROUNDS_LINE.fullmatch(line)):
            found.update(int(number) for number in match.group(1).split(", "))
    return found


def round_was_cut(record: str | None, round_number: int, findings_text: str = "") -> bool:
    """Whether that round's diff was cut. Such a round cannot end the loop, however clean it reads.

    A member's `No finding.` over a cut diff is a statement about the part it saw; letting it stop the
    loop would certify the change on a diff nobody reviewed in full (P2 of the #191 review). The record
    is deleted by a release, which carries the cut rounds as its own `Cut rounds:` line (O191-2).
    """
    return round_number in cut_rounds(record) or round_number in released_cut_rounds(findings_text)


def clean_round(rows: list[list[str]], round_number: int) -> bool:
    """A completed round is clean when every row is decided and none is accepted (ADR 0021, decision 1).

    No row at all is clean: the swarm answered and nothing was accepted; so is
    a round whose rows were all rejected. A row the repair marked `fixed` keeps
    the round not clean (criterion 11).
    """
    members = round_rows(rows, round_number)
    return not any(accepted_row(row) for row in members) and not undecided(members)


def fix_r_only(rows: list[list[str]], round_number: int) -> bool:
    """Whether the round has an accepted finding and every accepted row's Origin begins `fix-r` (criterion 10)."""
    members = round_rows(rows, round_number)
    took = [row for row in members if accepted_row(row)]
    return bool(took) and all(row[3].startswith("fix-r") for row in took)


def history_rounds(record: str | None, findings_text: str) -> dict[int, list[list[str]]]:
    """Every round's rows, from the record and from every released block (criterion 13).

    The record's rows are read through `record_rows` - the reviewers' words are
    not rows; a release contributes the rows of its block, decided statuses
    included. Round numbers never repeat between record and releases (a release
    deletes the record it counted), so rows merge by their `L<n>-` ids.
    """
    merged: dict[int, list[list[str]]] = {}
    for rows in (
        record_rows(record) if record is not None else [],
        findings_rows(findings_text)[0],
    ):
        for row in rows:
            match = ROUND_ID.fullmatch(row[0])
            if match:
                merged.setdefault(int(match.group(1)), []).append(row)
    return merged


def new_state(root: Path, free: dict) -> dict:
    """The stage snapshot of a fresh run: free selection, Flash swarm, ladder rungs.

    The snapshot pins the run's membership (ADR 0021, decision 9): an edited
    YAML takes effect on fresh runs, never inside this one. The Flash stage
    exists only when it has eligible members - an empty one is skipped without
    a round (decision 5).
    """
    ladder_ids = ladder(root)
    flash = ladder_ids[:FLASH_SIZE]
    return {
        "free": free,
        "paid": {
            "ladder": ladder_ids,
            "flash": flash,
            "rungs": [model for model in ladder_ids if model not in flash],
        },
        "consumed": [],
    }


def lens_order(lenses_run: dict) -> list[str]:
    """The run's lenses in the frozen policy's order; the saved state sorts its keys, so their order says nothing."""
    drawn = lenses_run.get("lens") or {}
    return [lens["id"] for lens in lenses_run["frozen_policy"]["lenses"] if lens["id"] in drawn]


def stages_of(state: dict) -> list[dict]:
    """The run's stages in order.

    A focused run (`lenses_run`, the central `review_loop` declaration) holds
    one stage per lens and then the free round when it is scheduled; the legacy
    order is the free swarm, the Flash swarm, one per remaining rung.
    """
    lenses_run = state.get("lenses_run")
    if lenses_run is not None:
        stages = [
            {"key": f"lens:{lens_id}", "kind": "focused", "members": list(lens["seats"]), "lens": lens_id}
            for lens_id, lens in ((name, lenses_run["lens"][name]) for name in lens_order(lenses_run))
        ]
        free_round = lenses_run.get("free_round") or {}
        if free_round.get("scheduled") and free_round.get("seats"):
            stages.append({"key": "free-round", "kind": "free-round", "members": list(free_round["seats"])})
        return stages
    stages: list[dict] = []
    if state["free"]["selected"] and not state["free"].get("skipped"):
        stages.append({"key": "free", "kind": "free", "members": list(state["free"]["selected"])})
    flash = list(state["paid"]["flash"])
    if flash:
        stages.append({"key": "flash", "kind": "paid-swarm", "members": flash})
    for model in state["paid"]["rungs"]:
        stages.append({"key": f"rung:{model}", "kind": "paid", "members": [model]})
    return stages


def next_stage(state: dict) -> dict | None:
    """The first stage the run has not consumed, or None when the stages are spent."""
    consumed = set(state["consumed"])
    for stage in stages_of(state):
        if stage["key"] not in consumed:
            return stage
    return None


def model_admission_problem(root: Path, entry: dict, model: str) -> str | None:
    """Why the current declaration does not admit this paid model now, or None (next-step rule).

    One check for rungs and Flash members: a model the declaration no longer lists, expired, missing or
    malformed terms, a dated skip, an exclusion, or unread retention or training terms.
    """
    try:
        declared = model_admission.members(entry, "review_ladder")
    except model_admission.DeclarationError as error:
        return str(error)
    if model not in declared:
        return f"the model {model} is not in the current declaration"
    return paid_problem(root, entry, model)


def stage_is_eligible(root: Path, entry: dict | None, state: dict, stage: dict) -> bool:
    """Whether an unconsumed stage can still run under the current declaration.

    A free stage is eligible. A rung is eligible when its model is admitted. A Flash stage stays eligible
    while one member is admitted or an unconsumed, admitted rung outside the stage could replace a failed one.
    An unreadable declaration leaves every stage eligible: the round itself refuses then.
    """
    if stage["kind"] in ("free", "free-round", "focused") or entry is None:
        return True

    def admitted(model: str) -> bool:
        return model_admission_problem(root, entry, model) is None

    if stage["kind"] == "paid":
        return admitted(stage["members"][0])
    if any(admitted(model) for model in stage["members"]):
        return True
    consumed = set(state["consumed"])
    return any(f"rung:{model}" not in consumed and admitted(model) for model in state["paid"]["rungs"])


def passed_over_models(root: Path, entry: dict | None, state: dict) -> list[tuple[str, str]]:
    """Each unconsumed paid model the current declaration does not admit, with its reason, in stage order."""
    if entry is None:
        return []
    consumed = set(state["consumed"])
    named: dict[str, str] = {}
    for stage in stages_of(state):
        if stage["key"] in consumed or stage["kind"] in ("free", "free-round"):
            continue
        for model in stage["members"]:
            problem = model_admission_problem(root, entry, model)
            if problem is not None:
                named.setdefault(model, problem)
    return list(named.items())


def publish_next_step(root: Path, change: str, verb: str, producer: str, row_ids: list[str] | None = None) -> None:
    """Write the run's `next.json` after validation; a failure raises `CallFailed` and names no step."""
    try:
        record = next_step.build(change, verb, producer, clock_now().utc, row_ids)
        next_step.publish(record_dir(change, root), record)
    except (next_step.InvalidNextStep, OSError) as error:
        raise CallFailed(f"the next-step instruction could not be published ({error}); no step is named.") from error


def drop_next_step(root: Path, change: str) -> None:
    """Delete the run's `next.json`; a failed deletion raises `CallFailed` rather than leave stale state."""
    try:
        next_step.invalidate(record_dir(change, root))
    except OSError as error:
        raise CallFailed(f"the previous next-step instruction could not be removed ({error}).") from error


def replace_record(path: Path, text: str) -> None:
    """Write the record whole or not at all: a temporary file in its directory, then an atomic rename
    (`Path.replace`, which is `os.replace`).

    `Path.write_text` truncates first and writes after; a write that fails between the two keeps a
    record cut short, and the record is the only copy of its rounds (DL-A-4 of the deep review). The
    temporary file never outlives a failed write.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(text)
            stream.flush()
            # Reconciliation also replaces findings.md: retain its permissions instead of
            # installing mkstemp's private mode. Fresh external records keep that private mode.
            if path.exists():
                os.fchmod(stream.fileno(), path.stat().st_mode & 0o7777)
            os.fsync(stream.fileno())
        Path(temporary).replace(path)
    except BaseException:
        with contextlib.suppress(OSError):
            Path(temporary).unlink()
        raise


def write_round(change: str, block: str, state: dict, root: Path) -> None:
    """Append the round and pin its stages as consumed in one write (R-6 of the review-swarm review).

    Two writes would leave a window: a crash between them keeps a round whose stage the snapshot does
    not know, and the next call repeats the stage as a new round with new ids - extra paid calls and
    two rounds for one stage. One `replace_record` closes it, for a fresh record too: its heading, its
    intro and the snapshot line before the rounds are part of the same write. The snapshot line is the
    runner's own; `kept_lines` leaves it out, because the release carries it itself (criterion 13).
    """
    path = record_dir(change, root) / "loop.md"
    line = f"{STATE_KEY}{json.dumps(state, sort_keys=True)}"
    text = (
        path.read_text(encoding="utf-8") if path.exists() else f"{RECORD_HEADING}{change}\n\n{RECORD_INTRO}\n{line}\n"
    )
    body = block.strip("\n")
    text = f"{text.rstrip(chr(10))}\n\n{body}\n" if text.strip() else f"{body}\n"
    if STATE_LINE.search(text):
        text = STATE_LINE.sub(lambda _match: line, text, count=1)
    else:
        match = ROUND_HEADING.search(text)
        text = text[: match.start()] + line + "\n\n" + text[match.start() :] if match else text + line + "\n"
    replace_record(path, text)


def read_state(record: str | None, findings_text: str) -> dict | None:
    """The run's stage snapshot: the record's own line first, else the last release's.

    Only the runner's own lines are read - the released block is cut at
    `Kept from the loop record:`, so the reviewers' words are never a snapshot
    (criterion 13). A record without its state line predates the swarms and is
    refused instead of continued with invented stages.
    """
    line: str | None = None
    if record is not None:
        for text, reviewer in _record_lines(record):
            if reviewer:
                continue
            match = STATE_LINE.match(text)
            if match:
                line = match.group(1)
                break
        if line is None:
            raise Refused("the loop record has no Loop state line; it predates the swarms and cannot be continued.")
    else:
        start = _last_release(findings_text)
        if start >= 0:
            block = findings_text[start:]
            cut = KEPT_FROM.search(block)
            if cut:
                block = block[: cut.start()]
            match = STATE_LINE.search(block)
            if match is None:
                # Every release of a record carries the snapshot; a block without it is not the runner's,
                # and reading it as no run would let it end the loop (DL-A-2 of the deep review).
                raise Refused(
                    "the last released block in findings.md carries no Loop state line; the runner writes "
                    "one with every release, so the block is not the runner's and the loop is not continued."
                )
            line = match.group(1)
    if line is None:
        return None
    try:
        state = json.loads(line)
    except ValueError as error:
        raise Refused(f"the run's Loop state line is not readable JSON: {error}") from None
    if (
        not isinstance(state, dict)
        or not isinstance(state.get("free"), dict)
        or not isinstance(state.get("paid"), dict)
        or not isinstance(state.get("consumed"), list)
    ):
        raise Refused("the run's Loop state line does not hold the expected stage snapshot.")
    return state


def persist_run_state(change: str, state: dict, root: Path) -> None:
    """Upsert only the run's Loop state line, without touching any round block.

    The focused run persists decisions between rounds - a drawn roster, a made
    free-round decision, a consumed phase-6 re-check - without a round to write
    them with. One `replace_record` keeps the line and the rounds in one file
    state, the same single-write rule `write_round` follows.
    """
    path = record_dir(change, root) / "loop.md"
    line = f"{STATE_KEY}{json.dumps(state, sort_keys=True)}"
    if path.exists():
        text = path.read_text(encoding="utf-8")
        if STATE_LINE.search(text):
            text = STATE_LINE.sub(lambda _match: line, text, count=1)
        else:
            match = ROUND_HEADING.search(text)
            text = text[: match.start()] + line + "\n\n" + text[match.start() :] if match else text + line + "\n"
        replace_record(path, text)
    else:
        replace_record(path, f"{RECORD_HEADING}{change}\n\n{RECORD_INTRO}\n{line}\n")


def quote_reviewer(text: str) -> str:
    """Preserve reviewer words as Markdown quotes, never as control lines."""
    return "\n".join(line if line.startswith("> ") else "> " + line for line in text.splitlines())


def highest_assigned_round(
    record: str | None, findings_text: str, *, root: Path | None = None, change: str | None = None
) -> int:
    """Highest assigned number from releases, restart floors, records and repository archives."""
    total = 0
    own = False
    for line in findings_text.splitlines():
        if line.startswith("## "):
            own = line.startswith(RELEASE_HEADING)
        elif KEPT_FROM.match(line):
            own = False
        elif own and (match := ROUNDS_LINE.fullmatch(line)):
            total += int(match.group(1))
        elif match := RESTART_LINE.match(line):
            total = max(total, int(match.group(2)))
    if record:
        headings = [int(match.group().split()[2]) for match in ROUND_HEADING.finditer(record)]
        total = max(total + len(headings), max(headings, default=0))
    total = max(total, max(history_rounds(record, findings_text), default=0))
    if root is not None and change is not None:
        total = max(total, archived_round_floor(change, root))
    return total


def rounds_run(record: str | None, findings_text: str) -> int:
    """Highest round in this worktree's current and released history."""
    return highest_assigned_round(record, findings_text)


def kept_lines(record: str) -> str:
    """Everything the record holds that the release does not carry as a row, exactly as it stands.

    Left out: the record's own furniture - its heading, its intro, the round headings, the `Loop state:` line
    (the release carries the snapshot itself, before the kept marker), the tables' header and
    separator - and the loop rows (`record_rows` has them). What is left goes to `findings.md`, because the
    record is deleted afterwards and is the only copy: the runner's own statements, and the reviewer's words
    line by line as they came, blank lines between them included (a heading or a comment that starts with `#`,
    a table line that is no row). The reviewer's words stand apart from the runner's lines by a blank line.
    """
    intro = set(RECORD_INTRO.splitlines())
    furniture = set(render_table(ROW_COLUMNS, []).splitlines())
    segments: list[tuple[bool, list[str]]] = []
    for number, (line, glm) in enumerate(_record_lines(record)):
        if not glm:
            cells = split_row(line)
            if (
                not line.strip()
                or line in intro
                or line.strip() in furniture
                or ROUND_HEADING.match(line)
                or STATE_LINE.match(line)
                or (number == 0 and line.startswith(RECORD_HEADING))
                or (cells and LOOP_ID.fullmatch(cells[0]))
            ):
                continue
        if not segments or segments[-1][0] != glm:
            segments.append((glm, []))
        segments[-1][1].append(line)
    kept = []
    for glm, lines in segments:
        while glm and lines and not lines[0].strip():
            lines.pop(0)
        while glm and lines and not lines[-1].strip():
            lines.pop()
        if lines:
            kept.append("\n".join(lines))
    return "\n\n".join(kept)


def release_block(record: str, text: str) -> str:
    """Render one released record, including a boundary for crash-time reconciliation."""
    rows = record_rows(record)
    state = read_state(record, text)
    released, _ = findings_rows(text)
    verdicts = {row[0]: row[-1] for row in released}
    block = [
        f"{RELEASE_HEADING} {today()}",
        render_table(RELEASED_COLUMNS, [[*row, verdicts.get(row[0], "—")] for row in rows]),
    ]
    if not rows:
        block.append("No loop row was reported.")
    block.append(f"Rounds run: {len(ROUND_HEADING.findall(record))}")
    block.append(f"{DIGEST_KEY}{record_digest(record)}")
    block.append(f"Record identity: {record_identity(record)}")
    cut = cut_rounds(record)
    if cut:
        block.append(f"Cut rounds: {', '.join(str(number) for number in cut)}")
    if state is not None:
        # The snapshot travels as the block's own line, before the kept words:
        # a continued run reads its stages from here, never from the reviewers'
        # text (criterion 13).
        block.append(f"{STATE_KEY}{json.dumps(state, sort_keys=True)}")
    kept = kept_lines(record)
    if kept:
        block.append(f"Kept from the loop record:\n\n{quote_reviewer(kept)}")
    block.append(RELEASE_END)
    return "\n\n".join(block)


def released_overlap_refusal(record: str, text: str) -> str | None:
    """Refuse a record whose rows or rounds still stand in released history."""
    released, _ = findings_rows(text)
    overlap = {row[0] for row in record_rows(record)} & {row[0] for row in released}
    released_rounds = rounds_run(None, text)
    old_rounds = [
        heading.split()[2] for heading in ROUND_HEADING.findall(record) if int(heading.split()[2]) <= released_rounds
    ]
    if not (overlap or old_rounds):
        return None
    identifiers = []
    if overlap:
        identifiers.append("row ids: " + ", ".join(sorted(overlap)))
    if old_rounds:
        identifiers.append("round ids: " + ", ".join(old_rounds))
    remedy = "the maintainer must reconcile the extended record."
    if released_digest(text) == record_digest(record):
        remedy = "run release-loop again: it appends nothing and removes the remnant already released."
    return (
        "the loop record overlaps rounds already released ("
        + "; ".join(identifiers)
        + "); nothing is appended or removed; "
        + remedy
    )


def superseded_by(root: Path, change: str, after_round: int | None = None) -> str | None:
    """Recognize an archive confirmed by the superseder's accounting line."""
    own = record_key(change, root)
    base = record_base().parent / ARCHIVE_DIR_NAME
    if not base.is_dir():
        return None
    try:
        listing = _git_output(root, "worktree", "list", "--porcelain")
    except Refused:
        return None
    worktrees = [Path(line[9:]) for line in listing.splitlines() if line.startswith("worktree ")]
    for archive in sorted(base.iterdir(), reverse=True):
        if archive.name.startswith(STAGING_PREFIX) or not (archive / own / "loop.md").is_file():
            continue
        try:
            if after_round is not None:
                archived_record = (archive / own / "loop.md").read_text(encoding="utf-8")
                rounds = [int(m.group(1)) for m in re.finditer(r"^## Round (\d+) —", archived_record, re.M)]
                if not rounds or max(rounds) <= after_round:
                    continue
            manifest = json.loads((archive / MANIFEST_NAME).read_text(encoding="utf-8"))
            superseder = manifest["superseder"]
            if manifest["change"] != change or own not in manifest["keys"]:
                continue
            for worktree in worktrees:
                if record_key(change, worktree) != superseder:
                    continue
                try:
                    text = _git_output(worktree, "show", f"HEAD:plans/changes/{change}/findings.md")
                except Refused:
                    continue
                needle = f"{ARCHIVE_PATH_FORM}/{archive.name}/{own}"
                if any(needle in match.group(3) for match in SUPERSEDED_RESTART_LINE.finditer(text)):
                    findings = folder_of(root, change) / "findings.md"
                    current_text = findings.read_text(encoding="utf-8") if findings.exists() else ""
                    calls = [line for line in current_text.splitlines() if LOOP_AUDIT_LINE.match(line)]
                    previous = manifest.get("audit_calls", {}).get(own)
                    if (
                        previous is None or calls[: len(previous)] != previous or len(calls) > len(previous)
                    ) and pending_audit_calls(current_text):
                        return None
                    return superseder
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return None


def release(root: Path, change: str) -> list[list[str]]:
    with holding_supersession(change, root):
        rows = _release_locked(root, change)
        # A successful release ends the instruction even when the record was gone already.
        drop_next_step(root, change)
    return rows


def _release_locked(root: Path, change: str) -> list[list[str]]:
    """The loop rows into findings.md, after the phase-6 verdict. Returns the rows released."""
    findings = folder_of(root, change) / "findings.md"
    text = findings.read_text(encoding="utf-8") if findings.exists() else ""
    record = read_record(change, root)
    # Before the reconciliation branch too: it rewrites findings.md and removes the record.
    refusal = origin_refusal(record, text)
    if refusal:
        raise Refused(refusal)
    if record is not None and (
        released_digest(text) == record_digest(record) or matches_released_identity(record, text)
    ):
        # The block stands already: a run stopped between the append and the removal (DL-A-3 of the
        # deep review). Appending it again would count its rounds twice and double its ids.
        if released_digest(text) != record_digest(record):
            # Repair may have changed Status cells; stage retirement also changes the snapshot and
            # retained explanation. Reconcile the existing block atomically before deleting its copy.
            start = _last_release(text)
            end = text.find("\n" + RELEASE_END, start)
            if end < 0:
                raise Refused("the released block has no record boundary; nothing is removed.")
            end += len("\n" + RELEASE_END)
            block = release_block(record, text)
            heading = text[start:].splitlines()[0]
            block = heading + "\n" + block.split("\n", 1)[1]
            replace_record(findings, text[:start] + block + text[end:])
            stamp_updated(findings)
        remove_loop_record(record_dir(change, root))
        rows = record_rows(record)
        print(
            f"release-loop: the record was released already ({record_digest(record)}); nothing is appended, "
            "the record is removed"
        )
        return rows
    if record is None:
        refusal = superseded_release_refusal(change, text)
        # Only an archive with a round after this restart can supersede the new run.
        superseder = superseded_by(root, change, restart_floor(text) if refusal else None)
        if superseder:
            line = f"Loop rows: superseded by {superseder}"
            if line not in text:
                append(findings, line)
            return []
        if refusal:
            raise Refused(refusal)
        refusal = lost_record_refusal(change, root, text)
        if refusal:
            raise Refused(refusal)
    # A record's rows need a verdict of their own: one after the last release and the last restart
    # (ADR 0021, restart amendment; DL-A-7 of the deep review).
    floor = max(_last_release(text), _last_restart(text), 0) if record is not None else 0
    if not VERDICT_LINE.search(text, floor):
        near = VERDICT_START.search(text, floor)
        if floor:
            raise Refused(
                "findings.md has no phase-6 verdict line after the last release or restart; the rows of "
                "this run are released after a phase-6 verdict of their own; nothing is released."
            )
        if near:
            raise Refused(
                f"findings.md has a line that starts like the phase-6 verdict but does not have the form "
                f"`Phase 6 verdict: <reviewer> <session>, <date>` (<date> as YYYY-MM-DD, last on the line; `pending` is no reviewer): "
                f"`{near.group(0).strip()}`; nothing is released."
            )
        raise Refused("findings.md has no phase-6 verdict line; nothing is released.")
    if record is None:
        # The runner's own lines stand at a line start; a block's quote of either line is not one (criterion 12).
        if not (NO_LOOP.search(text) or RELEASE_LINE.search(text)):
            append(findings, NO_LOOP_LINE)
        return []
    rows = record_rows(record)
    refusal = released_overlap_refusal(record, text)
    if refusal:
        raise Refused(refusal)
    refusal = undecided_refusal(rows, "nothing is released")
    if refusal:
        raise Refused(refusal)
    append(findings, release_block(record, text))
    remove_loop_record(record_dir(change, root))
    print(f"release-loop: {len(rows)} loop rows appended to {findings.relative_to(root)}")
    return rows


def remove_loop_record(directory: Path) -> None:
    """Delete the review loop's record, never the phase-1 research files beside it (deep review RS-2-1).

    The change's record directory also holds the research state store (`research/`, with the lock a running
    research run holds) and research preparation's receipt and probe audits (`research-*`). Deleting those
    would lose the reusable results of an interrupted run and let a second run take a fresh lock while the
    first still holds the old one. The focused run's phase-6 budget (`phase6.json`) stays too: the first
    review releases the record, and every later re-check still reads the spent budget (criterion 15). The
    directory goes only when nothing else is left in it.
    """
    for entry in directory.iterdir():
        if entry.name == "research" or entry.name.startswith("research-"):
            continue
        if entry.name in (stage2_review_lenses.PHASE6_STORE, stage2_review_lenses.LINKS_STORE):
            # The phase-6 mechanism links (criterion 16) are recorded after the release too.
            continue
        if entry.is_dir() and not entry.is_symlink():
            shutil.rmtree(entry)
        else:
            entry.unlink()
    with contextlib.suppress(OSError):
        directory.rmdir()


def retire_stage(root: Path, change: str, model: str, reason: str) -> None:
    """Retire the stage `model` belongs to, and let the loop continue (R-1 of the review-swarm review).

    A stage whose model keeps failing had no way out: the snapshot pins the stages, `prepare-loop`
    refuses while a record exists, `release-loop` needs the phase-6 verdict, and no verb skipped a
    stage. The only escape was deleting `loop.md` by hand. The maintainer's decision (bead
    coding-harness-tex, 2026-10-20): an explicit command retires it - the stage is consumed, the
    reason lands in the record, and every round row stays as it is.
    """
    reason = reason.strip()
    if not reason:
        raise Refused("--stage-failed needs a non-empty --reason: what the maintainer decided must be readable.")
    findings_path = folder_of(root, change) / "findings.md"
    findings_text = findings_path.read_text(encoding="utf-8") if findings_path.exists() else ""
    record = read_record(change, root)
    if record is None:
        refusal = lost_record_refusal(change, root, findings_text)
        if refusal:
            raise Refused(refusal)
    if record is None and not findings_text:
        raise Refused(
            f"there is no loop record for {change} and no released block; nothing can be retired."
            + foreign_record_refusal(change, root)
        )
    # After `release-loop` the snapshot lives in findings.md while loop.md is gone: a continued run
    # whose next stage fails every member writes no new record, and this is exactly the run the
    # command must unblock (the review of PR #198).
    # A restarted loop has no snapshot of its own until its first round; the old run's stages are spent.
    state = None if restarted_fresh(record, findings_text) else read_state(record, findings_text)
    if state is None:
        raise Refused(
            "the loop record carries no stage snapshot; nothing can be retired."
            + (foreign_record_refusal(change, root) if record is None else "")
        )
    stage = next((item for item in stages_of(state) if model in item["members"]), None)
    if stage is None:
        raise Refused(
            f"no stage of this run names {model}; the stages are "
            f"{', '.join(item['key'] for item in stages_of(state)) or 'none'}."
        )
    if stage["key"] in state["consumed"]:
        raise Refused(f"the stage {stage['key']} is consumed already; nothing is retired.")
    block = "\n\n".join(
        [
            f"## Stage failed — {stage['key']} ({model})",
            quote_reviewer(reason),
            "The stage is retired by the maintainer: no round of it counts, and the loop continues with "
            "the next stage.",
        ]
    )
    # The round and the consumption in one write, as for a finished round (R-6).
    state["consumed"] = [*state["consumed"], stage["key"]]
    write_round(change, block, state, root)
    drop_next_step(root, change)
    print(f"release-loop: stage {stage['key']} retired ({model}); the reason is in the loop record.")


def restart_loop(root: Path, change: str, reason: str) -> None:
    """Restart a completed loop on the maintainer's request (ADR 0021, restart amendment; bead coding-harness-0xjr).

    Decision 9 still holds for everything an agent, a release or an edited configuration could reset. Only
    this command restarts, and only with a reason: one line in findings.md, every earlier round, row,
    snapshot and release left as it stands. The next `review-loop` is a fresh run whose round numbers
    continue, so no row id repeats.
    """
    # One line: a pasted reason must not become a heading, a row or a state line (O198-1).
    reason = " ".join(reason.split())
    if not reason:
        raise Refused("--restart needs a non-empty --reason: the maintainer's request must be readable.")
    if read_record(change, root) is not None:
        raise Refused("a loop record exists; release the running loop first, after its phase-6 verdict.")
    # Another worktree's active record stays private (criterion 9); a plain restart here would number
    # the fresh run without accounting for the run that still stands there (criterion 13).
    other, unreadable = classified_foreign_records(change, root)
    active = sorted(set(other + unreadable))
    if active:
        raise Refused(
            f"another worktree holds the loop record of {change} under "
            + ", ".join(f"`{key}`" for key in active)
            + "; a plain restart would leave that run unaccounted. Supersede it first: "
            "`release-loop <change> --restart --supersedes <key> --reason <text>`, naming every active key."
        )
    findings_path = folder_of(root, change) / "findings.md"
    text = findings_path.read_text(encoding="utf-8") if findings_path.exists() else ""
    last = highest_assigned_round(None, text, root=root, change=change)
    if not last:
        refusal = lost_record_refusal(change, root, text)
        if refusal:
            raise Refused(
                refusal + " If the record is genuinely lost, account for the stale audit lines in findings.md "
                "by hand before retrying."
            )
        raise Refused(f"{change} has no completed loop round; a fresh review-loop needs no restart.")
    if restarted_fresh(None, text):
        raise Refused("the loop is already restarted and no round has run since; nothing is written.")
    if reason.startswith(SUPERSEDED_CLAUSE + " ") or reason == SUPERSEDED_CLAUSE:
        reason = "reason: " + reason
    append(findings_path, f"Loop restarted: {today()} after round {last} — {reason}")
    drop_next_step(root, change)
    print(f"release-loop: the loop of {change} restarts after round {last}; the next review-loop is a fresh run.")


def archived_round_floor(change: str, root: Path) -> int:
    """Highest round assigned in finalized archives for this change."""
    base = record_base().parent / ARCHIVE_DIR_NAME
    highest = 0
    if not base.is_dir():
        return highest
    owners = record_keys_of_worktrees(change, root)
    for archive in base.iterdir():
        if not archive.is_dir() or not any(archive.name.startswith(f"{owner}@") for owner in owners):
            continue
        try:
            manifest = json.loads((archive / MANIFEST_NAME).read_text(encoding="utf-8"))
            if manifest["change"] != change:
                continue
            for key in manifest["keys"]:
                if re.fullmatch(rf"{re.escape(change)}@[0-9a-f]{{8}}", key) is None:
                    raise ValueError("invalid archive key")
                record = (archive / key / "loop.md").read_text(encoding="utf-8")
                highest = max(highest, *(int(m.group().split()[2]) for m in ROUND_HEADING.finditer(record)), 0)
        except (OSError, ValueError, KeyError, TypeError) as error:
            raise Refused(
                f"cannot read supersession archive `{archive}` to establish the restart floor: {error}; "
                "restore the archive from a known-good backup before retrying."
            ) from error
    return highest


def _supersession_archive_name(archive_base: Path, change: str, digest: str) -> str:
    """A unique archive directory name: `<change>@<superseding digest>@<UTC timestamp>`."""
    stamp = clock_now().utc.strftime("%Y-%m-%dT%H-%M-%SZ")
    for counter in range(1, 100):
        name = f"{change}@{digest}@{stamp}" + (f"-{counter}" if counter > 1 else "")
        if not (archive_base / name).exists() and not (archive_base / f"{STAGING_PREFIX}{name}").exists():
            return name
    raise Refused(f"no unique archive name under {archive_base} for {change}; clean the superseded archives first.")


def _write_supersession_manifest(
    staging: Path, change: str, superseder: str, keys: list[str], audit_calls: dict | None = None
) -> None:
    """The staged archive's manifest, written before the first move: the complete key set and the
    superseding worktree key. A retry matches it before it moves or accounts anything, so only the
    superseding worktree completes its own key set (criterion 7)."""
    manifest = {"change": change, "superseder": superseder, "keys": sorted(keys)}
    if audit_calls is not None:
        manifest["audit_calls"] = audit_calls
    replace_record(
        staging / MANIFEST_NAME,
        json.dumps(manifest, sort_keys=True, indent=2) + "\n",
    )


def _supersession_resumes(
    change: str, superseder: str, keys: list[str], archive_base: Path, worktrees: dict[str, Path]
) -> dict | None:
    """The staged or archived supersession of this worktree whose key set is exactly `keys`.

    Only a manifest of the same change, the same superseding worktree key and the same complete key
    set resumes; anything else is another worktree's work, or a supersession whose key set changed,
    and neither is completed here (criterion 7; coding-harness-0aht follows the rest up).
    """
    found = []
    if not archive_base.is_dir():
        return None
    for entry in sorted(archive_base.iterdir()):
        staging = entry.name.startswith(STAGING_PREFIX)
        name = entry.name[len(STAGING_PREFIX) :] if staging else entry.name
        if not name.startswith(f"{change}@"):
            continue
        owner = next((key for key in worktrees if name.startswith(f"{key}@")), None)
        if owner is None:
            continue
        try:
            manifest = json.loads((entry / MANIFEST_NAME).read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            if staging and owner != superseder:
                raise Refused(
                    f"unfinished supersession by {owner} has an unreadable manifest; nothing is changed"
                ) from error
            if staging and owner == superseder:
                if entry.is_dir() and not any(entry.iterdir()):
                    found.append({"path": entry, "staging": True, "empty": True})
                    continue
                raise Refused(f"staged supersession manifest cannot be read at `{entry}`: {error}") from error
            continue
        if isinstance(manifest, dict) and manifest.get("change") == change and owner != superseder:
            if staging:
                raise Refused(f"unfinished supersession is held by {owner}; nothing is changed")
            findings = worktrees[owner] / "plans" / "changes" / change / "findings.md"
            text = findings.read_text(encoding="utf-8") if findings.exists() else ""
            needle = f"{ARCHIVE_PATH_FORM}/{entry.name}/"
            if not any(needle in match.group(3) for match in SUPERSEDED_RESTART_LINE.finditer(text)):
                try:
                    committed = _git_output(worktrees[owner], "show", f"HEAD:plans/changes/{change}/findings.md")
                except Refused:
                    committed = ""
                if not any(needle in match.group(3) for match in SUPERSEDED_RESTART_LINE.finditer(committed)):
                    raise Refused(f"unfinished supersession is held by {owner}; nothing is changed")
        if (
            staging
            and isinstance(manifest, dict)
            and manifest.get("change") == change
            and manifest.get("superseder") == superseder
            and manifest.get("keys") != sorted(keys)
        ):
            raise Refused(
                "unfinished supersession requires its complete key set: " + ", ".join(manifest.get("keys", []))
            )
        if (
            isinstance(manifest, dict)
            and manifest.get("change") == change
            and manifest.get("superseder") == superseder
            and manifest.get("keys") == sorted(keys)
        ):
            found.append({"path": entry, "staging": staging})
    if not found:
        return None
    # Unfinished work first, then the newest archive: only one can exist for one key set.
    found.sort(key=lambda item: (item["staging"], str(item["path"])))
    return found[-1]


def _move_archive_entry(source: Path, target: Path) -> None:
    """One record-directory entry into the staging archive; the seam an interrupted write fails at."""
    shutil.move(str(source), str(target))


def _supersede_accounting_line(
    keys: list[str],
    rounds: dict[str, list[int]],
    archive_name: str,
    highest: int,
    pending: int,
    reason: str,
) -> str:
    """The one accounting line: every key, its round-number range, its archive subdirectory in the
    state-relative form, the pending audit calls since the last release or restart, and the reason.
    The tail begins with the fixed `superseded record` clause (criterion 11), and the round N is the
    highest round ever assigned."""
    parts = []
    for key in keys:
        numbers = rounds.get(key) or []
        span = f"{min(numbers)}–{max(numbers)}" if numbers else "0"
        parts.append(f"{key} (rounds {span}, archived at {ARCHIVE_PATH_FORM}/{archive_name}/{key})")
    return (
        f"Loop restarted: {today()} after round {highest} — {SUPERSEDED_CLAUSE} "
        + ", ".join(parts)
        + f", audit calls {pending} — {reason}"
    )


def supersede_loop(root: Path, change: str, keys: list[str], reason: str) -> None:
    with holding_supersession(change, root):
        _supersede_loop_locked(root, change, keys, reason)


def _supersede_loop_locked(root: Path, change: str, keys: list[str], reason: str) -> None:
    """Archive another worktree's loop record and restart the loop here (bead coding-harness-e82i).

    The maintainer repeats `--supersedes <key>` for every active other-worktree key a refusal names.
    Every selected record is read only under its lock, moved whole - everything a release would
    delete, `availability.json` included, never the research siblings - into one unique archive
    directory beside the records, and accounted for in one `Loop restarted:` line. The next
    `review-loop` here is a fresh run whose rounds continue after the highest round ever assigned; the
    old key can no longer continue the archived record.
    """
    reason = " ".join(reason.split())
    if not reason:
        raise Refused("--supersedes needs a non-empty --reason: the maintainer's request must be readable.")
    keys = sorted(set(keys))
    current = record_key(change, root)
    base = record_base()
    archive_base = base.parent / ARCHIVE_DIR_NAME
    listed = set(record_keys_of_worktrees(change, root))
    for key in keys:
        if re.fullmatch(rf"{re.escape(change)}@[0-9a-f]{{8}}", key) is None:
            raise Refused(
                f"`{key}` is no record key of {change}: a key is `<change>@<digest>`, as the refusals name them."
            )
        if key == current:
            raise Refused(f"`{key}` is this worktree's own record key; supersession takes another worktree's key.")
        if key not in listed:
            raise Refused(
                f"`{key}` names no worktree of this repository (`git worktree list`); the record of a removed "
                "worktree or of another repository is not superseded."
            )
        if (base / key).is_symlink():
            raise Refused(f"the record directory of `{key}` is a symlink; supersession takes a real record directory.")
    listing = _git_output(root, "worktree", "list", "--porcelain")
    worktrees = {
        record_key(change, Path(line[9:])): Path(line[9:])
        for line in listing.splitlines()
        if line.startswith("worktree ")
    }
    resume = _supersession_resumes(change, current, keys, archive_base, worktrees)
    if resume is not None and resume.get("empty"):
        # Before the manifest exists no records have moved; validate the complete active set.
        refusal = _supersede_request_refusal(change, root, keys, None)
        if refusal:
            raise Refused(refusal)
    refusal = _supersede_request_refusal(change, root, keys, resume)
    if refusal:
        raise Refused(refusal)
    with contextlib.ExitStack() as stack:
        for key in sorted({current, *listed}):
            stack.enter_context(holding_key(key))
        if set(record_keys_of_worktrees(change, root)) != listed:
            raise Refused("the worktree key set changed during supersession; retry with the complete set.")
        # Re-checked under the locks: the first discovery ran before any of them was held.
        refusal = _supersede_request_refusal(change, root, keys, resume, require_current_free=True)
        if refusal:
            raise Refused(refusal)
        if resume is not None and resume["staging"]:
            for key in keys:
                if (resume["path"] / key / "loop.md").exists() and (base / key / "loop.md").exists():
                    raise Refused(f"`{key}` became active again during supersession; staged record is preserved.")
        records: dict[str, str] = {}
        for key in keys:
            if key not in other_record_keys(change, root):
                continue  # moved by the interrupted attempt this retry completes; nothing to read
            try:
                if (base / key).is_symlink() or (base / key / "loop.md").is_symlink():
                    raise OSError("symlinked record")
                records[key] = (base / key / "loop.md").read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as error:
                raise Refused(
                    f"the loop record of `{key}` cannot be read; nothing is superseded or archived."
                ) from error
        if resume is not None and resume.get("empty"):
            refusal = _supersede_request_refusal(change, root, keys, None, require_current_free=True)
            if refusal:
                raise Refused(refusal)
            resume["path"].rmdir()
            print("release-loop: removed empty interrupted staging directory; restarting supersession.")
            resume = None
        findings_path = folder_of(root, change) / "findings.md"
        text = findings_path.read_text(encoding="utf-8") if findings_path.exists() else ""
        pending = pending_audit_calls(text)
        if resume is not None and not resume["staging"] and not records:
            # Nothing named is active any more: the archive is complete and only the line may be
            # missing. An active record at a key an older archive holds is a new run there, and gets
            # its own archive below.
            archive_dir = resume["path"]
        else:
            if resume is not None and resume["staging"]:
                staging = resume["path"]
            else:
                archive_name = _supersession_archive_name(archive_base, change, current.split("@", 1)[1])
                staging = archive_base / f"{STAGING_PREFIX}{archive_name}"
            try:
                if resume is None or not resume["staging"]:
                    archive_base.mkdir(parents=True, exist_ok=True)
                    listing = _git_output(root, "worktree", "list", "--porcelain")
                    snapshots = {}
                    for line in listing.splitlines():
                        if line.startswith("worktree "):
                            worktree = Path(line[9:])
                            key = record_key(change, worktree)
                            if key in keys:
                                path = worktree / "plans" / "changes" / change / "findings.md"
                                source = path.read_text(encoding="utf-8") if path.exists() else ""
                                snapshots[key] = [line for line in source.splitlines() if LOOP_AUDIT_LINE.match(line)]
                    # Unpublished directories are ignored on retry, even if a killed process
                    # leaves one behind. Publish the complete manifest before moving records.
                    with tempfile.TemporaryDirectory(prefix=".preparing-", dir=archive_base) as temporary:
                        prepared = Path(temporary)
                        _write_supersession_manifest(prepared, change, current, keys, snapshots)
                        prepared.rename(staging)
                for key in keys:
                    source = base / key
                    target = staging / key
                    if source.is_dir():
                        target.mkdir(parents=True, exist_ok=True)
                        for entry in sorted(source.iterdir()):
                            if entry.name == "research" or entry.name.startswith("research-"):
                                continue  # research state stays at its own key, changed by nothing (criterion 8)
                            _move_archive_entry(entry, target / entry.name)
                        if not any(source.iterdir()):
                            source.rmdir()
                    elif not target.exists():
                        raise Refused(
                            f"the record directory of `{key}` is gone and the staging carries no copy of it; this "
                            "interrupted supersession cannot be completed (coding-harness-0aht follows it up)."
                        )
                archive_dir = archive_base / staging.name[len(STAGING_PREFIX) :]
                if archive_dir.exists():
                    raise Refused(f"the archive directory `{archive_dir.name}` stands already; nothing is moved again.")
                staging.rename(archive_dir)  # finalized before any accounting line (criterion 7)
            except OSError as error:
                raise CallFailed(
                    f"the archive could not be completed ({error}); the staged archive stands; repeat the "
                    "command with the same keys to complete it."
                ) from error
        # The accounting is truthful on a retry too: a key the archive already holds reports the
        # rounds of its archived record, the same facts the interrupted attempt would have written.
        for key in keys:
            if key in records:
                continue
            archived = archive_dir / key / "loop.md"
            try:
                records[key] = archived.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as error:
                raise Refused(
                    f"the archived record of `{key}` cannot be read at `{archived}`; the accounting line "
                    "would misstate its rounds, so nothing is written."
                ) from error
        rounds = {
            key: [int(match.group().split()[2]) for match in ROUND_HEADING.finditer(record)]
            for key, record in records.items()
        }
        highest = max(
            highest_assigned_round(None, text, root=root, change=change),
            max((max(numbers) for numbers in rounds.values() if numbers), default=0),
        )
        line = _supersede_accounting_line(keys, rounds, archive_dir.name, highest, pending, reason)
        matched = any(
            f"{ARCHIVE_PATH_FORM}/{archive_dir.name}/" in match.group(3)
            for match in SUPERSEDED_RESTART_LINE.finditer(text)
        )
        if not matched:  # the line is matched to its archive by the directory name (criterion 16)
            try:
                append(findings_path, line)
            except OSError as error:
                raise CallFailed(
                    f"the accounting line could not be written ({error}); the archive stands; repeat the "
                    "command with the same keys to complete it."
                ) from error
        drop_next_step(root, change)
        print(
            f"release-loop: the loop of {change} restarts after round {highest}; the next review-loop is a fresh run."
        )


def _supersede_request_refusal(
    change: str, root: Path, keys: list[str], resume: dict | None, require_current_free: bool = False
) -> str | None:
    """Why the supersession request cannot run, or None. Read-only: it changes nothing, so the
    pre-lock call and the re-check under the locks share one body."""
    active = other_record_keys(change, root)
    for key in keys:
        if key not in active and resume is None:
            return (
                f"`{key}` has no active loop record at `{record_base() / key / 'loop.md'}`; supersession takes "
                "an active record, or completes an interrupted archive of this worktree's own supersession "
                "when the exact key set is named again."
            )
    missing_named = [key for key in active if key not in keys]
    if missing_named:
        return (
            f"supersession takes every active other-worktree key of {change} at once; also name "
            + ", ".join(f"`{key}`" for key in missing_named)
            + "."
        )
    if require_current_free and read_record(change, root) is not None:
        return "a loop record exists in this worktree; release it first, after its phase-6 verdict."
    return None


def release_loop(
    root: Path,
    change: str,
    stage_failed: str | None = None,
    reason: str | None = None,
    restart: bool = False,
    supersedes: list[str] | None = None,
) -> None:
    if restart:
        if stage_failed is not None:
            raise Refused("--restart and --stage-failed exclude each other; nothing is written.")
        if supersedes:
            supersede_loop(root, change, supersedes, reason or "")
            return
        restart_loop(root, change, reason or "")
        return
    if supersedes:
        raise Refused("--supersedes belongs to --restart; nothing is superseded.")
    if stage_failed is not None:
        retire_stage(root, change, stage_failed, reason or "")
        return
    if reason is not None:
        raise Refused("--reason belongs to --stage-failed or --restart; nothing is released.")
    release(root, change)


def git_error_text(text: str) -> str:
    """Join every non-empty line of git's diagnostic without truncating its reason."""
    return " ".join(line.strip() for line in text.splitlines() if line.strip())


def _git_output(
    root: Path,
    *args: str,
    allow: dict[int, str] | None = None,
    env: dict[str, str] | None = None,
    stdin: str | None = None,
    preserve_newlines: bool = False,
) -> str:
    try:
        done = run_git(
            root,
            *args,
            env=env,
            stdin=os.fsencode(stdin) if preserve_newlines and stdin is not None else stdin,
            text=not preserve_newlines,
            errors=None if preserve_newlines else "replace",
            allow=allow,
        )
    except subprocess.TimeoutExpired as error:
        raise Refused(f"git {args[0]} did not finish within {GIT_SECONDS // 60} minutes") from error
    return os.fsdecode(done.stdout)


def change_diff(root: Path, *, renames: bool = True) -> str:
    """The diff against the merge base with origin/main, uncommitted and untracked files included.

    Without `renames` every file has a section of its own, so a filter that drops one file's section
    never takes another file's hunks with it.
    """
    base = _merge_base(root)
    flags = ["--no-color", "--no-ext-diff", "--no-textconv", *DIFF_PREFIX_FLAGS]
    if not renames:
        flags.append("--no-renames")
    parts = [_git_output(root, "diff", *flags, base)]
    untracked = _git_output(root, "ls-files", "-z", "--others", "--exclude-standard").split("\0")
    for path in filter(None, untracked):
        parts.append(_git_output(root, "diff", *flags, "--no-index", "--", "/dev/null", path, allow={1: r""}))
    return "".join(parts)


_QUOTED_SIDE = r'"(?:\\.|[^"\\])*"'
_C_ESCAPE = re.compile(rb"\\([0-7]{3}|.)")
_C_ESCAPES = {b"a": b"\a", b"b": b"\b", b"f": b"\f", b"n": b"\n", b"r": b"\r", b"t": b"\t", b"v": b"\v"}


def _unquote_diff_side(side: str) -> str:
    """One side of a `diff --git` header without the quotes and C escapes git adds (`core.quotePath`)."""
    if len(side) < 2 or not (side.startswith('"') and side.endswith('"')):
        return side
    raw = _C_ESCAPE.sub(
        lambda found: bytes([int(found[1], 8)]) if len(found[1]) == 3 else _C_ESCAPES.get(found[1], found[1]),
        side[1:-1].encode("utf-8", "surrogateescape"),
    )
    return raw.decode("utf-8", "surrogateescape")


def _diff_header_paths(header: str) -> list[str]:
    """The two paths a `diff --git` header names, unquoted and uncut.

    Unquoted paths may hold spaces. The same path on both sides splits exactly in the middle; only a
    rename or copy, which names two paths, falls back to the last ` b/`.
    """
    if header.startswith('"'):
        matched = re.fullmatch(rf"({_QUOTED_SIDE}) (.*)", header)
        sides = matched.groups() if matched else ()
    elif header.endswith('"'):
        matched = re.fullmatch(rf"(.*?) ({_QUOTED_SIDE})", header)
        sides = matched.groups() if matched else ()
    else:
        middle = len(header) // 2
        sides = (header[:middle], header[middle + 1 :])
        if header[middle : middle + 1] != " " or sides[0][2:] != sides[1][2:]:
            matched = re.fullmatch(r"(a/.*) (b/.*)", header)
            sides = matched.groups() if matched else ()
    paths = [_unquote_diff_side(side) for side in sides]
    if len(paths) != 2 or not (paths[0].startswith("a/") and paths[1].startswith("b/")):
        return []
    return [path[2:] for path in paths]


def drop_evidence_files(diff: str) -> str:
    """The diff with every evidence sidecar's whole file section removed (criterion 19).

    Research evidence never travels to a paid review: its hunks leave the diff before any bound is
    applied, so a publication can neither occupy the review prompt nor push another eligible change's
    lines out of it. Sections split on the `diff --git ` line starts; the header's a/ and b/ paths
    decide, so additions, modifications, deletions and untracked no-index sections all count.
    """
    sections = re.split(r"(?m)^diff --git ", diff)
    head = sections[0]
    kept = [head] if head else []
    for section in sections[1:]:
        paths = _diff_header_paths(section.split("\n", 1)[0])
        if not any(research_records.is_evidence_path(path) for path in paths):
            kept.append("diff --git " + section)
    return "".join(kept)


def lens_input(diff: str) -> str:
    """What a focused stage or the free round reads of a change diff: the same, without evidence sidecars.

    A non-empty diff the filter empties is refused here, before any model call: a seat that read nothing
    would be recorded as clean.
    """
    kept = drop_evidence_files(diff)
    if diff.strip() and not kept.strip():
        raise Refused("nothing is left to review: the lens input holds only research evidence sidecars.")
    return kept


def paid_review_diff(root: Path) -> tuple[str, str | None]:
    """The paid review's diff: evidence sidecars excluded first, then the prompt's line bound."""
    return bounded_review_diff(drop_evidence_files(change_diff(root)))


# ---------------------------------------------------------------------------
# Claude Code work phases (the runner's explore and implement routes)
# ---------------------------------------------------------------------------


TIME_HEADING = time_records.TIME_HEADING
WORK_READ_TOOLS = "Read,Grep,Glob"
WORK_WRITE_TOOLS = "Read,Grep,Glob,Edit,Write"

# Before `make verify` the runner formats the change's Python files itself: Claude Code work calls
# have file tools only; Codex repair attempts are command-capable workspace-write calls. Both ruff
# gates only check. Safe fixes only, never `--unsafe-fixes` (Q-1 of the spec), and the worktree's own
# ruff by a path with a slash, so `PATH` is never consulted.
RUFF = ".venv/bin/ruff"
FORMAT_DIRS = ("scripts/", "tests/")
RUFF_COMMANDS = (
    ("check", "--fix", "--no-unsafe-fixes", "--force-exclude", "--no-cache"),
    ("format", "--force-exclude", "--no-cache"),
)
FORMAT_LABEL = "Runner format before post-run verification"
FORMAT_COMMIT_HEADING = (
    "Runner format before post-run verification (ruff check --fix with safe fixes only, then ruff format):"
)

# After the safe formatting the runner runs an attempt's cheap checks, before derived preparation and
# `make verify` (bead coding-harness-5tyh): read-only ruff lint and format checks over the changed
# Python files the format step selected, then pytest over exactly the selected tests. Explicit
# targets only, passed as argv - never a shell, never a bare discovery run - and a command with no
# target is skipped. The first red, launch error or timeout ends the attempt before `make verify`
# starts, so a planted fault costs seconds instead of a full verification; cheap green never
# replaces full verification, it only earns the right to run it.
RUFF_CHECK = ("check", "--force-exclude", "--no-cache")
RUFF_FORMAT_CHECK = ("format", "--check", "--force-exclude", "--no-cache")
PYTEST = (".venv/bin/python3", "-m", "pytest", "-q", "-n", "auto")
CHEAP_LABEL = "Runner cheap checks before post-run verification"

# An implement or repair attempt's post-run verification is targeted when its coverage can be
# determined safely (bead coding-harness-gxwg, coding-harness-0swp): the whole touched and
# import-linked test files, ruff over the touched Python files and the existing local gates the
# file kinds need, all outside the machine-wide verify admission. Implement refuses new production
# code without a reachable test before any test runs or a fallback is admitted. Anything the
# selector cannot cover - a prompt, an unclassified input, code without a linked test, shared
# infrastructure, an unreadable inventory - falls back to the admitted full `make verify`. A
# targeted red, launch failure or timeout fails the attempt; it is never an invitation to the full
# check. Targeted green is never reported as full green; phase 6 owes its own fresh full check
# (`review`).
TARGETED_LABEL = "Runner targeted checks"
SCOPE_LABEL = "Runner verification scope"
SCOPE_COMMIT_HEADING = "Runner verification scope (the runner's post-run check):"
# Inputs whose change makes the full check necessary, whatever else the repair touched.
SHARED_INFRASTRUCTURE = (
    "scripts/ci_gates.py",
    "scripts/verify_all.sh",
    "scripts/verify_run.py",
    "scripts/stage2.py",
    "scripts/verify_lock.py",
    "scripts/touch_map.py",
    "scripts/leakcheck.py",
)

# An attempt's edits to its own findings.md are put back before any post-run check reads model-written
# state, so the edit alone never spends the attempt (spec, criterion 8). The rejected note joins the
# attempt's problems (block and retry prompt); the accepted notice is quoted under the audit line the
# checkpoint commits - a passing restored attempt is never labelled failed (spec, criterion 9).
FINDINGS_RESTORED = (
    "the attempt's edits to findings.md were restored before the checks; the file stands as it stood "
    "before the call, and the attempt failed for the reasons below"
)
FINDINGS_RESTORED_NOTICE = (
    "The attempt edited findings.md; the runner restored it before the post-run checks, and the attempt passed them."
)

# The lifecycle fields a repair may not change (status-fields-restore): the runner puts the pre-call lines
# back after every attempt, before a post-run check, the derived preparation or the checkpoint reads the
# documents, and the attempt's bookkeeping names what moved or says the fields stayed unchanged. A review
# table's Status cell is a different thing entirely and stays out of scope here.
LIFECYCLE_FIELDS = ("status", "implementation_status")
LIFECYCLE_DOCS = ("spec.md", "design.md", "plan.md")
LIFECYCLE_LABEL = "lifecycle fields"
LIFECYCLE_UNCHANGED = "unchanged"
RESTORATION_PREFIX = "Runner restoration, "


# The runner's own steps are bounded, and every program it starts from the worktree is the one it saw
# before the model ran: a step that hangs, and a tool the attempt overwrote, both abort the attempt
# with the limit or the path named - never a silent cut, never a wait without end (R-19, R-20 and
# R-21 of the review-swarm review).
# The one executable the runner resolves through `PATH`, and only once: every call names this path
# (R-17 of the review-swarm review). A poisoned `PATH` after start cannot swap it.
def resolve_git() -> str:
    """The `git` that `PATH` names now, or the bare name when there is none."""
    return shutil.which("git") or "git"


GIT = resolve_git()


def refuse_repository_git(root: Path) -> None:
    """Refuse a run whose resolved `git` lies inside the repository: an attempt could have written it (O192-3).

    Checked where a run starts. A bare name (no `git` on `PATH`) is not a path under the root and
    fails at the first call instead. Follow-up: once `runner_env` (PR #188) filters `PATH`, resolve
    through that filtered `PATH`.
    """
    program = Path(GIT)
    if not program.is_absolute():
        return
    try:
        resolved = program.resolve()
        inside = resolved.is_relative_to(root.resolve())
    except (OSError, RuntimeError):
        inside = True  # an unmeasurable path is not trusted
    if inside:
        raise Refused(
            f"`git` resolves to {GIT}, inside the repository; the runner starts no program the checkout holds. "
            "Take that directory off PATH and start the run again."
        )


TOOL_SECONDS = 5 * 60
VERIFY_SECONDS = 45 * 60
# The targeted pytest step of a repair or implement attempt is a slice of the full check, so it shares that limit:
# the swarm tests alone measured 8.5 to 10.5 minutes (2026-11-12/13), past TOOL_SECONDS (coding-harness-dq4u).
TARGETED_PYTEST_SECONDS = VERIFY_SECONDS
GIT_SECONDS = 2 * 60


@dataclass(frozen=True)
class GitRun:
    """One finished git command: its status, its output, and git's whole diagnostic."""

    returncode: int
    stdout: str | bytes
    stderr: str | bytes
    diagnostic: str


def run_git(
    root: Path,
    *args: str,
    env: dict[str, str] | None = None,
    stdin: str | bytes | None = None,
    text: bool = False,
    errors: str | None = None,
    timeout: float | None = GIT_SECONDS,
    allow: dict[int, str] | None = None,
) -> GitRun:
    """The one launch of git in the runner (decisions.md#Q-8): the resolved `GIT`, run in `root`.

    It forces the C locale over the inherited or supplied environment, so git's reason is English
    and recognisable, and keeps every non-empty line of git's diagnostic in `diagnostic`. The
    command fails closed unless both its nonzero exit code and its whole normalised diagnostic
    match an explicit `allow` entry (a code mapped to a full-match regular expression). An empty
    pattern handles only a silent status, such as diff's 1. One Refused error carries every
    non-empty diagnostic line. A timeout raises
    `subprocess.TimeoutExpired` for the caller to name; `timeout=None` waits as before.
    """
    done = subprocess.run(
        [GIT, "-C", str(root), *args],
        input=stdin,
        capture_output=True,
        text=text,
        errors=errors,
        check=False,
        env={**(os.environ if env is None else env), "LC_ALL": "C"},
        timeout=timeout,
    )
    stderr = done.stderr if done.stderr is not None else ("" if text else b"")
    diagnostic = git_error_text(stderr if isinstance(stderr, str) else os.fsdecode(stderr))
    if done.returncode != 0 and (
        allow is None or done.returncode not in allow or re.fullmatch(allow[done.returncode], diagnostic) is None
    ):
        raise Refused(f"git {args[0]} failed (exit {done.returncode}): {diagnostic}")
    return GitRun(done.returncode, done.stdout, stderr, diagnostic)


UNREADABLE = "unreadable"  # the digest entry for a file or directory tool_state cannot inspect


def tool_state(root: Path) -> dict[str, str]:
    """The digest of the worktree's `.venv/` tree, taken before the model runs (R-21).

    `.venv/` is ignored by git: a file there is invisible to `changed_paths` and survives
    `restore_baseline`, so this digest is the only thing that shows an overwritten tool, a planted
    `*.pth` file or a replaced package. Every file maps to the SHA-256 of its bytes and every symlink
    to its target; the runner's steps run with the interpreter, ruff and packages of this tree.
    """
    state: dict[str, str] = {}
    venv = root / ".venv"
    try:
        info = venv.lstat()
        if stat.S_ISLNK(info.st_mode):
            # Record the root link AND digest its tools: an unchanged link must not hide
            # overwritten target bytes. os.walk traverses its root even with followlinks=False;
            # nested directory links remain opaque, and _unlink_cache still rejects this root.
            state[".venv"] = "link:" + str(venv.readlink())
    except FileNotFoundError:
        return state
    except OSError:
        return {".venv": UNREADABLE}

    def unreadable_directory(error: OSError) -> None:
        # os.walk otherwise silently skips failed scandir calls, hiding newly planted caches.
        path = Path(error.filename) if error.filename is not None else venv
        state[path.relative_to(root).as_posix()] = UNREADABLE

    for directory, names, files in os.walk(venv, onerror=unreadable_directory):
        for name in sorted([*names, *files]):
            path = Path(directory) / name
            relative = path.relative_to(root).as_posix()
            try:
                if path.is_symlink():
                    state[relative] = "link:" + str(path.readlink())
                elif path.is_file():
                    state[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
            except OSError:
                state[relative] = UNREADABLE
    return state


def _is_cache_path(relative: str) -> bool:
    """True for a worktree-relative path below an exact `__pycache__` component inside `.venv/`.

    The component must lie strictly between `.venv/` and the file itself, so a file named
    `__pycache__` is not its own cache directory. The suffix is irrelevant: the import machinery
    names `.pyc` today, and pytest's assertion rewriting may not tomorrow.
    """
    parts = relative.split("/")
    return len(parts) > 2 and parts[0] == ".venv" and "__pycache__" in parts[1:-1]


def _unlink_cache(root: Path, relative: str) -> bool | None:
    """Unlink one cache candidate, reached only through real directories; say what happened.

    Every component from `.venv/` down is checked with `lstat`, rejecting a linked root, parent,
    cache directory or file in the inspected tree (spec criterion 6). This is a check-then-act
    sequence: a concurrent directory replacement between inspection and `unlink` could redirect
    deletion outside the tree. It assumes no concurrent filesystem writer; it does not provide
    race-safe no-follow deletion. Returns `True` when the file was unlinked, `False` when an eligible
    regular file could not be deleted, and `None` when the path is not a deletable cache file - a symlink, a
    directory, or already gone - which stays an ordinary difference for the refusal.
    """
    parts = relative.split("/")
    path = root
    try:
        for index, part in enumerate(parts):
            path = path / part
            info = path.lstat()
            if index == len(parts) - 1:
                if not stat.S_ISREG(info.st_mode):
                    return None
            elif not stat.S_ISDIR(info.st_mode):
                return None
    except OSError:
        return None  # a component that cannot be stat-ed is not a proven cache file
    try:
        path.unlink()
    except OSError:
        return False
    return True


def tool_problem(root: Path, before: dict[str, str] | None) -> str | None:
    """The first path of `.venv/` that is not what the runner saw before the call, named; `None` when none is.

    A new or content-changed regular file below an exact `__pycache__` component inside `.venv/` is
    deleted before any runner-owned step: pytest's assertion rewriting writes bytecode there during
    an attempt, and a deleted cache is rebuilt, so that write is normalized instead of refused (bead
    coding-harness-q94b). Every other difference keeps the refusal with the first path named. The
    baseline bookkeeping stays narrow: each successful unlink immediately removes that path's old
    entry from the shared `before` dictionary, even if a later check fails. This records only the
    runner's own deletions. Nothing that survives is rebaselined; recreated caches are deleted again.
    """
    if before is None:
        return None

    def differences(now: dict[str, str]) -> list[str]:
        return sorted(path for path in before.keys() | now.keys() if before.get(path) != now.get(path))

    now = tool_state(root)
    cleaned = False
    for path in sorted(before.keys() | now.keys()):
        if UNREADABLE in (before.get(path), now.get(path)):
            return f"`{path}` cannot be inspected, and a tool the attempt wrote is not run"
        if not _is_cache_path(path):
            continue  # retain the difference, but still clean eligible caches that sort later
        if before.get(path) == now.get(path):
            continue
        if before.get(path, "").startswith("link:"):
            continue  # removing a baseline symlink is never a cache-byte change
        deleted = _unlink_cache(root, path)
        if deleted is None:
            continue  # a linked or non-regular cache-looking path stays a difference
        if not deleted:
            return f"`{path}` cannot be deleted, and a tool the attempt wrote is not run"
        before.pop(path, None)  # record each runner-owned deletion even if a later check fails
        cleaned = True
    if cleaned:
        now = tool_state(root)  # the tree changed through the runner's own deletions
    if now == before:
        return None
    changed = differences(now)
    return f"`{changed[0]}` is not what the runner saw before the call, and a tool the attempt wrote is not run"


def runner_env(env: dict[str, str], *roots: Path) -> dict[str, str]:
    """The environment of the runner's own steps: no `PATH` entry inside the repository, no bytecode written.

    A directory inside the worktree is attempt-writable, so a `git` or `make` planted there would
    run before the real one; a relative entry resolves against the worktree and is dropped too.
    """
    resolved = [root.resolve() for root in roots]

    def inside(entry: str) -> bool:
        if not entry or not Path(entry).is_absolute():
            return True
        place = Path(entry).resolve()
        return any(place == root or root in place.parents for root in resolved)

    kept = [entry for entry in env.get("PATH", "").split(os.pathsep) if not inside(entry)] or ["/usr/bin", "/bin"]
    return {**env, "PATH": os.pathsep.join(kept), "PYTHONDONTWRITEBYTECODE": "1"}


def changed_paths(
    root: Path,
    env: dict[str, str] | None = None,
    against: str = "HEAD",
    *,
    skip_undecodable: bool = False,
) -> set[Path]:
    """Tracked changes against `against`, in the working tree or the index, and untracked files.

    `git diff <commit>` reads only the working tree, so a path staged and then put back in the file
    differs from the commit in the index alone; `--cached` lists it (bead coding-harness-0c8).

    Preserve undecodable bytes with surrogate escapes so other callers still see every path.
    Preliminary formatting/test selection may skip them; targeted coverage must reject them and
    require full verification. Intent-to-add handles the raw bytes independently.
    """
    # `--no-renames`: a rename must list both names, or the deleted one is invisible (O192-1).
    # Text-mode subprocess output translates CR to LF even with NUL delimiters.
    tracked = _git_bytes(root, "diff", "--no-renames", "--name-only", "-z", against, env=env).split(b"\0")
    tracked += _git_bytes(root, "diff", "--cached", "--no-renames", "--name-only", "-z", against, env=env).split(b"\0")
    untracked = _git_bytes(root, "ls-files", "-z", "--others", "--exclude-standard", env=env).split(b"\0")
    paths: set[Path] = set()
    for raw in [*tracked, *untracked]:
        if not raw:
            continue
        try:
            name = raw.decode("utf-8")
        except UnicodeDecodeError:
            if skip_undecodable:
                continue
            name = raw.decode("utf-8", errors="surrogateescape")
        path = Path(name)
        # Git lists an untracked nested repository as a directory ending in '/'.
        # That suffix is an inventory marker, not an unsafe pathname conversion.
        if path.is_absolute() or ".." in path.parts or name not in (path.as_posix(), path.as_posix() + "/"):
            raise Refused("a changed Git path cannot be mapped safely")
        paths.add(path)
    return paths


def file_inventory(root: Path, env: dict[str, str] | None = None) -> set[Path]:
    """Every path git currently sees: indexed entries and untracked non-ignored files.

    The repair scope guard compares this with the pre-attempt inventory, so a new file is one the
    inventory lacked at the attempt's start: an untracked non-ignored file, an indexed addition (an
    explicitly indexed ignored file included) or a rename destination. An untracked ignored file
    reaches neither listing, so it is never new for this guard (bead coding-harness-t83, S-2).
    """
    paths: set[Path] = set()
    for raw in [
        *_git_bytes(root, "ls-files", "-z", "--cached", env=env).split(b"\0"),
        *_git_bytes(root, "ls-files", "-z", "--others", "--exclude-standard", env=env).split(b"\0"),
    ]:
        if not raw:
            continue
        try:
            name = raw.decode("utf-8")
        except UnicodeDecodeError:
            name = raw.decode("utf-8", errors="surrogateescape")
        path = Path(name)
        if path.is_absolute() or ".." in path.parts or name not in (path.as_posix(), path.as_posix() + "/"):
            raise Refused("a staged or untracked path cannot be mapped safely")
        paths.add(path)
    return paths


def ignore_rules_state(root: Path, inventory: set[Path]) -> dict[str, bytes]:
    """Freeze the contents of ignore rules, including self-ignored rule files."""
    ignored = ignored_snapshot(root)
    exclude = _git_output(root, "rev-parse", "--git-path", "info/exclude").strip()
    sources = {".git/info/exclude": root / exclude}
    configured = _git_output(root, "config", "--path", "--get", "core.excludesFile", allow={1: ""}).strip()
    if configured:
        sources[".git/stage2-configured-excludes"] = root / configured
    sources.update({rel.as_posix(): root / rel for rel in inventory | set(ignored) if rel.name == ".gitignore"})
    state = {}
    for name, path in sources.items():
        try:
            state[name] = path.read_bytes()
        except FileNotFoundError:
            continue
        except OSError as error:
            raise Refused(f"cannot snapshot ignore rules {name}: {error}") from error
    return state


def attempt_new_files(
    root: Path,
    before: set[Path],
    rules_before: dict[str, bytes],
    ignored_before: dict[Path, tuple[int, int]] | None,
) -> set[Path]:
    """Fail closed on every inventory error, so callers take the restoration path."""
    try:
        return _attempt_new_files(root, before, rules_before, ignored_before)
    except Exception as error:
        raise Refused(f"inventory failed: {error}") from error


def _attempt_new_files(
    root: Path,
    before: set[Path],
    rules_before: dict[str, bytes],
    ignored_before: dict[Path, tuple[int, int]] | None,
) -> set[Path]:
    """Judge newly appearing paths by the rules frozen at the start of the call."""
    after = file_inventory(root)
    new = after - before
    if ignored_before is None:
        return new
    ignored_after = ignored_snapshot(root)
    if ignore_rules_state(root, after) == rules_before:
        return new
    candidates = (new | (set(ignored_after) - before)) - set(ignored_before)
    if not candidates:
        indexed = _git_bytes(root, "ls-files", "-z", "--cached")
        return new & {Path(os.fsdecode(name)) for name in indexed.split(b"\0") if name}
    # A separate temporary worktree reconstructs the original per-directory rules, so Git
    # applies its own matching semantics without changing the attempt's files or index.
    with tempfile.TemporaryDirectory(prefix="stage2-ignore-") as scratch:
        temp = Path(scratch)
        _git_output(temp, "init", "-q")
        for name, content in rules_before.items():
            path = temp / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        excludes = temp / ".git/stage2-configured-excludes"
        excludes.touch(exist_ok=True)
        names = b"".join(os.fsencode(path.as_posix()) + b"\0" for path in sorted(candidates))
        result = run_git(
            temp,
            "-c",
            f"core.excludesFile={excludes}",
            "check-ignore",
            "--no-index",
            "-z",
            "--stdin",
            stdin=names,
            allow={1: ""},
        )
        originally_ignored = {Path(os.fsdecode(name)) for name in result.stdout.split(b"\0") if name}
    # Indexed additions always count, even if the original rules ignored them.
    indexed = set()
    for raw in _git_bytes(root, "ls-files", "-z", "--cached").split(b"\0"):
        if raw:
            indexed.add(Path(os.fsdecode(raw)))
    return (candidates - originally_ignored) | ((after - before) & indexed)


def remove_stray_files(root: Path, stray: Iterable[Path]) -> list[str]:
    """Delete an attempt's new files outside the repair scope, index entries included; name what went."""
    paths = sorted(stray)
    # Verification can replace a parent after the inventory was captured. Check the
    # whole batch before changing the index or deleting any path.
    for relative in paths:
        problem = restoration_parent_problem(root, root / relative)
        if problem is not None:
            raise Refused(f"cleanup of {relative.as_posix()} is refused: its parent {problem}")
    removed: list[str] = []
    for relative in paths:
        _git_output(
            root, "--literal-pathspecs", "rm", "--cached", "-q", "--ignore-unmatch", "-f", "--", relative.as_posix()
        )
        path = root / relative
        if path.is_symlink() or path.is_file():
            path.unlink()
        elif path.is_dir():
            shutil.rmtree(path)
        else:
            continue
        removed.append(relative.as_posix())
    return removed


def _git_bytes(root: Path, *args: str, env: dict[str, str] | None = None, stdin: bytes | None = None) -> bytes:
    """Run Git without decoding path output or translating pathspec stdin."""
    try:
        done = run_git(root, *args, env=env, stdin=stdin)
    except subprocess.TimeoutExpired as error:
        raise Refused(f"git {args[0]} did not finish within {GIT_SECONDS // 60} minutes") from error
    return done.stdout


def intend_new_files(root: Path, env: dict[str, str] | None = None) -> list[bytes]:
    """Add every untracked, non-ignored file intent-to-add, so `git ls-files` lists it; return the names.

    A gate that reads the index (the leerprobe gate builds its foreign repository from `git ls-files`)
    would otherwise miss a script the attempt just created (bead coding-harness-fdz). Intent-to-add
    records only the path, not its content: the checkpoint's `git add -A` stages the content later, and
    `verify_attempt` drops the entries right after `make verify`.
    The names go to git on stdin, NUL-separated, so thousands of files cannot overflow the argument
    list, and `--literal-pathspecs` makes them paths, not patterns: `[i].md` does not match `i.md`
    and `:notes.md` is no pathspec magic. Paths remain filesystem bytes throughout listing,
    adding and cleanup, including names that cannot be decoded as UTF-8.
    """
    names = [
        name
        for name in _git_bytes(root, "ls-files", "-z", "--others", "--exclude-standard", env=env).split(b"\0")
        if name
    ]
    if names:
        _git_bytes(
            root,
            "--literal-pathspecs",
            "add",
            "--intent-to-add",
            "--pathspec-from-file=-",
            "--pathspec-file-nul",
            env=env,
            stdin=b"\0".join(names) + b"\0",
        )
    return names


def drop_intended(root: Path, names: list[bytes], env: dict[str, str] | None = None) -> None:
    """Remove the intent-to-add entries of `names` from the index; the files and the caller's entries stay.

    `rm --cached` on the literal paths touches only those entries: a reset to HEAD would also unstage
    a caller's change on a path that a pattern happens to match, or undo a caller's `git rm --cached`.
    """
    if names:
        _git_bytes(
            root,
            "--literal-pathspecs",
            "rm",
            "--cached",
            "-q",
            "--ignore-unmatch",
            "-f",
            "--pathspec-from-file=-",
            "--pathspec-file-nul",
            env=env,
            stdin=b"\0".join(names) + b"\0",
        )


def derived_leftover(root: Path, relative: Path) -> bool:
    """A change the runner itself derives before every verify, so a failed run may leave it (bead coding-harness-b5w).

    Three kinds, and only these: the rendered `plans/INDEX.md` (re-rendered from the tree before the next
    verify), a file whose only difference from `HEAD` is its `updated:` line (the date stamp), and Python
    bytecode under `__pycache__` that the runner's own renderer wrote. A content edit is never one.
    """
    # A stamp or rendered file never accounts for a tracked permission/type change.
    for index in ((), ("--cached",)):
        raw = _git_output(root, "diff", *index, "--raw", "--no-renames", "-z", "HEAD", "--", relative.as_posix())
        for metadata in raw.split("\0")[::2]:
            if metadata:
                modes = metadata.split()[:2]
                if modes[0] != ":000000" and modes[0][1:] != modes[1]:
                    return False
    if relative.as_posix() == "plans/INDEX.md":
        return True
    if "__pycache__" in relative.parts and relative.suffix == ".pyc":
        return not bool(
            _git_bytes(root, "--literal-pathspecs", "ls-files", "-z", "--cached", "--", relative.as_posix())
        )
    # The two versions are compared with the frontmatter `updated:` line masked, never through a parsed diff:
    # a diff line whose text starts `--` or `++` looks like a file header (runner review R-3). Both are
    # read as bytes and decoded without newline translation, so a CRLF to LF conversion is a change (P243-1).
    path = root / relative
    try:
        if path.is_symlink() or not path.is_file():
            return False
        now = path.read_bytes().decode("utf-8")
        then = _git_bytes(root, "show", f"HEAD:{relative.as_posix()}").decode("utf-8")
        staged = _git_bytes(root, "show", f":{relative.as_posix()}").decode("utf-8")
    except (OSError, UnicodeDecodeError, Refused):
        return False
    if now == staged == then:
        return False
    before = _mask_stamp(then, dated=False)
    # Check both independent versions against HEAD: git add -A must not erase a substantive staged edit.
    return before is not None and all(
        version == then or _mask_stamp(version, dated=True) == before for version in (now, staged)
    )


_STAMP_DATE = re.compile(r"updated: \d{4}-\d{2}-\d{2}\r?")


def _mask_stamp(text: str, *, dated: bool) -> str | None:
    """`text` with the frontmatter's one `updated:` line replaced by a mask; None when there is no such line.

    The line is found as `check_frontmatter_current.stamp` finds it, so the no-space form matches too. With
    `dated` the line must be what `stamp` writes, `updated: YYYY-MM-DD`; an inserted or missing line is None.
    """
    block = check_frontmatter_current._BLOCK.match(text)
    if block is None:
        return None
    lines = block.group(1).split("\n")
    found = [i for i, line in enumerate(lines) if check_frontmatter_current._UPDATED_LINE.match(line)]
    if len(found) != 1:
        return None
    line = lines[found[0]]
    if dated and not _STAMP_DATE.fullmatch(line):
        return None
    lines[found[0]] = "updated: <stamp>" + ("\r" if line.endswith("\r") else "")
    return text[: block.start(1)] + "\n".join(lines) + text[block.end(1) :]


def refuse_preexisting(root: Path, allowed: set[Path]) -> None:
    """Refuse pre-existing changes outside `allowed`, except the runner's own derived leftovers (bead coding-harness-b5w)."""
    outside = {path for path in changed_paths(root) - allowed if not derived_leftover(root, path)}
    if outside:
        listing = ", ".join(sorted(path.as_posix() for path in outside))
        raise Refused(f"the worktree has pre-existing changes outside this change's findings.md: {listing}")


def ignored_snapshot(root: Path) -> dict[Path, tuple[int, int]]:
    """Gitignored files with their mtime and size, so a later scan can tell which the run touched.

    `.venv/` is included: the gate runs repository code that can write into it. Only entries whose
    (mtime, size) differ from this snapshot are scanned, so installed third-party files are
    stat-ed, never read or rewritten. Measured 2026-10-07: about 1,700 ignored files, 0.06 s.
    """
    listing = _git_output(root, "ls-files", "-z", "--others", "--ignored", "--exclude-standard", "--", ".").split("\0")
    snapshot = {}
    for name in filter(None, listing):
        try:
            info = (root / name).lstat()
        except OSError:
            continue
        snapshot[Path(name)] = (info.st_mtime_ns, info.st_size)
    return snapshot


SAVE_IDENTITY = {
    "GIT_AUTHOR_NAME": "stage2 runner",
    "GIT_AUTHOR_EMAIL": "stage2@localhost",
    "GIT_COMMITTER_NAME": "stage2 runner",
    "GIT_COMMITTER_EMAIL": "stage2@localhost",
}


def save_attempt(
    root: Path, baseline: str, change: str, label: str, *, stray: Iterable[str] = (), reason: str = ""
) -> str:
    """Save the worktree as it stands after a failed call on a local ref; say where, or why not.

    A failed call is not a worthless one: a run that hits a spent budget after hours of edits still
    holds them (bead coding-harness-znc). The snapshot goes through a temporary index, so the real
    index and the files stay untouched; tracked and untracked files go in, together with named stray files.
    A scope refusal records its reason in the saved commit message.
    The temporary index is seeded with the baseline, as in `worktree_tree`, so a file tracked although
    ignored stays in the snapshot. The commit's parent is the baseline, so `git diff <baseline> <ref>`
    shows everything the run left in the tree: this attempt, any earlier attempt of the run whose tree
    it started on, and the runner's own writes. The ref lives under `refs/stage2/attempts/`, which no
    branch push carries. On the stop path a failed save ends the run without restoring; other callers
    name a failed save and follow their own recovery rules.
    The commit carries the runner's own identity, so a machine without a configured git user (a CI
    runner) saves as well, and the ref says who wrote it.
    """
    stamp = utc_now().strftime("%Y%m%dT%H%M%S%fZ")
    ref = f"refs/stage2/attempts/{change}/{label}-{stamp}"
    with tempfile.TemporaryDirectory(prefix="stage2-save-") as scratch:
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(scratch) / "index"), **SAVE_IDENTITY}
        try:
            _git_output(root, "read-tree", baseline, env=env)
            _git_output(root, "add", "-A", "--", ".", env=env)
            names = list(stray)
            if names:
                _git_bytes(
                    root,
                    "--literal-pathspecs",
                    "add",
                    "-f",
                    "--pathspec-from-file=-",
                    "--pathspec-file-nul",
                    env=env,
                    stdin=b"".join(os.fsencode(name) + b"\0" for name in names),
                )
            tree = _git_output(root, "write-tree", env=env).strip()
            commit = _git_output(
                root,
                "commit-tree",
                tree,
                "-p",
                baseline,
                "-m",
                f"stage2: saved {label} of {change}",
                *(["-m", reason] if reason else []),
                env=env,
            ).strip()
            _git_output(root, "update-ref", ref, commit)
        except (Refused, OSError) as error:
            return f"saving the attempt failed ({error})"
    return f"the attempt is saved at {ref} ({commit[:12]}); `git diff {baseline[:12]} {ref}` shows it"


AliasBaseline = tuple[dict[Path, Path], dict[Path, tuple[int, int]]]


def alias_baseline(root: Path, baseline: str, ignored_before: dict[Path, tuple[int, int]] | None) -> AliasBaseline:
    """The links that stood before the attempt: tracked ones from the baseline, ignored ones by their stat.

    Recovery compares every link in a destination's parent chain with this record instead of
    simulating what the recovery would do to it (decisions.md, Q-2): an attempt's own link, or a
    baseline link it replaced or changed, refuses the batch before its first mutation.
    """
    links: dict[Path, Path] = {}
    try:
        for entry in filter(None, _git_output(root, "ls-tree", "-rz", baseline).split("\0")):
            metadata, name = entry.split("\t", 1)
            mode, _, oid = metadata.split()
            if mode == "120000":
                links[Path(name)] = Path(_git_output(root, "cat-file", "blob", oid))
    except (Refused, OSError, ValueError) as error:
        raise RestorationRefused(
            f"restoration is refused: the links of the rollback baseline cannot be read ({error})"
        ) from error
    return links, dict(ignored_before or {})


def plan_baseline_restore(
    root: Path,
    keep: set[Path],
    ignored_before: dict[Path, tuple[int, int]] | None = None,
    baseline: str = "HEAD",
) -> tuple[list[str], list[Path]]:
    """The tracked and newly created ignored paths a failed attempt left, checked before any undo.

    Raises the restoration refusal before the caller mutates anything when a rollback or cleanup
    destination's parent chain would carry the restore outside the worktree. Callers that mutate
    other things first (findings, the saved attempt) run this before them and pass the result to
    `restore_baseline`, so the tree is read once and nothing is written against a refusal.
    """
    touched = sorted(path.as_posix() for path in changed_paths(root) - keep)
    created = sorted(ignored_snapshot(root).keys() - ignored_before.keys()) if ignored_before is not None else []
    if touched or created:
        preflight_recovery(
            root,
            [*(root / relative for relative in touched), *(root / relative for relative in created)],
            aliases=alias_baseline(root, baseline, ignored_before),
        )
    return touched, created


def save_answer_evidence(root: Path, change: str, token: str, attempt: int, answer: str, key: str | None) -> str:
    """Save one attempt's full answer as protected evidence below the worktree's own git directory.

    Written at the model-return boundary, before any HEAD check, verification or answer check can
    stop the run, so a rejected answer stays diagnosable from what the model actually returned (bead
    coding-harness-hgvp). The directory is git's resolved per-worktree `stage2/attempts/<change>/` - in
    a linked worktree below the main checkout's `.git/worktrees/<name>/`. Findings name it using
    `<git-dir>/stage2/attempts/<change>/<filename>`; retry prompts and terminal messages retain the
    absolute path. This local evidence is tracked by no path and carried by no branch push.
    The answer passes `protect_diagnostics` once on every route, the keyless ones included; an empty
    or unavailable answer is recorded as such, never fabricated or retried. The file is created
    exclusively, so an earlier attempt's evidence is never overwritten; an aliased destination, a
    protection failure or a failed write raises, so no checkpoint stands on lost or unprotected
    evidence. Returns the absolute saved file path for retry prompts and terminal messages; findings
    use the neutral locator.
    """
    try:
        git_dir = Path(_git_output(root, "rev-parse", "--absolute-git-dir").strip())
    except Refused as error:
        raise CallFailed(f"the answer evidence directory could not be resolved ({error})") from error
    if not git_dir.is_absolute():
        git_dir = root / git_dir
    body = protect_diagnostics(answer, key) if answer.strip() else "(no answer was returned)\n"
    directory = git_dir / "stage2" / "attempts" / change
    expected = Path(os.path.realpath(git_dir)) / "stage2" / "attempts" / change
    if directory.is_symlink() or os.path.realpath(directory) != str(expected):
        raise CallFailed(
            f"the answer evidence directory {directory} is not this worktree's own stage2/attempts/{change}; "
            "no evidence is written and no checkpoint is made"
        )
    destination = directory / f"attempt-{attempt}-{token}.md"
    created = False
    try:
        directory.mkdir(parents=True, exist_ok=True)
        handle = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        created = True
        with os.fdopen(handle, "w", encoding="utf-8") as file:
            file.write(body if body.endswith("\n") else body + "\n")
        if destination.is_symlink() or destination.stat().st_nlink > 1:
            raise OSError(f"the destination is aliased ({destination})")
    except OSError as error:
        # Remove only the file this call created, never an earlier exclusive destination.
        cleanup = "no evidence is written"
        if created:
            try:
                destination.unlink()
            except OSError as cleanup_error:
                cleanup = f"incomplete evidence remains at {destination} (cleanup failed: {cleanup_error})"
        raise CallFailed(
            f"the answer evidence could not be saved ({error}); {cleanup} and no checkpoint is made"
        ) from error
    return str(destination)


def restore_baseline(
    root: Path,
    baseline: str,
    keep: set[Path],
    ignored_before: dict[Path, tuple[int, int]] | None = None,
    planned: tuple[list[str], list[Path]] | None = None,
    verb: str | None = None,
) -> str:
    """After a failed model call, put every path but `keep` back at the baseline; say what was undone.

    The runner refused pre-existing changes outside `keep` before the first call, so what differs
    from the baseline outside it is the run's own - including a half-finished edit of a dead process.
    Gitignored paths the attempt created are removed too: `changed_paths` cannot see them and
    `git clean` without `-x` keeps them, so the run's earlier snapshot of the ignored files tells them
    apart from the ones that stood before (phase 6, F-5). This implementation/repair rollback's
    tracked destinations and newly created ignored cleanup paths are checked for an unsafe parent
    before its first `git restore`, `git clean`, `unlink`, `rmtree` or parent removal; a refusal
    leaves this recovery batch unwritten and ends the run.
    """
    if planned is None:
        planned = plan_baseline_restore(root, keep, ignored_before, baseline)
    touched, created = planned
    if not touched and not created:
        return "the worktree needed no restore."
    spec = [f":(exclude){path.as_posix()}" for path in sorted(keep, key=lambda path: path.as_posix())]
    try:
        _git_output(root, "restore", f"--source={baseline}", "--staged", "--worktree", "--", ".", *spec)
        _git_output(root, "clean", "-fdq", "--", ".", *spec)
    except Refused as error:
        listing = ", ".join([*touched, *(path.as_posix() for path in created)])
        return f"restoring the worktree to {baseline[:12]} failed ({error}); discard {listing} by hand."
    removed = []
    for relative in created:
        path = root / relative
        try:
            if path.is_dir() and not path.is_symlink():
                shutil.rmtree(path)
            else:
                path.unlink()
        except OSError as error:
            return (
                f"restoring the worktree to {baseline[:12]} failed (removing {relative}: {error}); discard it by hand."
            )
        removed.append(relative.as_posix())
        parent = path.parent
        while parent not in (root, parent.parent):
            try:
                parent.rmdir()
            except OSError:
                break
            parent = parent.parent
    undone = f"undone: {', '.join(touched)}" if touched else ""
    ignored = f"ignored paths removed: {', '.join(removed)}" if removed else ""
    inner = "; ".join(part for part in (undone, ignored) if part)
    advice = "rerun the verb"
    if verb == "repair":  # Explore and implement overrides start the same first model again.
        advice += " or add --stage2-off <REASON>"
    return f"the runner restored the worktree to {baseline[:12]} ({inner}); {advice}."


def restore_after_inventory_failure(
    root: Path,
    baseline: str,
    keep: set[Path],
    ignored_before: dict[Path, tuple[int, int]] | None,
    verb: str | None = None,
) -> str:
    """Restore or explicitly refuse when an unmeasurable inventory makes a retry unsafe."""
    try:
        result = restore_baseline(root, baseline, keep, ignored_before, verb=verb)
        touched, created = plan_baseline_restore(root, keep, ignored_before, baseline)
        if touched or created:
            raise RestorationRefused(f"restoration is incomplete after inventory failure: {result}")
        return result
    except RestorationRefused:
        raise
    except Exception as error:
        raise RestorationRefused(f"restoration after inventory failure is refused: {error}") from error


STOP_LABELS = ("expected:", "found:", "relevant:", "proposal:")
STOP_QUOTE_LINES = 4


def stop_report_start(answer: str) -> int | None:
    """The line index where a complete stop report begins in `answer`, or None.

    A complete report has the four labels `expected:`, `found:`, `relevant:` and `proposal:` at the
    start of lines, in that order, each with nonblank content; a field runs until the next label and
    `proposal:` to the end of the answer. Text may precede the report, and it begins at the first
    `expected:` line that the other three follow in order (bead coding-harness-b46l).
    """
    lines = answer.splitlines()
    for start, line in enumerate(lines):
        if not line.startswith(STOP_LABELS[0]):
            continue
        marks = [start]
        for label in STOP_LABELS[1:]:
            found = next((i for i in range(marks[-1] + 1, len(lines)) if lines[i].startswith(label)), None)
            if found is None:
                break
            if len(marks) == 1:
                later = next((i for i in range(start + 1, found) if lines[i].startswith(STOP_LABELS[0])), None)
                if (
                    later is not None
                    and not "\n".join([line[len(STOP_LABELS[0]) :], *lines[start + 1 : later]]).strip()
                ):
                    break
            marks.append(found)
        if len(marks) != len(STOP_LABELS):
            continue
        ends = [*marks[1:], len(lines)]
        for label, mark, end in zip(STOP_LABELS, marks, ends, strict=True):
            body = "\n".join([lines[mark][len(label) :], *lines[mark + 1 : end]])
            if not body.strip():
                break
        else:
            return start
    return None


def earlier_edits(
    root: Path,
    baseline: str,
    ctx: Context,
    clearings: Sequence[ClearingEvidence] = (),
    *,
    ignored_before: dict[Path, tuple[int, int]] | None = None,
) -> bool:
    """Measure baseline differences, including ignored files changed during the run."""
    try:
        if ignored_before is not None and ignored_snapshot(root) != ignored_before:
            return True
        base = _git_output(root, "rev-parse", f"{baseline}^{{tree}}").strip()
        after = worktree_tree(root)
        fields = _git_bytes(root, "diff-tree", "-r", "-z", "--raw", "--no-renames", "--no-abbrev", base, after).split(
            b"\0"
        )
        if fields[-1] == b"":
            fields.pop()
        if len(fields) % 2:
            raise Refused("malformed tree difference")
        findings = ctx.findings.relative_to(root).as_posix()
        plan = ctx.plan.relative_to(root).as_posix()
        for header, raw_path in zip(fields[0::2], fields[1::2], strict=True):
            parts = header.decode("ascii").lstrip(":").split(" ")
            if len(parts) != 5:
                raise Refused("malformed tree difference")
            old_mode, new_mode, old_id, new_id, status = parts
            path = os.fsdecode(raw_path)
            if path == findings:
                continue
            if path == plan and status == "M" and old_mode == new_mode and old_mode in ("100644", "100755"):
                old = _git_bytes(root, "cat-file", "blob", old_id)
                new = _git_bytes(root, "cat-file", "blob", new_id)
                for clearing in reversed(clearings):
                    if clearing.problem:
                        raise Refused(clearing.problem)
                    new = _undo_ledger_clearing(new, clearing.records)
                old_body, new_body = _minus_time_body(old), _minus_time_body(new)
                if old_body == new_body:
                    continue
                masked = _mask_stamp(old_body, dated=False)
                if masked is not None and _mask_stamp(new_body, dated=False) == masked:
                    continue
            return True
        return False
    except (Refused, OSError, ValueError):
        return True


def time_log(path: Path) -> str:
    """The bytes below `## Time used` and before the next level-two heading."""
    try:
        return time_records.section_text(path)
    except time_records.TimeSectionError as error:
        raise Refused(str(error)) from error


def utc_now() -> dt.datetime:
    """The wall clock of a measured span, in UTC (a seam for tests)."""
    return clock_now().utc


def monotonic_now() -> float:
    """The monotonic clock whose difference is a measured span (a seam for tests)."""
    return clock_now().monotonic


def time_entry(
    verb: str,
    attempt: int,
    route: str,
    model: str,
    accepted: bool,
    started: dt.datetime,
    ended: dt.datetime,
    seconds: int,
    scope: Sequence[str] = (),
) -> str:
    """The line the runner writes under `## Time used` for one completed attempt.

    `scope` is a passing attempt's verification evidence: it stands after the verdict word, in one
    line without the field separator, so the passing attempt leaves nothing else in findings.md.

    The elapsed span is the monotonic difference; the UTC endpoints only name it, and the end carries
    its date when that differs from the start's, so a span across midnight reads unambiguously.
    The shared writer owns the format; this adapter only names the outcome the runner's verdict gave.
    """
    return time_records.format_entry(
        started,
        ended,
        seconds,
        verb,
        attempt,
        route,
        model,
        time_records.ACCEPTED if accepted else time_records.REJECTED,
        scope_in_time_line(scope),
    )


def scope_in_time_line(scope: Sequence[str]) -> str | None:
    """A scope record as the time line's single field: one line, no `·`, never blank - or None."""
    plain = "".join(" " if ord(char) < 32 or ord(char) == 127 else char for char in " ".join(scope))
    text = " ".join(plain.split()).replace("·", "-").strip()
    return text or None


def with_time_entry(text: str, entry: str, *, prior: str | None = None) -> str:
    """`text` with `entry` as the last line of the time section, before the next level-two heading."""
    try:
        return time_records.insert_entry(text, entry, prior=prior)
    except time_records.TimeSectionError as error:
        raise Refused(str(error)) from error


def insert_before_time(path: Path, block: str) -> None:
    """Put runner routing evidence before the time section, so it cannot satisfy the time check."""
    text = path.read_text(encoding="utf-8")
    match = TIME_HEADING.search(text)
    if match is None:
        # An earlier attempt deleted the heading; the route block must still land, and the
        # restored empty heading keeps the measured-line check meaningful for this attempt.
        path.write_text(f"{text.rstrip()}\n\n{block.rstrip()}\n\n## Time used\n", encoding="utf-8")
        stamp_updated(path)
        return
    before = text[: match.start()].rstrip()
    after = text[match.start() :].lstrip("\n")
    path.write_text(f"{before}\n\n{block.rstrip()}\n\n{after}", encoding="utf-8")
    stamp_updated(path)


def run_work_model(
    ctx: Context,
    prompt: str,
    endpoint: tuple[str, str, str | None],
    writable: bool,
    *,
    verb: str,
    key: str | None = None,
    timeout: float | None = None,
    limit: str | None = None,
    allow_empty: bool = False,
) -> str:
    """One non-interactive Claude Code work call with file tools only.

    An explicit `timeout` (the spec review's own limit) is used as given. Otherwise the covered
    required verb selects its effective minutes, and a timeout raises `CallTimedOut` naming both.
    With `allow_empty` an empty answer is returned instead of failing (phase 6 keeps it as evidence).
    """
    active = None
    if timeout is None:
        scope = _ACTIVE_CALL_LIMIT.get()
        minutes = scope[1] if scope is not None and scope[0] == verb else call_limit(ctx.root, verb)
        active = (verb, minutes)
        timeout = minutes * 60.0
        limit = f"the {verb} call limit of {minutes} minutes"
    with tempfile.TemporaryDirectory(prefix="stage2-") as tmp:
        prompt_file = Path(tmp) / "work-prompt.md"
        prompt_file.write_text(prompt, encoding="utf-8")
        command = [
            "claude",
            "-p",
            f"Run the phase for {ctx.change} exactly as the appended instructions say.",
            "--append-system-prompt-file",
            str(prompt_file),
            "--model",
            endpoint[1],
        ]
        if endpoint[2]:
            command += ["--effort", endpoint[2]]
        command += [
            "--tools",
            WORK_WRITE_TOOLS if writable else WORK_READ_TOOLS,
            "--restricted",
            "--safe-mode",
            "--strict-mcp-config",
            "--permission-mode",
            "acceptEdits" if writable else "dontAsk",
            "--permission-prompts",
            "none",
            "--no-session-persistence",
            "--output-format",
            "text",
        ]
        if endpoint[0] != GLM[0] or key is None:
            env = subscription_claude_env()
        else:
            config_dir = Path(tmp) / "claude-config"
            config_dir.mkdir()
            env = glm_env(key, config_dir, endpoint[1])
        try:
            done = launch(command, ctx.root, env, key, timeout=timeout, limit=limit)
        except StepTimedOut as stopped:
            if active is None:
                raise
            raise CallTimedOut(str(stopped), active[0], active[1]) from stopped
    if done.returncode != 0:
        error = fail("claude", done, f"exit {done.returncode}", key)
        # A failed call's printed answer travels along for the repair evidence; nothing else changes.
        error.partial_answer = scrub(done.stdout or "", key)
        raise error
    answer = scrub(done.stdout or "", key)
    if not answer.strip() and not allow_empty:
        raise fail("claude", done, "the answer is empty", key)
    return answer


def remove_changed_credential(
    root: Path,
    key: str,
    ignored_before: dict[Path, tuple[int, int]] | None = None,
    against: str = "HEAD",
    findings: Path | None = None,
    scan_seen: set[str] | None = None,
    write_record: Callable[[Path, str], None] | None = None,
) -> list[Path]:
    """Remove an exact GLM credential from changed regular files and name those files.

    "Changed" is tracked changes, untracked files, and - when the run's earlier snapshot of the
    gitignored files is given - every ignored file created or touched since that snapshot. The
    comparison is `against`, not always HEAD: a draft passes its baseline, because files a model
    committed read as clean against its own new HEAD and must still be found (spec, criterion 25;
    2a's F-4).

    Skip changed paths whose parents escape the worktree or cannot be resolved, without
    reading or writing through them. Name each skip on stderr and, when supplied and safe,
    in the findings call record, through the caller's dedup interval and writer when given
    (restore-keeps-runner-entries, criterion 6); the other verbs pass neither and record as
    before. A skip does not establish whether the path holds a credential.
    """
    paths = changed_paths(root, against=against)
    if ignored_before is not None:
        paths |= {p for p, stat in ignored_snapshot(root).items() if ignored_before.get(p) != stat}
    # Scanning is not recovery: skip unsafe parents without reading or writing
    # through them, while retaining credential removal in contained files.
    found = []
    for relative in sorted(paths, key=lambda path: path.as_posix()):
        path = root / relative
        problem = restoration_parent_problem(root, path)
        if problem is not None:
            diagnostic = protect_diagnostics(
                f"credential scan skipped {relative.as_posix()}: its parent {problem}; contents were not inspected",
                key,
            )
            print(diagnostic, file=sys.stderr)
            record_credential_scan_skips(root, findings, [diagnostic], key, seen=scan_seen, write=write_record)
            continue
        if path.is_symlink() or not path.is_file():
            continue
        try:
            content = path.read_bytes()
        except OSError:
            continue
        if not credential_spans(content, key):
            continue
        path.write_bytes(replace_credential(content, key))
        found.append(relative)
    return found


def record_credential_scan_skips(
    root: Path,
    findings: Path | None,
    diagnostics: list[str],
    key: str | None,
    seen: set[str] | None = None,
    write: Callable[[Path, str], None] | None = None,
) -> None:
    """Record scan limits only in a contained regular call record, never through an alias.

    `seen` carries the diagnostics the caller's dedup interval already wrote: a diagnostic
    already there is dropped, so one implement or repair attempt never shows the same scan
    record twice, while a record from an earlier attempt, another run or the draft verb still
    passes (`seen` stays None there). `write` is the one writer of that interval, which keeps
    the record across restorations; without it the block is appended directly, as before.
    """
    if not diagnostics or findings is None or restoration_parent_problem(root, findings) is not None:
        return
    if findings.is_symlink() or (findings.exists() and (not findings.is_file() or findings.stat().st_nlink > 1)):
        return
    fresh = [d for d in diagnostics if seen is None or d not in seen]
    if not fresh:
        return
    block = quote_block("\n".join(fresh), key, root=root)
    try:
        if write is not None:
            write(findings, block)
        else:
            append(findings, block)
    except OSError as error:
        raise Refused(f"credential scan record could not be written: {error}") from error
    if seen is not None:
        seen.update(fresh)


def credential_message(exposed: list[Path]) -> str:
    listing = ", ".join(path.as_posix() for path in exposed)
    return f"the GLM credential occurred in changed files and was removed ({listing}); no fallback starts."


def worktree_tree(root: Path) -> str:
    """The tree id of the worktree as git counts it, written through a temporary index.

    Seed a fresh index with the real index's path, mode and object entries, including newly
    force-added ignored files, never inheriting flags that could hide changes. Then add current
    contents without forcing ignored, untracked children of a replaced path into the tree.
    The real index is only read; it, the stash and the refs are never
    changed (spec, criterion 10).
    """
    with tempfile.TemporaryDirectory(prefix="stage2-") as tmp:
        temporary_index = Path(tmp) / "index"
        tracked = _git_bytes(root, "ls-files", "-s", "-z")
        env = {**os.environ, "GIT_INDEX_FILE": str(temporary_index)}
        _git_output(root, "read-tree", "--empty", env=env)
        if tracked:
            _git_bytes(
                root,
                "update-index",
                "-z",
                "--index-info",
                env=env,
                stdin=tracked,
            )
        _git_output(root, "add", "-A", env=env)
        return _git_output(root, "write-tree", env=env).strip()


def attempt_files(root: Path, before: str, after: str) -> list[str]:
    """The files between two trees, as `git diff-tree --numstat` counts them, bounded at `ATTEMPT_FILES`.

    One entry is `` `<path>` +<added> -<removed> ``, or `` `<path>` binary `` where git counts none.
    With more entries than the bound, the first ones stand and one line says how many follow
    (spec, criterion 14). `-z` keeps paths with newlines or tabs whole; the path is the record's last field.
    """
    done = _git_output(root, "diff-tree", "-r", "-z", "--numstat", "--no-renames", before, after)
    entries = []
    for record in filter(None, done.split("\0")):
        fields = record.split("\t", 2)
        if len(fields) != 3:
            raise Refused(f"git diff-tree --numstat returned a record without two counts: {record!r}")
        added, removed, relative = fields
        entries.append(f"`{relative}` binary" if added == "-" else f"`{relative}` +{added} -{removed}")
    if len(entries) > ATTEMPT_FILES:
        entries = entries[:ATTEMPT_FILES] + [f"… and {len(entries) - ATTEMPT_FILES} more files"]
    return entries


NO_WORK = "no work done"


def _minus_time_body(data: bytes) -> str:
    """A plan's text without the body of its `## Time used` section: the one part the runner restores."""
    text = data.decode("utf-8", "surrogateescape")
    match = time_records.TIME_HEADING.search(text)
    if match is None:
        return text
    following = time_records.FOLLOWING_HEADING.search(text[match.end() :])
    end = match.end() + following.start() if following else len(text)
    return text[: match.end()] + text[end:]


@dataclass(frozen=True)
class LedgerClearing:
    """One ledger entry the runner's clearing rewrote, with its place in the plan.

    `section` is the position of the entry's `## Criterion ledger` section among the plan's
    sections when the clearing ran, `position` the entry line's position within that section;
    positions, not criterion numbers, identify the entry, because several tests can hold one
    criterion. `before` is the marked entry line as the clearing found it - the model call's
    own bytes, the formatting already applied - and `after` the cleared line it wrote.
    """

    section: int
    position: int
    before: str
    after: str


@dataclass
class ClearingEvidence:
    """What one attempt's verification actually removed from its plan's criterion ledger.

    A fresh container stands around every model call and travels with the verification
    result to the work check. `records` are the clearing discount's exact shape; `problem`
    set means the clearing could not be captured reliably, and the work check refuses
    instead of measuring - never permissive (spec, criterion 5).
    """

    records: list[LedgerClearing] = field(default_factory=list)
    problem: str | None = None


def capture_ledger_clearing(root: Path, plan: Path, evidence: ClearingEvidence | None) -> None:
    """The runner's ledger clearing, with the entries it rewrote recorded in `evidence`.

    The plan bytes stand read immediately before and after the actual clearing - after the
    formatting step and the cheap checks, before stamping and verification. Without a
    container the clearing runs exactly as it always did. A diff the ledger entries cannot
    explain - a line-count change, a line outside a criterion-ledger section, a fenced line,
    a change that is not one marked entry going to its cleared form - is recorded as a
    problem, not discounted. Read errors propagate to the caller's existing ledger
    diagnostic, which fails the attempt.
    """
    if evidence is None:
        check_criterion_ledger.clear_written(root, plan)
        return
    before = plan.read_bytes()
    if not check_criterion_ledger.clear_written(root, plan):
        return
    after = plan.read_bytes()
    records = _clearing_records(before, after)
    if records is None:
        evidence.problem = (
            "the runner's ledger clearing wrote bytes its ledger entries cannot explain; "
            "the work check refuses instead of discounting them"
        )
        return
    evidence.records = records


def _clearing_records(before: bytes, after: bytes) -> list[LedgerClearing] | None:
    """The clearing's changed lines as entries with their section positions, or None.

    `None` says the diff holds something the clearing cannot have written, so no discount
    may be built from it.
    """
    before_lines = before.decode("utf-8", "surrogateescape").split("\n")
    after_lines = after.decode("utf-8", "surrogateescape").split("\n")
    if len(before_lines) != len(after_lines):
        return None
    lines = check_criterion_ledger._lines(before.decode("utf-8", "surrogateescape"))
    fenced = check_criterion_ledger._fenced(lines)
    sections = check_criterion_ledger.ledger_sections(lines)
    places = {
        number: (side, place) for side, section in enumerate(sections) for place, (number, _text) in enumerate(section)
    }
    records: list[LedgerClearing] = []
    for number, (old, new) in enumerate(zip(before_lines, after_lines, strict=True), start=1):
        if old == new:
            continue
        entry = check_criterion_ledger.parse_entry(old, number)
        cleared = check_criterion_ledger.parse_entry(new, number)
        if (
            entry is None
            or entry.kind != "not yet written"
            or cleared is None
            or cleared.kind == "not yet written"
            or fenced[number - 1]
            or number not in places
        ):
            return None
        side, place = places[number]
        records.append(LedgerClearing(section=side, position=place, before=old, after=new))
    return records


def _undo_ledger_clearing(final: bytes, records: Sequence[LedgerClearing]) -> bytes:
    """The final plan bytes with this attempt's captured marker removals put back, in memory only.

    Every recorded entry is matched within its recorded ledger section by position, and the
    line there must still hold exactly the bytes the clearing wrote; anything else refuses
    (fail closed). Every other byte stands as verification left it, so the comparison after
    this undo still sees the model's own prose, ledger edits and marker removals.
    """
    text = final.decode("utf-8", "surrogateescape")
    raw = text.split("\n")
    lines = check_criterion_ledger._lines(text)
    fenced = check_criterion_ledger._fenced(lines)
    sections = check_criterion_ledger.ledger_sections(lines)
    touched: set[int] = set()
    for record in records:
        if record.section >= len(sections):
            raise Refused(
                f"clearing evidence names criterion-ledger section {record.section + 1}; "
                f"the plan to measure holds {len(sections)}"
            )
        section = sections[record.section]
        if record.position >= len(section):
            raise Refused(
                f"clearing evidence names ledger line {record.position + 1} of section "
                f"{record.section + 1}; that section holds {len(section)} lines"
            )
        number, _text = section[record.position]
        if fenced[number - 1]:
            raise Refused(f"clearing evidence names fenced ledger line {number}")
        if number in touched:
            raise Refused(f"two clearing records name ledger line {number}")
        if raw[number - 1] != record.after:
            raise Refused(f"ledger line {number} no longer holds the bytes the runner's clearing wrote")
        raw[number - 1] = record.before
        touched.add(number)
    return "\n".join(raw).encode("utf-8", "surrogateescape")


def attempt_has_work(
    root: Path,
    before: str,
    after: str,
    findings: Path,
    plan: Path,
    *,
    model_after: str | None = None,
    clearing: ClearingEvidence | None = None,
) -> bool:
    """Measure surviving model work after verification, excluding writes the runner owns.

    Only paths changed by this call qualify. The final tree includes formatting and derived
    preparation; the generated index and stamp-only changes in any document are excluded
    from work, whether or not checkpoint preparation restores them. The unbounded raw
    comparison also preserves binary and mode-only work. The plan comparison alone puts this
    attempt's captured ledger clearing back in memory: the runner's removal of a
    pending-test marker cannot qualify the attempt, while every model edit beside it -
    prose, a changed ledger reference, a marker the model removed itself - stays visible
    against the pre-call plan. Unreliable clearing evidence refuses the measurement.
    """
    if clearing is not None and clearing.problem:
        raise Refused(clearing.problem)
    candidates = None
    if model_after is not None:
        candidates = set(
            _git_bytes(root, "diff-tree", "-r", "-z", "--name-only", "--no-renames", before, model_after)
            .rstrip(b"\0")
            .split(b"\0")
        )
    done = _git_bytes(root, "diff-tree", "-r", "-z", "--raw", "--no-renames", "--no-abbrev", before, after)
    fields = done.split(b"\0")
    if fields and fields[-1] == b"":
        fields.pop()
    if len(fields) % 2:
        raise Refused("git diff-tree --raw returned a record without its path")
    findings_path = findings.relative_to(root).as_posix()
    plan_path = plan.relative_to(root).as_posix()
    discounted_plan = None
    if clearing is not None and clearing.records:
        # Validate every captured entry before any path can qualify as work, even when
        # the plan is not a model candidate or another changed path sorts before it.
        discounted_plan = _undo_ledger_clearing(
            _git_bytes(root, "cat-file", "blob", f"{after}:{plan_path}"), clearing.records
        )
    for header, raw_path in zip(fields[0::2], fields[1::2], strict=True):
        parts = header.decode("ascii").lstrip(":").split(" ")
        if len(parts) != 5:
            raise Refused(f"git diff-tree --raw returned a malformed record: {header!r}")
        old_mode, new_mode, old_id, new_id, status = parts
        path = os.fsdecode(raw_path)
        if candidates is not None and raw_path not in candidates:
            continue
        if path in (findings_path, "plans/INDEX.md"):
            continue
        if status == "M" and old_mode == new_mode and old_mode in ("100644", "100755"):
            old = _git_bytes(root, "cat-file", "blob", old_id)
            new = _git_bytes(root, "cat-file", "blob", new_id)
            # Ignore stamp-only edits on every document, including malformed replacement
            # values and stamps outside held paths that the checkpoint does not restore.
            old_text = old.decode("utf-8", "surrogateescape")
            new_text = new.decode("utf-8", "surrogateescape")
            masked = _mask_stamp(old_text, dated=False)
            if masked is not None and _mask_stamp(new_text, dated=False) == masked:
                continue
        if path == plan_path and status == "M" and old_mode == new_mode:
            old = _git_bytes(root, "cat-file", "blob", old_id)
            new = _git_bytes(root, "cat-file", "blob", new_id)
            # In memory only: this attempt's own captured clearing cannot qualify the attempt.
            if discounted_plan is not None:
                new = discounted_plan
            old_body, new_body = _minus_time_body(old), _minus_time_body(new)
            if old_body == new_body:
                continue
            masked = _mask_stamp(old_body, dated=False)
            if masked is not None and _mask_stamp(new_body, dated=False) == masked:
                continue
        return True
    return False


def put_back_lines(paths: list[str]) -> list[str]:
    """The put-back list lines: every path in backticks, without a bound.

    The record of what the runner put back is the audit's only way to name each restored path, so
    no remainder line may hide one (spec, criterion 8; 2a's F-8 replaces the bound of loop row
    L2-5).
    """
    return [f"- `{path}`" for path in paths]


# A root match starts at the text's beginning, after a character outside the prefix characters, or
# right after a `file://` scheme before the leading slash; it ends at the text's end, a newline, a
# slash, or any character outside the name characters (spec, criterion 4). The prefix characters
# are `[A-Za-z0-9._/-]`, the name characters `[A-Za-z0-9_-]`.
_PATH_PREFIX_CHARS = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._/-")
_PATH_NAME_CHARS = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-")


def _root_spellings(path: Path, marker: str, candidates: list[tuple[str, str]]) -> None:
    """Register `path` in its configured and its realpath spelling under one marker."""
    if path.is_absolute():
        candidates.append((str(path), marker))
    resolved = os.path.realpath(str(path))
    if resolved != str(path):
        candidates.append((resolved, marker))


def findings_root_markers(root: Path) -> list[tuple[str, str]]:
    """This worktree's local root spellings with the neutral markers findings write for them.

    One list per worktree: the git directory, the worktree root, the XDG state root and the home
    directory, each in its configured and its realpath spelling, deduplicated, longest first -
    equal spellings keep the precedence the spec fixes for equal roots (`<git-dir>`, `<repo>`,
    the state form, `~`), because the sort is stable (spec, criteria 3-5). A root that cannot be
    determined is left out, so the remaining roots still neutralize (criterion 6); the caller
    never sees a refusal from here.
    """
    candidates: list[tuple[str, str]] = []
    try:
        git_dir = Path(_git_output(root, "rev-parse", "--absolute-git-dir").strip())
        if not git_dir.is_absolute():
            git_dir = root / git_dir
        _root_spellings(git_dir, "<git-dir>", candidates)
    except (Refused, OSError):
        pass  # an unavailable git directory omits only its own root (spec, criterion 6)
    _root_spellings(root, "<repo>", candidates)
    # The state root itself, never the record base below it: the marker stands for the XDG
    # state root, so a record locator keeps its `/coding-harness/stage2/...` tail as literal
    # text (spec, criterion 2 of findings-no-abs-paths).
    state = os.environ.get("XDG_STATE_HOME")
    _root_spellings(Path(state) if state else Path.home() / ".local" / "state", FINDINGS_STATE_FORM, candidates)
    _root_spellings(Path.home(), "~", candidates)
    ordered: list[tuple[str, str]] = []
    seen: set[str] = set()
    for spelling, marker in candidates:
        if spelling and spelling not in seen:
            seen.add(spelling)
            ordered.append((spelling, marker))
    return sorted(ordered, key=lambda pair: -len(pair[0]))


def _neutralize_spelling(text: str, spelling: str, marker: str) -> str:
    """Every boundary-checked occurrence of `spelling` in `text` becomes `marker`.

    A candidate inside a longer name (`/Users/alice2` beside a `/Users/alice` root) or glued to a
    preceding path character fails its start check and is rescanned from its next character, so a
    shorter root never bites inside a longer spelling (spec, criterion 4).
    """
    pieces: list[str] = []
    position = 0
    while True:
        found = text.find(spelling, position)
        if found < 0:
            pieces.append(text[position:])
            return "".join(pieces)
        start = (
            found == 0
            or text[found - 1] not in _PATH_PREFIX_CHARS
            or (spelling.startswith("/") and text[max(0, found - 7) : found] == "file://")
        )
        end = found + len(spelling)
        finish = end == len(text) or text[end] not in _PATH_NAME_CHARS
        if start and finish:
            pieces.append(text[position:found])
            pieces.append(marker)
            position = end
        else:
            pieces.append(text[position : found + 1])
            position = found + 1


def neutralize_findings_paths(text: str, root: Path, roots: list[tuple[str, str]] | None = None) -> str:
    """A runner-authored findings text with this worktree's local roots in their neutral forms.

    One helper, used only where runner text reaches findings.md: the attempt blocks and the
    findings-bound `quote_block` calls, the hand-step record locator, and the phase-6 notices.
    Reviewer-authored blocks, all `release-loop` output, retry prompts, terminal messages and
    saved evidence bodies keep their bytes (spec, criteria 8 and 10-12). The longest eligible
    prefix wins and neutralization runs before `quote_block` cuts a line, so no cut leaves a root
    fragment behind (spec, criteria 4 and 13).
    """
    for spelling, marker in findings_root_markers(root) if roots is None else roots:
        text = _neutralize_spelling(text, spelling, marker)
    return text


def attempt_block(
    attempt: int,
    route: str,
    listing: str,
    files: list[str] | str,
    *,
    moved_head: bool = False,
    stopped: bool = False,
    restore_failed: bool = False,
) -> str:
    """The unquoted text of one failed attempt's block: its header, the files, the diagnostics.

    `files` is the entry list of `attempt_files`, a reason string when the trees could not be measured,
    or empty when the attempt's model changed no file. The diagnostics stand in a fenced code block
    whose fence is one backtick longer than the longest run they contain, at least three, so gate
    output with fences of its own is quoted whole (spec: the block's shape). A moved-HEAD stop
    precedes all post-run checks, so its header must not claim those checks failed.
    """
    if restore_failed:
        head = f"Attempt {attempt} ({route}) failed to restore the baseline after its stop report."
    elif stopped:
        head = f"Attempt {attempt} ({route}) stopped the run with its own stop report; no further attempt started."
    elif moved_head:
        head = f"Attempt {attempt} ({route}) stopped because the call moved HEAD; no post-run check ran."
    else:
        head = f"Attempt {attempt} ({route}) failed its post-run checks."
    if isinstance(files, str):
        # The reason is a raw git error: one line, and one full stop of this sentence's own.
        reason = " ".join(files.split()).rstrip(".")
        file_part = f"Files the attempt changed: not measured — {reason}."
    elif files:
        file_part = "Files the attempt changed (lines added, removed):\n" + "\n".join(f"- {entry}" for entry in files)
    else:
        file_part = "Files the attempt changed: none."
    longest = max((len(run) for run in re.findall(r"`+", listing)), default=2)
    fence = "`" * max(longest + 1, 3)
    return f"{head}\n\n{file_part}\n\nDiagnostics:\n{fence}text\n{listing}\n{fence}"


def quote_block(
    text: str,
    key: str | None,
    whole: tuple[str, ...] | list[str] = (),
    root: Path | None = None,
) -> str:
    """`text` as one Markdown quote: every line begins `>`, the key scrubbed, long lines cut.

    One mark on every line defeats the line-anchored readers of findings.md at once (spec, criterion 11).
    A line longer than `QUOTE_LINE_CHARS` keeps its first characters and says how many were left out
    (criterion 13). A line that is one of `whole` is never cut: the put-back list names each path in
    full, and a cut would turn two long paths into one line (spec, criterion 8; phase-6 F-12). Under
    `--stage2-off` the key is `None` and nothing is scrubbed: that run never reads it. With `root`,
    the text and every `whole` entry carry this worktree's roots in their neutral forms before the
    cut runs, so an exempt line keeps its length only after neutralization, not before (spec,
    criteria 13 and 14); the same entries reach the retry prompt raw (criterion 10).
    """
    if root is not None:
        roots = findings_root_markers(root)
        text = neutralize_findings_paths(text, root, roots)
        whole = [neutralize_findings_paths(line, root, roots) for line in whole]
    lines = []
    # An entry may itself hold line breaks (a path can): every line it splits into stays uncut (F-15).
    uncut = {part for line in whole for part in scrub(line, key).splitlines()}
    for line in scrub(text, key).splitlines():
        if len(line) > QUOTE_LINE_CHARS and line not in uncut:
            line = f"{line[:QUOTE_LINE_CHARS]} [… {len(line) - QUOTE_LINE_CHARS} characters left out …]"
        lines.append(f"> {line}" if line else ">")
    return scrub("\n".join(lines), key)


RED_SECTION_LINES = 60
RED_TOTAL_LINES = 200
TAIL_LINES = 80
GATE_START = re.compile(r"^── \[(?P<gate>[^\]]+)\] \$ ")
# Any frame line of the open gate that is not a start ends it, whatever its verdict is spelled (loop row L2-1).
GATE_END = re.compile(r"^── \[(?P<gate>[^\]]+)\] (?!\$ )(?P<verdict>.+)")
STDERR_LINES = 40


def _frame_lines(output: str) -> list[str]:
    """The output's lines, with a frame split off a line it was printed onto (phase 6, F-3).

    `verify_all.sh` echoes a gate's closing frame right after the gate's output; when that output ends without
    a newline, the frame lands on the same line.
    """
    found: list[str] = []
    for line in output.splitlines():
        cut = line.rfind("── [")
        if cut > 0 and (GATE_START.match(line[cut:]) or GATE_END.match(line[cut:])):
            found += [line[:cut], line[cut:]]
        else:
            found.append(line)
    return found


def _shrink(body: list[str], limit: int, *, subject: str = " of this gate") -> list[str]:
    """A section of at most `limit` lines, marker included: its start frame, the marker, its last lines."""
    if len(body) <= limit:
        return body
    return [body[0], f"[… {len(body) - limit + 1} lines{subject} left out …]", *body[-(limit - 2) :]]


def red_sections(output: str) -> str | None:
    """The sections of the gates `verify_all.sh` framed `RED (block)`, bounded, in run order - or None.

    A repair attempt needs the gate that blocked. The log's tail is the report-only gates (docs-links,
    markdownlint), thousands of lines after a pytest failure (bead coding-harness-zci). The red gates share
    the budget: each keeps its start frame, its last lines and its RED line, markers count against the bounds
    (phase 6, F-1 and F-2).
    """
    lines = _frame_lines(output)
    # The gates run one after another: a frame line counts only as the open gate's end or, with none open, as
    # the next gate's start - a frame quoted inside a gate's own output opens or closes nothing.
    open_gate: tuple[str, int] | None = None
    sections: list[list[str]] = []
    for index, line in enumerate(lines):
        if open_gate is None:
            start = GATE_START.match(line)
            if start:
                open_gate = (start["gate"], index)
            continue
        end = GATE_END.match(line)
        if not end or end["gate"] != open_gate[0]:
            continue
        begin, open_gate = open_gate[1], None
        if end["verdict"].startswith("RED (block)"):
            sections.append(lines[begin : index + 1])
    if not sections:
        return None
    room = RED_TOTAL_LINES
    if len(sections) * 3 > room:
        # More red gates than three lines each can hold: the first ones, and one line saying how many follow.
        shown = (room - 1) // 3
        dropped = len(sections) - shown
        sections, room = sections[:shown], room - 1
    else:
        dropped = 0
    share = min(RED_SECTION_LINES, room // len(sections))
    kept = [line for body in sections for line in _shrink(body, share)]
    if dropped:
        kept.append(f"[… {dropped} more red gate sections left out …]")
    return "\n".join(kept)


def trusted_registry(root: Path, env: dict[str, str]) -> Path:
    """A scratch mirror of the worktree whose `scripts/` is the committed one (R-19).

    `plans_registry.py` reads its repository root from its own path, so the committed code cannot
    simply run somewhere else. Worktree entries except `scripts/` and `.venv` are linked into the mirror;
    `.venv` is excluded so the guard cannot re-execute committed code under the attempt-controlled interpreter.
    The mirror’s `scripts/` comes from `HEAD`, so the renderer's code is the committed one while the data it
    renders stays the attempt's. The caller removes the mirror.

    This removes one execution path, not all of them (R-19). `make verify` still runs next, from the
    attempt's own tree: its Makefile, `scripts/verify_all.sh`, `conftest.py` and tests are all
    attempt-editable, and they run outside any sandbox with the caller's real `HOME`, `PATH` and
    `TMPDIR`. A payload moved from the renderer into a test therefore still runs. The scratch `HOME`
    and `TMPDIR` below bound the renderer only; they are not a boundary around the attempt's code.
    The residual risk is accepted, not removed: the attempt is a model the runner started itself.
    """
    mirror = Path(tempfile.mkdtemp(prefix="harness-registry-"))
    try:
        for entry in root.iterdir():
            # No `.venv`: the mirror's venv guard would re-exec into it (bead coding-harness-s55e).
            if entry.name not in ("scripts", ".venv"):
                (mirror / entry.name).symlink_to(entry.resolve())
        try:
            archive = run_git(root, "archive", "--format=tar", "HEAD", "scripts/", env=env)
        except subprocess.TimeoutExpired as error:
            # The runner's own bound, turned into a diagnostic: an escaping TimeoutExpired would end the
            # run as a traceback and leave the mirror behind (P2 of the #188 review).
            raise Refused(f"the committed scripts could not be read within {GIT_SECONDS // 60} minutes") from error
        with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as tar:
            for member in tar.getmembers():
                if not member.isfile() or not member.name.startswith("scripts/"):
                    continue
                relative = Path(member.name).relative_to("scripts")
                if ".." in relative.parts:
                    continue
                target = mirror / "scripts" / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(tar.extractfile(member).read())
    except BaseException:
        shutil.rmtree(mirror, ignore_errors=True)
        raise
    return mirror


_ATTEMPT_STAMPS: dict[Path, dt.date] = {}
"""Held documents the runner stamped in this attempt, with the day each stamp was written.

`prepare_derived` clears the registry and writes one entry per document it stamps, at that
call's own day; the checkpoint refreshes the eligible ones to its commit day, drops the ones
its held-path restore took back, and reruns the frontmatter check over exactly what remains
(stamp-day-source, criteria 7 and 8). Only `prepare_derived` and the checkpoint write it,
and `checkpoint` empties it however it ends.
"""


def prepare_derived(root: Path, env: dict[str, str], key: str | None = None) -> list[str]:
    """Stamp only changed, held documents, then render the index before verification.

    Clean documents are not an implementation's repair surface. The existing stamp leaves
    duplicate or absent headers alone, so the verifier still reports those structural errors.
    `env` is the environment of the checks that follow: the stamping day is written into it, so
    the frontmatter check judges the uncommitted documents on the same clock reading.
    Before emitting diagnostics, read the active denylist and raise Refused fail-closed if
    protection refuses, on every route including keyless routes (key=None).
    """
    # This attempt's stamps start here: the checkpoint's rerun judges exactly what this call and
    # its own refresh stamped, never an earlier attempt's leftovers (stamp-day-source, criterion 7).
    _ATTEMPT_STAMPS.clear()
    try:
        paths, excluded = check_frontmatter_current.load_map(root)
        if any(not isinstance(entry, dict) or not isinstance(entry.get("prefix"), str) for entry in paths):
            raise check_frontmatter_current.CannotMeasure("provenance paths must be mappings with string prefixes")
        errors = []
        # One writing day for the whole batch: a batch straddling midnight stamps one day, not two.
        stamp_day = clock_now().local_date
        env[check_frontmatter_current.STAMP_DAY_ENV] = stamp_day.isoformat()
        # The day reaches only the documents stamped below (phase-6 P6-1): none until they are.
        env[check_frontmatter_current.STAMPED_ENV] = "[]"
        for relative in sorted(changed_paths(root, env=env)):
            if not check_frontmatter_current.is_held(relative.as_posix(), paths, excluded):
                continue
            path = root / relative
            try:
                if not path.resolve().is_relative_to(root.resolve()):
                    raise OSError("refusing a document outside the worktree")
                if path.resolve() != root.resolve() / relative:
                    raise OSError("refusing an aliased document path")
                if path.is_file():
                    if path.stat().st_nlink > 1:
                        raise OSError("refusing a hard-linked document path")
                    check_frontmatter_current.stamp(path, stamp_day)
                    # Only a document that now carries this day was stamped: the index and a header the
                    # stamp leaves alone carry none, and the checkpoint's rerun must not judge them.
                    written = path.read_bytes().decode("utf-8", errors="replace")
                    if check_frontmatter_current.read_updated(written) == stamp_day:
                        _ATTEMPT_STAMPS[relative] = stamp_day
            except (check_frontmatter_current.CannotStamp, OSError, RuntimeError) as error:
                errors.append(f"{relative}: {error}")
        env[check_frontmatter_current.STAMPED_ENV] = json.dumps(sorted(p.as_posix() for p in _ATTEMPT_STAMPS))
        if not errors:
            index = root / "plans" / "INDEX.md"
            if not index.resolve().is_relative_to(root.resolve()):
                raise OSError("refusing an index outside the worktree: plans/INDEX.md")
            if index.resolve() != root.resolve() / "plans" / "INDEX.md":
                raise OSError("refusing an aliased index path: plans/INDEX.md")
            if index.exists() and index.stat().st_nlink > 1:
                raise OSError("refusing a hard-linked index path: plans/INDEX.md")
            mirror = trusted_registry(root, env)
            # Outside the mirror, and outside anything the worktree mirrors: the mirror links every top-level
            # entry, so a repository path named `scratch` would be written to instead (P2 of the #188 review).
            scratch = Path(tempfile.mkdtemp(prefix="harness-scratch-"))
            for name in ("home", "tmp"):
                (scratch / name).mkdir()
            try:
                done = launch(
                    [sys.executable, str(mirror / "scripts" / "plans_registry.py"), "--index"],
                    root,
                    {**env, "HOME": str(scratch / "home"), "TMPDIR": str(scratch / "tmp")},
                    key,
                    timeout=TOOL_SECONDS,
                    limit=f"the runner's tool limit after {TOOL_SECONDS // 60} minutes",
                )
            finally:
                shutil.rmtree(mirror, ignore_errors=True)
                shutil.rmtree(scratch, ignore_errors=True)
    except (
        check_frontmatter_current.CannotMeasure,
        check_frontmatter_current.CannotStamp,
        OSError,
        CallFailed,
        Refused,
        RuntimeError,
        UnicodeError,
    ) as error:
        evidence = "\n".join(protect_diagnostics(str(error), key).splitlines()[-TAIL_LINES:])
        return [f"Derived-file preparation failed: {evidence}"]
    if errors:
        evidence = "\n".join(_shrink(protect_diagnostics("\n".join(errors), key).splitlines(), TAIL_LINES))
        return [f"Derived-file preparation failed: {evidence}"]
    if done.returncode:
        text = protect_diagnostics((done.stdout or "") + (done.stderr or ""), key)
        evidence = "\n".join(text.splitlines()[-TAIL_LINES:])
        return [f"Derived-file preparation failed: index renderer exited {done.returncode}\n{evidence}"]
    return []


def verify_evidence(done: subprocess.CompletedProcess, key: str | None) -> str:
    """The bounded evidence of a red post-run check (`make verify`, or the draft's document check).

    It renders the framed gates that blocked, else the run's tail.

    Read the active denylist at diagnostic emission time and raise Refused fail-closed if
    protection refuses, on every route including keyless routes (key=None). The complete
    concatenated streams are checked before reduction; their mapped boundary retains framing.
    """
    # Protected whole, before any reduction: a cut must not split a multiline match and leave a part of it.
    raw_stdout = done.stdout or ""
    output, boundary = _protect_diagnostics(raw_stdout + (done.stderr or ""), key, len(raw_stdout))
    stdout, stderr = output[:boundary], output[boundary:]
    # verify_all.sh frames gates on standard output; a gate's standard error arrives unframed after them.
    red = red_sections(stdout)
    if red is None:
        return scrub("\n".join(output.splitlines()[-TAIL_LINES:]), key)
    evidence = "The gates that blocked, each with its last lines:\n" + red
    errors = stderr.splitlines()
    if errors:
        # Unframed: the last lines of the whole run's standard error, not of the blocking gate alone.
        cut = len(errors) - STDERR_LINES
        kept = ([f"[… {cut} earlier lines left out …]"] if cut > 0 else []) + errors[-STDERR_LINES:]
        evidence += "\n\nStandard error of the whole run, last lines:\n" + "\n".join(kept)
    return scrub(evidence, key)


def verify_evidence_text(out_text: str, err_text: str, key: str | None) -> str:
    """The bounded evidence of a red scheduler run, from its captured streams.

    The scheduler captures the same two streams the whole-run launch did, so the
    evidence is the same rendering of them.
    """
    return verify_evidence(subprocess.CompletedProcess([], 1, out_text, err_text), key)


def _gate_argv(command: str, pinned: str) -> list[str]:
    """The launch vector of one gate, with its first `python3` resolved to the pinned interpreter.

    The substitution is the shell runner's `${cmd/python3/$PYTHON}`: the first occurrence, once.
    Every gate, plain or not, starts under the shared `verify_run.shell_argv` as the shell entry
    point starts it, so a missing or non-executable program is the shell's 127 or 126 gate verdict,
    never a launch failure (decisions.md Q-9).
    """
    resolved = command.replace("python3", shlex.quote(pinned), 1)
    return verify_run.shell_argv(resolved)


def gate_env_path(root: Path, env: dict[str, str]) -> str:
    """A gate's `PATH`: the worktree's locked environment first when it exists, as the shell runner sets it."""
    path = env.get("PATH", "")
    venv_bin = root / ".venv" / "bin"
    if not ((venv_bin / "python3").is_file() and os.access(venv_bin / "python3", os.X_OK)):
        return path
    if str(venv_bin) in path.split(os.pathsep):
        return path
    return os.pathsep.join([str(venv_bin), path]).rstrip(os.pathsep)


def _scheduled_verify(root: Path, env: dict[str, str], job: str) -> tuple[str, str, int]:
    """One run of `job` through the shared two-phase scheduler; returns (stdout, stderr, exit code).

    The scheduler selects the gates from the one gate list (`ci_gates.selection_at`), runs every
    cheap gate before any admission and holds the one machine admission itself around the protected
    set — this caller passes only the launch callback, never a whole-run admission of its own. The
    callback starts each gate (`_gate_argv`) with the shared `VERIFY_SECONDS` allowance as the bound:
    the budget counts from before the first gate and the scheduler extends it by the measured
    admission wait, so a queue or memory wait consumes none of it (bead coding-harness-bxxt.6). A
    protected gate's environment carries the admission marker, and the held lock descriptors travel
    with it through `lock_slot`. Admission refusals and selection errors return a red
    result with the captured diagnostics; a stopped gate raises to the caller's handlers.
    """
    budget: dict[str, float] = {"deadline": clock_now().monotonic + VERIFY_SECONDS}
    slot: dict[str, tuple[int, ...] | None] = {"fds": ()}
    limit = f"the runner's step limit after {VERIFY_SECONDS // 60} minutes"

    # The interpreter every gate runs under, chosen by the scheduler's one rule (the shell entry
    # point's): an explicit `PYTHON` of the caller, else the worktree's own locked environment, else
    # the runner's. A gate's bare `python3` becomes this one, and its directory leads `PATH` so a gate
    # that calls `ruff` by name finds the locked one (decisions.md Q-8).
    pinned, explicit = verify_run.choose_interpreter(root, env)

    def run_gate(_gate: dict[str, object], command: str, gate_env: dict[str, str]) -> verify_run.GateProcess:
        descriptors = slot.get("fds") or ()
        pass_fds = tuple(descriptors) if gate_env.get(verify_lock.LOCK_ENV) and descriptors else ()
        path = gate_env_path(root, gate_env)
        if explicit and "/" in pinned:
            interpreter_dir = str(Path(pinned).parent)
            if interpreter_dir not in path.split(os.pathsep):
                path = os.pathsep.join([interpreter_dir, path]).rstrip(os.pathsep)
        gate_env = {**gate_env, "PYTHON": pinned, "PATH": path}
        argv = _gate_argv(str(command), pinned)
        try:
            done = launch(
                argv,
                root,
                gate_env,
                # The step limit, cut to what is left of the shared allowance when the gate starts.
                timeout=max(0.0, min(VERIFY_SECONDS, budget["deadline"] - clock_now().monotonic)),
                limit=limit,
                deadline=budget["deadline"],
                pass_fds=pass_fds,
            )
        except NotStarted as error:
            # An allowance spent before this gate is the verification's own timeout, repairable by
            # the next attempt - never the reviewer round's "could not start" (row F6-4). Any other
            # refusal (an interrupted runner) stays what it is.
            if _LAUNCH_STOPPED.is_set() or clock_now().monotonic < budget["deadline"]:
                raise
            raise StepTimedOut(f"{argv[0]} was stopped by {limit}") from error
        return verify_run.GateProcess(done.returncode, done.stdout or "", done.stderr or "")

    captured_out = io.StringIO()
    captured_err = io.StringIO()
    try:
        # The run's own temporary area with the pytest guard, as the shell entry point installs it
        # (decisions.md Q-8): a `--basetemp` outside it is refused, never cleared.
        with verify_run.guarded_tmp_area(env) as guarded:
            result = verify_run.run_verification(
                root,
                job=job,
                env=guarded,
                out=captured_out,
                err=captured_err,
                executor=run_gate,
                clock=lambda: clock_now().monotonic,
                budget=budget,
                lock_slot=slot,
                admission_command=[sys.executable, *sys.argv],
            )
    except (verify_lock.VerifyLockError, OSError, ValueError, yaml.YAMLError) as error:
        # Cheap work may already have executed. Keep its frames and diagnostics
        # alongside the refusal/selection error as an ordinary failed check.
        captured_err.write(f"verification could not complete: {error}\n")
        return captured_out.getvalue(), captured_err.getvalue(), 2
    return captured_out.getvalue(), captured_err.getvalue(), result.exit_code


def format_targets(root: Path, env: dict[str, str]) -> list[str]:
    """The change's Python files under `scripts/` and `tests/` that the format step may rewrite.

    Targets are the changes against HEAD - what the checkpoint commits and the gates measure - not
    one attempt's file list; formatting is idempotent, so a file an earlier attempt formatted stays
    as it is. A link is left out (ruff would write through it, out of the worktree), so is a
    hard-linked file, and a path that cannot be stated (`OSError`); the gates name whatever then
    stays unformatted.
    """
    targets: list[str] = []
    for relative in changed_paths(root, env=env, skip_undecodable=True):
        posix = relative.as_posix()
        if not posix.endswith(".py") or not posix.startswith(FORMAT_DIRS):
            continue
        path = root / relative
        try:
            if path.is_symlink() or not path.is_file():
                continue
            if path.resolve() != root.resolve() / relative or path.stat().st_nlink != 1:
                continue
        except OSError:
            continue
        targets.append(posix)
    return sorted(targets)


def _not_run(reason: str, key: str | None) -> str:
    """The format line of a step that did not run: the reason on one line, one full stop of its own."""
    return protect_diagnostics(f"not run — {' '.join(reason.split()).rstrip('.')}.", key)


# Every character a path can hold and still break the line the format line lands in - the block's
# first entry, the checkpoint commit message; `str.splitlines` splits on all of these. Each maps to
# its written escape, so a path holding one keeps the format line one line.
_LINE_BREAK_ESCAPES = {
    "\n": "\\n",
    "\r": "\\r",
    "\v": "\\v",
    "\f": "\\f",
    "\x1c": "\\x1c",
    "\x1d": "\\x1d",
    "\x1e": "\\x1e",
    "\x85": "\\x85",
    chr(0x2028): "\\u2028",
    chr(0x2029): "\\u2029",
}


def _one_line(path: str) -> str:
    """A target path with its line breaks written as escapes, so the format line stays one line."""
    return "".join(_LINE_BREAK_ESCAPES.get(character, character) for character in path)


def format_step(
    root: Path,
    env: dict[str, str],
    key: str | None = None,
    tools: dict[str, str] | None = None,
    *,
    inherit_admission: bool = True,
) -> str | None:
    """Ruff's safe fixes, then its formatter, over the targets - and what that changed, in one line.

    `None` without targets: no ruff process starts. A ruff that cannot start, a command that ends
    non-zero another way, findings without a safe fix or a file that does not parse - the line says
    so, and the attempt passes or fails exactly as `make verify` and the time check decide. What
    the step changed is measured by comparing each target's bytes around it, not out of ruff's
    output; a launch failure of either command makes the whole line `not run`, for the binary that
    cannot start for one cannot start for the other. A target that cannot be read is named by its
    repository path, never by the absolute one its `OSError` would carry. A target whose name holds
    a line break is written with that break escaped - the line stays one line, while ruff still gets
    the path as it is.
    """
    try:
        targets = format_targets(root, env)
    except (Refused, OSError) as error:
        return _not_run(str(error), key)
    if not targets:
        return None
    if not (root / RUFF).is_file():
        return protect_diagnostics(f"not run — no ruff at `{RUFF}`; `make venv` builds it.", key)
    problem = tool_problem(root, tools)
    if problem:
        return protect_diagnostics(f"not run — {problem}.", key)
    before: dict[str, bytes] = {}
    for target in targets:
        try:
            before[target] = (root / target).read_bytes()
        except OSError:
            # The reason names the target by its repository path; the raw error text would carry the
            # machine's absolute one into the block and the checkpoint commit message.
            return _not_run(f"cannot read `{target}`", key)
    notes: list[str] = []
    for command in RUFF_COMMANDS:
        try:
            done = launch(
                [RUFF, *command, *targets],
                root,
                # Full verification carries its admission; targeted preparation uses its
                # already stripped environment, even when this process has an active admission.
                verify_lock.inherit_env(env) if inherit_admission else dict(env),
                key,
                timeout=TOOL_SECONDS,
                limit=f"the runner's tool limit after {TOOL_SECONDS // 60} minutes",
            )
        except CallFailed as error:
            return _not_run(str(error), key)
        if done.returncode == 1 and command[0] == "check":
            # Exit 1 also covers a target that does not parse, and the exit code alone does not say
            # which of the two it left, so the note names both.
            notes.append("ruff check left findings without a safe fix or a file that does not parse")
        elif done.returncode:
            notes.append(f"ruff {command[0]} exited {done.returncode}")
    changed = []
    for target in targets:
        try:
            after = (root / target).read_bytes()
        except OSError:
            after = None  # a target that cannot be read any more counts as changed
        if after != before[target]:
            changed.append(target)
    named = ", ".join(f"`{_one_line(target)}`" for target in changed)
    line = f"ruff changed {named}" if changed else "ruff changed no file"
    if notes:
        line += "; " + "; ".join(notes)
    return protect_diagnostics(line + ".", key)


def _cheap_evidence(done: subprocess.CompletedProcess, key: str | None) -> str:
    """The bounded evidence of a red cheap command: both streams protected whole, then the tail.

    As `verify_evidence`: the complete concatenated streams are checked before any reduction, and
    a refusal of that protection propagates - a red attempt whose output cannot be made publishable
    stops the run instead of passing silently (spec, criterion 6). The streams are then tailed apart,
    as `verify_evidence` tails standard error: a long standard error (a worker crash, plugin
    warnings) must not push pytest's `FAILED` summary on standard output out of the evidence and of
    the next attempt's selection (review rows L4-3, L5-1, L8-1).
    """
    raw_stdout = done.stdout or ""
    output, boundary = _protect_diagnostics(raw_stdout + (done.stderr or ""), key, len(raw_stdout))
    stdout, stderr = output[:boundary], output[boundary:]
    evidence = "\n".join(stdout.splitlines()[-TAIL_LINES:])
    errors = stderr.splitlines()
    if errors:
        cut = len(errors) - STDERR_LINES
        kept = ([f"[… {cut} earlier lines left out …]"] if cut > 0 else []) + errors[-STDERR_LINES:]
        evidence += ("\n\n" if evidence else "") + "Standard error, last lines:\n" + "\n".join(kept)
    return scrub(evidence, key)


def _cheap_ruff(root: Path, env: dict[str, str], key: str | None, targets: list[str]) -> str | None:
    """The read-only ruff half of the cheap checks: lint, then the format check, over the targets.

    `None` when both are green. A missing ruff, a target that cannot be read, a non-zero exit, a
    timeout and a program that cannot start are all red: a cheap check that never ran is never
    cheap-green (spec, criterion 10). The targets are the format step's - ordinary, surviving,
    changed `.py` files under `scripts/` and `tests/` - so links and hard links stay out and their
    final verdict stays with the unchanged gates.
    """
    if not (root / RUFF).is_file():
        return protect_diagnostics(f"no ruff at `{RUFF}`; `make venv` builds it.", key)
    for target in targets:
        try:
            (root / target).read_bytes()
        except OSError:
            return protect_diagnostics(f"cannot read `{target}`; the cheap checks cannot run", key)
    for command, name in ((RUFF_CHECK, "check"), (RUFF_FORMAT_CHECK, "format --check")):
        identity = f"`{RUFF} {name}`"
        try:
            done = launch(
                [RUFF, *command, *targets],
                root,
                env,
                key,
                timeout=TOOL_SECONDS,
                limit=f"the runner's tool limit after {TOOL_SECONDS // 60} minutes",
            )
        except StepTimedOut as error:
            return protect_diagnostics(f"{identity} did not finish: {error}", key)
        except CallFailed as error:
            return protect_diagnostics(f"{identity} could not be run: {error}", key)
        if done.returncode:
            return f"{identity} exited {done.returncode}\n{_cheap_evidence(done, key)}"
    return None


def _is_test_module(posix: str) -> bool:
    """Whether a repository path names a `tests/**/test_*.py` file."""
    parts = posix.split("/")
    return len(parts) >= 2 and parts[0] == "tests" and posix.endswith(".py") and parts[-1].startswith("test_")


# The id is the bare node path plus an optional `[...]` parameter part, which may itself hold ` - `
# (review rows L1-3, L1-20); the message after the separator is never part of it.
FAILED_LINE = re.compile(r"^[ \t]*FAILED (tests/[^\s\[]+(?:\[.*?\])?)(?: - .*)?[ \t]*$", re.MULTILINE)


def failed_test_ids(problems: list[str]) -> list[str]:
    """The test ids pytest reported as failed in an attempt's diagnostics, in order, without duplicates.

    Read from the `FAILED <node id>` lines of pytest's short summary, in the cheap run's output and
    in `make verify`'s alike; a line cut by the summary's width (`...`) names no usable id.
    """
    found: dict[str, None] = {}
    for problem in problems:
        for match in FAILED_LINE.finditer(problem):
            ident = match.group(1).strip()
            if not ident.endswith("..."):
                found[ident] = None
    return list(found)


def _ledger_entries(plan: bytes) -> list[tuple[str, bool]]:
    """The accepted plan's criterion-ledger test references, as (`tests/x.py::test_y`, written) pairs.

    Both test forms count - a written entry and one still marked `not yet written`; a `not a test`
    row names no test, and lines inside a fence are examples, never references. The bytes are the
    accepted plan's snapshot, so a rejected attempt's own plan edits never change this list. A plan
    that cannot be decoded or read raises; a line in none of the recognized entry forms is no entry
    - the criterion-ledger gate names it, and the cheap selection neither selects nor reports it
    (spec, criterion 17).
    """
    lines = check_criterion_ledger._lines(plan.decode("utf-8"))
    fenced = check_criterion_ledger._fenced(lines)
    entries: list[tuple[str, bool]] = []
    for section in check_criterion_ledger.ledger_sections(lines):
        for number, line in section:
            if fenced[number - 1]:
                continue
            entry = check_criterion_ledger.parse_entry(line, number)
            if entry is None or entry.kind == "not a test" or not entry.path:
                continue
            entries.append((f"{entry.path}::{entry.function}", entry.kind == "test"))
    return entries


def _test_functions(source: str, filename: str) -> dict[str, str]:
    """The file's top-level `test_*` functions by name, each as its AST dump; parsed, never imported."""
    tree = ast.parse(source, filename=filename)
    return {
        node.name: ast.dump(node)
        for node in tree.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) and node.name.startswith("test_")
    }


def _top_level_names(source: str, filename: str) -> set[str]:
    """A test file's standing names: top-level functions and classes, and `Class::method` for each
    method of a top-level class; parsed, never imported. A class with a base also stands as
    `Class::*`: its inherited tests are not visible to the parse (review row F6-3)."""
    tree = ast.parse(source, filename=filename)
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
            names.add(node.name)
        if isinstance(node, ast.ClassDef):
            if node.bases:
                names.add(f"{node.name}::*")
            names.update(
                f"{node.name}::{item.name}"
                for item in node.body
                if isinstance(item, ast.FunctionDef | ast.AsyncFunctionDef)
            )
    return names


def _id_stands(rest: str, names: set[str]) -> bool:
    """Whether a node id's part after the file names a standing test: `test_x[...]` or
    `Class::method[...]` (review row L5-2); a deeper id is judged by its first two parts."""
    parts = rest.split("[", 1)[0].split("::")
    if len(parts) > 1:
        return "::".join(parts[:2]) in names or f"{parts[0]}::*" in names
    return parts[0] in names


def _standing_names(root: Path, posix: str) -> set[str]:
    """A test file's standing top-level names, with an unreadable or unparseable file named as the input.

    The parse never imports the file: a read or parse fault is a fault that names its input, never
    a missing test and never a green run (spec, criterion 9).
    """
    try:
        return _top_level_names((root / posix).read_text(encoding="utf-8"), posix)
    except (OSError, SyntaxError, UnicodeDecodeError, ValueError) as error:
        raise Refused(f"`{posix}` cannot be read or parsed ({error})") from error


def ledger_standings(root: Path, plan: bytes) -> tuple[dict[str, str], dict[str, str], list[str]]:
    """The accepted plan's ledger tests classified against the tree, before pytest is ever started.

    Returns the standing and the missing ids, each `tests/x.py::test_y` mapped to the entry's state
    (`written` or `not yet written`, written taking precedence when duplicate entries name one id),
    and one fault line per ledger test file that exists but cannot be read or parsed - named as the
    input, so the cheap check can fail on the fault instead of guessing (spec, criterion 9). A file
    that does not exist makes its ids missing, never a fault (spec, criterion 15). An existing file
    is judged by the same parsed-name check the selection uses, so a top-level `async def` stands
    and a name defined only inside a string is missing. A plan that cannot be decoded or read
    raises to the caller.
    """
    wanted: dict[str, str] = {}
    for ref, written in _ledger_entries(plan):
        state = "written" if written else "not yet written"
        if wanted.get(ref) != "written":
            wanted[ref] = state
    standing: dict[str, str] = {}
    missing: dict[str, str] = {}
    faults: list[str] = []
    names: dict[str, set[str]] = {}
    absent: set[str] = set()
    unjudgable: set[str] = set()
    for ref, state in wanted.items():
        posix, _, rest = ref.partition("::")
        if posix in unjudgable:
            continue
        if posix not in absent and posix not in names:
            try:
                exists = (root / posix).is_file()
            except OSError as error:
                unjudgable.add(posix)
                faults.append(f"`{posix}` cannot be read or parsed ({error})")
                continue
            if exists:
                try:
                    names[posix] = _standing_names(root, posix)
                except Refused as error:
                    unjudgable.add(posix)
                    faults.append(str(error))
                    continue
            else:
                absent.add(posix)
        if posix not in absent and _id_stands(rest, names[posix]):
            standing[ref] = state
        else:
            missing[ref] = state
    return standing, missing, faults


def _changed_test_ids(root: Path, env: dict[str, str], posix: str) -> list[str]:
    """In one changed test file, the ids of the test functions that are new or differ from HEAD.

    A file absent at HEAD is selected whole. Helpers, fixtures and classes are not compared: a
    failure reached only through a changed helper waits for `make verify` (decisions.md, Q-3).
    """
    # Absent at HEAD is measured, never inferred from a failing `git show`: a git failure is a
    # selection fault, not a reason to run a changed file whole (review row L6-1).
    if not _git_bytes(root, "ls-tree", "HEAD", "--", posix, env=env).strip():
        return [posix]
    before = _git_bytes(root, "show", f"HEAD:{posix}", env=env).decode("utf-8")
    old = _test_functions(before, posix)
    new = _test_functions((root / posix).read_text(encoding="utf-8"), posix)
    return [f"{posix}::{name}" for name, dump in new.items() if old.get(name) != dump]


def selected_tests(
    root: Path, env: dict[str, str], plan: bytes, previous: Sequence[str] = ()
) -> tuple[list[str] | None, str | None, dict[str, str], list[str]]:
    """The cheap pytest run's explicit targets, deduplicated and sorted, or why they cannot stand.

    Sources (spec, "Selected tests", amended by decisions.md Q-3): in each surviving changed
    `tests/**/test_*.py` file, the test functions that are new or differ from HEAD (a new file
    whole); the accepted plan's standing ledger test references, as function ids; and, on a retry,
    the ids `previous` names - the tests pytest reported as failed in the attempt before - whose
    test file and top-level test or class still stand. A ledger test whose file or function does
    not stand is classified missing and never reaches pytest: the runner names it itself, and
    standing targets run beside it (spec, criteria 1 and 3). Importers of changed `scripts/`
    modules are not selected. `None` targets with a reason - a selection failure is a diagnostic,
    never an empty green set. The third and fourth results are the ledger tests classified missing
    (`tests/x.py::test_y` to `written` or `not yet written`) and one line per existing ledger test
    file that cannot be read or parsed - a fault of its own, never a missing id (spec, criterion 9).
    """
    missing: dict[str, str] = {}
    ledger_faults: list[str] = []
    try:
        changed = changed_paths(root, env=env, skip_undecodable=True)
    except (Refused, OSError) as error:
        return None, str(error), missing, ledger_faults
    targets: set[str] = set()
    try:
        for posix in sorted(relative.as_posix() for relative in changed):
            if _is_test_module(posix) and (root / posix).is_file():
                try:
                    targets.update(_changed_test_ids(root, env, posix))
                except (OSError, SyntaxError, UnicodeDecodeError, ValueError) as error:
                    raise Refused(f"`{posix}` cannot be read or parsed ({error})") from error
        try:
            standing_ledger, missing, ledger_faults = ledger_standings(root, plan)
        except (OSError, UnicodeDecodeError, SyntaxError, ValueError) as error:
            raise Refused(f"the accepted plan cannot be read for its ledger tests ({error})") from error
        targets.update(standing_ledger)
        standing: dict[str, set[str]] = {}
        for ident in previous:
            posix, _, rest = ident.partition("::")
            if not (_is_test_module(posix) and (root / posix).is_file()):
                continue
            # A failed test the attempt removed or renamed no longer stands: pytest would refuse
            # the run on its id alone (review row L1-12).
            if posix not in standing:
                standing[posix] = _standing_names(root, posix)
            if not rest or _id_stands(rest, standing[posix]):
                # The function, not its parameter: a retry may rename a parameter, and pytest
                # refuses the whole run on an id it no longer collects (review row F6-2).
                targets.add(ident.split("[", 1)[0])
        # A whole changed file covers the standing ids it holds: a ledger id the file also names is
        # dropped as a duplicate, and one the file lacks is classified missing instead of staying a
        # target (review row L3-1, carried by the classification now).
        whole = {target for target in targets if "::" not in target}
        for posix in whole:
            _standing_names(root, posix)  # A whole file must still be readable and parseable.
        kept = sorted(t for t in targets if "::" not in t or t.split("::", 1)[0] not in whole)
    except (Refused, OSError, SyntaxError, UnicodeDecodeError, ValueError) as error:
        return None, str(error), missing, ledger_faults
    return kept, None, missing, ledger_faults


def cheap_checks(
    root: Path,
    env: dict[str, str],
    plan: Path,
    key: str | None,
    accepted_plan: bytes | None,
    previous: Sequence[str] = (),
    verb: str = "implement",
    evidence: list[str] | None = None,
) -> list[str]:
    """An attempt's own cheap checks: ruff lint, ruff format check, the ledger classification, pytest.

    `previous` is the test ids the attempt before reported as failed, on a retry. `verb` names the
    attempt type: an implement attempt owes every ledger test, a repair one only the written
    entries, so a missing unwritten-only reference alone fails no repair's cheap check (spec,
    criteria 5-7). `evidence` collects one line per missing ledger test the attempt does not owe -
    named in the attempt's record whatever the verdict, never passed to pytest (spec, criterion 2).
    Empty when all applicable commands are green. A command with no target is skipped (spec,
    criterion 4); a red, an unstartable or an over-bound command returns its bounded, protected
    diagnostic and the attempt ends before derived preparation and `make verify` (spec, criteria 1,
    2 and 10). The ledger references come from `accepted_plan` - the accepted plan's snapshot;
    without one the working plan stands in, as a direct `verify_attempt` call does.
    """
    try:
        targets = format_targets(root, env)
    except (Refused, OSError) as error:
        lines = protect_diagnostics(f"the cheap lint targets could not be listed: {error}", key).splitlines()
        return ["\n".join(_shrink(lines, TAIL_LINES))]
    if targets:
        problem = _cheap_ruff(root, env, key, targets)
        if problem:
            return [problem]
    if accepted_plan is None:
        try:
            accepted_plan = plan.read_bytes()
        except OSError as error:
            return [protect_diagnostics(f"the accepted plan could not be read for the cheap tests: {error}", key)]
    tests, fault, missing, ledger_faults = selected_tests(root, env, accepted_plan, previous)
    # Classify missing references before returning any selection or file fault, so the
    # attempt record retains the debt discovered alongside that fault.
    owed = {ref: state for ref, state in missing.items() if verb != "repair" or state == "written"}
    unowed = [
        f"missing ledger test, named but not owed ({state}): `{ref}`"
        for ref, state in sorted(missing.items())
        if ref not in owed
    ]
    if evidence is not None and unowed:
        evidence.extend(_shrink(unowed, TAIL_LINES, subject=""))
    if fault is not None or ledger_faults:
        lines = []
        if fault is not None:
            lines.append(f"the cheap tests could not be selected: {fault}")
        if ledger_faults:
            lines.extend(
                ["the cheap tests cannot be checked; a ledger test file cannot be read or parsed:", *ledger_faults]
            )
        fault_lines = protect_diagnostics("\n".join(lines), key).splitlines()
        missing_lines = protect_diagnostics(
            "\n".join(f"missing ledger test owed ({state}): `{ref}`" for ref, state in sorted(owed.items())), key
        ).splitlines()
        return [
            "\n".join(_shrink(fault_lines, TAIL_LINES, subject="") + _shrink(missing_lines, TAIL_LINES, subject=""))
        ]
    problems: list[str] = []
    if tests:
        identity = "`" + " ".join(PYTEST) + "`"
        if not (root / PYTEST[0]).is_file():
            problems.append(protect_diagnostics(f"no pytest interpreter at `{PYTEST[0]}`; `make venv` builds it.", key))
        else:
            try:
                # The targeted worker policy bounds `-n auto` outside the admission (bead
                # coding-harness-bxxt.13); a copy, so the caller's dictionary never carries it.
                done = launch(
                    [*PYTEST, *tests],
                    root,
                    targeted_pytest_env(root, env),
                    key,
                    timeout=TOOL_SECONDS,
                    limit=f"the runner's tool limit after {TOOL_SECONDS // 60} minutes",
                )
            except StepTimedOut as error:
                # Name what ran, bounded: a timeout has no output of its own (review row L1-10).
                shown_tests = ", ".join(tests[:TAIL_LINES]) + (
                    f" and {len(tests) - TAIL_LINES} more" if len(tests) > TAIL_LINES else ""
                )
                problems.append(
                    protect_diagnostics(f"{identity} did not finish: {error}\nselected tests: {shown_tests}", key)
                )
            except CallFailed as error:
                problems.append(protect_diagnostics(f"{identity} could not be run: {error}", key))
            else:
                if done.returncode:
                    problems.append(f"{identity} exited {done.returncode}\n{_cheap_evidence(done, key)}")
    if owed:
        shown_owed = "\n".join(f"`{ref}` ({state})" for ref, state in sorted(owed.items()))
        lines = protect_diagnostics(
            "the criterion ledger names tests that do not stand, and this attempt owes them: " + shown_owed, key
        ).splitlines()
        problems.append("\n".join(_shrink(lines, TAIL_LINES, subject="")))
    return problems


def must_run_refs(root: Path, plan: bytes) -> str:
    """Classify implement's ledger targets; every missing test remains owed."""
    try:
        standing, missing, faults = ledger_standings(root, plan)
    except (OSError, UnicodeDecodeError, SyntaxError, ValueError):
        return "the plan's criterion ledger could not be read for test names; follow its `## Criterion ledger` section itself"
    if not standing and not missing and not faults:
        return "none - the plan's criterion ledger names no test; write every test the plan asks for"
    lines = []
    if standing:
        lines.append("Standing ledger tests, the runner will run these pytest targets:")
        lines.extend(f"- {ref}" for ref in sorted(standing))
    if missing:
        lines.append("Missing ledger tests - owed: write them for the runner to check:")
        lines.extend(f"- {ref}" for ref in sorted(missing))
    if faults:
        lines.append("Ledger tests the runner cannot inspect, their files unreadable or unparseable - owed:")
        lines.extend(f"- {fault}" for fault in faults)
    return "\n".join(lines)


def repair_must_run_refs(root: Path, plan: bytes) -> str:
    """The repair prompt's ledger list: what the repair owes, and the unwritten debt named beside it.

    A written entry is owed whether its test stands or not - a missing one is named as owed, so the
    model writes it instead of counting on a green run (spec, criterion 7). Standing entries head
    the pytest list, and that list is all pytest ever gets: a missing id is never passed to pytest
    (spec, criterion 14). An unwritten entry whose test is missing is named but not owed (spec,
    criterion 13). A ledger test file that cannot be read or parsed is named as uninspectable,
    never as standing, and the prompt still builds (spec, criterion 16); a plan that cannot be read
    names the section to follow instead of a list.
    """
    try:
        standing, missing, faults = ledger_standings(root, plan)
    except (OSError, UnicodeDecodeError, SyntaxError, ValueError):
        return "the plan's criterion ledger could not be read for test names; follow its `## Criterion ledger` section itself"
    if not standing and not missing and not faults:
        return "none - the plan's criterion ledger names no test"
    lines = []
    if standing:
        lines.append("Standing ledger tests, the pytest targets - run them and leave them green:")
        lines.extend(f"- {ref}" for ref in sorted(standing))
    owed_missing = sorted(ref for ref, state in missing.items() if state == "written")
    if owed_missing:
        lines.append("Written ledger entries whose test is missing - owed: write them:")
        lines.extend(f"- {ref}" for ref in owed_missing)
    unowned = sorted(ref for ref, state in missing.items() if state != "written")
    if unowned:
        lines.append("Missing unwritten ledger tests - named but not owed, never passed to pytest:")
        lines.extend(f"- {ref}" for ref in unowned)
    if faults:
        lines.append(
            "Ledger tests the runner cannot inspect, their files unreadable or unparseable - the cheap check fails on these faults:"
        )
        lines.extend(f"- {fault}" for fault in faults)
    return "\n".join(lines)


MUST_RUN_DELEGATED = (
    "You cannot run commands, so the runner runs this attempt's must-run checks itself, before post-run "
    "verification: ruff lint and format checks over the changed Python files, then pytest over exactly "
    "the selected tests - the new or changed test functions, the standing accepted plan ledger tests and, on a "
    "retry, the tests the attempt before failed. "
    "Write every test the ledger names, including the rows still marked `not yet written`: a missing "
    "ledger test fails the attempt before post-run verification. The runner then runs the post-run "
    "targeted check for implement and repair - the whole touched and linked test files, ruff and the "
    "existing local gates, outside the verify admission. Implement refuses new production code without "
    "a reachable test before any test runs: add its test. When the targeted coverage cannot be "
    "established safely, the same route takes the admitted full `make verify`; a targeted red never "
    "falls back to override it, and a fresh full `make verify` runs before phase 6. Execute nothing "
    "yourself - delegation to the runner is the contract, and no extra tool is yours."
)
MUST_RUN_COMMANDS_COMMON = (
    "Before you hand back, run the must-run checks yourself and leave them green: "
    "`.venv/bin/ruff check --force-exclude --no-cache` and `.venv/bin/ruff format --check "
    "--force-exclude --no-cache` over the Python files you changed, and "
    "`.venv/bin/python3 -m pytest -q -n auto` over the standing ledger tests below - a missing "
    "ledger id is never passed to pytest. The runner runs the same cheap "
    "checks after the call, then the post-run targeted check for implement and repair - the whole "
    "touched and linked test files, ruff and the existing local gates, outside the verify admission. "
    "When the targeted coverage cannot be established safely, the same route takes the admitted "
    "full `make verify`; a targeted red never falls back to override it, and a fresh full "
    "`make verify` runs before phase 6. Findings.md is the runner's audit file: an edit "
    "of it is restored before the checks, so never put a verdict there. "
)
MUST_RUN_COMMANDS = MUST_RUN_COMMANDS_COMMON + (
    "A repair owes the proof of "
    "every finding it addresses - a test red first, named in its fixed line - and every written "
    "entry of the plan's criterion ledger, standing or missing: write it. Ledger entries still "
    "marked `not yet written` whose test is missing are named below but not owed."
)
MUST_RUN_DELEGATED_REPAIR = (
    "You cannot run commands, so the runner runs this attempt's must-run checks itself, before post-run "
    "verification: ruff lint and format checks over the changed Python files, then pytest over exactly "
    "the selected tests - the new or changed test functions, the standing tests of the accepted plan's "
    "criterion ledger and, on a retry, the tests the attempt before failed. A missing ledger id is "
    "never passed to pytest. "
    "A repair owes the proof of every finding it addresses - a test red first, named in its fixed "
    "line - and every written entry of the plan's criterion ledger, standing or missing: write it. "
    "Ledger entries still marked `not yet written` whose test is missing are named but not owed. "
    "The runner then runs the post-run targeted check for implement and repair - the whole touched "
    "and linked test files, ruff and the existing local gates, outside the verify admission. "
    "When the targeted coverage cannot be established safely, the same route takes the admitted "
    "full `make verify`; a targeted red never falls back to override it, and a fresh full "
    "`make verify` runs before phase 6. Execute nothing yourself - delegation to the runner is the "
    "contract, and no extra tool is yours."
)


@dataclass
class Targeted:
    """The coverage of one implement or repair targeted check - or the reason it must be the full check."""

    tests: list[str]  # whole test files to run, sorted
    ruff: list[str]  # touched Python files the cheap checks' ruff did not already cover
    gates: list[dict]  # the selected local gates, in the gate list's order
    fallback: str | None = None


def _baseline_inventory(root: Path, env: dict[str, str], against: str) -> set[str]:
    """Every path the baseline commit holds, as the repository's own posix names."""
    names = _git_bytes(root, "ls-tree", "-r", "-z", "--name-only", against, env=env).split(b"\0")
    return {touch_map.inventory_path(name) for name in names if name}


def new_code_without_test(root: Path, env: dict[str, str], against: str) -> list[str] | None:
    """Added production `.py`/`.sh` files the current inventory proves uncovered, or None when it cannot.

    An implement attempt with new production code and no reachable test is refused before any test
    runs or a fallback is admitted (bead coding-harness-0swp): a baseline-only, a deleted or an
    unreachable test never licenses the new file, while a test untracked in the working tree may.
    `None` means the delta or the link inventory could not be read: absence is then unproven, and
    the attempt keeps its existing fallbacks instead of a refusal. Existing uncovered code stays
    the selector's own fallback, and prompts or shared infrastructure the selector's refusals.
    """
    try:
        touched = sorted(path.as_posix() for path in changed_paths(root, env=env, against=against))
        if any(0xDC80 <= ord(char) <= 0xDCFF for path in touched for char in path):
            return None
        before = _baseline_inventory(root, env, against)
        links = _linked_tests(
            touch_map.links(touch_map.WorktreeSnapshot(str(root), env=env, timeout=GIT_SECONDS)), root
        )
    except (Refused, OSError, touch_map.CannotMeasure, ValueError, RecursionError):
        return None
    return sorted(
        posix
        for posix in touched
        if posix not in before
        and posix.endswith((".py", ".sh"))
        and not posix.startswith("prompts/")
        and posix not in SHARED_INFRASTRUCTURE
        and not _is_test_module(posix)
        and posix.rsplit("/", 1)[-1] != "conftest.py"
        and not links.get(posix)
    )


@dataclass
class GateCommand:
    assignments: list[str]
    argv: list[str]
    entrypoints: set[str]

    def locked_command(self, python: Path, original: str) -> str:
        """Replace only the parsed Python program, keeping shell assignments and literal arguments."""
        if not self.argv or self.argv[0] != "python3":
            return original
        assignments = []
        for word in self.assignments:
            name, value = word.split("=", 1)
            assignments.append(f"{name}={shlex.quote(value)}")
        return " ".join([*assignments, shlex.join([str(python), *self.argv[1:]])])


def _parse_gate_command(command: list[str]) -> GateCommand:
    """Parse leading assignments, the program and its module/script/test entrypoints once."""
    words = list(command)
    assignments = []
    while words and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", words[0]):
        assignments.append(words.pop(0))
    if not words:
        return GateCommand(assignments, words, set())
    if words[0] != "python3":
        return GateCommand(assignments, words, {words[0]})
    args = words[1:]
    entrypoints: set[str] = set()
    if len(args) >= 2 and args[0] == "-m":
        module = args[1].replace(".", "/")
        entrypoints.update((f"{module}.py", f"{module}/__main__.py", f"{module}/__init__.py"))
        args = args[2:]
    elif args:
        entrypoints.add(args[0])
        args = args[1:]
    # Keep exact file paths: directory arguments must not select the whole pytest/ruff
    # gate for every repair underneath them, nor may a basename match a different file.
    for arg in args:
        path = arg.split("::", 1)[0]
        if not arg.startswith("-") and path.endswith(".py"):
            entrypoints.add(path)
    return GateCommand(assignments, words, entrypoints)


def _linked_tests(edges: set[tuple[str, str, str]], root: Path) -> dict[str, set[str]]:
    """Per file, the surviving test modules that reach it directly or through import chains.

    Two edge kinds count, never `runs` or `reads` (bead coding-harness-0swp): a `tests` edge names
    the file a surviving `tests/**/test_*.py` module covers, and an `imports` edge names the file a
    Python source imports. The walk goes from a file to its importers and collects the `tests` edges
    of everything reached - static links only, never a claim of runtime coverage - and the visited
    set ends cycles. One graph, one closure: the caller computes this per snapshot and unions the
    results, so a chain is never fabricated across the current and the baseline graph.
    """
    importers: dict[str, set[str]] = {}
    direct: dict[str, set[str]] = {}
    for source, target, kind in edges:
        if kind == "imports":
            importers.setdefault(target, set()).add(source)
        elif kind == "tests" and _is_test_module(source) and (root / source).is_file():
            direct.setdefault(target, set()).add(source)

    def reach(node: str) -> set[str]:
        found: set[str] = set()
        seen = {node}
        waiting = [node]
        while waiting:
            for importer in sorted(importers.get(waiting.pop(), ())):
                if importer not in seen:
                    seen.add(importer)
                    waiting.append(importer)
                    found |= direct.get(importer, set())
        return found | direct.get(node, set())

    return {node: reach(node) for node in set(direct) | set(importers)}


def targeted_selection(root: Path, env: dict[str, str], against: str) -> Targeted:
    """What a targeted check covers, or why only the full check may stand in (bead coding-harness-gxwg, coding-harness-0swp).

    The touched paths are the attempt's whole delta against `against` - index, working tree, untracked
    files, both names of a rename, edits an earlier attempt left. Linked tests are the surviving test
    modules the touch map links to a touched path directly or through reverse `imports` chains; the
    working tree and the baseline each keep their own closure and their union covers the whole delta,
    so a chain is never fabricated across the two snapshots. Every surviving touched or linked test
    file runs whole. A prompt, shared test or execution configuration, an input kind outside Python
    and the documents, production code with no linked test in either graph, an aliased file or an
    unreadable inventory makes the check full instead.
    """

    def full(reason: str) -> Targeted:
        return Targeted([], [], [], reason)

    try:
        touched = sorted(path.as_posix() for path in changed_paths(root, env=env, against=against))
        if any(0xDC80 <= ord(char) <= 0xDCFF for path in touched for char in path):
            return full("a changed Git path cannot be decoded safely")
        before = _baseline_inventory(root, env, against)
    except (Refused, OSError, touch_map.CannotMeasure) as error:
        return full(f"the touched paths could not be listed ({error})")
    resolved = root.resolve()
    present: dict[str, bool] = {}
    touched_tests: list[str] = []
    code: list[str] = []
    python: list[str] = []
    for posix in touched:
        name = posix.rsplit("/", 1)[-1]
        if posix.startswith("prompts/"):
            return full("a prompt changed")
        if posix in SHARED_INFRASTRUCTURE:
            return full(f"`{posix}` is shared execution infrastructure")
        if name == "conftest.py":
            return full(f"`{posix}` is shared test configuration")
        path = root / posix
        try:
            if path.is_symlink():
                return full(f"`{posix}` is a link")
            present[posix] = path.exists()
            if present[posix] and (
                not path.is_file() or path.stat().st_nlink != 1 or path.resolve() != resolved / posix
            ):
                return full(f"`{posix}` is not an ordinary single-linked file")
        except (OSError, RuntimeError) as error:
            return full(f"`{posix}` cannot be inspected ({error})")
        if posix.endswith(".md") and posix.startswith(("plans/", "docs/")):
            continue
        if not posix.endswith(".py"):
            return full(f"`{posix}` is an input kind the targeted selector does not cover")
        if _is_test_module(posix):
            if present[posix]:
                touched_tests.append(posix)
        else:
            code.append(posix)
        if present[posix]:
            python.append(posix)
    # Two independent closures, one per snapshot: the current graph sees the attempt's own new
    # links, the baseline graph the chains a removed or renamed file sat in. Their union covers
    # the whole delta; a chain neither graph holds on its own is not coverage.
    try:
        current = _linked_tests(
            touch_map.links(touch_map.WorktreeSnapshot(str(root), env=env, timeout=GIT_SECONDS)), root
        )
    except (touch_map.CannotMeasure, OSError, ValueError, RecursionError) as error:
        return full(f"the link inventory could not be read ({error})")
    try:
        baseline = _linked_tests(
            touch_map.links(touch_map.Snapshot(str(root), against, env=env, timeout=GIT_SECONDS)), root
        )
    except (touch_map.CannotMeasure, OSError, ValueError, RecursionError) as error:
        return full(f"the link inventory could not be read ({error})")

    def linked(posix: str) -> set[str]:
        """The surviving test modules either snapshot's own closure reaches this file through."""
        return current.get(posix, set()) | baseline.get(posix, set())

    touched_set = set(touched)
    for posix in code:
        if not linked(posix):
            return full(f"`{posix}` has no linked test")
    tests = sorted(set(touched_tests).union(*(linked(posix) for posix in touched)))
    # Maintainer's option A (2026-11-04): until bead coding-harness-vg9 splits this
    # file, its whole-file run needs the admitted full check's budget. Select that
    # route before execution; a targeted timeout must still reject the attempt.
    if "tests/test_stage2.py" in tests:
        return full("the whole tests/test_stage2.py requires full verification until coding-harness-vg9 splits it")
    try:
        covered = set(format_targets(root, env))
        listed = ci_gates.gates()
    except (Refused, OSError, ValueError, yaml.YAMLError) as error:
        return full(f"the checks could not be selected ({error})")
    membership = any((posix in before) != present[posix] for posix in touched)
    gates = []
    for gate in listed:
        if gate["job"] != "verify" or not gate["local_runnable"] or not ci_gates.misst_in(gate, "lokal"):
            continue
        # The document subset always stands: a repair rewrites derived plan, findings and index text.
        # A changed entrypoint selects its own gate, and a path that appeared or vanished the kit probe.
        try:
            command = shlex.split(str(gate["command"]))
        except ValueError as error:
            return full(f"gate `{gate['id']}` has an unreadable command ({error})")
        if (
            "docs" in gate["subsets"]
            or (membership and gate["id"] == "leerprobe")
            or _parse_gate_command(command).entrypoints & touched_set
        ):
            gates.append(gate)
    return Targeted(tests, sorted(set(python) - covered), gates)


def scope_text(chosen: Targeted, result: str, notes: Sequence[str] = ()) -> str:
    """The runner-owned evidence line of one targeted check: mode, selected checks, result - never 'full green'."""
    files = ", ".join(f"`{_one_line(path)}`" for path in chosen.tests) or "none"
    ruff = ", ".join(f"`{_one_line(path)}`" for path in chosen.ruff) or "none beyond the cheap checks"
    gates = ", ".join(f"`{gate['id']}` ({gate['enforcement']})" for gate in chosen.gates) or "none"
    # The result stands first: a long line may be cut at the end by the findings quote.
    line = (
        f"targeted verification, not the full `make verify`; result: {result}; test files {files}; "
        f"extra ruff targets {ruff}; gates {gates}"
    )
    if notes:
        line += "; reported without blocking: " + ", ".join(notes)
    return line + "; a fresh full `make verify` is still required before phase 6"


def fallback_text(reason: str, result: str) -> str:
    """The evidence line of a repair whose targeted coverage could not stand: the full check, and why."""
    action = "selected" if result == "not completed" else "ran"
    return f"full `make verify` {action} (result: {result}) because the targeted coverage was not safe: {reason}"


def targeted_pytest_env(root: Path, env: dict[str, str]) -> dict[str, str]:
    """Size the targeted check's test workers without entering admission.

    The rule is the full check's own: `verify_run.worker_bound`, the smaller of half the logical
    cores and the memory in 2-GiB steps, so a change to the rule reaches both checks (review row
    L2-6). Only the readings stay this function's own (CPU affinity and `/proc/meminfo` directly on
    Linux, `sys.platform` instead of `uname`), so on a machine where the two readers see different
    cores the counts can still differ; unifying the readings would change the targeted check's
    worker policy, which bead coding-harness-bxxt.6 leaves alone.
    """
    env = dict(env)
    if env.get("PYTEST_XDIST_AUTO_NUM_WORKERS"):
        return env
    cores: int | None = None
    memory: int | None = None
    try:
        if sys.platform == "darwin":
            values = []
            for name in ("hw.logicalcpu", "hw.memsize"):
                done = launch(["/usr/sbin/sysctl", "-n", name], root, env, timeout=TOOL_SECONDS)
                raw = done.stdout.strip() if done.returncode == 0 else ""
                values.append(int(raw) if raw.isascii() and raw.isdecimal() and len(raw) <= 18 else None)
            cores, memory = values
        elif sys.platform.startswith("linux"):
            cores = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count()
            for line in Path("/proc/meminfo").read_text().splitlines():
                if line.startswith("MemTotal:"):
                    raw = line.split()[1]
                    if raw.isascii() and raw.isdecimal() and len(raw) <= 15:
                        memory = int(raw) * 1024
                    break
    except (OSError, ValueError, CallFailed):
        pass  # Unavailable readings are ignored, as in the full runner.
    workers = verify_run.worker_bound(cores, memory)
    if workers is not None:
        env["PYTEST_XDIST_AUTO_NUM_WORKERS"] = str(workers)
    else:
        env.pop("PYTEST_XDIST_AUTO_NUM_WORKERS", None)
    return env


def _gate_child_env(root: Path, env: dict[str, str]) -> dict[str, str]:
    """The environment every local gate child runs in; the gate executors share it."""
    python = root / PYTEST[0]
    # The shared state root travels to every gate child, the way the admitted run's
    # `inherit_env` hands it to a local child: the base, never the root itself, so a gate
    # resolves the same shared root without carrying any admission ownership marker.
    return {
        **env,
        "PYTHON": str(python),
        "PATH": os.pathsep.join([str(python.parent), env.get("PATH", "")]),
        "XDG_STATE_HOME": str(verify_lock.state_base()),
    }


@dataclass
class RunEveryGate:
    """What turns `run_gates` into a run through every gate, as the starting-tree check needs it.

    `label` names the check in its diagnostics, `mark` is an environment variable set on each launch,
    and `deadline` (`monotonic_now()` seconds) bounds all the gates together. The run fills `red`
    with every blocking gate that exited nonzero, beside its full protected output and exit code, and
    `not_run` with the gates the expired deadline left unfinished.
    """

    label: str
    mark: str
    deadline: float
    red: list[tuple[dict, str, int]] = field(default_factory=list)
    not_run: list[dict] = field(default_factory=list)


SHELL_CANNOT_RUN = (126, 127)  # POSIX sh: command found but not executable, command not found


def run_gates(
    root: Path,
    env: dict[str, str],
    key: str | None,
    gates: Sequence[dict],
    every: RunEveryGate | None = None,
) -> tuple[list[str], list[str]]:
    """Run the selected gates outside the verify admission: (blocking problems, reported notes).

    Gate-list order, through the locked interpreter, as `verify_all.sh` runs them - the one gate
    executor of the targeted check, of the draft's document check (bead coding-harness-0swp) and of
    the starting-tree check (bead coding-harness-yv9i.3) alike. The first blocking red, launch error
    or timeout ends the run with one bounded, protected diagnostic; a gate that only reports or
    advises is noted and never blocks, as in the local runner. A missing or non-executable locked
    interpreter is red before any gate starts, and a blocking gate whose shell answers 126 or 127
    (found but not executable, or not found) did not run to the end: it is never read as a gate
    finding (runner-preflight-gates phase-6 F-1).

    With `every`, nothing is skipped for an earlier result: a blocking nonzero exit is collected in
    `every.red` with its full output and exit code, and the problems are the blocking gates that could
    not run to the end. A gate its shared deadline leaves unfinished is collected in `every.not_run`
    instead.
    """
    label = every.label if every else TARGETED_LABEL
    python = root / PYTEST[0]
    if gates and not (python.is_file() and os.access(python, os.X_OK)):
        return [
            protect_diagnostics(
                f"{label}: no interpreter at `{PYTEST[0]}` that can run (missing or not executable); "
                "`make venv` builds it.",
                key,
            )
        ], []
    limit = f"the runner's tool limit after {TOOL_SECONDS // 60} minutes"
    gate_env = _gate_child_env(root, env)
    if every:
        gate_env[every.mark] = "1"
    bound = {"deadline": every.deadline} if every else {}
    problems: list[str] = []
    notes: list[str] = []
    for gate in gates:
        if every and monotonic_now() >= every.deadline:
            every.not_run.append(gate)
            continue
        command = str(gate["command"])
        command = _parse_gate_command(shlex.split(command)).locked_command(python, command)
        identity = f"gate `{gate['id']}` ({gate['enforcement']})"
        blocking = gate["enforcement"] == "block"
        try:
            done = launch(["sh", "-c", command], root, gate_env, key, timeout=TOOL_SECONDS, limit=limit, **bound)
        except (StepTimedOut, CallFailed) as error:
            cut_off = isinstance(error, StepTimedOut | NotStarted)
            if every and cut_off and monotonic_now() >= every.deadline:
                every.not_run.append(gate)
            elif blocking:
                problems.append(protect_diagnostics(f"{label}: {identity} did not run to the end: {error}", key))
                if not every:
                    break
            else:
                notes.append(f"`{gate['id']}` did not run to the end")
            continue
        if done.returncode in SHELL_CANNOT_RUN and blocking:
            # The shell could not start the command: the gate never measured anything.
            problems.append(
                f"{label}: {identity} did not run to the end: the shell could not start it "
                f"(exit {done.returncode})\n{_cheap_evidence(done, key)}"
            )
            if not every:
                break
            continue
        if done.returncode and blocking:
            if every:
                # The whole output: the failing files are read from it, and a bounded tail would lose some.
                output = (done.stdout or "") + "\n" + (done.stderr or "")
                every.red.append((gate, protect_diagnostics(output, key), done.returncode))
                continue
            problems.append(f"{label}: {identity} exited {done.returncode}\n{_cheap_evidence(done, key)}")
            break
        if done.returncode:
            notes.append(f"`{gate['id']}` exited {done.returncode}")
    return problems, notes


def _checked_tree(root: Path, change: str | None) -> str | None:
    """The slip comparison identity of the checked tree, or the explicit unknown.

    Contents and modes, never a commit: the checkpoint commit, stamping and audit
    finalization move the commit between a targeted check and the later full one.
    The change's own `plan.md` and `findings.md` are left out (decisions Q-3,
    bead coding-harness-bxxt.7): the runner's time line and call records, and
    phase 6's committed rows and audit lines, land there between the two checks,
    so a whole-tree identity could never pair them. Every other path counts.
    Without a change name, or when git cannot answer, the identity is unknown.
    """
    if not change:
        return None
    try:
        tree = worktree_tree(root)
        with tempfile.TemporaryDirectory(prefix="stage2-") as tmp:
            env = {**os.environ, "GIT_INDEX_FILE": str(Path(tmp) / "index")}
            _git_output(root, "read-tree", tree, env=env)
            folder = f"plans/changes/{change}"
            _git_output(
                root,
                "update-index",
                "--force-remove",
                "--",
                f"{folder}/plan.md",
                f"{folder}/findings.md",
                env=env,
            )
            return _git_output(root, "write-tree", env=env).strip()
    except (Refused, OSError):
        return None


def run_targeted(
    root: Path, env: dict[str, str], key: str | None, chosen: Targeted, change: str | None = None
) -> tuple[list[str], list[str]]:
    """Run the selected targeted check outside the verify admission, with its run evidence.

    (blocking problems, reported notes), as before. The targeted start precedes
    the checks and the end follows their completion (`verify_duration`
    bead coding-harness-bxxt.7); the checked tree is captured on both sides of
    execution, so a tree that moved during the check invalidates its own
    comparison evidence. A timed-out or failed-to-launch check is red and ends
    with a red row, never a predecessor; an exception that escapes the checks
    records no end — no green evidence exists for work that did not finish. A refused history append
    becomes a reported note and never changes the verdict. Order: ruff over the
    touched files, pytest over the whole test files, then the selected gates
    through `run_gates`. The first blocking red, launch error or timeout ends
    the run with one bounded, protected diagnostic; a missing tool is red.
    """
    receipt = verify_duration.begin_targeted_run(root, change, _checked_tree(root, change))
    problems, notes = _targeted_commands(root, env, key, chosen)
    outcome = "red" if problems else "green"
    return problems, [*notes, *verify_duration.finish_targeted_run(receipt, _checked_tree(root, change), outcome)]


def _targeted_commands(
    root: Path, env: dict[str, str], key: str | None, chosen: Targeted
) -> tuple[list[str], list[str]]:
    """The selected targeted commands themselves: (blocking problems, reported notes).

    Order: ruff over the touched files, pytest over the whole test files, then the selected gates
    through `run_gates`. The first blocking red, launch error or timeout ends the run with one
    bounded, protected diagnostic; a missing tool is red.
    """
    if chosen.ruff:
        problem = _cheap_ruff(root, env, key, chosen.ruff)
        if problem:
            return [f"{TARGETED_LABEL}: {problem}"], []
    python = root / PYTEST[0]
    if chosen.tests and not python.is_file():
        return [
            protect_diagnostics(f"{TARGETED_LABEL}: no interpreter at `{PYTEST[0]}`; `make venv` builds it.", key)
        ], []
    if chosen.tests:
        identity = "`" + " ".join(PYTEST) + "`"
        try:
            done = launch(
                [*PYTEST, *chosen.tests],
                root,
                targeted_pytest_env(root, env),
                key,
                timeout=TARGETED_PYTEST_SECONDS,
                limit=f"the runner's targeted-test limit after {TARGETED_PYTEST_SECONDS // 60} minutes",
            )
        except (StepTimedOut, CallFailed) as error:
            return [protect_diagnostics(f"{TARGETED_LABEL}: {identity} could not be run: {error}", key)], []
        if done.returncode:
            return [f"{TARGETED_LABEL}: {identity} exited {done.returncode}\n{_cheap_evidence(done, key)}"], []
    return run_gates(root, env, key, chosen.gates)


def full_verify(
    root: Path,
    env: dict[str, str],
    key: str | None,
    change: str | None = None,
    prepare: Callable[[], list[str]] | None = None,
) -> list[str]:
    """The full check through the shared two-phase scheduler: the problems, empty when it is green.

    The one full check of the runner: a targeted route whose coverage was not safe, phase 6's
    boundary and the full-mode attempt verification (whose `prepare` runs first, outside any
    admission). The scheduler selects the gates from the one gate list and holds the one machine
    admission itself, around the protected gates only; this caller passes the launch callback and
    keeps the intent-to-add postcondition. A refusal of the admission, a timeout and a red exit are
    problems; a gate the launch callback cannot start raises `CallFailed` (bead
    coding-harness-bxxt.6). The scheduler's environment carries the runner-owned comparison context
    (`verify_duration.full_run_context`), so the run's start record can later be paired with a
    targeted predecessor: the checked tree is captured after the intent-to-add entries, exactly
    what the gates are handed (bead coding-harness-bxxt.7).
    """
    problems: list[str] = []
    intended: list[bytes] = []
    try:
        if prepare is not None:
            preparation = prepare()
            if preparation:
                return preparation
        try:
            intended = intend_new_files(root, env)
        except (Refused, OSError) as error:
            return [f"the attempt's new files could not be added intent-to-add before `make verify`: {error}"]
        scheduled_env = {**env, **verify_duration.full_run_context(_checked_tree(root, change), change)}
        out_text, err_text, code = _scheduled_verify(root, scheduled_env, "verify")
        if code != 0:
            problems.append(f"`make verify` exited {code}\n{verify_evidence_text(out_text, err_text, key)}".rstrip())
    except verify_lock.VerifyLockError as error:
        problems.append(scrub(f"`make verify` could not complete: {error}", key))
    except StepTimedOut as error:
        problems.append(f"`make verify` did not finish: {error}")
    finally:
        try:
            drop_intended(root, intended, env)
        except (Refused, OSError) as error:
            problems.append(f"the attempt's intent-to-add entries could not be removed after `make verify`: {error}")
    return problems


def _targeted_body(
    root: Path,
    plan: Path,
    env: dict[str, str],
    key: str | None,
    formatted: list[str] | None,
    tools: dict[str, str] | None,
    accepted_plan: bytes | None,
    previous_failures: Sequence[str],
    against: str,
    scope: list[str] | None,
    new_file_guard: bool = False,
    clearing: ClearingEvidence | None = None,
    verb: str = "implement",
    evidence: list[str] | None = None,
) -> list[str]:
    """The targeted mode's post-run checks: the shared preparation, then the targeted or full check.

    Everything before the selection - format, cheap checks, ledger clearing, derived preparation - is
    `verify_attempt`'s own, run outside the admission and without its marker. The selection follows
    the preparation, so generated files are in it; a coverage that cannot be determined safely runs the
    admitted full check instead. A passing result is never worded as full verification. Implement adds
    the `new_file_guard`: new production code without a reachable test refuses the attempt before any
    test runs or a fallback is admitted (bead coding-harness-0swp). The clearing capture covers the
    fallback too: the clearing happened in the shared preparation, before the selection chose the
    admitted full check. `verb` and `evidence` carry the attempt type and the missing-ledger record
    into the cheap checks, so both the targeted and the admitted-full path classify the ledger the
    same way (spec, criteria 1-7).
    """
    # Nothing a targeted run starts carries or claims the verify admission.
    env = {name: value for name, value in env.items() if name not in (verify_lock.LOCK_ENV, verify_lock.TOKEN_ENV)}
    change = plan.parent.name  # the change the check verifies; it names the run evidence

    def ledger(error: BaseException) -> list[str]:
        return [
            f"the criterion ledger of {plan.name} could not be updated: {getattr(error, 'strerror', None) or error}"
        ]

    try:
        line = format_step(root, env, key, tools, inherit_admission=False)
        if formatted is not None and line is not None:
            formatted.append(line)
    except (OSError, RuntimeError, ValueError) as error:
        return ledger(error)
    if new_file_guard:
        uncovered = new_code_without_test(root, env, against)
        if uncovered:
            listing = ", ".join(f"`{_one_line(path)}`" for path in uncovered)
            return [
                f"{TARGETED_LABEL}: new production code without a reachable test: {listing} — "
                "add a test that reaches this file before the attempt can run"
            ]
    try:
        cheap = cheap_checks(root, env, plan, key, accepted_plan, previous_failures, verb=verb, evidence=evidence)
    except (OSError, RuntimeError, ValueError) as error:
        return [protect_diagnostics(f"{CHEAP_LABEL}: the cheap checks could not run: {error}", key)]
    if cheap:
        return [f"{CHEAP_LABEL}: {entry}" for entry in cheap]
    try:
        capture_ledger_clearing(root, plan, clearing)
    except (OSError, RuntimeError, ValueError) as error:
        return ledger(error)
    preparation = prepare_derived(root, env, key)
    if preparation:
        return preparation
    chosen = targeted_selection(root, env, against)
    if chosen.fallback is not None:
        # Keep the selected scope even if the full check raises before returning its result.
        if scope is not None:
            scope.append(fallback_text(chosen.fallback, "not completed"))
        problems = full_verify(root, env, key, change)
        if scope is not None:
            scope[-1] = fallback_text(chosen.fallback, "red" if problems else "green")
        return problems
    problems = []
    notes: list[str] = []
    intended: list[bytes] = []
    try:
        try:
            intended = intend_new_files(root, env)
        except (Refused, OSError) as error:
            problems.append(f"the attempt's new files could not be added intent-to-add before the checks: {error}")
        else:
            try:
                problems, notes = (
                    _targeted_commands(root, env, key, chosen)
                    if new_file_guard
                    else run_targeted(root, env, key, chosen, change)
                )
            except StepTimedOut as error:
                problems.append(
                    protect_diagnostics(f"{TARGETED_LABEL}: targeted check exceeded its time bound: {error}", key)
                )
    finally:
        try:
            drop_intended(root, intended, env)
        except (Refused, OSError) as error:
            problems.append(f"the attempt's intent-to-add entries could not be removed after the checks: {error}")
    if scope is not None:
        scope.append(scope_text(chosen, "red" if problems else "green", notes))
    return problems


def verify_attempt(
    root: Path,
    plan: Path,
    key: str | None = None,
    formatted: list[str] | None = None,
    tools: dict[str, str] | None = None,
    accepted_plan: bytes | None = None,
    previous_failures: Sequence[str] = (),
    mode: str = "full",
    against: str = "HEAD",
    scope: list[str] | None = None,
    new_file_guard: bool = False,
    clearing: ClearingEvidence | None = None,
    verb: str = "implement",
    evidence: list[str] | None = None,
) -> list[str]:
    """Format, run the cheap checks, clear derivable ledger markers, stamp documents, render, `make verify`.

    Preparation writes to the tree and executes its registry renderer. Before `make verify` the
    runner applies ruff's safe fixes and its formatter to the changed Python files under `scripts/`
    and `tests/`; when `formatted` is given, the step's line lands there. The cheap checks follow:
    read-only ruff lint and format checks, then pytest over the selected tests, with the first red,
    launch error or timeout ending the attempt before the ledger clearing, the derived preparation
    and `make verify` (spec, criteria 1, 2 and 10). Cheap green never replaces full verification.
    Return bounded diagnostics for failed preparation or postconditions, naming the gates that
    blocked. The time section must still be readable; the entry itself is the runner's
    (`run_attempts`), so the model adds none and nothing is compared with the pre-call plan.
    When `clearing` carries a container, the ledger clearing's exact rewrites are captured in it
    for the work check's discount; without one, clearing stands unchanged for direct callers.

    `mode="targeted"` is the implement and repair post-run check (bead coding-harness-0swp): the same
    format, cheap checks, ledger clearing and derived preparation run outside the verify admission,
    and the attempt's delta against `against` selects the whole touched and import-linked test files,
    ruff over the touched Python files and the existing local gates its file kinds need
    (`targeted_selection`). A coverage that cannot be determined safely runs the admitted full
    `make verify` instead, and a targeted red, launch failure or timeout fails the attempt - it never
    falls back to the full check to override it. `new_file_guard` adds the implement-only refusal of
    new production code without a reachable test. `scope` receives the runner-owned evidence line
    that names the mode, the selected checks and the result. Draft keeps its own document-only path
    (`verify_draft`). `verb` names the attempt type for the ledger classification - implement owes
    every ledger test, repair only the written entries - and `evidence` collects the missing ledger
    tests the attempt does not owe, one line each, for the attempt's record (spec, criteria 2, 5-7).
    """
    env = runner_env(
        foreign_env(
            {
                "GIT_CONFIG_COUNT": "1",
                "GIT_CONFIG_KEY_0": "commit.gpgsign",
                "GIT_CONFIG_VALUE_0": "false",
            }
        ),
        root,
    )
    tampered = tool_problem(root, tools)
    if tampered:
        # The attempt overwrote a program the runner starts: it fails here, before the renderer or
        # ruff runs, and the diagnostic names the path (R-21, acceptance criterion).
        return [tampered]
    try:
        # The marker of a test the attempt wrote is derivable, so it is not the attempt's to forget
        # (bead coding-harness-7g6h); the stamp below then sees the plan as changed. The plan is an
        # attempt-writable path: an alias (a symlink in it or its parents, a hard link) would carry the
        # write outside the worktree, so it is refused first (runner review R-1, 2026-10-25).
        relative = plan.relative_to(root)
        if plan.is_symlink() or plan.resolve() != root.resolve() / relative:
            return [f"refusing an aliased plan before clearing its ledger: {relative.as_posix()}"]
        if plan.exists() and plan.stat().st_nlink > 1:
            return [f"refusing a hard-linked plan before clearing its ledger: {relative.as_posix()}"]
    except (OSError, RuntimeError, ValueError) as error:
        return [
            f"the criterion ledger of {plan.name} could not be updated: {getattr(error, 'strerror', None) or error}"
        ]
    if mode == "targeted":
        # Implement and repair ask for this (bead coding-harness-gxwg, coding-harness-0swp): the same
        # preparation outside the admission, then the targeted checks - or the admitted full check
        # when the coverage is unsafe. A targeted red is a failed attempt, never a fallback trigger.
        targeted = _targeted_body(
            root,
            plan,
            env,
            key,
            formatted,
            tools,
            accepted_plan,
            previous_failures,
            against,
            scope,
            clearing=clearing,
            new_file_guard=new_file_guard,
            verb=verb,
            evidence=evidence,
        )
        try:
            time_log(plan)
        except Refused as error:
            targeted.append(str(error))
        return targeted

    def prepare() -> list[str]:
        # The preparation runs outside the admission, as the targeted mode's already does
        # (bead coding-harness-bxxt.6): the scheduler takes the one machine admission itself,
        # around the protected gates only, and the cheap ones never wait for the slot.
        try:
            # Ruff can normalize `def test_new ():` into the definition the ledger recognizes.
            # Clear against those final bytes, before stamping the plan and verifying (F-1).
            line = format_step(root, env, key, tools)
            if formatted is not None and line is not None:
                formatted.append(line)
        except (OSError, RuntimeError, ValueError) as error:
            return [
                f"the criterion ledger of {plan.name} could not be updated: {getattr(error, 'strerror', None) or error}"
            ]
        # The attempt's own cheap checks, before anything derived: a planted fault stops here
        # (bead coding-harness-5tyh). Cheap green continues into the clearing below.
        try:
            # The verify environment (state root, memory floor) without an admission: none is held yet.
            cheap = cheap_checks(
                root,
                verify_lock.inherit_env(env),
                plan,
                key,
                accepted_plan,
                previous_failures,
                verb=verb,
                evidence=evidence,
            )
        except (OSError, RuntimeError, ValueError) as error:
            # Named as the cheap checks' own failure, never as the ledger's (review row L7-2).
            return [protect_diagnostics(f"{CHEAP_LABEL}: the cheap checks could not run: {error}", key)]
        if cheap:
            return [f"{CHEAP_LABEL}: {entry}" for entry in cheap]
        try:
            capture_ledger_clearing(root, plan, clearing)
        except (OSError, RuntimeError, ValueError) as error:
            return [
                f"the criterion ledger of {plan.name} could not be updated: {getattr(error, 'strerror', None) or error}"
            ]
        return prepare_derived(root, env, key)

    # The one full check (`full_verify`): intent-to-add entries for the gates only, dropped again
    # whatever the verdict, so a failed run never leaves them in the operator's index and a passing
    # one is staged whole by the checkpoint (runner review R-5); a hang the attempt caused is a
    # repairable diagnostic for the next attempt (O188-4 of the #188 review).
    problems = full_verify(root, env, key, plan.parent.name, prepare=prepare)
    try:
        time_log(plan)
    except Refused as error:
        problems.append(str(error))
    return problems


# Paths a stage-2 attempt never writes, whatever `provenance.yaml` says: the runner's own rules, the
# prompts, the workflow's decision area and the tracker. `decisions/gates.yaml` is here because it has
# no provenance class of its own - the class is the maintainer's decision (R-22 of the review-swarm
# review), and until it is made the runner refuses the file rather than let a weakened gate through.
RUNNER_HELD = (
    "provenance.yaml",
    "decisions/gates.yaml",
    "model-endpoints.yaml",
    # Everything a harness loads as instructions, hooks, agents, skills or tools. `.claude/` is held
    # whole (settings, hooks, agents, commands, rules); `CLAUDE.md` would silently replace `AGENTS.md`
    # for Claude Code (docs/WORKFLOW.md §3 lists it and `.mcp.json` as "not created"); `.codex/` holds
    # the hook list, `.agents/` the skills, `.pi/` the reviewer session's own files.
    ".claude/",
    ".codex/",
    ".agents/",
    ".pi/",
    ".mcp.json",
    "CLAUDE.md",
    "prompts/",
    "templates/",
    ".github/",
    ".beads/",
    "AGENTS.md",
    "README.md",
    # Handovers and the journal are the orchestrator's record, never an attempt's (bead
    # coding-harness-t83: a Codex repair wrote its own handover on 2026-10-15).
    "docs/journal/",
)


def _human_decided_prefixes(root: Path) -> list[str]:
    """The committed map's human-decided prefixes, case-folded.

    A document under one of them keeps its date as written: the checkpoint never refreshes its
    stamp (stamp-day-source S-9, Protected areas). Read from `HEAD` like `_held_prefixes`, so the
    classes come from the committed map, never from the tree the attempt wrote.
    """
    try:
        data = yaml.safe_load(_git_output(root, "show", "HEAD:provenance.yaml"))
        # A commit without a provenance map declares no class.
        entries = data.get("paths") or [] if isinstance(data, dict) else []
        return [
            str(entry["prefix"]).casefold()
            for entry in entries
            if entry.get("allowed") and set(entry["allowed"]) == {"human-decided"}
        ]
    except (Refused, subprocess.TimeoutExpired, KeyError, TypeError, AttributeError, yaml.YAMLError) as error:
        raise Refused(f"the committed provenance map cannot be read; no attempt is committed ({error})") from error


def _held_prefixes(root: Path) -> list[str]:
    """Committed human-decided and runner-held prefixes for checkpoint protection."""
    # Case-folded on both sides: on a case-insensitive checkout `.Claude/Rules/` is `.claude/rules/` (O192-2).
    return [*_human_decided_prefixes(root), *(path.casefold() for path in RUNNER_HELD)]


def uncommittable(root: Path, change: str, keep: set[Path] | None = None) -> list[str]:
    """The changed paths a stage-2 attempt must not commit, named (R-16 of the review-swarm review).

    The classes come from the committed `provenance.yaml`, never from the tree the attempt wrote:
    a `human-decided` prefix or one of `RUNNER_HELD` is out of a model's reach, the change's own
    folder is not. `keep` holds what the verb may keep changed - a draft's own new ADR under the
    `docs/adr/` prefix is exactly that (P1 of the #192 review).
    """
    spared = {path.as_posix() for path in keep or ()}
    folder = f"plans/changes/{change}/"
    held = _held_prefixes(root)
    return sorted(
        relative.as_posix()
        for relative in changed_paths(root)
        if relative.as_posix() not in spared
        and not relative.as_posix().startswith(folder)
        and any(relative.as_posix().casefold().startswith(path) for path in held)
    )


def _commit_instant(reading: ClockReading) -> str:
    """The checkpoint reading as Git's own date: the instant shown in its local offset (S-13).

    The commit records this offset, so its `%cs` day is the reading's local date - the same day
    the checkpoint's stamps carry, whatever the machine zone does across the boundary.
    """
    return reading.utc.astimezone(dt.timezone(reading.local_offset)).isoformat(timespec="seconds")


def _stamp_for_checkpoint(path: Path, day: dt.date) -> None:
    """One changed held document's stamp, made the given day or refused by name (stamp-day-source S-4).

    A document whose header cannot carry one stamp - no frontmatter block, or two `updated:`
    lines - and one that is not valid UTF-8 refuse as `CannotStamp`: committed as they stand,
    they could never pass the frontmatter check, so no checkpoint is created for them.
    """
    try:
        text = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        raise check_frontmatter_current.CannotStamp(f"not valid UTF-8 ({exc.reason} at byte {exc.start})") from exc
    verdict = check_frontmatter_current.read_updated(text)
    if verdict in (check_frontmatter_current.NO_FRONTMATTER, check_frontmatter_current.DUPLICATE):
        raise check_frontmatter_current.CannotStamp(f"the header cannot carry one stamp ({verdict})")
    check_frontmatter_current.stamp(path, day)


def _held_at(root: Path, commit: str, relative: Path) -> bool:
    """Whether `commit` already holds the path."""
    listed = _git_output(root, "--literal-pathspecs", "ls-tree", "--name-only", "-z", commit, "--", relative.as_posix())
    return bool(listed.strip("\0"))


def _refresh_stamps(root: Path, reading: ClockReading, decided: list[str], baseline: str = "HEAD") -> list[str]:
    """Stamp every changed held document the runner maintains to the checkpoint day.

    The runner-maintained stamps (stamp-day-source S-12): a changed document the provenance map
    holds (`frontmatter: required`) that no `human-decided` prefix covers - and a document under
    such a prefix that this attempt created (`baseline` does not hold it) and `prepare_derived`
    stamped, because that stamp is the runner's own, not decided content. Each is stamped with
    the reading's local date and registered for the rerun; a linked, aliased, hard-linked or
    outside path is refused by name before any write, under the same safety rules as
    `prepare_derived`. A generated or headerless file is exempt only where the provenance map does
    not hold it (`frontmatter` other than `required`), like the plans index. Returns the named
    failures; empty means every stamp stands.
    """
    try:
        candidates = sorted(changed_paths(root))
        # Without a changed path there is no document to hold, so the map is not needed.
        paths, excluded = check_frontmatter_current.load_map(root) if candidates else ([], [])
        if any(not isinstance(entry, dict) or not isinstance(entry.get("prefix"), str) for entry in paths):
            raise check_frontmatter_current.CannotMeasure("provenance paths must be mappings with string prefixes")
        # Human-decided in either map protects: the committed one (`decided`) or the tree's own,
        # which also answers what is held - so a map the attempt changed fails closed.
        decided = [
            *decided,
            *(
                entry["prefix"].casefold()
                for entry in paths
                if entry.get("allowed") and set(entry["allowed"]) == {"human-decided"}
            ),
        ]
    except (check_frontmatter_current.CannotMeasure, Refused, TypeError) as error:
        return [str(error)]
    live = set(candidates)
    for relative in [entry for entry in _ATTEMPT_STAMPS if entry not in live]:
        # A document put back before the checkpoint differs from HEAD no more: no stamp of this
        # attempt stands in it, and the rerun must not judge its baseline bytes (S-7).
        _ATTEMPT_STAMPS.pop(relative, None)
    errors: list[str] = []
    for relative in candidates:
        posix = relative.as_posix()
        if not check_frontmatter_current.is_held(posix, paths, excluded):
            continue
        protected = any(posix.casefold().startswith(prefix) for prefix in decided)
        path = root / relative
        try:
            if protected and (relative not in _ATTEMPT_STAMPS or _held_at(root, baseline, relative)):
                # A human-decided document that existed before the attempt keeps its date as
                # written (S-9); the checkpoint never touches it.
                continue
            if not path.resolve().is_relative_to(root.resolve()):
                raise OSError("refusing a document outside the worktree")
            if path.resolve() != root.resolve() / relative:
                raise OSError("refusing an aliased document path")
            if path.is_file():
                if path.stat().st_nlink > 1:
                    raise OSError("refusing a hard-linked document path")
                _stamp_for_checkpoint(path, reading.local_date)
                _ATTEMPT_STAMPS[relative] = reading.local_date
        except (
            check_frontmatter_current.CannotStamp,
            OSError,
            RuntimeError,
            Refused,
            subprocess.TimeoutExpired,
        ) as error:
            errors.append(f"{relative}: {error}")
    return errors


def _rerun_attempt_stamps(root: Path) -> list[str]:
    """Read back every document stamped in this attempt: it must carry exactly its registered day (S-7).

    A refreshed document is registered with the checkpoint day, an earlier protected stamp with
    its writing day. A stamp that did not land, or landed as another day, is reported. Empty when
    nothing was stamped: a checkpoint without runner-maintained stamps measures nothing here.
    """
    dates = {relative.as_posix(): day for relative, day in _ATTEMPT_STAMPS.items()}
    return [
        f"{f}: {kind}" + (f" — {detail}" if detail else "")
        for f, kind, detail in check_frontmatter_current.scoped_findings(root, dates)
    ]


def checkpoint_assistants(assistant: str | Sequence[str] | None) -> list[str]:
    """The models a checkpoint names in its `Assisted-by` trailers: once each, in order.

    One model's name stands alone; a sequence holds every model whose edits the commit
    contains (spec criterion 13, decisions.md Q-1). Empty names are dropped.
    """
    if assistant is None:
        return []
    named = [assistant] if isinstance(assistant, str) else list(assistant)
    models: list[str] = []
    for name in named:
        model = str(name).strip()
        if model and model not in models:
            models.append(model)
    return models


# Earlier attempts are recorded in call order; tree IDs are retained for the existing interface.
Contribution = tuple[str, str, str]


def checkpoint_contributors(
    _root: Path, _baseline: str, contributions: Sequence[Contribution], current: str
) -> list[str]:
    """Name every model called on the checkpoint's tree, once in attempt order (Q-5)."""
    return checkpoint_assistants([*(model for model, _, _ in contributions), current])


def _commit_checkpoint(
    root: Path,
    change: str,
    baseline: str,
    key: str | None,
    ignored_before: dict[Path, tuple[int, int]] | None,
    message: str | None,
    keep: set[Path] | None,
    repair_scope: frozenset[str] | None,
    scope_baseline: set[Path] | None,
    attempt_label: str | None,
    scope_new: set[Path] | None,
    scope_rules: dict[str, bytes] | None,
    scope_ignored: dict[Path, tuple[int, int]] | None,
    scan_seen: set[str] | None,
    write_scan_record: Callable[[Path, str], None] | None,
    verb: str | None,
    assistant: str | Sequence[str] | None = None,
) -> None:
    """The guards and the commit of `checkpoint`, its one caller."""
    if key is not None:
        exposed = remove_changed_credential(
            root,
            key,
            ignored_before,
            findings=root / "plans/changes" / change / "findings.md",
            scan_seen=scan_seen,
            write_record=write_scan_record,
        )
        if exposed:
            raise Refused(credential_message(exposed))
    stamps: set[Path] = set()
    try:
        # A protected document's derived stamp may enter the run, but must not enter its commit.
        # Journal edits belong to the orchestrator, including stamp-only edits.
        # Reclassify both index and disk here: a substantive attempt edit still reaches the guard below.
        held = _held_prefixes(root)
        stamps = {
            path
            for path in changed_paths(root)
            if not path.as_posix().casefold().startswith("docs/journal/")
            and any(path.as_posix().casefold().startswith(prefix) for prefix in held)
            and derived_leftover(root, path)
        }
        # Classify without resetting stamps: a later rollback must check its entire batch
        # before even these derived bytes are restored.
        blocked = uncommittable(root, change, set(keep or ()) | stamps)
        decided = _human_decided_prefixes(root)
    except Refused as error:
        # An unreadable map is a failure of this attempt, repairable by the next one - and the edits go
        # first, so nothing the runner could not classify stays in the tree (O192-5). Preserve the
        # classification failure if the rollback itself must refuse.
        try:
            restored = restore_baseline(root, baseline, set(keep or ()) - stamps, ignored_before, verb=verb)
        except RestorationRefused as safety_error:
            preserve_attempt_failure(safety_error, error)
            raise
        raise CheckpointRolledBack(f"{error}; {restored}") from error
    if blocked:
        # The tree goes back to the baseline, but `keep` stands: what the verb itself may keep changed -
        # its change folder, a draft's own new ADR, the findings a human may have touched - is not the
        # refused attempt's to lose (P1 and P2 of the #192 review).
        reason = "the attempt changed paths a stage-2 run does not commit: " + ", ".join(
            f"`{path}`" for path in blocked
        )
        try:
            restored = restore_baseline(root, baseline, set(keep or ()) - stamps, ignored_before, verb=verb)
        except RestorationRefused as safety_error:
            preserve_attempt_failure(safety_error, Refused(reason))
            raise
        raise CheckpointRolledBack(f"{reason}; {restored}")
    if repair_scope is not None and scope_baseline is not None:
        # A repair's new files are confined to its frozen scope: the change folder, `tests/` and the
        # taken rows' Where grants (bead coding-harness-t83). Held paths took precedence above; an
        # edit to an existing tracked file is not a new file; and what the runner itself derives
        # (the rendered index, a stamp, its bytecode) is not the attempt's to answer for.
        try:
            if scope_new is None:
                # No measurement from the call itself: judge against the pre-attempt inventory the
                # same way (L3-3), with the rules and ignored files the caller froze, if any.
                candidates = attempt_new_files(root, scope_baseline, scope_rules or {}, scope_ignored)
            else:
                # Measured right after the call, before verification: what `make verify` or the
                # targeted check itself writes is never the attempt's stray (L2-11). A candidate the
                # checks removed again is gone.
                candidates = {path for path in scope_new if os.path.lexists(root / path)}
            stray = sorted(relative.as_posix() for relative in candidates if not within_scope(relative, repair_scope))
        except Refused as error:
            # An unreadable inventory fails this attempt like an unreadable held-path map: the edits
            # go first, so nothing the runner could not classify stays in the tree (L2-9).
            try:
                restored = restore_after_inventory_failure(
                    root, baseline, set(keep or ()) - stamps, ignored_before, verb=verb
                )
            except RestorationRefused as safety_error:
                preserve_attempt_failure(safety_error, error)
                raise
            raise CheckpointRolledBack(
                f"the repair scope guard could not read the file inventory ({error}); {restored}"
            ) from error
        if stray:
            names = ", ".join(f"`{path}`" for path in stray)
            reason = (
                "the repair left new files outside its scope (the change folder, `tests/` and the taken "
                f"rows' Where cells grant the rest): {names}. No commit was made."
            )
            saved = save_attempt(root, baseline, change, attempt_label or "attempt", stray=stray, reason=reason)
            try:
                restored = restore_baseline(root, baseline, set(keep or ()) - stamps, ignored_before, verb=verb)
            except RestorationRefused as safety_error:
                preserve_attempt_failure(safety_error, Refused(reason))
                raise
            raise CheckpointRolledBack(f"{reason} {saved}; {restored}")
    if stamps:
        preflight_recovery(
            root, [root / path for path in sorted(stamps)], aliases=alias_baseline(root, baseline, ignored_before)
        )
        for path in sorted(stamps):
            _git_output(root, "restore", f"--source={baseline}", "--staged", "--worktree", "--", path.as_posix())
            # The restored bytes carry no stamp of this attempt; the rerun below must not judge them.
            _ATTEMPT_STAMPS.pop(path, None)
    # One reading binds the checkpoint: the stamps it writes, the commit it records and the rerun
    # that judges them share this instant, so a verification that crossed midnight cannot commit a
    # stamp of the day before (stamp-day-source, AC 1-3; S-1 and S-13).
    reading = clock_now()
    refresh_errors = _refresh_stamps(root, reading, decided, baseline)
    rerun_errors = _rerun_attempt_stamps(root)
    if refresh_errors or rerun_errors:
        reason = "the checkpoint could not keep its runner-maintained stamps current: " + "; ".join(
            [*refresh_errors, *rerun_errors]
        )
        # A caller with an attempt has it saved under the local attempts ref, reason in the commit
        # message (S-5); a caller without one - the hand-step commit - gets the plain rollback (Q-3).
        saved = ""
        if attempt_label:
            saved = save_attempt(root, baseline, change, attempt_label, reason=reason)
        try:
            restored = restore_baseline(root, baseline, set(keep or ()) - stamps, ignored_before)
        except RestorationRefused as safety_error:
            preserve_attempt_failure(safety_error, Refused(reason))
            raise
        named = f"{reason} {saved}" if saved else reason
        raise CheckpointStampRefused(f"{named}; {restored}")
    try:
        _git_output(root, "add", "-A")
        # The same instant the stamps were read in: the commit's recorded day is the stamps' day
        # (S-1), in the reading's own offset - never a second, fresher clock read.
        commit_env = {
            **os.environ,
            "GIT_AUTHOR_DATE": _commit_instant(reading),
            "GIT_COMMITTER_DATE": _commit_instant(reading),
        }
        commit_message = message or f"feat({change}): implement accepted plan"
        # One `Assisted-by` trailer per model whose edits the commit contains (spec criterion 13;
        # decisions.md Q-1): a failed attempt's edits stay for the next attempt, which may be
        # another model. `git commit --trailer` writes them the way `git interpret-trailers`
        # reads them: into the message's own trailer block when it ends in one, so a
        # `Closes-Bead:` above stays readable, else as a new final paragraph (review row L1-3).
        trailers = [
            arg for model in checkpoint_assistants(assistant) for arg in ("--trailer", f"Assisted-by: stage2 {model}")
        ]
        _git_output(
            root,
            "-c",
            "commit.gpgsign=false",
            "-c",
            "user.name=stage2-runner",
            "-c",
            "user.email=stage2-runner@invalid",
            "-c",
            "trailer.ifexists=addIfDifferent",
            "-c",
            "trailer.where=end",
            "commit",
            "-m",
            commit_message,
            *trailers,
            env=commit_env,
        )
        count = _git_output(root, "rev-list", "--count", f"{baseline}..HEAD").strip()
    except Refused as error:
        raise CallFailed(f"the runner checkpoint failed: {error}") from error
    try:
        run_git(root, "merge-base", "--is-ancestor", baseline, "HEAD")
    except subprocess.TimeoutExpired as error:
        raise CallFailed(f"the runner checkpoint could not be measured within {GIT_SECONDS // 60} minutes") from error
    except Refused as error:
        raise CallFailed(f"the runner checkpoint failed: {error}") from error
    if count != "1":
        raise CallFailed("the runner checkpoint is not exactly one descendant commit")
    try:
        dirty = _git_output(root, "status", "--porcelain=v1", "--untracked-files=all").strip()
    except Refused as error:
        raise CallFailed(f"the runner checkpoint failed: {error}") from error
    if dirty:
        raise CallFailed("the runner checkpoint left a dirty worktree")


def checkpoint(
    root: Path,
    change: str,
    baseline: str,
    key: str | None = None,
    ignored_before: dict[Path, tuple[int, int]] | None = None,
    message: str | None = None,
    keep: set[Path] | None = None,
    repair_scope: frozenset[str] | None = None,
    scope_baseline: set[Path] | None = None,
    attempt_label: str | None = None,
    scope_new: set[Path] | None = None,
    scope_rules: dict[str, bytes] | None = None,
    scope_ignored: dict[Path, tuple[int, int]] | None = None,
    scan_seen: set[str] | None = None,
    write_scan_record: Callable[[Path, str], None] | None = None,
    verb: str | None = None,
    assistant: str | Sequence[str] | None = None,
) -> None:
    """Commit a passing work phase and prove the one clean descendant commit.

    `scan_seen` and `write_scan_record` carry the calling attempt's dedup interval and its one
    findings writer, so the pre-commit scan does not append a record the attempt already wrote
    (restore-keeps-runner-entries, criterion 6) and the rollback restore keeps the one it wrote.
    The attempt's stamp registry is consumed here, whether the checkpoint commits or refuses.
    `assistant` names the model, or every model, whose edits the commit holds; each becomes
    one `Assisted-by: stage2 <model>` trailer in the message's trailer block (spec criterion 13,
    this change).
    """
    try:
        _commit_checkpoint(
            root,
            change,
            baseline,
            key,
            ignored_before,
            message,
            keep,
            repair_scope,
            scope_baseline,
            attempt_label,
            scope_new,
            scope_rules,
            scope_ignored,
            scan_seen,
            write_scan_record,
            verb,
            assistant,
        )
    finally:
        _ATTEMPT_STAMPS.clear()


# ---------------------------------------------------------------------------
# The repair of the taken findings
# ---------------------------------------------------------------------------


def red_first_python(root: Path) -> str:
    """The interpreter of a red-first run: the checkout's venv when it is executable, else this one."""
    venv = root / ".venv" / "bin" / "python3"
    return str(venv) if (venv.is_file() and os.access(venv, os.X_OK)) else sys.executable


def _ref_targets(root: Path) -> dict[str, str]:
    """Every ref's object and symbolic target, including HEAD's detached state."""
    listing = _git_output(root, "for-each-ref", "--format=%(refname) %(objectname) %(symref)")
    refs = {name: target.rstrip() for name, _, target in (line.partition(" ") for line in listing.splitlines() if line)}
    head = _git_output(root, "rev-parse", "HEAD").strip()
    symbolic = _git_output(root, "symbolic-ref", "-q", "HEAD", allow={1: r""}).strip()
    refs["HEAD"] = f"{head} {symbolic or '(detached)'}"
    return refs


def _red_report_bytes(path: Path) -> bytes | None:
    """The outcome record's bytes, or None when it cannot be read."""
    try:
        return path.read_bytes()
    except OSError:
        return None


def _red_own_selector(nodeid: str, selector: str) -> bool:
    """Whether a recorded node id is the requested test or one of its parameterized cases."""
    return nodeid == selector or nodeid.startswith(selector + "[")


def _red_record_fault(
    record: bytes | None, token: str, selector: str, *, passing: bool = False, check_exit: bool = True
) -> str | None:
    """Why the outcome record cannot prove this invocation red first, or None when it can.

    The record must be this selector's and this invocation's (a fresh token binds it to one run),
    show a finished session that pytest ended as a failing run, and hold phases that prove at least
    one call of the requested test failing by an ordinary assertion or pytest's own failed outcome
    (`pytest.fail.Exception`: a DID-NOT-RAISE `pytest.raises`, a DID-NOT-WARN `pytest.warns`, an
    explicit body `pytest.fail`, a subclass included), passing setup and teardown for every selected case and no other outcome
    among the calls. The fixed-code proof runs the same classifier with `passing`: the session must
    have ended as a passing run and every selected call to have passed. Text quoted from the
    record - a foreign selector, a node id - is the caller's to scrub before it reaches a
    diagnostic.
    """
    if record is None:
        return "the outcome record is missing; the named test's outcome cannot be proven"
    try:
        parsed = json.loads(record.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return "the outcome record is not readable JSON"
    if not isinstance(parsed, dict):
        return "the outcome record is not a JSON object"
    if parsed.get("schema") != 1:
        return f"the outcome record has schema {parsed.get('schema')!r}, not 1"
    named = parsed.get("selector")
    if named != selector:
        return f"the outcome record names `{_one_line(str(named))}`, not the requested test"
    if parsed.get("token") != token:
        return "the outcome record is not this invocation's (a stale or foreign token)"
    session = parsed.get("session")
    if not isinstance(session, dict) or session.get("finished") is not True:
        return "the outcome record shows no finished session; the run's outcome cannot be proven"
    expected_exit = 0 if passing else 1
    # `check_exit=False` reads the record for what the cases did, when pytest's own exit already
    # refused the run: the refusal then names the first true outcome, not the session status.
    if check_exit and session.get("exitstatus") != expected_exit:
        expected_run = "passing" if passing else "failing"
        return f"the session ended {session.get('exitstatus')!r}, not as a {expected_run} run"
    errors, selected, phases = (parsed.get("collection_errors"), parsed.get("selected"), parsed.get("phases"))
    if not isinstance(errors, list) or not isinstance(selected, list) or not isinstance(phases, list):
        return "the outcome record does not hold the collection errors, the selection and the phases"
    if errors:
        return "collection failed before any selected test ran: " + ", ".join(
            f"`{_one_line(str(nodeid))}`" for nodeid in errors
        )
    if not selected:
        return "no test was selected; the named test did not run"
    for nodeid in (*selected, *(phase.get("nodeid") for phase in phases if isinstance(phase, dict))):
        if not isinstance(nodeid, str) or not _red_own_selector(nodeid, selector):
            return f"the outcome record names `{_one_line(str(nodeid))}`, not the requested test"
    by_case: dict[str, dict[str, dict]] = {}
    for phase in phases:
        if not isinstance(phase, dict):
            return "the outcome record holds a phase that is not an object"
        nodeid, name, recorded = phase.get("nodeid"), phase.get("phase"), phase.get("outcome")
        if (
            not isinstance(nodeid, str)
            or name not in ("setup", "call", "teardown")
            or recorded not in ("passed", "failed", "skipped")
            or not isinstance(phase.get("assertion"), bool)
            or not isinstance(phase.get("pytest_failed"), bool)
            or not isinstance(phase.get("expected"), bool)
            or not (phase.get("exception") is None or isinstance(phase.get("exception"), str))
        ):
            return "the outcome record holds a phase of an invalid form"
        case = by_case.setdefault(nodeid, {})
        if name in case:
            return f"the outcome record holds two {name} phases for `{_one_line(nodeid)}`"
        case[name] = phase
    red = False
    for nodeid in selected:
        case = by_case.get(nodeid)
        if case is None:
            return f"the outcome record holds no phases for `{_one_line(nodeid)}`"
        # A failed setup records no call phase, so the setup and teardown verdicts come before the
        # presence of the other phases: the refusal must name the failure, not the phase the
        # failure removed (a missing dependency's fixture error, bead coding-harness-omp).
        if "setup" not in case:
            return f"the outcome record holds no setup phase for `{_one_line(nodeid)}`"
        if case["setup"]["outcome"] != "passed":
            return (
                f"the setup phase of `{_one_line(nodeid)}` ended {case['setup']['outcome']}; "
                "red first needs passing setup and teardown"
            )
        if "teardown" not in case:
            return f"the outcome record holds no teardown phase for `{_one_line(nodeid)}`"
        if case["teardown"]["outcome"] != "passed":
            return (
                f"the teardown phase of `{_one_line(nodeid)}` ended {case['teardown']['outcome']}; "
                "red first needs passing setup and teardown"
            )
        if "call" not in case:
            return f"the outcome record holds no call phase for `{_one_line(nodeid)}`"
        call = case["call"]
        if call["expected"]:
            return f"the call of `{_one_line(nodeid)}` is marked expected-failing or unexpectedly passed"
        if call["outcome"] == "skipped":
            return f"the call of `{_one_line(nodeid)}` was skipped"
        if passing and call["outcome"] != "passed":
            return (
                f"the call of `{_one_line(nodeid)}` ended {call['outcome']}; fixed-code proof needs every case to pass"
            )
        if call["outcome"] == "failed":
            # By the probe's exception-type flags, never by the recorded name: an application class
            # merely named `Failed` refuses, and so does a missing helper's error.
            if not (call["assertion"] or call["pytest_failed"]):
                # One wording for every name: a class merely named `Failed` or `AssertionError`
                # reads as what it is, without a special case per name.
                return (
                    f"the call of `{_one_line(nodeid)}` failed with {call['exception'] or 'an exception'}, "
                    "which is neither Python's AssertionError nor pytest's own failed outcome (pytest.fail.Exception)"
                )
            red = True
        elif call["outcome"] != "passed":
            return f"the call of `{_one_line(nodeid)}` ended {call['outcome']!r}"
    if not passing and not red:
        if not check_exit:
            return "the named test passed; no selected call failed"
        return "no selected call failed by an assertion or pytest's own failed outcome; the run is green for the requested test"
    return None


RED_DIAGNOSTIC_LINES = 40
RED_DIAGNOSTIC_CHARS = 4000
RED_DIAGNOSTIC_MARKER = "[... truncated]"


def _red_record_selected(record: bytes | None) -> bool:
    """Whether the outcome record exists and holds at least one selected case."""
    if record is None:
        return False
    try:
        parsed = json.loads(record.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return False
    return isinstance(parsed, dict) and isinstance(parsed.get("selected"), list) and bool(parsed["selected"])


def _red_failing_cases(record: bytes | None, token: str, selector: str) -> set[str]:
    """The distinct failing case ids this invocation's record shows; empty when it shows none.

    A case counts when its call phase failed by an ordinary assertion or pytest's own failed
    outcome, not expected-failing - the qualifying failure `_red_record_fault` accepts, from this
    invocation's record only. The count is evidence of a proof's breadth across a row's listed
    places, never runtime line tracing (spec, criterion 5; decisions.md#Q-2).
    """
    if record is None:
        return set()
    try:
        parsed = json.loads(record.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return set()
    if not isinstance(parsed, dict) or parsed.get("schema") != 1 or parsed.get("token") != token:
        return set()
    if parsed.get("selector") != selector or not isinstance(parsed.get("phases"), list):
        return set()
    cases: set[str] = set()
    for phase in parsed["phases"]:
        if not isinstance(phase, dict) or not isinstance(phase.get("nodeid"), str):
            continue
        if not _red_own_selector(phase["nodeid"], selector):
            continue
        if (
            phase.get("phase") == "call"
            and phase.get("outcome") == "failed"
            and not phase.get("expected")
            and (phase.get("assertion") is True or phase.get("pytest_failed") is True)
        ):
            cases.add(phase["nodeid"])
    return cases


def _red_pre_record_diagnostic(done: subprocess.CompletedProcess, key: str | None) -> str:
    """The protected tail of pytest's combined output, within the line and character caps.

    The whole text is protected before any cut, so no secret is split across the cut; a protection
    failure raises `Refused` and nothing of the output is shown. The cap counts the marker.
    """
    combined = "\n".join(part for part in ((done.stdout or ""), (done.stderr or "")) if part.strip())
    safe = protect_diagnostics(combined, key).strip("\n")
    lines = safe.splitlines()
    if len(lines) <= RED_DIAGNOSTIC_LINES and len(safe) <= RED_DIAGNOSTIC_CHARS:
        return safe
    kept = lines[-(RED_DIAGNOSTIC_LINES - 1) :]
    while len(kept) > 1 and len("\n".join([RED_DIAGNOSTIC_MARKER, *kept])) > RED_DIAGNOSTIC_CHARS:
        kept = kept[1:]
    if kept:
        available = RED_DIAGNOSTIC_CHARS - len(RED_DIAGNOSTIC_MARKER) - 1
        kept[-1] = kept[-1][-available:]
    return "\n".join([RED_DIAGNOSTIC_MARKER, *kept])


def _remove_private(path: Path) -> str | None:
    """Remove one proof's private directory; a failure is named, never ignored.

    The private repository and its store are the proof's own scratch: deleting them after the
    measurement is normal cleanup, never permission to delete a source reference. A failed
    removal is reported, so no successful proof stands on a leftover (spec, criterion 8).
    """
    try:
        shutil.rmtree(path)
    except OSError as error:
        return f"{error.strerror or error} ({path})"
    return None


def _private_repository(root: Path, destination: Path, checkout: str) -> None:
    """Create a proof's private repository at `destination`, its checkout materialized at `checkout`.

    The clone carries the source's objects wholesale - unreferenced ones included - with no
    hardlinks and no object alternates, so the proof runs against bytes of its own and a local
    object copy carries the fixed tree `worktree_tree` wrote without a ref. Every source ref is
    preserved under its own name first, so a ref the source already had stays a move in the
    proof's store, not an accidental creation; the remote configuration goes, so an ordinary
    Git operation in the proof has no path back to the source. HEAD is detached at `checkout`
    when it names the baseline commit, or at the source's HEAD for a fixed-code tree id.
    `checkout` is read into the index and the working tree, leaving a baseline clean against
    its own commit. The source's refs, index and worktree are read here, never
    written (spec, criteria 1 and 6).
    """
    # Snapshot before copying objects: later source refs may name objects the clone never saw.
    refs = _ref_targets(root)
    head = refs.pop("HEAD").split(" ", 1)[0]
    _git_output(root, "clone", "--quiet", "--no-hardlinks", str(root), str(destination))
    # An alternates file makes the clone depend on another object store. Refuse rather than
    # silently discarding that dependency and assuming all required objects were copied.
    alternates = destination / ".git" / "objects" / "info" / "alternates"
    if alternates.exists() or alternates.is_symlink():
        raise Refused("the private repository contains objects/info/alternates")
    _git_output(destination, "remote", "remove", "origin")
    if _git_output(destination, "cat-file", "-t", checkout).strip() == "commit":
        head = checkout
    # Detach HEAD in its own transaction before updating its former referent. Git
    # otherwise refuses both names in one transaction, even with --no-deref.
    _git_output(
        destination,
        "update-ref",
        "--no-deref",
        "--stdin",
        stdin=(
            f"start\nupdate HEAD {head}\nprepare\ncommit\nstart\n"
            + "".join(f"update {name} {target}\n" for name, target in refs.items() if " " not in target)
            + "prepare\ncommit\n"
        ),
    )
    # Measurements retain both the resolved object and symbolic target. Restore
    # symbolic refs by kind, using symbolic-ref for Git versions without symref-update.
    for name, target in refs.items():
        _, _, symbolic = target.partition(" ")
        if symbolic:
            _git_output(destination, "symbolic-ref", name, symbolic)
    _git_output(destination, "read-tree", "--reset", "-u", checkout)


def _proof_ref_targets(root: Path) -> dict[str, tuple[str, str]]:
    """Measure logical private refs, refusing nonregular entries before Git reads them."""
    store = root / ".git"
    names: set[str] = set()

    def regular(path: Path) -> bool:
        try:
            mode = path.lstat().st_mode
        except FileNotFoundError:
            return False
        if not stat.S_ISREG(mode):
            raise Refused(f"the private reference entry is not a regular file: {path.relative_to(store)}")
        return True

    def walk(directory: Path) -> None:
        try:
            mode = directory.lstat().st_mode
        except FileNotFoundError:
            return
        if not stat.S_ISDIR(mode):
            raise Refused(f"the private reference entry is not a directory: {directory.relative_to(store)}")
        for path in directory.iterdir():
            mode = path.lstat().st_mode
            if stat.S_ISDIR(mode):
                walk(path)
            elif regular(path):
                names.add(path.relative_to(store).as_posix())

    walk(store / "refs")
    if not regular(store / "HEAD"):
        raise Refused("the private reference HEAD is missing")
    names.add("HEAD")
    packed = store / "packed-refs"
    if regular(packed):
        for line in packed.read_text(encoding="utf-8").splitlines():
            if not line or line.startswith(("#", "^")):
                continue
            _, separator, name = line.partition(" ")
            if not separator or not name.startswith("refs/"):
                raise Refused("the private packed-refs listing is malformed")
            names.add(name)
    snapshot = {}
    for name in sorted(names):
        symbolic = _git_output(root, "symbolic-ref", "--no-recurse", "-q", name, allow={1: r""}).strip()
        if symbolic:
            snapshot[name] = ("symbolic", symbolic)
        else:
            target = _git_output(root, "rev-parse", "--verify", "-q", name).strip()
            snapshot[name] = ("object", target)
    return snapshot


def _proof_reference_guard(
    root: Path, before: dict[str, str], test: str, key: str | None, logical_before: dict[str, tuple[str, str]] | None
) -> str | None:
    """Measure private refs before disposal, with one scrubbed verdict for both proof paths."""
    changed: set[str] = set()
    faults = []
    if logical_before is not None:
        try:
            logical_after = _proof_ref_targets(root)
        except Exception as error:
            # Do not let Git inspect an entry the safe walk has already refused.
            return scrub(f"{test}: the private logical ref listing failed ({error})", key)
        changed.update(
            name
            for name in logical_before.keys() | logical_after.keys()
            if logical_before.get(name) != logical_after.get(name)
        )
    try:
        after = _ref_targets(root)
    except Exception as error:
        faults.append(f"the private ref listing failed ({error})")
    else:
        changed.update(ref for ref in before.keys() | after.keys() if before.get(ref) != after.get(ref))
    if changed:
        faults.append("refs changed while the named test ran: " + ", ".join(sorted(changed)))
    return scrub(f"{test}: {'; '.join(faults)}", key) if faults else None


GUARD_SOURCE_PROBE_SOURCE = '''

class GuardSourceProbe:
    """Read the functions pytest actually collected, including overwritten definitions."""

    def pytest_collection_finish(self, session):
        import inspect

        fault = None
        try:
            if not session.items:
                fault = "the guard source check collected no tests"
            for item in session.items:
                if "STAGE2_PLANT_FAULT" not in inspect.getsource(item.function):
                    function = _SELECTOR.partition("::")[2]
                    fault = (
                        f"{_SELECTOR} names STAGE2_PLANT_FAULT nowhere in `{function}`; "
                        "a guard proof plants nothing there"
                    )
                    break
        except Exception:
            fault = "the collected guard function's source could not be read"
        with open(_REPORT + ".source", "w", encoding="utf-8") as stream:
            json.dump({"token": _TOKEN, "selector": _SELECTOR, "fault": fault}, stream)
'''


def _attempt_tree_proof(
    root: Path,
    test: str,
    key: str | None,
    tools: dict[str, str] | None,
    *,
    planted: bool,
    leg: str,
    failing: set[str] | None = None,
) -> str | None:
    """Run the named test on the attempt's tree under the runner-owned probe; None when the leg proves.

    This is the one execution the fixed-code proof and the guard proof share (ADR 0023): the tool
    snapshot, the environment filtering, the pinned interpreter, the admission lock, the time limit,
    the tree and ref snapshots and the scrubbed diagnostics are the same. The clean legs expect exit
    0 and every selected case passing; the planted leg alone adds `STAGE2_PLANT_FAULT=1` to its own
    environment after the caller's is filtered away - a caller's value supplies neither launch - and
    expects the qualifying red the red-first classifier states. Each call carries its own token,
    report and time limit; `leg` names the proof in every refusal.

    The proof runs in a private repository of its own: the source worktree's current Git-visible
    tree is materialized in the checkout, so the attempt's bytes are what runs, and another
    session's Git activity in the source cannot void the proof. A proof that changes its own tree
    or any of its own refs is refused, with every changed reference named; nothing in the source
    is compared, deleted or reset, and the private repository is removed on every exit.
    """
    tampered = tool_problem(root, tools)
    if tampered:
        return f"{test}: {leg}: {tampered}"
    bootstrap = (
        "import importlib.util, sys, pytest; "
        "spec = importlib.util.spec_from_file_location('stage2_fixed_probe', sys.argv[1]); "
        "probe = importlib.util.module_from_spec(spec); spec.loader.exec_module(probe); "
        "plugins = [probe] + ([probe.GuardSourceProbe()] if hasattr(probe, 'GuardSourceProbe') else []); "
        "raise SystemExit(pytest.main(['-q', '-p', 'no:cacheprovider', sys.argv[2]], plugins=plugins))"
    )
    token = os.urandom(16).hex()
    tmp = None
    fault = None
    cleanup = None
    named: list[str] = []
    refs_before: dict[str, str] | None = None
    logical_refs_before: dict[str, tuple[str, str]] | None = None
    tree_before: str | None = None
    private: Path | None = None
    ref_fault = None
    try:
        tmp = Path(tempfile.mkdtemp(prefix="stage2-fixed-"))
        private = tmp / "tree"
        probe = tmp / "probe.py"
        report = tmp / "outcome.json"
        probe.write_text(RED_PROBE_SOURCE + (GUARD_SOURCE_PROBE_SOURCE if planted else ""), encoding="utf-8")
        # The fixed tree is captured before the clone copies objects: the tree `worktree_tree`
        # writes is unreferenced, and the local object copy carries it; a tree the clone cannot
        # read refuses the proof instead of running older bytes.
        fixed_tree = worktree_tree(root)
        _private_repository(root, private, fixed_tree)
        logical_refs_before = _proof_ref_targets(private)
        refs_before = _ref_targets(private)
        tree_before = worktree_tree(private)
        # One machine-wide admission around the timed proof; queue and memory waits consume
        # none of the proof's time limit (bead coding-harness-p6mu).
        with verify_lock.hold_admission(["pytest", test]) as owned:
            own = {
                "STAGE2_RED_REPORT": str(report),
                "STAGE2_RED_TOKEN": token,
                "STAGE2_RED_SELECTOR": test,
            }
            if planted:
                own[GUARD_SWITCH] = "1"
            done = launch(
                [red_first_python(root), "-c", bootstrap, str(probe), test],
                private,
                verify_lock.inherit_env(
                    runner_env(
                        foreign_env(own),
                        root,
                        tmp,
                    )
                ),
                key,
                timeout=RED_FIRST_MINUTES * 60,
                limit=f"the {leg} time limit",
                pass_fds=_lock_fds(owned),
            )
        recorded = _red_report_bytes(report)
        fault = _red_record_fault(recorded, token, test, passing=not planted)
        if planted and failing is not None:
            failing |= _red_failing_cases(recorded, token, test)
        if planted:
            if done.returncode != 1:
                fault = (
                    "pytest ended "
                    f"{done.returncode} on the planted run; a guard proof needs exit 1 with an "
                    "assertion failure or pytest's own failed outcome"
                ) + (f"; {fault}" if fault else "")
        elif done.returncode != 0:
            fault = f"pytest ended {done.returncode} on the fixed code" + (f"; {fault}" if fault else "")
        if planted:
            # Collection is performed in the same private tree and invocation as the proof.
            # inspect.getsource follows pytest's actual function, rather than guessing from ASTs.
            try:
                source = json.loads(report.with_suffix(".json.source").read_text(encoding="utf-8"))
                if (
                    not isinstance(source, dict)
                    or source.get("token") != token
                    or source.get("selector") != test
                    or (source.get("fault") is not None and not isinstance(source["fault"], str))
                    or "fault" not in source
                ):
                    raise ValueError("invalid guard source record")
            except (OSError, ValueError):
                source_fault = "the collected guard source record is missing or invalid"
            else:
                source_fault = source["fault"]
            if source_fault:
                fault = f"{fault}; {source_fault}" if fault else source_fault
    except (CallFailed, Refused, OSError, verify_lock.VerifyLockError) as error:
        fault = str(error)
    finally:
        try:
            # The private store's own names and targets are compared before it is deleted, on a
            # launch failure or a timeout exactly as on a finished run; the source's refs are not
            # an acceptance condition and are not read here.
            if refs_before is not None and private is not None:
                ref_fault = _proof_reference_guard(private, refs_before, test, key, logical_refs_before)
            if tree_before is not None and private is not None:
                try:
                    tree_now = worktree_tree(private)
                except Exception as error:
                    named.append(f"the private tree could not be measured ({error})")
                else:
                    if tree_now != tree_before:
                        named.append(f"the private checkout changed while the {leg} ran")
        finally:
            if tmp is not None:
                cleanup = _remove_private(tmp)
    if named:
        fault = f"{fault}; {'; '.join(named)}" if fault else "; ".join(named)
    if cleanup is not None:
        removal = f"the private {leg} repository could not be removed ({cleanup})"
        fault = f"{fault}; {removal}" if fault else removal
    outcome = scrub(f"{test}: {leg}: {fault}", key) if fault else None
    if ref_fault:
        outcome = f"{outcome}\n{ref_fault}" if outcome else ref_fault
    return outcome


def fixed_test_proof(root: Path, test: str, key: str | None, tools: dict[str, str] | None = None) -> str | None:
    """Prove the named test actually passes on fixed code before writing its evidence mark (O199-1).

    A green suite can include a skipped or expected-failing named test. The same runner-owned probe
    used for red first must show passing setup, call and teardown for every selected case here.
    The proof runs in a private repository of its own: the source worktree's current Git-visible
    tree - uncommitted changes, deletions, new files, file modes and symlinks included - is
    materialized in the checkout, so the attempt's bytes are what runs, and another session's Git
    activity in the source cannot void the proof. A proof that changes its own tree or any of its
    own refs is refused, with every changed reference named; nothing in the source is compared,
    deleted or reset, and the private repository is removed on every exit.
    """
    return _attempt_tree_proof(root, test, key, tools, planted=False, leg="fixed-code proof")


def guard_test_proof(
    root: Path, test: str, key: str | None, tools: dict[str, str] | None = None, *, failing: set[str] | None = None
) -> str | None:
    """Prove an authorised guard repair on the attempt's code: planted red, then clean green (ADR 0023).

    The planted leg runs the named test with `STAGE2_PLANT_FAULT=1` and needs the qualifying red of
    the red-first classifier - the fault the test plants under the switch is the only failure it may
    show. The clean leg then reruns the same test without the switch and needs every case passing; a
    caller's value of the switch supplies neither launch. Each leg carries its own token, report and
    time limit; the tool, tree and ref safeguards of the fixed-code proof hold on both. The guard
    marks are written only after both legs prove (spec, criteria 3, 4 and 7). When `failing` is
    given, the planted leg's distinct failing case ids are added to it, so a multi-place proof can
    count them across anchors.
    """
    planted = _attempt_tree_proof(root, test, key, tools, planted=True, leg="planted guard proof", failing=failing)
    if planted is not None:
        return planted
    return _attempt_tree_proof(root, test, key, tools, planted=False, leg="clean guard proof")


def _red_first_refusal(
    test: str, selector: str, token: str, recorded: bytes | None, done, key: str | None
) -> str | None:
    """Compose the pytest verdict from its exit, recorded outcome and protected diagnostic."""
    if done.returncode == 1 and recorded is not None:
        fault = _red_record_fault(recorded, token, selector)
        return f"{test}: {scrub(fault, key)}" if fault is not None else None
    detail = _red_record_fault(recorded, token, selector, check_exit=False)
    if detail is None and recorded is not None:
        detail = "the named test had a qualifying assertion or pytest failure"
    outcome = (
        f"{test}: pytest ended {done.returncode} on the baseline's code; "
        "red first needs exit 1 with an assertion failure or pytest's own failed outcome"
    )
    if detail is not None:
        label = "the recorded outcome: " if recorded is not None else ""
        outcome += f"; {label}{scrub(detail, key)}"
    if not _red_record_selected(recorded):
        try:
            shown = _red_pre_record_diagnostic(done, key)
        except Refused as error:
            shown = f"[output withheld: {scrub(str(error), key)}]"
        if shown:
            outcome += "\npytest output (protected, capped):\n" + shown
    return outcome


def red_first(
    root: Path,
    baseline: str,
    test: str,
    key: str | None,
    tools: dict[str, str] | None = None,
    *,
    failing: set[str] | None = None,
) -> str | None:
    """Run one named test against the baseline's code in a private repository of its own; None when it was red.

    The private checkout's `tests/` is the attempt's Git-visible tests, including tracked caches: a test of the
    new tests against the old code is what "red first" means, and a real git checkout keeps tests that
    call git honest. The checkout is a clone with its own reference store (`_private_repository`), so
    another session's branch, remote-tracking or saved-attempt reference moving in the source repository
    while the proof runs cannot void it, and the source's refs, index and worktree are never written. The
    interpreter must start pytest first: a `No module named pytest` startup failure
    exits 1 too, and reading it as red would accept a run in which the named test never ran (phase 6,
    F-1). Exit 1 alone proves nothing either: the runner-owned probe (`RED_PROBE_SOURCE`) travels into
    the private checkout and records, in a private JSON report outside the copied tests, which cases
    pytest selected and how every setup, call and teardown phase ended. The proof holds only when the
    report is this invocation's, the session finished as exit 1, at least one selected call of the
    requested test failed by an expectation the test itself states - an ordinary assertion or pytest's
    own failed outcome in any form, for example DID-NOT-RAISE, DID-NOT-WARN or a body `pytest.fail`
    (bead coding-harness-a7m, Q-1 and Q-2) -, every setup and
    teardown passed and no skip, xfail, XPASS, collection error or nonqualifying failure stands among
    them - so a missing dependency failing its fixture refuses instead of certifying the repair (bead
    coding-harness-omp). Never is a
    success inferred from terminal output or the exit code alone. Every ref of the private store is
    compared before and after, and the comparison stands in `finally`, before the store is deleted: a
    difference in a ref's name or target fails the proof with the refs named, and nothing is deleted or
    reset - a test's write into its own store is interference, while a neighbour's branch in the source
    is never this proof's business (phase 6, F-6 and F-7, over the private store). The clean-up removes
    the private repository on every exit, and a failed removal is named in the returned problem.
    """
    tampered = tool_problem(root, tools)
    if tampered:
        # The red-first interpreter and pytest come from `.venv/`: a changed tree is not run (R-21).
        return f"{test}: {tampered}"
    file, _, function = test.partition("::")
    selector = f"{file}::{function}"
    token = os.urandom(16).hex()
    tmp = None
    outcome = None
    cleanup = None
    refs_before: dict[str, str] | None = None
    logical_refs_before: dict[str, tuple[str, str]] | None = None
    ref_fault = None
    try:
        tmp = Path(tempfile.mkdtemp(prefix="stage2-red-"))
        tree = tmp / "tree"
        report = tmp / "red-outcome.json"
        try:
            current = worktree_tree(root)
            _private_repository(root, tree, baseline)
        except (Refused, OSError) as error:
            outcome = f"{test}: the red-first checkout failed ({scrub(str(error), key)})"
        if outcome is None:
            shutil.rmtree(tree / "tests", ignore_errors=True)
            try:
                # Both proofs use worktree_tree's Git-visible snapshot, including tracked
                # ignored fixtures. Restore the captured bytes, modes and symlinks from its
                # objects in the private store, with no second filesystem copy/filter.
                _git_output(tree, "restore", "--source", current, "--worktree", "--", "tests")
            except (Refused, OSError) as error:
                outcome = (
                    f"{test}: the red-first checkout could not take the attempt's tests ({scrub(str(error), key)})"
                )
        if outcome is None:
            try:
                (tree / f"{RED_PROBE_NAME}.py").write_text(RED_PROBE_SOURCE, encoding="utf-8")
            except OSError as error:
                outcome = f"{test}: the red-first outcome probe could not be written ({scrub(str(error), key)})"
        if outcome is None:
            # A failed snapshot fails the attempt, because branch state could not be proven preserved.
            try:
                logical_refs_before = _proof_ref_targets(tree)
                refs_before = _ref_targets(tree)
            except Refused as error:
                outcome = f"{test}: the red-first ref snapshot failed ({scrub(str(error), key)})"
        if outcome is None:
            try:
                # The machine admission covers the pytest import probe too: it is protected work
                # (bead coding-harness-p6mu), and its waits consume none of the probe's limit.
                with verify_lock.hold_admission(["pytest", "import probe"]) as owned:
                    started = launch(
                        [red_first_python(root), "-c", "import pytest"],
                        tree,
                        verify_lock.inherit_env(runner_env(foreign_env({}), root, tmp)),
                        key,
                        timeout=RED_FIRST_MINUTES * 60,
                        limit="the red-first time limit",
                        pass_fds=_lock_fds(owned),
                    )
            except (CallFailed, verify_lock.VerifyLockError) as error:
                outcome = f"{test}: {scrub(str(error), key)}"
            else:
                if started.returncode != 0:
                    outcome = (
                        f"{test}: the red-first interpreter cannot start pytest (exit {started.returncode}); "
                        "the named test did not run"
                    )
        if outcome is None:
            try:
                # The machine admission wraps the red-first pytest run itself; its queue and
                # memory waits consume none of the red-first time limit (bead coding-harness-p6mu).
                with verify_lock.hold_admission(["pytest", selector]) as owned:
                    done = launch(
                        [
                            red_first_python(root),
                            "-m",
                            "pytest",
                            "-q",
                            "-p",
                            "no:cacheprovider",
                            "-p",
                            RED_PROBE_NAME,
                            selector,
                        ],
                        tree,
                        verify_lock.inherit_env(
                            runner_env(
                                foreign_env(
                                    {
                                        "STAGE2_RED_REPORT": str(report),
                                        "STAGE2_RED_TOKEN": token,
                                        "STAGE2_RED_SELECTOR": selector,
                                    }
                                ),
                                root,
                                tmp,
                            )
                        ),
                        key,
                        timeout=RED_FIRST_MINUTES * 60,
                        limit="the red-first time limit",
                        pass_fds=_lock_fds(owned),
                    )
            except (CallFailed, verify_lock.VerifyLockError) as error:
                outcome = f"{test}: {scrub(str(error), key)}"
            else:
                recorded = _red_report_bytes(report)
                outcome = _red_first_refusal(test, selector, token, recorded, done, key)
                if failing is not None:
                    failing |= _red_failing_cases(recorded, token, selector)
    except (CallFailed, Refused, OSError, verify_lock.VerifyLockError) as error:
        outcome = f"{test}: {scrub(str(error), key)}"
    finally:
        try:
            if refs_before is not None:
                # The private store's own names and targets, compared before the store is deleted: a
                # launch failure and a timeout compare exactly as a finished run. Nothing is deleted
                # or reset here - the comparison is the whole verdict.
                ref_fault = _proof_reference_guard(tree, refs_before, test, key, logical_refs_before)
        finally:
            if tmp is not None:
                cleanup = _remove_private(tmp)
    if ref_fault:
        outcome = f"{outcome}\n{ref_fault}" if outcome else ref_fault
    if cleanup is not None:
        named = scrub(f"{test}: the red-first checkout could not be removed ({cleanup})", key)
        outcome = f"{outcome}\n{named}" if outcome else named
    return outcome


def _test_ref_problem(ref: str) -> str | None:
    """Why a fixed line's tail is no provable test reference, or None when it is one."""
    if (test := FIXED_TEST.fullmatch(ref)) and Path(test.group("file")).name.startswith("test_"):
        if any(segment in (".", "..") for segment in ref.partition("::")[0].split("/")):
            return f"`{ref}` would climb out of `tests/`; a `.` or `..` path segment is no test path"
        return None
    return f"`{ref}` is neither a test `tests/<path>::<function>` nor `not a test — <reason>`"


def fixed_status(ident: str, rest: str) -> str:
    """The Status one fixed line gives, or the problem sentence that holds for it."""
    match = re.fullmatch(r"fixed — (.+)", rest)
    if match is None:
        return (
            f"{ident}: the line is neither `<ID>: fixed — tests/<path>::<function>`, "
            "`<ID>: fixed — guard test — tests/<path>::<function>` nor "
            "`<ID>: fixed — not a test — <reason>`"
        )
    body = match.group(1).strip()
    if body == "not a test" or body.startswith("not a test —"):
        reason = body.partition("—")[2].strip()
        if not reason:
            return f"{ident}: `fixed — not a test` without a reason"
        # Escaped once, whatever the fixed line spelled: a `\|` the format asked for is unfolded first,
        # so a reason written the way REPAIR_FORMAT asks never lands with a second backslash.
        return "fixed — not a test — " + reason.replace("\\|", "|").replace("|", "\\|")
    if body == "guard test" or body.startswith("guard test — "):
        ref = body.partition("—")[2].strip()
        if not ref:
            return f"{ident}: `fixed — guard test` without the named test"
        problem = _anchors_problem(ref)
        if problem is not None:
            return f"{ident}: {problem}"
        return "fixed — guard test — " + ", ".join(
            dict.fromkeys(part.strip() for part in ref.split(",") if part.strip())
        )
    problem = _anchors_problem(body)
    if problem is not None:
        return f"{ident}: {problem}"
    return "fixed — " + ", ".join(dict.fromkeys(part.strip() for part in body.split(",") if part.strip()))


def status_anchors(fix: str) -> list[str]:
    """The test anchors a fixed status names, in order; empty when the status names none.

    One anchor keeps the historical form; a multi-place proof names several anchors on one line,
    comma-separated (spec, criterion 6; decisions.md#Q-2). The `not a test` route names none.
    """
    if fix.startswith("fixed — not a test"):
        return []
    for prefix in ("fixed — guard test — ", "fixed — "):
        if fix.startswith(prefix):
            return list(dict.fromkeys(part.strip() for part in fix[len(prefix) :].split(",") if part.strip()))
    return []


def _anchors_problem(ref: str) -> str | None:
    """Why a fixed line's anchor list is not provable, or None when every anchor is one."""
    anchors = [part.strip() for part in ref.split(",") if part.strip()]
    if not anchors:
        return f"`{ref}` names no test anchor"
    return next((problem for anchor in anchors if (problem := _test_ref_problem(anchor))), None)


def guard_authorised(status: str) -> bool:
    """Whether a row's own Status authorises the guard proof (spec, criterion 2).

    Only the complete unquoted form `taken — guard test — <reason>` with a nonempty
    reason opens the planted run; a quoted marker is a reviewer's or an attempt's
    words, and an ordinary or `not a test` row keeps its own route.
    """
    unquoted = re.sub(r"""`+[^`]*`+|"[^"]*"|'[^']*'""", "", status).strip().lower()
    reason = unquoted[len("taken — guard test — ") :] if unquoted.startswith("taken — guard test — ") else ""
    return bool(reason.strip())


def only_scan_records_added(before: str, now: str) -> bool:
    """Whether `now` is `before` plus nothing but the runner's own skipped-scan records.

    `record_credential_scan_skips` appends them at the end of the call record: bookkeeping, not an
    edit of a finding.
    """
    return now.startswith(before) and all(
        not line.strip() or line.startswith("> credential scan skipped ") for line in now[len(before) :].splitlines()
    )


def findings_body_problem(before: str, now: str) -> str | None:
    """Protect the whole file, allowing only the runner's one frontmatter date refresh."""
    if now == before or only_scan_records_added(before, now):
        return None
    masked = _mask_stamp(before, dated=False)
    if masked is not None and _mask_stamp(now, dated=True) == masked:
        return None
    return "findings.md changed outside runner bookkeeping; every finding and earlier attempt's evidence must stand"


def check_repair_answer(
    ctx: Context,
    answer: str,
    taken: list[tuple[str, list[str]]],
    baseline: str,
    key: str | None,
    before: tuple[list[list[str]], list[list[str]]],
    audit_line: str | None = None,
    findings_before: str | None = None,
    tools: dict[str, str] | None = None,
) -> tuple[dict[str, str], dict[str, str], list[str]]:
    """Read an answer's fixed lines: the Status each taken row takes, the `Broke a test` marks its own
    evidence proves, and the problems that fail the attempt.

    Each problem names its ID. Lines without a colon, and colon lines whose left side names neither an
    active row exactly nor a finding-shaped id, are ignored unless their right side claims a fixed
    status. A finding-shaped id or claimed fix that names no taken row still fails. A taken row's
    claims are its collected lines whose right side starts `fixed` followed by a dash, including
    malformed spacing: explanations beside them are prose, identical claims count once, two distinct
    claims fail as `several fixed lines`, and with
    no claim at all the missing or malformed diagnostics stand as they did (spec, criteria 1-4).
    Every row of
    findings.md must also stand as `before` holds it - the taken rows and the others alike, cell for cell: the runner restores an edit
    outside the taken rows' Status before this check (spec, criterion 8), and the comparison stays as
    the guard that the restore held, so such an edit is never checkpointed (phase 6, F-3; review row L3-2). The pre-call findings body also protects
    other phases and every earlier attempt's evidence; only the frontmatter's one `updated:` date
    may be refreshed by the runner. A row the orchestrator took as `taken — guard test — <reason>`
    with a nonempty reason may be answered `fixed — guard test — tests/<path>::<function>`; its named
    test must define `STAGE2_PLANT_FAULT` in its own source, and the runner proves it planted red and
    clean green on the attempt's code instead of the baseline route (spec, criteria 2, 3 and 6). A
    fixed line may name several anchors, comma-separated (spec, criterion 6); every anchor is proven,
    and a mechanism row whose Where lists two or more places needs at least one distinct failing case
    per place across the anchors' baseline or planted runs (spec, criterion 5). Only
    when no problem stands do the red-first runs start, one pytest run
    per named test; every text is scrubbed with the key.
    """
    active = {row[0] for _, row in taken}
    # Include rejected and fixed findings: they establish the same vocabulary as active rows.
    rows = [*(row for _, row in taken), *before[0], *before[1], *record_rows(read_record(ctx.change, ctx.root) or "")]
    prefixes = {match[1] for row in rows if (match := FINDING_ID.fullmatch(row[0])) and match[1] != "L"}
    if any(LOOP_ID.fullmatch(row[0]) for row in rows):
        prefixes.add("L")
    problems: list[str] = []
    parsed: dict[str, list[str]] = {}
    for raw in answer.splitlines():
        line = raw.strip()
        if not line:
            continue
        line = re.sub(r"^[-*+]\s+", "", line)
        ident, sep, rest = line.partition(":")
        ident = ident.strip().strip("*`").strip()
        rest = rest.strip()
        # An active row is matched exactly first: a phase-6 id is free text, so the finding shape alone
        # cannot carry every real fixed line (spec, criterion 2).
        if not sep or not ident:
            continue
        shape = FINDING_ID.fullmatch(ident)
        if (
            ident not in active
            and not LOOP_ID.fullmatch(ident)
            and not (shape and shape[1] in prefixes)
            and not rest.lstrip("*` ").startswith("fixed — ")
        ):
            continue
        parsed.setdefault(ident, []).append(rest)
    fixes: dict[str, str] = {}
    for _place, row in taken:
        ident, given = row[0], parsed.pop(row[0], [])
        # A claim starts with fixed and a dash, including malformed spacing; other text is report
        # prose (spec, criterion 1). Claims are deduplicated in their normalized form as the parser
        # collected them, before `fixed_status` rewrites anything, so two different claims can never
        # collapse into one (spec, criterion 2); identical repetitions count once, in encounter order.
        claims = list(dict.fromkeys(line for line in given if re.match(r"^fixed\s*[—–-]", line)))
        if not claims:
            # Explanations alone, or a lone malformed line, keep the missing or malformed diagnostic
            # rather than passing as a repair (spec, criterion 4).
            problems.append(f"{ident}: no fixed line" if not given else fixed_status(ident, given[0]))
            continue
        if len(claims) > 1:
            quoted = "; ".join(f"`{claim}`" for claim in claims)
            problems.append(f"{ident}: several fixed lines ({quoted})")
            continue
        outcome = fixed_status(ident, claims[0])
        if outcome.startswith("fixed — "):
            fixes[ident] = outcome
        else:
            # A malformed fixed claim stays a claim: it is validated here, or it conflicted above.
            problems.append(outcome)
    for ident in parsed:
        problems.append(f"{ident}: no taken row carries this id")
    if problems:
        return {}, {}, [scrub(problem, key) for problem in problems]
    findings_now = ctx.findings.read_text(encoding="utf-8") if ctx.findings.exists() else ""
    released_now, phase6_now = findings_rows(findings_now)
    if audit_line and audit_line not in findings_now.splitlines():
        problems.append("findings.md no longer holds the audit line of this call; a passing repair keeps it")
    if findings_before is not None:
        problem = findings_body_problem(findings_before, findings_now)
        if problem:
            problems.append(problem)
    for _place, row in taken:
        ident, fix = row[0], fixes[row[0]]
        if fix.startswith("fixed — not a test"):
            if not row[7].lower().startswith("taken — not a test"):
                problems.append(
                    f"{ident}: answered `not a test`, but the row is a code row; it needs a test that was red first"
                )
            continue
        guard = fix.startswith("fixed — guard test — ")
        if guard and not guard_authorised(row[7]):
            problems.append(
                f"{ident}: answered `guard test`, but the row does not authorise it; only "
                "`taken — guard test — <reason>` with a nonempty reason opens the planted proof"
            )
            continue
        for anchor in status_anchors(fix):
            function = anchor.partition("::")[2]
            body = _read_quietly(ctx.root / anchor.partition("::")[0])
            if not defines_test(body, function):
                problems.append(f"{ident}: {anchor} defines no function `def {function}(`")
    for place, rows_before, rows_now in (
        ("released", before[0], released_now),
        ("phase-6", before[1], phase6_now),
    ):
        # Rows are compared with their counts: an added or a removed identical copy fails too (F-9).
        counts_before = Counter(tuple(row) for row in rows_before)
        counts_now = Counter(tuple(row) for row in rows_now)
        for row in (counts_before - counts_now).elements():
            problems.append(f"{row[0]}: the {place} row no longer stands in findings.md as it stood before the repair")
        for row in (counts_now - counts_before).elements():
            problems.append(f"{row[0]}: findings.md holds a {place} row that stood nowhere before the repair")
    if problems:
        return {}, {}, [scrub(problem, key) for problem in problems]
    marks: dict[str, str] = {}
    for _place, row in taken:
        fix = fixes[row[0]]
        if fix.startswith("fixed — not a test"):
            marks[row[0]] = "no — not a test"
            continue
        guard = fix.startswith("fixed — guard test — ")
        anchors = status_anchors(fix)
        # A mechanism row whose Where lists two or more places proves breadth: the anchors
        # together must show at least one distinct failing case per place on the baseline or
        # planted run (spec, criterion 5; decisions.md#Q-3, Q-4, Q-10). The count says the proof
        # reached every listed place, not that each case exercises it - phase 6 reviews that.
        name = mechanism_of_row(row)
        places = where_places(row[4], ctx.root, ctx.change) if name else []
        needing = len(places) if name and len(places) >= 2 else 0
        failing: set[str] = set()
        for anchor in anchors:
            if guard:
                outcome = guard_test_proof(ctx.root, anchor, key, tools, failing=failing)
            else:
                outcome = red_first(ctx.root, baseline, anchor, key, tools, failing=failing)
                if outcome is None:
                    outcome = fixed_test_proof(ctx.root, anchor, key, tools)
            if outcome is not None:
                problems.append(f"{row[0]}: {outcome}")
        if needing and len(failing) < needing:
            problems.append(
                f"{row[0]}: the anchors' runs show {len(failing)} distinct failing case(s), but the "
                f"Where cell lists {needing} places; every place needs its own failing case on the "
                "baseline or planted run"
            )
        if problems:
            continue
        if guard:
            # Both legs proved for every anchor - planted red under the runner's own switch, clean
            # green without it, on this attempt's code: the status and the mark list the anchors in
            # order (spec, criterion 6; ADR 0023).
            marks[row[0]] = "yes — guard test — " + ", ".join(anchors)
        else:
            # The proofs ran and passed: the mark states exactly what was shown (R-24, the
            # maintainer's answer C in the night interview of 2026-10-20).
            marks[row[0]] = "yes — " + ", ".join(anchors)
    if problems:
        return {}, {}, [scrub(problem, key) for problem in problems]
    return {ident: scrub(status, key) for ident, status in fixes.items()}, marks, []


def defines_test(body: str, function: str) -> bool:
    """Whether the test body defines exactly this test function, at any indentation and possibly `async`.

    A test method inside a class (`    def test_x(self):`) is a test like any other; requiring `def` at
    column 0 refused it as "defines no function" (R-23 of the review-swarm review).
    """
    return re.search(rf"^\s*(?:async\s+)?def\s+{re.escape(function)}\s*\(", body, re.M) is not None


def _read_quietly(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def _require_unchanged_resolved_row(lines: list[str], item: ResolvedFindingRow) -> None:
    """Refuse a stale row location before either status writer replaces it."""
    rows = []
    if item.line < len(lines):
        if item.place == "record":
            rows = record_rows(lines[item.line])
        else:
            cells = split_row(lines[item.line])
            rows = [cells] if cells else []
    if rows != [item.cells]:
        source = "loop.md" if item.place == "record" else "findings.md"
        raise Refused(f"{item.cells[0]} in {source} changed since resolution; no fixed statuses were written.")


def mark_repaired_findings(
    ctx: Context,
    taken: list[tuple[str, list[str]]],
    fixes: dict[str, str],
    *,
    resolved: list[ResolvedFindingRow],
) -> None:
    """Write each taken findings row's fixed Status in its place, before the checkpoint commit.

    Only the Status cell (index 7) of a taken row changes; a `|` of a reason stands escaped, as the
    fixed line carried it. Every other cell of any row and every other line stays as it is, the
    file's final newline included: the lines are split on `\\n`, so the ending empty line survives.
    """
    by_key = {(place, row[0]): row for place, row in taken}
    text = ctx.findings.read_text(encoding="utf-8")
    lines = text.split("\n")
    roots = findings_root_markers(ctx.root)
    for item in resolved:
        cells = item.cells.copy()
        if item.place != "record" and cells == by_key.get((item.place, cells[0])):
            _require_unchanged_resolved_row(lines, item)
            cells[7] = neutralize_findings_paths(fixes[cells[0]], ctx.root, roots)
            lines[item.line] = "| " + " | ".join(cells) + " |"
    ctx.findings.write_text("\n".join(lines), encoding="utf-8")
    stamp_updated(ctx.findings)


def require_unchanged_repair_rows(
    ctx: Context, taken: list[tuple[str, list[str]]], resolved: list[ResolvedFindingRow]
) -> None:
    """Check both sources before writing findings statuses or making the checkpoint.

    Repair holds the record lock throughout; its record marks still follow the commit.
    """
    selected = {(place, row[0]): row for place, row in taken}
    record = read_record(ctx.change, ctx.root)
    sources = {
        "record": record.splitlines() if record is not None else [],
        "findings": ctx.findings.read_text(encoding="utf-8").split("\n"),
    }
    for item in resolved:
        if item.cells == selected.get((item.place, item.cells[0])):
            _require_unchanged_resolved_row(sources["record" if item.place == "record" else "findings"], item)


def mark_repaired_record(
    change: str,
    taken: list[tuple[str, list[str]]],
    fixes: dict[str, str],
    root: Path,
    marks: dict[str, str] | None = None,
    *,
    lock_held: bool = False,
    resolved: list[ResolvedFindingRow] | None = None,
) -> None:
    """Mark the record's own row lines the same way, after the checkpoint commit.

    The record lies outside what the file tools reach, so only the runner can write it; a failure
    leaves the statuses unwritten there and names the IDs to mark by hand. The record's ending stays
    as it was read. `repair` holds the record lock for its whole run (`lock_held`); a lone call takes it.
    """
    by_key = {row[0]: row for place, row in taken if place == "record"}
    if not by_key:
        return
    if lock_held:
        _mark_record_rows(change, by_key, fixes, root, marks, resolved=resolved)
        return
    # The record is read and rewritten whole: a round appended in between, or a release that removes
    # the record, would be lost, so the rewrite holds the lock the loop verbs hold (O190-4).
    try:
        with holding_record(change, root):
            _mark_record_rows(change, by_key, fixes, root, marks, resolved=resolved)
    except Refused as error:
        waiting = ", ".join(sorted(by_key))
        raise CallFailed(f"the loop record could not be marked ({error}); mark {waiting} by hand.") from error


def _mark_record_rows(
    change: str,
    by_key: dict[str, list[str]],
    fixes: dict[str, str],
    root: Path,
    marks: dict[str, str] | None = None,
    *,
    resolved: list[ResolvedFindingRow] | None = None,
) -> None:
    record = read_record(change, root)
    if record is None:
        # Findings were marked before the checkpoint; the vanished record cannot be marked (DL-A-5).
        waiting = ", ".join(sorted(by_key))
        raise CallFailed(
            f"the loop record is gone; findings.md already carries the fixed status of {waiting}; "
            "no record was marked. Check these rows in findings.md; the maintainer must decide how to recover the record."
        )
    ending = "\n" if record.endswith("\n") else ""
    lines = record.splitlines()
    for item in resolved if resolved is not None else resolve_finding_rows(record, ""):
        cells = item.cells
        if item.place == "record" and cells == by_key.get(cells[0]):
            _require_unchanged_resolved_row(lines, item)
            mark = (marks or {}).get(cells[0], cells[-1])
            lines[item.line] = "| " + " | ".join([*cells[:7], fixes[cells[0]], mark]) + " |"
    try:
        replace_record(record_dir(change, root) / "loop.md", "\n".join(lines) + ending)
    except OSError as error:
        waiting = ", ".join(sorted(by_key))
        raise CallFailed(f"the loop record could not be marked ({error}); mark {waiting} by hand.") from error


# ---------------------------------------------------------------------------
# Triage: the orchestrator records an already-made loop-row decision (bead coding-harness-o2s1)
# ---------------------------------------------------------------------------


TRIAGE_STATUSES = ("taken", "rejected", "taken — not a test", "taken — guard test")

# A Where cell splits on whitespace, commas and semicolons, and on the escaped pipe a cell carries.
_WHERE_TOKEN_SPLIT = re.compile(r"[\s,;]+|\\\|")


def where_locations(cell: str, root: Path = REPO_ROOT) -> list[str]:
    """Recognise only exact indexed paths and the Boundary's enumerated line suffixes.

    Markdown links contribute their target, external URLs and prose contribute nothing. Other
    path-like tokens refuse rather than guessing a tracked prefix or normalising another spelling.
    """
    tracked = set(_git_output(root, "ls-files", "-z").split("\0")) - {""}
    locations = []
    cell = re.sub(r"\[[^\]]*\]\(([^)]+)\)", r" \1 ", cell)
    for token in _WHERE_TOKEN_SPLIT.split(cell):
        wrappers = {"`": "`", "*": "*", "_": "_", '"': '"', "'": "'", "(": ")", "<": ">"}
        while len(token) >= 2 and token[0] in wrappers and token[-1] == wrappers[token[0]]:
            token = token[1:-1]
        if not token or re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*://", token):
            continue
        # Check the whole name first: punctuation may itself belong to an indexed filename.
        path = token if token in tracked else re.sub(r"(?::[0-9]+(?:[-–][0-9]+)?|#L[0-9]+(?:[-–]L[0-9]+)?)$", "", token)
        if path in tracked:
            locations.append(path)
        elif "/" in token or re.search(r"\.[\w-]+", token):
            raise Refused(
                f"unrecognised Where location `{token}`; correct the location by hand first, nothing has been written. "
                "Use an exact tracked path with an optional :<line>, :<line>-<line>, #L<line> or #L<line>-L<line> suffix. "
                "For test-only work, record `taken — not a test — <reason>` after correcting the location."
            )
    return locations


def repair_scope_locations(
    cell: str, change: str, root: Path, tracking: WhereTracking | None = None
) -> list[tuple[str, bool]]:
    """One Where cell's repair-scope grants as (path, descendants) pairs; it reads `where_named_tokens` only.

    No second grammar and no refusal (bead coding-harness-t83, L2-1/2/4/7/8/12/14): a path that names
    a tracked file grants it; a path that is not tracked yet grants that exact path when it looks
    like one (it has a `/` or an extension); a directory grants its tree only when the cell writes
    it with a trailing slash; a bare word that merely names a tracked directory, and prose, grant
    nothing. A bare file name resolves against the change folder first.
    """
    tracking = where_tracking(root) if tracking is None else tracking
    folder = f"plans/changes/{change}/"
    grants: list[tuple[str, bool]] = []
    for token, path in where_named_tokens(cell, root, tracking):
        if _WHERE_LOCATION.sub("", token.rstrip(_WHERE_TRAILING)).endswith("/"):
            grants.append((path.rstrip("/") + "/", True))
        elif path.endswith("/"):
            continue  # a bare word naming a tracked directory is prose, not a grant
        elif "/" not in path and f"{folder}{path}" in tracking.exact:
            grants.append((f"{folder}{path}", False))
        elif path in tracking.exact or "/" in path or re.search(r"\.[A-Za-z0-9_-]+$", path):
            grants.append((path, False))
    return grants


def repair_scope(cells: list[str], change: str, root: Path) -> frozenset[str]:
    """The frozen repair scope: the change folder, `tests/` and the taken rows' Where grants.

    Built before the first model call from the rows as they stand, so an attempt-written plan or
    finding text can never enlarge what its own checkpoint accepts and the plan is never a source
    (bead coding-harness-t83, S-3). A file entry
    is exact, a directory entry carries its trailing slash.
    """
    scope = {f"plans/changes/{change}/", "tests/"}
    tracking = where_tracking(root)
    for cell in cells:
        for path, _descendants in repair_scope_locations(cell, change, root, tracking):
            scope.add(path)
    return frozenset(scope)


def within_scope(relative: Path, scope: frozenset[str]) -> bool:
    """Whether a new file's exact path stands inside the frozen repair scope."""
    posix = relative.as_posix()
    for entry in scope:
        if entry.endswith("/"):
            # A directory grant covers descendants only, not a file or symlink at the directory path.
            if posix.startswith(entry):
                return True
        elif posix == entry:
            return True
    return False


def where_is_test_only(cell: str, root: Path = REPO_ROOT) -> bool:
    """Whether a `Where` cell names at least one repository location and every location is below `tests/`.

    A mechanical trigger on paths, not on words: prose that only says "test", a mixture with a
    production location and a cell without any location stay the orchestrator's judgment - the command
    cannot establish what a later repair will touch.
    """
    locations = where_locations(cell, root)
    return bool(locations) and all(location == "tests" or location.startswith("tests/") for location in locations)


# A Where token that is only a line or range and inherits the path named before it
# (decisions.md#Q-9): `989-993`, `:989-993`, `#L989` or `#L989-L993`.
_WHERE_RANGE_ONLY = re.compile(r"(?::|#L?)?[0-9]+(?:[-–]#?L?[0-9]+)?")


def _where_line_span(suffix: str) -> str:
    """The line span a location suffix names: `:5` and `#L5` name the same place, ranges keep their bounds."""
    numbers = re.findall(r"[0-9]+", suffix)
    return "-".join(numbers) if numbers else ""


def where_places(cell: str, root: Path, change: str | None = None) -> list[tuple[str, str]]:
    """The distinct places a Where cell lists, as `(path, span)` pairs: tracked production code only.

    A place is a distinct tracked file with its optional line or range suffix (`:line`,
    `:line-line`, `#L<line>`, `#L<line>-L<line>`); `:line` and `#L<line>` are one place, a bare
    path yields when a line-specific entry names the same file, and distinct ranges stay distinct
    even when they overlap (spec, criterion 5). A comma-separated bare range inherits the path
    before it (decisions.md#Q-9). Rows under `tests/` and the change folder's plans are no
    places, and neither are untracked paths or directory grants (decisions.md#Q-4). The reading
    never refuses: counting a proof's breadth must not raise where the strict `where_locations`
    already did.
    """
    tracking = where_tracking(root)
    folder = f"plans/changes/{change}/" if change else ""
    places: list[tuple[str, str]] = []
    previous = ""
    cell = re.sub(r"\[[^\]]*\]\(([^)]+)\)", r" \1 ", cell)
    after_comma = False
    for token in re.split(r"(,)|[\s;]+|\\\|", cell):
        if token is None or not token:
            continue
        if token == ",":
            after_comma = True
            continue
        inherited = after_comma
        after_comma = False
        wrappers = {"`": "`", "*": "*", "_": "_", '"': '"', "'": "'", "(": ")", "<": ">"}
        while len(token) >= 2 and token[0] in wrappers and token[-1] == wrappers[token[0]]:
            token = token[1:-1]
        if token not in tracking.exact:
            # Punctuation comes off the end; at the start only an unmatched wrapper does, so `.github/` keeps its dot.
            token = token.rstrip(_WHERE_TRAILING).lstrip("\"'`<([{*")
        if not token or _WHERE_URL.match(token):
            continue
        if inherited and _WHERE_RANGE_ONLY.fullmatch(token):
            if previous and not (previous.startswith("tests/") or (folder and previous.startswith(folder))):
                places.append((previous, _where_line_span(token)))
            continue
        suffix_match = _WHERE_LOCATION.search(token)
        suffix = suffix_match.group(0) if suffix_match else ""
        path = _where_token_path(token[: -len(suffix)] if suffix else token, root, tracking)
        if not path or path not in tracking.exact:
            previous = ""
            continue  # untracked paths and directory grants are no places (decisions.md#Q-4)
        previous = path
        if path == "tests" or path.startswith("tests/") or (folder and path.startswith(folder)):
            continue
        places.append((path, _where_line_span(suffix) if suffix else ""))
    # A bare path yields when a line-specific entry names the same file; identical places count once.
    line_paths = {path for path, span in places if span}
    return list(dict.fromkeys(place for place in places if place[1] or place[0] not in line_paths))


# The findings.md block a repair run appends for the rows handed to the orchestrator, and the reason
# every hand step names (bead coding-harness-0zhf).
HAND_STEP_HEADING = "## Hand steps for the orchestrator"
HAND_STEP_REASON = "runner-held path"

# A Where token's location suffix: `:line`, `:line-line`, `#L<line>` or `#L<line>-L<line>`, en dash included.
_WHERE_LOCATION = re.compile(r"(?::[0-9]+(?:[-–][0-9]+)?|#L[0-9]+(?:[-–]L[0-9]+)?)$")
# A Markdown link; its text and its target can each name a repository path (spec, Terms).
_WHERE_LINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
# Trailing punctuation prose leaves on a token: an unmatched closing quote or bracket, and punctuation.
_WHERE_TRAILING = "\"'`>)}].,:;!?*"
_WHERE_URL = re.compile(r"[a-zA-Z][a-zA-Z0-9+.-]*://")


@dataclass(frozen=True)
class WhereTracking:
    """The tracked names one `Where` reading shares: exact spellings, spellings by casefold, tracked directories."""

    exact: frozenset[str]
    spellings: dict[str, str]
    directories: dict[str, str]


def where_tracking(root: Path) -> WhereTracking:
    """Read `git ls-files` once: every tracked path, and the tracked directories above it."""
    tracked = [path for path in _git_output(root, "ls-files", "-z").split("\0") if path]
    directories: dict[str, str] = {}
    for path in tracked:
        parts = path.split("/")
        for index in range(1, len(parts)):
            prefix = "/".join(parts[:index])
            directories.setdefault(prefix.casefold(), prefix + "/")
    return WhereTracking(frozenset(tracked), {path.casefold(): path for path in tracked}, directories)


def _where_token_path(token: str, root: Path, tracking: WhereTracking) -> str | None:
    """One Where token's normalized repository path, or None when it names none (spec, Terms).

    Matched wrappers come off whole, trailing punctuation and a location suffix come off the end, an
    initial `./` goes, an absolute path inside the checkout becomes relative to the root, and `.` and
    `..` collapse while the path stays inside that root. An exact or case-insensitive tracked match
    answers with its tracked spelling; a token naming an existing directory that holds a tracked file
    answers with that directory and its slash. Everything else - an external URL, an absolute path
    outside the checkout, a path escaping the root, an untracked bare word - stays literal or names
    nothing, and never refuses: classification must not raise where the strict `where_locations` does.
    """
    wrappers = {"`": "`", "*": "*", "_": "_", '"': '"', "'": "'", "(": ")", "<": ">", "[": "]"}
    # Whole-token wrappers come off first; then prose punctuation after a wrapper (`AGENTS.md`. or
    # "AGENTS.md",) is dropped and the unwrapping tried again, so the opening wrapper cannot survive.
    while True:  # each pass shortens the token or breaks, so this ends
        if len(token) >= 2 and token[0] in wrappers and token[-1] == wrappers[token[0]]:
            token = token[1:-1]
            continue
        if token in tracking.exact:
            break
        trimmed = token.rstrip(".,;:!?")
        if trimmed != token and len(trimmed) >= 2 and trimmed[0] in wrappers and trimmed[-1] == wrappers[trimmed[0]]:
            token = trimmed[1:-1]
            continue
        break
    # An opening wrapper whose closing partner sits on a later token (`(AGENTS.md, rule 9)` splits
    # into `(AGENTS.md`, `rule`, `9)`) comes off alone, unless the whole token is an indexed name.
    if token not in tracking.exact:
        token = token.lstrip("`\"'([<")
    if not token or _WHERE_URL.match(token):
        return None
    # Check the whole name first: punctuation may itself belong to an indexed filename.
    if token in tracking.exact:
        return token
    folded = token.casefold()
    if folded in tracking.spellings:
        return tracking.spellings[folded]
    stripped = _WHERE_LOCATION.sub("", token.rstrip(_WHERE_TRAILING))
    if stripped.startswith("./"):
        stripped = stripped[2:]
    if stripped.startswith("/"):
        try:
            stripped = Path(stripped).resolve().relative_to(root.resolve()).as_posix()
        except (ValueError, OSError):
            return None  # an absolute path outside the checkout names no repository path
    parts: list[str] = []
    for part in stripped.split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if not parts:
                return None  # the path escapes the repository root
            parts.pop()
        else:
            parts.append(part)
    collapsed = "/".join(parts)
    if not collapsed:
        return None
    if collapsed in tracking.exact:
        return collapsed
    folded = collapsed.casefold()
    if folded in tracking.spellings:
        return tracking.spellings[folded]
    directory = tracking.directories.get(folded)
    # The canonical tracked spelling is checked on disk, so a case-variant token still answers with
    # the tracked directory and its slash on a case-sensitive checkout.
    if directory is not None and (root / directory.rstrip("/")).is_dir():
        return directory
    return collapsed


def where_named_paths(cell: str, root: Path = REPO_ROOT, tracking: WhereTracking | None = None) -> list[str]:
    """Every repository path a `Where` cell names, normalized; it refuses nothing (spec, Terms).

    Unlike the strict `where_locations`, this reads the cell the way repair classification needs: a
    Markdown link contributes its text and its target, prose punctuation around a token is stripped,
    a tracked file is not required, and an unknown token stays literal instead of refusing. A cell
    naming only an external URL, an outside path or bare prose names nothing.
    """
    named: list[str] = []
    for _token, path in where_named_tokens(cell, root, tracking):
        if path not in named:
            named.append(path)
    return named


def where_named_tokens(
    cell: str, root: Path = REPO_ROOT, tracking: WhereTracking | None = None
) -> list[tuple[str, str]]:
    """Every (raw token, normalized path) pair a `Where` cell names: the one grammar all its readers share.

    The repair scope reads the raw token as well, because only a directory written with a trailing
    slash grants its tree (spec, Terms); the classification itself stays `_where_token_path`.
    """
    tracking = where_tracking(root) if tracking is None else tracking
    named: list[tuple[str, str]] = []
    for token in _WHERE_TOKEN_SPLIT.split(_WHERE_LINK.sub(lambda match: f" {match[1]} {match[2]} ", cell)):
        path = _where_token_path(token, root, tracking)
        if path is not None:
            named.append((token, path))
    return named


def repair_hand_rows(
    root: Path, change: str, taken: list[tuple[str, list[str]]]
) -> list[tuple[str, list[str], list[str]]]:
    """The taken rows whose `Where` names a held path, each with its normalized held paths (spec, criterion 1).

    The classification reads the checkpoint's own committed prefix map with its case-insensitive
    prefix semantics and the change-folder exception - there is no second held list (plan, scope 1).
    A row naming a committable path beside a held one is wholly held; a row naming no held path keeps
    its eligibility, whatever else the cell says (spec, criterion 2).
    """
    held = _held_prefixes(root)
    folder = f"plans/changes/{change}/".casefold()
    tracking = where_tracking(root)
    hand: list[tuple[str, list[str], list[str]]] = []
    for place, row in taken:
        held_paths: list[str] = []
        for named in where_named_paths(row[4], root, tracking):
            folded = named.casefold()
            if folded.startswith(folder):
                continue  # the checkpoint commits the change's own folder (its existing exception)
            # A bare directory token names the prefix that ends in a slash, whether or not the
            # directory holds a tracked file (L5-2).
            spellings = (folded,) if folded.endswith("/") else (folded, folded + "/")
            if not any(spelling.startswith(prefix) for prefix in held for spelling in spellings):
                continue
            if named not in held_paths:
                held_paths.append(named)
        if held_paths:
            hand.append((place, row, held_paths))
    return hand


def hand_step_listing(
    hand: list[tuple[str, list[str], list[str]]],
    day: str,
    record_path: str = "the loop record",
    root: Path | None = None,
) -> str:
    """The dated bullet block the runner appends to findings.md once per invocation (spec, criteria 5, 12 and 15).

    One bullet per row with its identifier, its normalized held paths and the reason. The booking
    hint keeps the existing valid forms and opens `fixed — not a test — orchestrator hand edit <sha>`
    only behind a retake as `taken — not a test`; no bare hand-edit form exists. It names the file
    each row's Status is edited in: `findings.md`, or the loop record at `record_path` (P6-2).
    With `root`, the record locator carries this worktree's roots in their neutral forms (spec,
    criterion 2 of findings-no-abs-paths); the row bullets are paths the runner does not commit
    and stay as they are.
    """
    if root is not None:
        record_path = neutralize_findings_paths(record_path, root)
    in_record = [row[0] for place, row, _ in hand if place == "record"]
    in_findings = [row[0] for place, row, _ in hand if place != "record"]
    places = []
    if in_findings:
        places.append(f"{', '.join(in_findings)} in findings.md")
    if in_record:
        places.append(f"{', '.join(in_record)} in the loop record `{record_path}`")
    bullets = "\n".join(
        f"- {row[0]} — {', '.join(f'`{path}`' for path in held_paths)} — {HAND_STEP_REASON}"
        for _, row, held_paths in hand
    )
    return (
        f"{HAND_STEP_HEADING} — {day}\n\n"
        "The runner handed the taken rows below to the orchestrator before any model call: each "
        "row's `Where` names a path the runner does not commit. The runner left every Status and "
        "`Broke a test` cell of these rows unchanged.\n\n"
        f"{bullets}\n\n"
        f"Each row's Status and `Broke a test` cells live in: {'; '.join(places)}.\n\n"
        "Book each row from your own evidence as `fixed — tests/<path>::<function>`, setting its "
        "`Broke a test` mark. Book `fixed — guard test — tests/<path>::<function>` only for a row "
        "taken as `taken — guard test — <reason>` with a nonempty unquoted reason. When no test "
        "fits, retake the row as `taken — not a test — <reason>` by editing its Status in "
        "the file named above by hand (correct its `Where` cell there first when `triage` refuses it); "
        "only then book it as `fixed — not a test — orchestrator hand edit <sha>`."
    )


_HAND_BULLET = re.compile(rf"^- (\S+) — (.+) — {re.escape(HAND_STEP_REASON)}$")


def listed_hand_steps(text: str) -> set[tuple[str, tuple[str, ...]]]:
    """The (row id, held paths) pairs earlier hand-step blocks of a findings text already list.

    Only bullets below a `Hand steps for the orchestrator` heading count, up to the next level-two
    heading; the runner reads its own listing, never a table row (spec, criterion 13).
    """
    listed: set[tuple[str, tuple[str, ...]]] = set()
    inside = False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = line.startswith(HAND_STEP_HEADING)
            continue
        match = _HAND_BULLET.match(line) if inside else None
        if match:
            listed.add((match[1], tuple(re.findall(r"`([^`]+)`", match[2]))))
    return listed


def _names_id(left: str, ident: str) -> bool:
    """Whether the text before an answer line's first colon names `ident` as a whole token."""
    return re.search(rf"(?<![\w-]){re.escape(ident)}(?![\w-])", left) is not None


def without_held_answer_lines(
    answer: str, held_ids: list[str], eligible_ids: Sequence[str] = ()
) -> tuple[str, list[str]]:
    """The answer without its lines for handed-off rows, and the problems of lines that mix ids.

    A line whose ids before its first colon are all held is ignored, never booked, whatever words
    surround them (spec, criterion 17): a held row's claim neither fails the attempt nor marks the
    row, and the orchestrator books it by hand from the listing. A line naming a held id together
    with an eligible one cannot be split, so it is a problem that names both.
    """
    if not held_ids:
        return answer, []
    kept: list[str] = []
    problems: list[str] = []
    for line in answer.splitlines():
        left, sep, _rest = line.partition(":")
        named_held = [ident for ident in held_ids if _names_id(left, ident)] if sep else []
        if not named_held:
            kept.append(line)
            continue
        named_eligible = [ident for ident in eligible_ids if _names_id(left, ident)]
        if named_eligible:
            problems.append(
                f"an answer line names handed-off row(s) {', '.join(named_held)} together with taken row(s) "
                f"{', '.join(named_eligible)}; answer each taken row on its own `<ID>: fixed — …` line and "
                "leave the handed-off rows out"
            )
            kept.append(line)
    return "\n".join(kept), problems


def triage_status(decision: str, reason: str) -> str:
    """The canonical Status cell of a decision: the reason once, literal and already escaped pipes escaped once."""
    escaped = reason.replace("\\|", "|").replace("|", "\\|")
    return f"{decision} — {escaped}"


def _write_triage_row(change: str, ident: str, status: str, record: str, root: Path, origin: str | None = None) -> None:
    """Splice one row's Status cell (and its Origin cell when given) in its own physical line; publish whole.

    The caller has validated the physical cells against ROW_COLUMNS with the strict reader under its lock.
    Preserve the other cells, line spacing and line endings verbatim. Both cells go in one replacement.
    """
    lines: list[str] = []
    written = False
    status_column = ROW_COLUMNS.index("Status")
    origin_column = ROW_COLUMNS.index("Origin")
    for original, (line, reviewer) in zip(record.splitlines(keepends=True), _record_lines(record), strict=True):
        cells = None if reviewer else split_row(line)
        if cells and len(cells) == len(ROW_COLUMNS) and cells[0] == ident:
            separators = list(_PIPE.finditer(line))
            # The later cell first, so the earlier cell's offsets stay valid.
            start, end = separators[status_column].end(), separators[status_column + 1].start()
            original = original[:start] + " " + status + " " + original[end:]
            if origin is not None:
                start, end = separators[origin_column].end(), separators[origin_column + 1].start()
                original = original[:start] + " " + origin + " " + original[end:]
            written = True
        lines.append(original)
    if not written:
        raise Refused(f"loop row `{ident}` has no editable line; mend the record first, nothing has been written.")
    replace_record(record_dir(change, root) / "loop.md", "".join(lines))


def triage(root: Path, change: str, row_status: str | None, reason: str | None, origin: str | None = None) -> None:
    """Record one already-made loop-row decision in this worktree's own loop record, and nothing else.

    The orchestrator has decided; this local command writes the decision down. It starts no model and
    reads no credential, works on a dirty tree, and changes no repository file and no git state. Only
    the named row's `Status` cell changes (and, with `origin` on a taken decision, its `Origin` cell);
    every proof mark stays where it is, so a row marked `taken`
    still waits for its `Broke a test` mark before the next round or the release. Invalid input, a
    damaged record and a held lock refuse with exit 2; a failed replacement reports exit 1 and leaves
    the prior record whole.
    """
    if not row_status:
        raise Refused("triage needs a first operand '<row>=<status>' and a second operand <reason>.")
    if not reason or not reason.strip():
        raise Refused("triage needs a nonempty reason; an empty decision says nothing a later round can read.")
    if reason.splitlines() != [reason]:
        raise Refused("triage takes a single-line reason; a line break would break the record's table shape.")
    reason = reason.strip()
    row, equals, given = row_status.partition("=")
    row = row.strip()
    if not equals or not LOOP_ID.fullmatch(row):
        raise Refused(f"`{row_status}` is no '<row>=<status>' operand: name a loop id like `L1-1`.")
    decision = given.strip()
    if decision not in TRIAGE_STATUSES:
        raise Refused(
            f"unsupported status `{decision}`; triage takes: "
            + ", ".join(f"`{item}`" for item in TRIAGE_STATUSES)
            + "."
        )
    if origin is not None:
        origin = origin.strip()
        if decision == "rejected":
            raise Refused("--origin sets the Origin of a taken row; a `rejected` decision needs no provenance.")
        if not ORIGIN_VALUE.fullmatch(origin):
            raise Refused(
                f"`{origin}` is no valid Origin; --origin takes `base` for a finding no repair caused, or "
                "`fix-r<N>` (N a positive whole number without a leading zero) for one that repair round N caused."
            )
    folder_of(root, change)
    status = triage_status(decision, reason)
    if decision != "taken — guard test" and guard_authorised(status):
        raise Refused("the reason would grant guard authority; supply `taken — guard test` explicitly as the decision.")
    if decision == "taken — guard test" and not guard_authorised(status):
        raise Refused("`taken — guard test` needs a nonempty unquoted reason; a quoted reason opens no guard proof.")
    try:
        with holding_record(change, root):
            record = read_record(change, root)
            if record is None:
                raise Refused(
                    "the change has no loop record here; the loop has not run for it in this worktree."
                    + foreign_record_refusal(change, root)
                )
            targets = [item for item in record_rows(record, strict=True) if item[0] == row]
            if not targets:
                raise Refused(f"no loop row `{row}` is in the record; triage decides a row the record carries.")
            if len(targets) > 1:
                raise Refused(
                    f"two loop rows carry `{row}`; mend the record first, triage would not know which to decide."
                )
            existing_status = targets[0][ROW_COLUMNS.index("Status")]
            existing_mark = targets[0][ROW_COLUMNS.index("Broke a test")]
            if existing_status.lower().startswith("fixed"):
                raise Refused(
                    f"loop row `{row}` is already `fixed`; triage records intent and never corrects finished repair evidence."
                )
            if marks_a_test(existing_mark):
                raise Refused(
                    f"loop row `{row}` already pairs Status `{existing_status}` with Broke a test `{existing_mark}`; "
                    "triage cannot re-decide a row carrying repair evidence."
                )
            test_only = where_is_test_only(targets[0][4], root)
            if decision == "taken" and test_only:
                raise Refused(
                    f"loop row `{row}` names only test locations (`{targets[0][4]}`); an ordinary `taken` would send "
                    "a repair that cannot exist. Write `taken — not a test — <reason>` instead."
                )
            existing_origin = targets[0][ROW_COLUMNS.index("Origin")].strip()
            _write_triage_row(change, row, status, record, root, origin)
            drop_next_step(root, change)
    except OSError as error:
        raise CallFailed(f"the loop record could not be replaced ({error}); the prior record stands.") from error
    suffix = f", Origin {origin}" if origin is not None else ""
    print(f"triage: {row} recorded as {status}{suffix}")
    if origin is None and decision.startswith("taken") and not ORIGIN_VALUE.fullmatch(existing_origin):
        print(
            f"notice: {row} has no valid Origin; set it with --origin base or --origin fix-r<N>.",
            file=sys.stderr,
        )


# The explorer's role, stated by the runner in every exploration prompt (bead coding-harness-e7m): on
# 2026-10-20 a `--stage2-off` model took itself for the orchestrator, said its Bash tool was disabled and
# asked to be rerun, and wrote no research.
EXPLORER_ROLE = (
    "You are the phase-1 explorer that the runner has already started; you are not the orchestrator and "
    "you run no command. Your tools are read-only (Read, Grep, Glob) and that is all this phase needs; "
    "where the phase prompt says `rg`, use Grep. Read the repository and answer with the research now."
)

_PATH_TOKEN = re.compile(r"/?[\w.\-]+(?:/[\w.\-]+)*/?")


def names_a_repository_file(root: Path, answer: str) -> bool:
    """Whether the answer names at least one file or directory that exists inside the worktree.

    A heuristic: "exists in the worktree" includes ignored files, and `.git` never counts.
    """
    base = root.resolve()
    # A bare word counts only as a file directly at the root (`Makefile`): a folder name such as
    # `tests` or `scripts` also stands in an ordinary refusal ("I cannot run the tests").
    root_files = {entry.name for entry in base.iterdir() if entry.is_file()} if base.is_dir() else set()
    seen: set[str] = set()
    for raw in _PATH_TOKEN.findall(answer.replace("\\", "/")):
        token = raw.rstrip(".-")  # sentence punctuation glued to the end of a path
        if token in seen or token.strip("/") in ("", ".", ".."):
            continue
        if "/" not in token and "." not in token:
            if token in root_files:
                return True
            continue
        seen.add(token)
        # Cap the path-like candidates, so filler words do not hide a later path.
        if len(seen) > 5000:
            break
        try:
            path = (root / token).resolve()
            # exists() raises on a component over the file system's name limit (runner review R-6).
            if path == base or not path.is_relative_to(base) or path.relative_to(base).parts[0] == ".git":
                continue
            if path.exists():
                return True
        except (OSError, RuntimeError, ValueError):
            continue
    return False


def declared_class(root: Path, change: str, klass: str | None) -> str:
    """The one class every available statement states, or the refusal before any call.

    Sources: the explore-only `--class` argument and the `class:` of
    `research.md`'s and `spec.md`'s headers. Every statement that is present
    must name a class and agree with the others - a header that does not
    parse, or a `class:` key with an empty value, is a present statement that
    names none and refuses; an explicit argument does not cure a stated one,
    and none present refuses, because a silently assumed
    small change would keep a large change off the swarm (spec, criteria 3
    and 4).
    """
    folder = root / "plans" / "changes" / change
    found: dict[str, str] = {}
    for name in ("research.md", "spec.md"):
        try:
            text = (folder / name).read_text(encoding="utf-8")
        except FileNotFoundError:
            continue  # not written yet is the normal state before the spec
        except (OSError, UnicodeDecodeError) as error:
            raise Refused(
                f"plans/changes/{change}/{name} cannot be read; repair the file and its class header ({error})."
            ) from error
        match = re.match(r"---\n(.*?)\n---(?:\n|$)", text, re.S)
        if not match:
            if text.split("\n", 1)[0].rstrip("\r") == "---":
                raise Refused(f"plans/changes/{change}/{name}: repair the unterminated front matter header.")
            continue
        try:
            node = yaml.compose(match.group(1), Loader=yaml.SafeLoader)
            if isinstance(node, yaml.MappingNode):
                class_keys = [
                    key for key, _ in node.value if key.tag == "tag:yaml.org,2002:str" and key.value == "class"
                ]
                if len(class_keys) > 1:
                    raise Refused(
                        f"plans/changes/{change}/{name} states class more than once; "
                        "repair the header to contain exactly one `class:` declaration."
                    )
            header = yaml.safe_load(match.group(1))
        except yaml.YAMLError:
            header = None
        if not isinstance(header, dict):
            # A present header that does not read is no statement of "no class":
            # it may say `bounded`, so an explicit argument cannot cure it.
            raise Refused(
                f"plans/changes/{change}/{name} has a header that does not read as YAML fields; "
                "the class it states cannot be known."
            )
        if "class" not in header:
            continue
        stated = header["class"]
        if not isinstance(stated, str) or stated not in CLASSES:
            raise Refused(
                f"plans/changes/{change}/{name} states the class '{stated}', which is none of {', '.join(CLASSES)}."
            )
        found[name] = stated
    if klass is not None and klass not in CLASSES:
        raise Refused(f"--class {klass} is none of {', '.join(CLASSES)}.")
    for name, stated in found.items():
        if klass is not None and stated != klass:
            raise Refused(
                f"--class {klass} contradicts the class '{stated}' of plans/changes/{change}/{name}; "
                "the runner does not override a stated class."
            )
    if len(set(found.values())) > 1:
        listing = ", ".join(f"{name} says {stated}" for name, stated in sorted(found.items()))
        raise Refused(f"the stated classes disagree: {listing}.")
    if klass is not None:
        return klass
    if found:
        return next(iter(found.values()))
    raise Refused(
        f"no class is stated for {change}: state `class:` in the header of research.md or spec.md "
        "- a change must declare its class before routing."
    )


def seat_choice(values: list[str] | None) -> dict[str, list[str]] | None:
    """`--seats repository=a,b` and `--seats online=x,y,z` as {trio: models}, or a refusal naming the fault."""
    if not values:
        return None
    choice: dict[str, list[str]] = {}
    for value in values:
        label, sep, models = value.partition("=")
        names = [name.strip() for name in models.split(",") if name.strip()]
        if not sep or not names or label in choice:
            raise Refused(f"--seats takes TRIO=model,model once per trio (repository, online), not `{value}`.")
        choice[label] = names
    return choice


def prepare_explore(root: Path, change: str, klass: str | None = None, seats: list[str] | None = None) -> None:
    """Phase 1, step one for a swarm class: select and probe the six seats and print the report.

    Writes a single-use receipt outside the worktree; `explore <change> --availability-reported <id>`
    consumes it once the maintainer has answered which models to use (Q-18). `seats` carries that answer
    when it differs from the recommendation.
    """
    import stage2_availability

    path = stage2_availability.research_receipt_path(change, sys.modules[__name__], root)
    with stage2_availability.receipt_lock(path):
        path.unlink(missing_ok=True)
    stage2_availability.prepare_research(root, change, sys.modules[__name__], klass, seat_choice(seats))


def explore(
    root: Path,
    change: str,
    stage2_off: str | None = None,
    klass: str | None = None,
    availability_reported: str | None = None,
) -> None:
    """Phase 1: the swarm for a feature or architectural change, Haiku for a bounded
    change or a spike without a Z.ai credential, or the explicit Stage-1 Haiku
    override - the answer lands in research.md (bead coding-harness-364q)."""
    if stage2_off is None:
        klass = declared_class(root, change, klass)
        if klass in SWARM_CLASSES:
            import stage2_availability
            import stage2_swarm

            # The reported receipt comes first: no research call, probe or catalog read starts without it.
            selection = stage2_availability.consume_research(
                root, change, availability_reported, sys.modules[__name__], klass
            )
            stage2_swarm.run(root, change, sys.modules[__name__], klass, selection=selection)
            return
        if availability_reported is not None:
            raise Refused(f"--availability-reported belongs to a swarm class; this change is {klass}.")
        endpoint = HAIKU
    else:
        if availability_reported is not None or klass is not None:
            raise Refused("--stage2-off explores without a class or a selection receipt.")
        # The explicit Stage-1 route skips the class entirely: Haiku explores,
        # and only the reason is carried for the later plan (spec, criterion 20).
        endpoint = HAIKU
    ctx = preflight(root, change, endpoint, bead_file="research.md")
    key = read_secret("GLM_KEY") if stage2_off is None else None  # Scrub only; never send it to Haiku.
    route = "stage-1" if stage2_off is not None else "haiku"
    extra = (
        f"{EXPLORER_ROLE} "
        "Report repository facts with source paths as prose ready to append to `research.md`. "
        "Do not design, recommend, edit a file or use review-table formatting."
    )
    prompt = work_prompt(root, "01-explore.md", change, extra)
    minutes = call_limit(root, "explore")
    begin_work_call(ctx, "explore", endpoint, prompt, 1, route, ctx.research, stage2_off)
    with covered_call(ctx.root, ctx.research, "explore", route, "explore", minutes):
        answer = run_work_model(ctx, prompt, endpoint, writable=False, verb="explore", key=key)
    if not names_a_repository_file(root, answer):
        # Research names its sources; an answer that names no file of the repository is a refusal or a
        # question, not research, and is shown rather than appended (bead coding-harness-e7m).
        tail = "\n".join(answer.strip().splitlines()[-40:])
        print(f"explore: the answer, as it came:\n{tail}", file=sys.stderr)
        raise CallFailed("the exploration answer names no file of the repository; nothing was appended")
    # The publication, not a plain append: the header's provenance fields are corrected and the skeleton's
    # opening notices removed in the same atomic replacement that lands the answer (spec, criteria 1-5).
    prepared = research_publication(
        ctx.research.read_bytes(), producer=producer_for(endpoint), day=today(), model=endpoint[1]
    )
    publish_research(
        ctx.research,
        prepared,
        f"## Runner exploration — {today()}\n\n{quote_research_records(answer.strip())}",
    )
    print(f"explore: answer appended to {ctx.research.relative_to(root)} · route {route}")


def quote_research_records(text: str) -> str:
    """A model answer with every research-swarm/v2 run marker and record fence made inert (deep review RS-1-10).

    The research-handoff gate trusts each well-formed run envelope in `research.md`; only the research runner
    writes one. A single explorer's answer is appended as prose, so a forged envelope or record fence in it is
    quoted: the marker no longer matches the gate's envelope or record syntax and is read as plain text.
    """
    text = re.sub(r"<!--(\s*/?)research-swarm/v2", r"<!--\1research-swarm/v2 (quoted)", text)
    text = re.sub(r"(?m)^([ \t]*`{3,}[ \t]*)research-swarm/v2", r"\1quoted-research-swarm/v2", text)
    # An evidence reference line (column 0, after any line break the reader honours) is quoted too, so
    # model prose never forges a reference (L2-10).
    return re.sub(r"(?:\A|(?<=[\r\n]))(evidence: research-evidence/)", r"\\\1", text)


def implementation_prompt(
    ctx: Context,
    baseline: str,
    diagnostics: list[str],
    inputs: dict[Path, bytes] | None = None,
    endpoint: tuple[str, str, str | None] | None = None,
) -> str:
    """The accepted inputs, the must-run checks and the bounded evidence from earlier attempts.

    The tool boundary follows the route: a Codex attempt runs inside the CLI's
    workspace-write sandbox and may run the change's tests there, but it never
    commits - the runner checks and commits (bead coding-harness-364q). The
    Claude Code routes keep file tools only and run no command at all.
    """
    spec = prompt_input(ctx.folder / "spec.md", inputs)
    plan = prompt_input(ctx.plan, inputs)
    if endpoint == CODEX:
        boundary = (
            "Implement only the accepted plan inside your sandbox. You may run the change's tests there to "
            "check your work, but you must not commit: the runner runs the post-run checks, stages the "
            "result and creates the checkpoint commit. "
            "Write no entry under `## Time used` in plan.md: the runner measures this attempt and writes "
            "its span itself."
        )
    else:
        boundary = (
            "Implement only the accepted plan with the available file tools. You cannot run commands. "
            "Write no entry under `## Time used` in plan.md: the runner measures this attempt and writes "
            "its span itself. The runner runs `make verify`, stages the result and creates the checkpoint commit."
        )
    extra = [
        boundary,
        # The references come from the accepted plan's cached snapshot, so a rejected attempt's own
        # plan edits never change the list on a retry (spec, criterion 7).
        "## Must-run checks before handback\n\n"
        + (
            MUST_RUN_COMMANDS_COMMON
            + "Implement owes every ledger test, including entries marked `not yet written`; write them."
            if endpoint == CODEX
            else MUST_RUN_DELEGATED
        )
        + "\n\nLedger tests:\n"
        + must_run_refs(ctx.root, plan.encode("utf-8")),
        f"Implementation baseline: {baseline}",
        f"## Accepted spec\n\n{spec}",
        f"## Accepted plan\n\n{plan}",
    ]
    if diagnostics:
        extra.append("## Earlier post-run diagnostics\n\n" + "\n\n".join(diagnostics))
    prompt = work_prompt(ctx.root, "04-implement.md", ctx.change, "\n\n".join(extra), inputs)
    if endpoint == CODEX:
        old_boundary = "Under the Stage-2 runner an implement attempt has\nfile tools but no command tool (a Codex repair attempt may run tests and\n`make verify`, never commit):"
        if prompt.count(old_boundary) != 1:
            raise Refused("implement prompt command boundary is missing or repeated")
        prompt = prompt.replace(
            old_boundary,
            "Under the Stage-2 runner this Codex implement attempt may run tests and\n`make verify`, but never commits:",
        )
    return prompt


# The macOS kernel resolves at most 32 links; the revisit set detects loops separately.
RESTORATION_PARENT_LINK_LIMIT = 32


def restoration_parent_problem(root: Path, path: Path) -> str | None:
    """Why a recovery must not touch `path`, or None when every existing ancestor stands inside.

    Each existing ancestor between the worktree root and the destination is resolved and compared
    with the canonical root by path containment, never string prefixes. One whose resolved location
    falls outside the worktree makes the destination unsafe, including relative or nested links
    and dangling links to missing external targets. A dangling link to a missing target inside the
    worktree remains recoverable when its chain can be resolved. An ancestor whose chain cannot
    be resolved is also unsafe: a resolver that gives up (an error) or
    one that walks in circles (a link loop, self-linked or paired) leaves containment
    unestablishable, which is why the ancestor's link chain is walked by hand instead of trusting a
    resolver's partial answer for a loop. A missing ordinary parent stays recoverable: restoration
    recreates it from trusted bytes, following nothing. The leaf is not followed merely to decide
    containment, so detaching a leaf alias or a hard link stays safe.
    """
    canonical = root.resolve()
    parent = root
    for part in path.relative_to(root).parts[:-1]:
        parent = parent / part
        try:
            standing, link = parent.exists(), parent.is_symlink()
        except OSError:
            return f"{parent.relative_to(root).as_posix()} cannot be resolved"
        if not link and not standing:
            continue
        # The ancestor's link chain is walked by hand with a revisit and hop bound: a resolver's
        # answer for a loop is partial and can name a place inside the worktree, which would hide
        # the escape, and a readlink that fails leaves containment as unestablishable as a loop.
        seen: set[Path] = set()
        probe = parent
        while True:
            try:
                link = probe.is_symlink()
            except OSError:
                return f"{parent.relative_to(root).as_posix()} cannot be resolved"
            if not link:
                break
            if probe in seen:
                return f"{parent.relative_to(root).as_posix()} cannot be resolved"
            if len(seen) >= RESTORATION_PARENT_LINK_LIMIT:
                return (
                    f"{parent.relative_to(root).as_posix()} cannot be resolved "
                    f"(more than {RESTORATION_PARENT_LINK_LIMIT} links)"
                )
            seen.add(probe)
            try:
                target = probe.readlink()
            except OSError:
                return f"{parent.relative_to(root).as_posix()} cannot be resolved"
            try:
                # Resolve the containing directory before interpreting a relative target's `..`:
                # its lexical depth can differ from its real depth through an ancestor link.
                probe = target if target.is_absolute() else probe.parent.resolve() / target
            except (OSError, RuntimeError):
                return f"{parent.relative_to(root).as_posix()} cannot be resolved"
        try:
            resolved = probe.resolve()
        except (OSError, RuntimeError):
            return f"{parent.relative_to(root).as_posix()} cannot be resolved"
        if not resolved.is_relative_to(canonical):
            return f"{parent.relative_to(root).as_posix()} escapes the worktree"
        if not standing and (resolved == parent or resolved in parent.parents):
            return f"{parent.relative_to(root).as_posix()} cannot be resolved"
    return None


def refuse_unsafe_recovery(root: Path, path: Path, *, aliases: AliasBaseline | None = None) -> None:
    """Refuse linked or replaced parents before recovery, including contained unchanged links."""
    problem = restoration_parent_problem(root, path)
    if problem is None:
        problem = changed_alias_problem(root, path.relative_to(root), aliases or ({}, {}))
    if problem is not None:
        raise RestorationRefused(f"restoration of {path.relative_to(root).as_posix()} is refused: its parent {problem}")


def alias_changed(path: Path, local: Path, aliases: AliasBaseline) -> bool:
    """Whether `path` (worktree-relative `local`) is a link the attempt created or changed, or a replaced baseline link."""
    links, ignored = aliases
    before = links.get(local)
    if path.is_symlink():
        if before is not None:
            return path.readlink() != before
        if local in ignored:
            info = path.lstat()
            return (info.st_mtime_ns, info.st_size) != ignored[local]
        return True
    # The ignored snapshot contains leaves, never ordinary directories. Any such baseline
    # entry in a parent position is unsafe, including a link replaced by a file or removed.
    return before is not None or local in ignored


def changed_alias_problem(root: Path, relative: Path, aliases: AliasBaseline) -> str | None:
    """Refuse any baseline/current link or non-directory in a destination's parent chain.

    Missing ordinary directories remain recoverable. Baseline tracked links and ignored
    leaves remain unsafe even when removed or replaced. Never follow a parent link: even
    an unchanged contained link can escape after another member of the batch is restored.
    The destination leaf is excluded, preserving its safe detachment behavior.
    """
    parent = root
    for part in relative.parts[:-1]:
        parent /= part
        local = parent.relative_to(root)
        try:
            if alias_changed(parent, local, aliases):
                return f"{local.as_posix()} is a link the attempt created or changed"
            if parent.is_symlink():
                return f"{local.as_posix()} is a symbolic link (including unchanged baseline links)"
            if parent.exists() and not parent.is_dir():
                return f"{local.as_posix()} is no longer a directory"
        except (OSError, RuntimeError, ValueError):
            return f"{local.as_posix()} cannot be resolved"
    return None


def preflight_recovery(root: Path, destinations: Iterable[Path], *, aliases: AliasBaseline) -> None:
    """Validate the whole batch before mutation; all linked or replaced parents refuse."""
    for path in destinations:
        refuse_unsafe_recovery(root, path, aliases=aliases)


def restore_work_input(root: Path, path: Path, content: bytes) -> None:
    """Restore an input beneath ordinary parents, detaching aliases only at the leaf.

    Raise RestorationRefused before any tree write if a parent escapes the worktree or cannot
    be resolved, is linked or replaced; otherwise detach the leaf before restoring the input.
    """
    refuse_unsafe_recovery(root, path)
    parent = root
    for part in path.relative_to(root).parts[:-1]:
        parent /= part
        parent.mkdir(exist_ok=True)
    replace = path.is_symlink() or not path.is_file()
    if not replace:
        try:
            # Matching bytes do not make a hard link safe: a later date stamp would
            # still write through it to the external target. Detach before reading.
            replace = path.stat().st_nlink > 1 or path.read_bytes() != content
        except OSError:
            # A readable parent can replace an unreadable model-written input. Recovery
            # uses trusted bytes, so a failed comparison must not prevent that replacement.
            replace = True
    if replace:
        if path.is_symlink() or path.is_file():
            path.unlink()
        elif path.is_dir():
            shutil.rmtree(path)
        path.write_bytes(content)


def frontmatter_fields(text: str) -> dict[str, object] | None:
    """Effective protected values, using the registry's parser (and its merge semantics)."""
    # Path.read_text in the registry uses universal newlines. Match it for byte snapshots.
    try:
        values = plans_registry.parse_frontmatter(text.replace("\r\n", "\n").replace("\r", "\n"))
    except (ValueError, OverflowError, RecursionError):
        # SafeLoader constructors can reject values (such as invalid dates) without a YAMLError.
        return None
    if values is None:
        return None
    return {key: values[key] for key in LIFECYCLE_FIELDS if key in values}


def lifecycle_snapshot(folder: Path) -> dict[Path, bytes | None]:
    """Trusted whole-document bytes before the attempt; absent optional design stays absent."""
    baseline: dict[Path, bytes | None] = {}
    for name in LIFECYCLE_DOCS:
        path = folder / name
        try:
            content = path.read_bytes()
            fields = frontmatter_fields(content.decode("utf-8"))
        except FileNotFoundError as error:
            if name == "design.md" and not path.is_symlink():
                baseline[path] = None
                continue
            raise CallFailed(f"lifecycle snapshot failed for {path}: {error}") from error
        except (OSError, UnicodeDecodeError) as error:
            raise CallFailed(f"lifecycle snapshot failed for {path}: {error}") from error
        if fields is None:
            raise CallFailed(f"lifecycle snapshot failed for {path}: missing frontmatter")
        baseline[path] = content
    return baseline


def lifecycle_header_end(text: str) -> int:
    """End of the registry's initial YAML block; keep all following body bytes intact."""
    # Match the registry delimiter after normalizing only for locating the byte-preserving span.
    match = re.match(r"---(?:\r\n|\n|\r)", text)
    assert match is not None
    opening = match.end()
    end = re.search(r"(?:\r\n|\n|\r)---", text[opening:])
    assert end is not None
    return opening + end.end()


def reapply_lifecycle_fields(text: str, baseline: str) -> tuple[str, list[str]]:
    """Restore the trusted complete YAML block when an effective protected value changes.

    YAML anchors and merge keys couple metadata entries: splicing individual field lines cannot
    preserve validity. Header edits survive when the effective lifecycle is unchanged; body edits
    always survive this restoration. Membership matters, so missing and explicit null differ.
    """
    before = frontmatter_fields(baseline)
    after = frontmatter_fields(text)
    assert before is not None and after is not None
    touched = [
        key for key in LIFECYCLE_FIELDS if (key in before) != (key in after) or before.get(key) != after.get(key)
    ]
    if not touched:
        return text, []
    return baseline[: lifecycle_header_end(baseline)] + text[lifecycle_header_end(text) :], touched


def restore_lifecycle_fields(
    root: Path,
    baseline: dict[Path, bytes | None],
    aliases: AliasBaseline,
    recovery_inputs: dict[Path, bytes] | None = None,
) -> tuple[list[str], list[str]]:
    """Restore trusted frontmatter on effective lifecycle changes, before verification.

    Linked leaves recover whole trusted inputs without reading their targets. Unreadable metadata
    rejects the attempt and recovers trusted bytes. Preflight the complete batch before any writes.
    """
    # A safe lifecycle destination does not authorize recovery when a different snapshotted
    # input is unsafe. Check the entire recovery boundary before reading or writing fields.
    try:
        preflight_recovery(root, {*baseline, *(recovery_inputs or {})}, aliases=aliases)
    except RestorationRefused as safety_error:
        raise RestorationRefused(f"lifecycle field restoration is refused: {safety_error}") from safety_error
    changes: dict[Path, bytes | None] = {}
    report: list[str] = []
    unchanged: list[str] = []
    problems: list[str] = []
    for path, content_before in baseline.items():
        relative = path.relative_to(root).as_posix()
        if content_before is None:
            if path.exists() or path.is_symlink():
                changes[path] = None
                report.append(f"{relative} — removed (absent before the attempt; no lifecycle baseline)")
            continue
        if path.is_symlink() or (path.is_file() and path.stat().st_nlink > 1):
            problems.append(f"{relative} was replaced by a linked leaf; the snapshotted-input recovery owns it")
            changes[path] = content_before
            report.append(f"{relative} — {', '.join(LIFECYCLE_FIELDS)}; restored snapshotted input (linked leaf)")
            continue
        try:
            text = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            text = None
        if text is None or frontmatter_fields(text) is None:
            problems.append(f"{relative} was deleted or lost its frontmatter; the snapshotted-input recovery owns it")
            changes[path] = content_before
            report.append(f"{relative} — {', '.join(LIFECYCLE_FIELDS)}; restored snapshotted input")
            continue
        updated, touched = reapply_lifecycle_fields(text, content_before.decode("utf-8"))
        if touched:
            changes[path] = updated.encode("utf-8")
            # Report effective changed fields in their fixed order.
            restored = ", ".join(field for field in LIFECYCLE_FIELDS if field in touched)
            report.append(f"{relative} — {restored}")
        else:
            unchanged.append(relative)
    if unchanged or not baseline:
        relatives = ", ".join(sorted(unchanged)) or "no protected document"
        report.append(f"{relatives} — {LIFECYCLE_UNCHANGED}")
    if changes:
        try:
            preflight_recovery(root, changes, aliases=aliases)
        except RestorationRefused as safety_error:
            raise RestorationRefused(f"lifecycle field restoration is refused: {safety_error}") from safety_error
        for path, content in changes.items():
            if content is None:
                if path.is_dir() and not path.is_symlink():
                    shutil.rmtree(path)
                else:
                    path.unlink()
            else:
                restore_work_input(root, path, content)
    return report, problems


def restoration_line(verb: str, attempt: int, route: str, report: list[str]) -> str:
    """The runner-owned per-attempt restoration line: what moved, or that nothing did."""
    return (
        f"{RESTORATION_PREFIX}{today()}: {verb} · attempt {attempt} · route {route} — "
        f"{LIFECYCLE_LABEL}: {'; '.join(report)}"
    )


def preserve_attempt_failure(error: RestorationRefused, original: BaseException | None) -> None:
    """Keep both causes visible without permitting recovery or hiding a call's failure exit."""
    if original is not None:
        error.args = (f"{error}; the attempt's own failure stands: {original}",)
        error.exit_code = 1 if isinstance(original, CallFailed) else 2


def persist_time_entry(
    root: Path,
    plan: Path,
    entry: str,
    prior: str,
    inputs_before: dict[Path, bytes],
    *,
    accepted: bool,
    retry: bool,
    original: BaseException | None = None,
) -> None:
    """Persist one completed attempt's entry - the one writer for normal and exceptional departures.

    `retry` persists the entry on the pre-call plan and updates `inputs_before`, so even a failed
    input restore cannot lose it; every other attempt writes the plan here too. A rejected entry whose
    destination is missing, unreadable or aliased recovers the pre-call plan safely first: parents
    are rebuilt and aliases detach from the worktree outward, so a linked external target never
    receives the write, and model bytes are never restored for it. A failed write fails closed -
    beside the attempt's own failure when one stands - and never retries, checkpoints or turns a
    refusal into success. The span must already have ended at the last check that ran; this
    function only persists it.

    A restoration safety refusal is the explicit exception to all of this: the parent check runs
    before any write, retry or direct, and the refusal propagates unwritten instead of an entry.
    """

    def restore(destination: Path, content: bytes) -> None:
        restore_work_input(root, destination, content)

    def direct(destination: Path, content: bytes) -> None:
        # The same text write as before the shared writer, so its failure stays the runner's to report.
        destination.write_text(content.decode("utf-8"), encoding="utf-8")

    # The parent check stands before the first time write of either path: persistence must not act
    # through a parent outside the worktree, and must not be written after such a refusal.
    try:
        refuse_unsafe_recovery(root, plan)
        if retry:
            # Persist before restoring any other input: that restoration can fail before reaching
            # the plan. Keep the same trusted bytes in the retry snapshot for a successful restore.
            content = time_records.write_entry(entry, plan, text=prior, publish=restore)
            stamp_updated(plan)
            inputs_before[plan] = content
            return
        try:
            # A parent alias cannot safely be repaired by unlinking the document: that would
            # remove a path in the alias target. Refuse before reading or writing through it.
            if plan.parent.resolve() != root.resolve() / plan.relative_to(root).parent:
                raise Refused("refusing an aliased plan parent")
            if plan.is_symlink() or plan.stat().st_nlink > 1:
                raise Refused("refusing an aliased or hard-linked plan")
            time_records.write_entry(entry, plan, prior=prior, publish=direct)
        except RestorationRefused:
            raise
        except (time_records.TimeSectionError, Refused, OSError, UnicodeDecodeError, RuntimeError):
            if accepted:
                raise
            # A rejected attempt left the plan missing, unreadable or aliased: the trusted pre-call
            # plan takes the entry, aliases detached, parents repaired, never through a link.
            time_records.write_entry(entry, plan, text=prior, publish=restore)
        stamp_updated(plan)
    except RestorationRefused as error:
        preserve_attempt_failure(error, original)
        raise
    except (time_records.TimeSectionError, Refused, OSError, UnicodeDecodeError, RuntimeError) as logging_error:
        message = f"the runner could not write the attempt's time entry to {plan}: {logging_error}"
        if original is None:
            raise CallFailed(message) from logging_error
        raise CallFailed(f"{message}; the attempt's own failure stands: {original}") from original


def mark_time_entry_rejected(plan: Path, accepted: str) -> bool:
    """Rewrite the exact accepted entry, dropping its passing-only scope; return whether found."""
    try:
        text = plan.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise CallFailed(f"cannot read attempt time entry in {plan}: {error}") from error
    lines = text.splitlines(keepends=True)
    marker = f" · {time_records.ACCEPTED} · "
    stem = accepted.removeprefix("- ").split(marker)[0] + marker
    target = next((i for i in reversed(range(len(lines))) if lines[i].removeprefix("- ").startswith(stem)), None)
    if target is None:
        return False
    original = lines[target]
    ending = original[len(original.rstrip("\r\n")) :]
    bullet = "- " if original.startswith("- ") else ""
    rejected = accepted.replace(marker, f" · {time_records.REJECTED} · ", 1)
    lines[target] = bullet + rejected.removeprefix("- ") + ending
    try:
        plan.write_bytes("".join(lines).encode("utf-8"))
        stamp_updated(plan)
    except (OSError, UnicodeDecodeError) as error:
        raise CallFailed(f"cannot rewrite attempt time entry in {plan}: {error}") from error
    return True


def reject_checkpoint_attempt(
    root: Path,
    plan: Path,
    verb: str,
    attempt: int,
    route: str,
    model: str,
    started: dt.datetime,
    ended: dt.datetime,
    seconds: int,
    prior: str,
    inputs: dict[Path, bytes],
    original: BaseException,
) -> None:
    """A stamp-refused checkpoint records its attempt as rejected, wherever the restore left the plan.

    Criterion 9 (stamp-day-source): the refusal is a failed attempt. Where the plan kept its bytes,
    its accepted verdict is rewritten in place; where the restore put the plan back at its baseline,
    the rejected entry is persisted fresh, with the span the verdict already measured. The baseline
    is the commit the refused checkpoint left at `HEAD`: after a retry its plan differs from the
    attempt's pre-call bytes, which hold the earlier attempts' uncommitted lines. A plan that kept
    other bytes without the accepted line is a named refusal. A failed write fails closed through
    `persist_time_entry`, beside the refusal.
    """
    if mark_time_entry_rejected(plan, time_entry(verb, attempt, route, model, True, started, ended, seconds)):
        return
    try:
        restored = plan.read_bytes() == inputs.get(plan) or not _git_output(
            root, "status", "--porcelain=v1", "--untracked-files=all", "--", plan.relative_to(root).as_posix()
        )
    except (OSError, Refused) as error:
        raise CallFailed(f"cannot read attempt time entry in {plan}: {error}; original refusal: {original}") from error
    if not restored:
        raise CallFailed(
            f"cannot find the accepted attempt time entry in {plan}; original refusal: {original}"
        ) from original
    persist_time_entry(
        root,
        plan,
        time_entry(verb, attempt, route, model, False, started, ended, seconds),
        prior,
        inputs,
        accepted=False,
        retry=False,
        original=original,
    )


def run_attempts(
    ctx: Context,
    verb: str,
    routes: list[tuple[tuple[str, str, str | None], str | None, str, str | None]],
    build_prompt,  # (diagnostics, endpoint, inputs) -> prompt
    baseline: str,
    key: str | None,
    ignored_before: dict[Path, tuple[int, int]] | None,
    commit_message: str,
    closing: str,
    answer_check=None,  # answer -> problems, only when `verify_attempt` returned none
    before_commit=None,  # a write between the checks and the checkpoint commit
    after_commit=None,  # a write after the checkpoint commit
    snapshot_findings=None,  # () -> the findings text as it stands right before the model call
    restore_findings=None,  # (text) -> None, put findings.md back after a failed attempt
    tools: dict[str, str] | None = None,  # the `.venv/` digest the verb took before this call, else taken here
    retain_answer: bool = False,  # repair: every attempt's protected answer is saved before any check can stop the run
    verify_mode: str = "full",  # implement and repair: "targeted" (bead coding-harness-0swp); draft keeps its own path
    new_file_guard: bool = False,  # implement: new production code without a reachable test refuses the attempt
    protect_lifecycle: bool = False,  # repair: the change's lifecycle fields go back before any check reads them
    repair_scope: frozenset[str] | None = None,  # repair: new files outside this frozen scope refuse the checkpoint
    call_failure_advice: str | None = None,  # implement: what the caller should do after a failed model call
    stop_report: bool = False,  # implement: save every answer; a complete stop report without work ends the run
    entry_reports: list[str]
    | None = None,  # the starting-tree check's fixable-fault reports, from before the first call
) -> None:
    """The attempt loop the work verbs share: call, measure, check, commit - or leave the diagnostics.

    A failed attempt leaves its diagnostics and the files its model changed, quoted, below its audit
    line in `findings.md`; the route block on `stage-1` names the verb. A verb that passes
    `snapshot_findings` and `restore_findings` puts findings.md back as it stood right before the model
    call whenever an attempt fails: the audit line above the snapshot stays, the model's own edits to
    the file - a Status it wrote itself included - go, so no failed run leaves them behind (phase 6,
    F-2). Every entry the runner itself wrote after the snapshot - a scan record, a restoration line,
    the restore notice - goes back on top of the restored snapshot, at every restore of the attempt,
    so a record written between call and restore survives it whether or not the model edited the file;
    an attempt-authored line never does, and a record identical to one this attempt already wrote is
    not appended a second time (restore-keeps-runner-entries, criteria 1-6). Before the failure is
    decided, findings.md is restored outright: every post-run check, cheap
    or full, reads the runner's file, an edit alone fails nothing, and a completed attempt that edited
    it carries a quoted restore notice under its audit line (spec, criteria 8 and 9).

    A verb that passes `retain_answer` keeps every attempt's full answer: right at the model-return
    boundary, before any HEAD check, verification or answer check can stop the run, the protected
    answer is saved as local evidence and its location joins the attempt's diagnostics - the parser's
    rejections, the call and verify failures included - and is printed on success for repair (bead coding-harness-hgvp). Implement prints each
    saved path to standard error immediately. A failed call keeps the output it returned.

    A verb that passes `protect_lifecycle` snapshots the change's lifecycle fields (`status`,
    `implementation_status`) in spec, optional design and plan right before every call. Once the
    attempt's changed-file measurement stands, changed effective values restore the trusted whole
    frontmatter block, preserving body edits and YAML anchors - before verification, the
    derived preparation or the checkpoint reads the documents. The same per-attempt snapshot serves
    the early exits: a failed call and a retry recover whole snapshotted inputs, a moved HEAD keeps
    its commit while the safe working-tree fields go back, a refused checkpoint puts the fields back
    before the run stops, and every attempt's bookkeeping names what was restored or says the fields
    stayed unchanged (status-fields-restore). A deleted document or an unreadable header is the
    existing snapshotted-input recovery's to repair; the attempt is rejected, never accepted on
    invented surrounding content.

    The failed-check listing and the changed-file entries pass through `protect_diagnostics` once, on
    every route, the keyless ones included; the block in findings.md and the retry prompt both take that
    one safe text, so a fixture secret a check printed blocks neither the next attempt's leak check nor
    its prompt (bead coding-harness-8hr).

    A completed call keeps its measured time whatever stops the run afterwards: every post-call exit
    - a refusal, an unreadable or moved HEAD, an unstartable or refusing verifier, diagnostic
    protection, or a reported stop - passes one finalization boundary that persists the attempt's one rejected entry
    through `persist_time_entry`, then lets the original refusal or failure stand (bead
    coding-harness-9wp). A call that never completed - a `CallFailed` result, an empty Codex answer
    included - gets no entry, as preflight refusals get none. The restoration safety refusal
    (`RestorationRefused`) is the explicit exception: every recovery batch stands checked before its
    first write, and the refusal propagates unwritten - no entry, no findings restore, no cleanup
    after it (bead coding-harness-10w).
    """
    root = ctx.root
    allowed = {ctx.findings.relative_to(root)}
    # Build each endpoint's base prompt before any model can edit or delete a dependency. Every
    # builder read goes into the same snapshot, including the phase prompt and repository rules;
    # later attempts append diagnostics to these strings and never read prompt inputs again.
    inputs: dict[Path, bytes] = {}
    prompts = {}
    for endpoint, _, _, _ in routes:
        if endpoint not in prompts:
            prompts[endpoint] = build_prompt([], endpoint, inputs)
    # These optional change inputs are read by the worker rather than inlined in its prompt.
    for name in ("decisions.md", "design.md"):
        path = ctx.folder / name
        if path.is_file():
            prompt_input(path, inputs)
    diagnostics: list[str] = []
    # The starting-tree check's fixable faults (bead coding-harness-yv9i.3): reported before the
    # first call, so the attempt knows what it is expected to fix; retries keep them.
    entry_note = ""
    if entry_reports:
        entry_note = f"{ENTRY_HEADING}\n\n" + "\n\n".join(entry_reports)
    record: list[str] = []
    scope_record: list[str] = []  # targeted verification: the passing attempt's mode, selected checks and result
    # Record every model called on this tree, including attempts later rewritten (Q-5).
    contributions: list[Contribution] = []
    # The tests pytest reported as failed in the attempt before; the next cheap run selects them too.
    previous_failures: list[str] = []
    # The tools the runner itself starts, as they were before the first model ran. One digest for the
    # whole run: an attempt that overwrote a tool is refused, and the refused bytes must not become the
    # next attempt's reference by taking the digest again (P1 of the #188 review).
    tools = tool_state(root) if tools is None else tools
    # The links standing before the first call; recovery refuses any it finds created or changed (Q-2).
    aliases = alias_baseline(root, baseline, ignored_before)
    # One token per invocation: every attempt's evidence file carries it beside its attempt number,
    # so a rerun of the verb never overwrites an earlier run's evidence (spec, criterion 6).
    save_answer = retain_answer or stop_report
    token = f"{utc_now().strftime('%Y%m%dT%H%M%S%fZ')}-{os.urandom(4).hex()}" if save_answer else ""
    run_clearings: list[ClearingEvidence] = []
    for attempt, (endpoint, credential, route, reason) in enumerate(routes, 1):
        if endpoint != CODEX and credential is None:
            caller_claude_profile()
        prompt = prompts[endpoint]
        extra: list[str] = []
        if entry_note:
            extra.append(entry_note)
        if diagnostics:
            extra.append("## Earlier post-run diagnostics\n\n" + "\n\n".join(diagnostics))
        if extra:
            prompt = "\n\n".join(
                [
                    prompt.removesuffix(f"\n\n{READ_REQUEST}"),
                    *extra,
                    READ_REQUEST,
                ]
            )
        minutes = call_limit(root, verb)
        begin_work_call(ctx, verb, endpoint, prompt, attempt, route, ctx.findings, reason)
        if route == "stage-1":
            insert_before_time(
                ctx.plan,
                f"## Runner route — {today()}\n\nStage-1 route: {verb} · model {endpoint[1]} · reason: {reason}.",
            )
        # The pre-call plan, route block and time records included, is what a rejected attempt's plan is
        # restored to (plus the runner's entry), while the accepted plan in every prompt stays the
        # original snapshot.
        baseline_time = ctx.plan.read_text(encoding="utf-8")
        inputs_before = {**inputs, ctx.plan: baseline_time.encode("utf-8")}
        kept = snapshot_findings() if snapshot_findings is not None else None
        findings_before = ctx.findings.read_bytes()
        # The lifecycle baseline is this attempt's own: a retry's documents stand at their restored
        # pre-call bytes, so the fields protected here are the values this attempt saw.
        lifecycle_before = lifecycle_snapshot(ctx.folder) if protect_lifecycle else {}
        recovery_inputs = {**inputs_before, ctx.findings: findings_before}
        # This attempt's own interval for the runner's findings records: every entry the runner
        # itself appends after the snapshot, as the text its append carried, in written order.
        # A restore re-applies them on top of the pre-call snapshot, so a record written between
        # call and restore survives it, whether or not the attempt edited findings.md; an
        # attempt-authored line - a forged record included - never enters the list and is
        # restored away as before. An identical record is not appended twice inside the
        # interval; records from earlier attempts or runs do not suppress a new one. The list
        # resets with every attempt, and a verb without a findings snapshot keeps its recording.
        runner_records: list[str] = []
        scan_seen: set[str] = set()
        # The call's timeout, when it reached its limit: read by the one recovery preflight below.
        timed_out: list[CallTimedOut] = []

        def write_runner_record(text: str, path=ctx.findings, records=runner_records) -> None:
            """The one writer for the runner's own findings appends of this attempt."""
            if text in records:
                return
            append(path, text)
            records.append(text)

        def write_scan_record(path: Path, text: str) -> None:
            write_runner_record(text, path=path)

        def restore_attempt_input(
            path: Path,
            content: bytes | None = None,
            kept=kept,
            records=runner_records,
        ) -> None:
            """The one way this attempt puts a snapshotted file back, findings.md included.

            `content` holds the bytes to restore; None means the verb's own findings snapshot. Every
            restore of the attempt goes through here, so after any restore of findings.md the
            runner's own records go back on top and no restore can skip them.
            """
            if content is None:
                restore_findings(kept)
            else:
                restore_work_input(root, path, content)
            if path != ctx.findings:
                return
            unsafe = restoration_parent_problem(root, path) is not None
            if unsafe or path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_nlink > 1)):
                raise RestorationRefused(f"findings record restoration is refused: unsafe destination {path}")
            try:
                for text in records:
                    append(path, text)
            except OSError as append_error:
                raise RestorationRefused(f"findings record restoration is refused: {append_error}") from append_error

        def restore_attempt_lifecycle(
            lifecycle_before=lifecycle_before,
            recovery_inputs=recovery_inputs,
        ) -> tuple[list[str], list[str]]:
            """One recovery boundary for normal verification and exceptional handback alike."""
            return restore_lifecycle_fields(root, lifecycle_before, aliases, recovery_inputs)

        def put_findings_back(
            original: BaseException | None = None,
            kept=kept,
            destinations=(*inputs_before, ctx.findings),
            timed=timed_out,
            route=route,
            write=write_runner_record,
        ) -> None:
            """Put findings.md back, refusing first when its parent would carry the write outside."""
            # Even implement (without a findings snapshot) must validate the complete batch
            # before its caller can append diagnostics or finalize time on an early exit.
            try:
                preflight_recovery(root, destinations, aliases=aliases)
            except RestorationRefused as safety_error:
                preserve_attempt_failure(safety_error, original)
                raise
            if kept is not None:
                # Restore model edits on every failed call, preserving runner records.
                restore_attempt_input(ctx.findings)
            if timed:
                # The timeout record follows the call line after the recovery preflight.
                write(timeout_line(verb, route, timed[0].minutes))

        unmeasured: str | None = None
        # This call's own ledger-clearing evidence, fresh per attempt: what verification actually
        # removed from the plan, for the work check's discount (bead coding-harness-twbl).
        clearing = ClearingEvidence()
        try:
            before = worktree_tree(root)
        except (Refused, OSError) as error:
            before, unmeasured = "", str(error)
        # The scope guard's own baseline: every path git sees right before the call, so the
        # checkpoint's new files are measured against this attempt's start, never a sibling's
        # leftover (bead coding-harness-t83, S-1). Without a baseline no model may start: its
        # new files could otherwise become the next route's baseline.
        scope_before: set[Path] | None = None
        scope_rules: dict[str, bytes] = {}
        scope_problem: str | None = None
        scope_new: set[Path] | None = None
        scope_ignored: dict[Path, tuple[int, int]] | None = None
        if repair_scope is not None:
            try:
                scope_before = file_inventory(root)
                scope_rules = ignore_rules_state(root, scope_before)
                scope_ignored = ignored_snapshot(root)
            except (Refused, OSError) as error:
                raise Refused(
                    f"the repair scope guard could not read the file inventory before the call ({error})"
                ) from error
        call_error: CallFailed | None = None
        answer = ""
        evidence: str | None = None
        lifecycle_report: list[str] = []
        lifecycle_report_persisted = False
        broken: list[str] = []

        def persist_lifecycle_report(
            report: list[str],
            destinations=(*inputs_before, ctx.findings),
            attempt=attempt,
            route=route,
            write=write_runner_record,
        ) -> None:
            nonlocal lifecycle_report_persisted
            preflight_recovery(root, destinations, aliases=aliases)
            # Through the one writer: a line identical to one this attempt already wrote is not
            # appended a second time, and the written line joins the records a restore keeps.
            write(restoration_line(verb, attempt, route, report))
            lifecycle_report_persisted = True

        # The runner's own span of this attempt starts right before the model and ends at the verdict.
        # A completed call keeps its measured entry whatever post-call check then stops the run; a
        # call that failed, an empty Codex answer included, never gets one (spec, criterion 6).
        started_wall, started_mono = utc_now(), monotonic_now()
        completed = False
        logged = False
        try:
            # The completion boundary: from here to the verdict, every departure of a completed
            # attempt - the HEAD checks, both scans, verification, the answer check and diagnostic
            # protection included - passes the handler below, which persists the attempt's one
            # rejected entry through the one writer and then lets the original refusal or failure
            # stand. The boundary never starts a model call, a retry or a checkpoint of its own,
            # and never resets HEAD.
            try:
                contributions.append((endpoint[1], "", ""))
                if endpoint == CODEX:
                    # A fresh writing Codex call, never resumed; its thread is not kept (ADR 0017).
                    with call_scope(verb, minutes):
                        if verb == "implement":
                            answer, _ = run_codex(ctx, prompt, writable=True, verb=verb, secret=key)
                        else:
                            answer, _ = run_codex(ctx, prompt, writable=True, verb=verb)
                    if not answer.strip():
                        raise CallFailed("codex: the answer is empty")
                else:
                    with call_scope(verb, minutes):
                        answer = run_work_model(ctx, prompt, endpoint, writable=True, verb=verb, key=credential)
            except CallFailed as error:
                call_error = error
                if isinstance(error, CallTimedOut):
                    timed_out.append(error)
            else:
                completed = True
            if save_answer:
                # Before the HEAD checks, verification or the answer check can stop the run: the
                # whole answer, a failed call's available output included, protected once for the
                # route it arrived on. A protection or write failure raises and stops the run with
                # no checkpoint (spec, criteria 6 and 8).
                output = answer if completed else (call_error.partial_answer if call_error is not None else "")
                try:
                    evidence = save_answer_evidence(root, ctx.change, token, attempt, output, key)
                except (Refused, CallFailed, OSError) as evidence_error:
                    # Evidence is a terminal boundary, but the model's edits still need the same
                    # recovery as a failed call. Keep both failures and the snapshot location.
                    # The whole recovery batch stands checked before findings are restored, the
                    # credential removed or the attempt saved: a refusal leaves it unwritten.
                    # As in the normal HEAD check, never rewrite a commit made by the model.
                    try:
                        moved = _git_output(root, "rev-parse", "HEAD").strip() != baseline
                    except Refused:
                        moved = True
                    try:
                        planned = None if moved else plan_baseline_restore(root, allowed, ignored_before, baseline)
                    except RestorationRefused as safety_error:
                        preserve_attempt_failure(safety_error, evidence_error)
                        raise
                    put_findings_back(original=evidence_error)
                    exposed = remove_changed_credential(root, key, ignored_before) if key is not None else []
                    try:
                        saved = save_attempt(root, baseline, ctx.change, f"{verb}-attempt-{attempt}")
                    except OSError as save_error:
                        saved = f"saving the attempt failed ({save_error})"
                    if verb == "implement" and saved.startswith("saving the attempt failed"):
                        failure_type = Refused if isinstance(evidence_error, Refused) else CallFailed
                        raise failure_type(
                            f"{evidence_error}; {saved}; unsaved edits were left in the worktree"
                        ) from evidence_error
                    if protect_lifecycle:
                        try:
                            # Measure recovery before generic input restoration removes the edits.
                            # A moved HEAD is never reset or amended.
                            preflight_recovery(root, (*inputs_before, ctx.findings), aliases=aliases)
                            lifecycle_report, broken = restore_attempt_lifecycle()
                        except RestorationRefused as safety_error:
                            preserve_attempt_failure(safety_error, evidence_error)
                            raise
                    restored = (
                        "HEAD moved or could not be read; history was not rewritten"
                        if moved
                        else restore_baseline(root, baseline, allowed, ignored_before, planned=planned, verb=verb)
                    )
                    if protect_lifecycle:
                        persist_lifecycle_report([*lifecycle_report, *broken])
                    failures = [str(call_error)] if call_error is not None else []
                    failures += [str(evidence_error), saved, restored]
                    failures += [f"{LIFECYCLE_LABEL}: {line}" for line in [*broken, *lifecycle_report]]
                    if exposed:
                        failures.append(credential_message(exposed))
                    failure_type = Refused if isinstance(evidence_error, Refused) else CallFailed
                    raise failure_type("; ".join(failures)) from evidence_error
                if stop_report and evidence is not None:
                    # Visible before any retry or exit: the answer is the reason a stop would give.
                    print(f"{verb}: the attempt's protected answer is saved at {evidence}", file=sys.stderr)
            try:
                head_now = _git_output(root, "rev-parse", "HEAD").strip()
            except (Refused, OSError) as error:
                raise CallFailed(f"the {verb} call's HEAD could not be read ({error})") from error
            if head_now != baseline:
                if key is not None:
                    # Compare with the original baseline: the call may have committed the file.
                    # Scrub before measuring the tree, which writes blobs to the object store.
                    exposed = remove_changed_credential(
                        root,
                        key,
                        ignored_before,
                        against=baseline,
                        findings=ctx.findings,
                        scan_seen=scan_seen,
                        write_record=write_scan_record,
                    )
                    if exposed:
                        raise Refused(credential_message(exposed))
                # A moved HEAD stops the run without a rewrite: resetting a commit the model made
                # would rewrite history, and the decision is a person's (ADR 0017). Measure its
                # files before restoring findings alone, so its own statuses go and the audit stays.
                problem = (
                    f"the {verb} call moved HEAD from {baseline[:12]} to {head_now[:12]}; "
                    "history was not rewritten and no runner checkpoint was made"
                )
                if unmeasured is None:
                    try:
                        moved_files: list[str] | str = attempt_files(root, before, worktree_tree(root))
                    except (Refused, OSError) as error:
                        moved_files = str(error)
                else:
                    moved_files = unmeasured
                if protect_lifecycle:
                    try:
                        # The commit stays the maintainer's; the safe working-tree fields go
                        # back before the audit names the stop (status-fields-restore).
                        lifecycle_report, broken = restore_attempt_lifecycle()
                    except RestorationRefused as safety_error:
                        # No audit may be written after this refusal either: the moved-HEAD
                        # problem travels in the refusal's terminal diagnostic.
                        safety_error.args = (f"{safety_error}; {problem}",)
                        raise
                try:
                    put_findings_back()
                except RestorationRefused as safety_error:
                    # No audit may be written after this refusal, so carry the
                    # unverified commit in stderr rather than lose the HEAD stop.
                    safety_error.args = (f"{safety_error}; {problem}",)
                    raise
                listing = f"- {problem}"
                if call_error is not None:
                    listing += f"\n- {call_error}"
                for line in [*lifecycle_report, *broken]:
                    listing += f"\n- {LIFECYCLE_LABEL}: {line}"
                if (retain_answer or stop_report) and evidence is not None:
                    listing += f"\n- the attempt's protected answer is saved at {evidence}"
                write_runner_record(
                    quote_block(
                        attempt_block(
                            attempt,
                            route,
                            protect_diagnostics(listing, key),
                            protect_files(moved_files, key),
                            moved_head=True,
                        ),
                        key,
                        whole=[line for line in listing.splitlines() if evidence and evidence in line],
                        root=root,
                    )
                )
                lifecycle_report_persisted = protect_lifecycle
                raise CallFailed(problem) from call_error
            if call_error is not None:
                error = call_error
                # The whole failed-call recovery stands behind the parent check: the baseline
                # rollback and cleanup destinations are validated before findings are restored or
                # the attempt is saved, so a refusal leaves the branch without a single write.
                preflight_recovery(root, {**inputs_before, ctx.findings: findings_before}, aliases=aliases)
                planned = plan_baseline_restore(root, allowed, ignored_before, baseline)
                put_findings_back()
                exposed = []
                if key is not None:
                    # Scrub before the snapshot writes the changed files into the object store.
                    exposed = remove_changed_credential(
                        root,
                        key,
                        ignored_before,
                        findings=ctx.findings,
                        scan_seen=scan_seen,
                        write_record=write_scan_record,
                    )
                try:
                    saved = save_attempt(root, baseline, ctx.change, f"{verb}-attempt-{attempt}")
                except OSError as save_error:
                    saved = f"saving the attempt failed ({save_error})"
                if protect_lifecycle:
                    lifecycle_report, broken = restore_attempt_lifecycle()
                restored = restore_baseline(root, baseline, allowed, ignored_before, planned=planned, verb=verb)
                if protect_lifecycle:
                    persist_lifecycle_report([*lifecycle_report, *broken])
                leaked = f"; {credential_message(exposed)}" if exposed else ""
                ended = f"{error}; {saved}; {restored}{leaked}"
                if call_failure_advice:
                    ended += f"; {call_failure_advice}"
                for line in [*lifecycle_report, *broken]:
                    ended += f"; {LIFECYCLE_LABEL}: {line}"
                if (retain_answer or stop_report) and evidence is not None:
                    ended += f"\nthe attempt's protected answer is saved at {evidence}"
                raise CallFailed(ended) from error
            # What the attempt itself left in findings.md, read before the runner's scan below can append
            # its own skipped-scan record (review rows L1-2, L5-3).
            try:
                findings_after_call: bytes | None = ctx.findings.read_bytes()
            except OSError:
                findings_after_call = None
            if key is not None:
                # Every route scans with the key read in this run - the Sonnet fallback included - before
                # the second snapshot can write the changed files into the object store (spec, criterion 9).
                exposed = remove_changed_credential(
                    root,
                    key,
                    ignored_before,
                    findings=ctx.findings,
                    scan_seen=scan_seen,
                    write_record=write_scan_record,
                )
                if exposed:
                    error = Refused(credential_message(exposed))
                    put_findings_back(original=error)
                    raise error
            files: list[str] | str
            work_unmeasured: str | None = None
            worked = False
            if unmeasured is None:
                # Both snapshots stand around the model call alone: the runner's own writes - the audit
                # line, the route block, the preparation, the block below - fall outside both of them.
                try:
                    after = worktree_tree(root)
                except (Refused, OSError) as error:
                    files = str(error)
                    work_unmeasured = str(error)
                else:
                    try:
                        files = attempt_files(root, before, after)
                    except (Refused, OSError) as error:
                        files = str(error)
            else:
                files = unmeasured
                work_unmeasured = unmeasured
            if scope_before is not None:
                # The attempt's new files, measured before verification writes anything of its own
                # (L2-11) and judged by the ignore rules the attempt started under (L2-3).
                try:
                    scope_new = attempt_new_files(root, scope_before, scope_rules, scope_ignored)
                except Refused as error:
                    scope_problem = f"the repair scope guard could not read the file inventory after the call ({error})"
            # findings.md is runner-owned: an attempt's edits to its own audit file go back before any
            # post-run check reads model-written state, so the edit alone never spends the attempt
            # (spec, criterion 8). The whole batch stands checked before the first write; a refusal
            # propagates unwritten, as every recovery refusal does.
            findings_restored = False
            # Measured before the restore below: writing findings.md recreates its parents, and a
            # change folder the model deleted must still bring every snapshotted input back.
            parent_gone = not ctx.plan.parent.is_dir()
            if kept is not None:
                # Judged on the bytes the attempt left, before the runner's scan appended anything: the
                # runner's own record is never the attempt's edit, and a line the attempt shaped like
                # one is (review rows L1-2, L5-3).
                unchanged = findings_after_call == findings_before
                if not unchanged:
                    preflight_recovery(root, {**inputs_before, ctx.findings: findings_before}, aliases=aliases)
                    # The scan record this attempt wrote between call and restore goes back on
                    # top of the snapshot; a later scan does not recreate it (criterion 1).
                    restore_attempt_input(ctx.findings)
                    findings_restored = True
            # The lifecycle fields go back before any post-run check, the derived preparation or the
            # checkpoint reads the documents; the changed-file measurement above still names the
            # model's edit (status-fields-restore). The whole batch stands checked before its first
            # write; a refusal propagates unwritten, as every recovery refusal does.
            lifecycle_problems: list[str] = []
            if protect_lifecycle:
                lifecycle_report, lifecycle_problems = restore_attempt_lifecycle()
            cannot_start: CallFailed | None = None
            formatted: list[str] = []
            scope_lines: list[str] = []
            # The missing ledger tests the attempt does not owe - implement owes all, repair only the
            # written entries. They are named in the attempt's record whatever the verdict, and are
            # never pytest targets (bead coding-harness-bxxt.9, spec criteria 2-7).
            ledger_evidence: list[str] = []
            try:
                if verify_mode == "full":
                    problems = verify_attempt(
                        root,
                        ctx.plan,
                        key,
                        formatted,
                        tools,
                        inputs[ctx.plan],
                        previous_failures,
                        clearing=clearing,
                        verb=verb,
                        evidence=ledger_evidence,
                    )
                else:
                    problems = verify_attempt(
                        root,
                        ctx.plan,
                        key,
                        formatted,
                        tools,
                        inputs[ctx.plan],
                        previous_failures,
                        mode=verify_mode,
                        against=baseline,
                        scope=scope_lines,
                        new_file_guard=new_file_guard,
                        clearing=clearing,
                        verb=verb,
                        evidence=ledger_evidence,
                    )
            except Refused as error:
                put_findings_back(original=error)
                raise
            except CallFailed as error:
                # `make verify` could not be started: no model can repair that, so this attempt's block
                # says why and the run stops after the scan below, with no further attempt (spec, criterion 6).
                put_findings_back(original=error)
                cannot_start = error
                lines = protect_diagnostics(str(error), key).splitlines() or ["make could not be started"]
                problems = ["`make verify` could not be run\n" + "\n".join(_shrink(lines, TAIL_LINES))]
            except (OSError, RuntimeError, ValueError) as error:
                # A model that deleted or replaced its own inputs must not break the attempt boundary:
                # the checks' unexpected filesystem failure is this attempt's diagnostic, the inputs go
                # back through the batch restore below, and the verdict stays rejected (F-5).
                put_findings_back()
                problems = [protect_diagnostics(f"the post-run checks could not run: {error}", key)]
            # Verification executes edited code. Scrub before the final tree can store its
            # output as Git objects, just as before the immediate post-call snapshot.
            verified_exposed = remove_changed_credential(root, key, ignored_before) if key is not None else []
            # Judge the tree verification leaves, using only this call's changed paths.
            # This discounts formatter reversions, derived rendering and checkpoint stamp restores.
            if not verified_exposed and work_unmeasured is None:
                try:
                    worked = attempt_has_work(
                        root,
                        before,
                        worktree_tree(root),
                        ctx.findings,
                        ctx.plan,
                        model_after=after,
                        clearing=clearing,
                    )
                except (Refused, OSError, ValueError) as error:
                    work_unmeasured = str(error)
            if verified_exposed:
                # A safety refusal is not a failed work measurement. Record its real
                # diagnostic before the audit is written, without taking another snapshot.
                work_problems = [credential_message(verified_exposed)]
            elif work_unmeasured is not None:
                work_problems = [
                    f"{NO_WORK}: the runner could not measure whether the attempt produced work ({work_unmeasured})"
                ]
            elif not worked:
                expected_work = (
                    "repair the taken rows of the loop record" if verb == "repair" else "make the change the plan names"
                )
                work_problems = [
                    f"{NO_WORK}: the attempt left no model work after runner bookkeeping, "
                    f"derived preparation and formatting; {expected_work}"
                ]
            else:
                work_problems = []
            # A completed implement call that left no work, or whose work could not be measured, and
            # answered with a complete stop report ends the run as stopped. A credential refusal or a
            # verifier that could not start stands ahead of it (bead coding-harness-b46l).
            stop_at: int | None = None
            if (
                stop_report
                and (work_unmeasured is not None or not worked)
                and not verified_exposed
                and cannot_start is None
            ):
                stop_at = stop_report_start(answer)
            if ledger_evidence:
                # Accepted: the measured time line names them. Failed: the scope lines stand beside
                # the failure reasons in the one diagnostics block (spec, criterion 2).
                scope_lines.extend(ledger_evidence)
            # An attempt without work is rejected whatever verification said; the reason leads the list,
            # so the answer check below never runs and no repair row is marked fixed (bead coding-harness-te7q).
            # A structurally broken protected document rejects the attempt even when every check
            # would pass on the restored bytes (status-fields-restore).
            problems = [*work_problems, *lifecycle_problems, *problems]
            if scope_problem is not None:
                problems.append(scope_problem)
            # An unchanged hard-linked plan can escape changed-document preparation. Validate the
            # logging destination independently before deciding the result, even in that case.
            try:
                if ctx.plan.resolve() != root.resolve() / ctx.plan.relative_to(root):
                    raise Refused("refusing an aliased plan destination")
                if ctx.plan.is_symlink() or ctx.plan.stat().st_nlink > 1:
                    raise Refused("refusing an aliased or hard-linked plan destination")
            except (Refused, OSError, RuntimeError) as error:
                problems.append(f"The time entry destination is unsafe or unreadable: {error}")
            try:
                aliased_parent = ctx.plan.parent.resolve() != root.resolve() / ctx.plan.relative_to(root).parent
            except (OSError, RuntimeError):
                aliased_parent = True
            # The complete input/findings batch is checked before the first recovery, diagnostic or
            # retry-time write of the boundary below: a safe plan must not be logged or restored
            # before an unsafe later destination stops the batch (spec, criterion 1).
            batch = {**inputs_before, ctx.findings: findings_before}
            try:
                preflight_recovery(root, batch, aliases=aliases)
            except RestorationRefused as safety_error:
                if problems:
                    preserve_attempt_failure(safety_error, Refused(protect_diagnostics("\n".join(problems), key)))
                raise
            if aliased_parent or parent_gone or not ctx.plan.parent.is_dir():
                # Detach an alias itself, never a document in its target; recreate missing parents too.
                # Restore the snapshotted inputs and audit before diagnostics, logging or retry writes.
                # The runner's own findings records of this attempt go back on top of the restored
                # findings bytes, as at every restore (criterion 1, decisions.md Q-2).
                for path, content in batch.items():
                    restore_attempt_input(path, content)
            if not problems and answer_check is not None:
                problems = answer_check(answer)
            scope_inventory_failed = scope_before is not None and scope_problem is not None and scope_new is None
            if scope_inventory_failed:
                # Without the post-call inventory no retry can safely inherit the tree: a stray
                # would become part of the next attempt's baseline. Restore and stop this run.
                try:
                    restored = restore_after_inventory_failure(root, baseline, allowed, ignored_before, verb=verb)
                except RestorationRefused as safety_error:
                    preserve_attempt_failure(safety_error, Refused(scope_problem))
                    raise
                problems.append(restored)
            if problems and stop_at is None:
                # A failed verification never reaches checkpoint's held-path rollback.
                # Refuse journal edits here too, before a retry can inherit them.
                journal = [
                    path.as_posix()
                    for path in changed_paths(root)
                    if path.as_posix().casefold().startswith("docs/journal/")
                ]
                if journal:
                    reason = "the attempt changed paths a stage-2 run does not commit: " + ", ".join(
                        f"`{path}`" for path in journal
                    )
                    try:
                        restored = restore_baseline(root, baseline, allowed, ignored_before, verb=verb)
                    except RestorationRefused as safety_error:
                        preserve_attempt_failure(safety_error, Refused(reason))
                        raise
                    raise CheckpointRolledBack(f"{reason}; {restored}")
            if problems and repair_scope is not None and scope_new is not None:
                # A failed attempt's new files outside the scope never survive it, whatever failed -
                # a check, a rejected answer or the last route: the next route's checkpoint would
                # commit them through `git add -A` without naming them (L2-5, L3-1, L3-4), and the
                # next run would stop at preflight on them.
                try:
                    outside = {path for path in scope_new if not within_scope(path, repair_scope)}
                    removed = remove_stray_files(root, outside)
                except (Refused, OSError) as error:
                    raise RestorationRefused(
                        f"the repair scope guard could not remove the attempt's new files ({error}); retry stopped"
                    ) from error
                else:
                    if removed:
                        problems.append(
                            "the repair scope guard removed the attempt's new files outside its scope: "
                            + ", ".join(f"`{name}`" for name in removed)
                        )
            stop_lines: list[str] = []
            stop_ref: str | None = None
            stop_recovery = ""
            if stop_at is not None:
                # The safe recovery is planned first: a refusal leaves everything below unwritten.
                plan_baseline_restore(root, allowed, ignored_before, baseline)
                put_findings_back()
                first_lines = answer.splitlines()[stop_at : stop_at + STOP_QUOTE_LINES]
                stop_lines = protect_diagnostics("\n".join(first_lines), key).splitlines()
                where = evidence or ""
            elif problems:
                previous_failures = failed_test_ids(problems)
                # The restore notes stand first, then the format line: the next model learns that its
                # findings edits and lifecycle fields went back, that the runner formatted, and what
                # failed after.
                problems = [
                    *([FINDINGS_RESTORED] if findings_restored else []),
                    *(f"{LIFECYCLE_LABEL}: {line}" for line in lifecycle_report),
                    *(f"{FORMAT_LABEL}: {line}" for line in formatted),
                    *(f"{SCOPE_LABEL}: {line}" for line in scope_lines),
                    *problems,
                ]
                if (retain_answer or stop_report) and evidence is not None:
                    # The locator stands last, so tailing the listing keeps it even where the
                    # displayed diagnostics are cut (spec, criterion 7).
                    problems.append(f"the attempt's protected answer is saved at {evidence}")
                # Before the block is appended, so the quoted diagnostics stand beside the rows as
                # they were, not beside the model's edits of them. The parent check inside
                # `put_findings_back` refuses first when the destination escapes the worktree.
                listing = protect_diagnostics("\n".join(f"- {p}" for p in problems), key)
                put_findings_back(original=Refused(listing))
                # The block lands below this attempt's audit line, before the next attempt starts or the
                # run exits 1; the post-run scan after it covers the block too (spec, criteria 1 and 9).
                # One safe listing and one safe file list feed both destinations (the block and the retry prompt).
                files = protect_files(files, key)
                diagnostics.append(f"Attempt {attempt} ({route}):\n{listing}")
                write_runner_record(
                    quote_block(
                        attempt_block(attempt, route, listing, files),
                        key,
                        # Conflict diagnostics already passed protection above. Keep every quoted
                        # claim, even when a long preceding reason would push it past the line cut.
                        whole=[
                            line
                            for line in listing.splitlines()
                            if (evidence and evidence in line)
                            or (retain_answer and ": several fixed lines (" in line)
                            or line.startswith(f"- {SCOPE_LABEL}: ")
                        ],
                        root=root,
                    )
                )
            record += [protect_diagnostics(f"- Attempt {attempt} ({route}): {line}", key) for line in formatted]
            if not problems:
                scope_record += [
                    protect_diagnostics(f"- Attempt {attempt} ({route}): {line}", key) for line in scope_lines
                ]
            exposed = verified_exposed
            if key is not None and not exposed:
                # The gate runs repository code the model just edited: scan again after it and the
                # diagnostic block, before finalizing either the verdict or its measured endpoint.
                exposed = remove_changed_credential(
                    root,
                    key,
                    ignored_before,
                    findings=ctx.findings,
                    scan_seen=scan_seen,
                    write_record=write_scan_record,
                )
            if exposed:
                if not problems:
                    put_findings_back(original=Refused(credential_message(exposed)))
                    listing = protect_diagnostics(
                        "\n".join(
                            [*(f"- {SCOPE_LABEL}: {line}" for line in scope_lines), f"- {credential_message(exposed)}"]
                        ),
                        key,
                    )
                    write_runner_record(
                        quote_block(
                            attempt_block(attempt, route, listing, protect_files(files, key)),
                            key,
                            whole=[line for line in listing.splitlines() if line.startswith(f"- {SCOPE_LABEL}: ")],
                            root=root,
                        )
                    )
                if not verified_exposed:
                    problems.append(credential_message(exposed))
            # The verdict is in: the runner writes the attempt's span, accepted or rejected,
            # through the one writer - so a later refusal cannot meet an inline writer and
            # produce a duplicate. A rejected attempt that will be retried gets its plan back
            # at the pre-call bytes plus this entry, so the restore below keeps the entry and
            # drops the model's other plan edits.
            ended_wall, ended_mono = utc_now(), monotonic_now()
            terminal_failure: Refused | CallFailed | None = None
            if exposed:
                terminal_failure = Refused(credential_message(exposed))
            elif cannot_start is not None:
                terminal_failure = CallFailed(
                    "`make verify` could not be started; why, and the files this attempt changed: "
                    f"{ctx.findings.relative_to(root)}"
                )
                terminal_failure.__cause__ = cannot_start
            elif scope_inventory_failed:
                terminal_failure = CallFailed(f"{scope_problem}; {restored}")
            logged = True
            persist_time_entry(
                root,
                ctx.plan,
                time_entry(
                    verb,
                    attempt,
                    route,
                    endpoint[1],
                    not problems,
                    started_wall,
                    ended_wall,
                    max(0, round(ended_mono - started_mono)),
                    # Failed attempts keep their scope in the diagnostics block, not the time line.
                    [protect_diagnostics(line, key) for line in scope_lines] if not problems else (),
                ),
                baseline_time,
                inputs_before,
                accepted=not problems,
                retry=(
                    bool(problems)
                    and attempt < len(routes)
                    and cannot_start is None
                    and not exposed
                    and not scope_inventory_failed
                    and stop_at is None
                ),
                original=terminal_failure,
            )
            if terminal_failure is not None:
                raise terminal_failure
            run_clearings.append(clearing)
            if stop_at is not None:
                # What an earlier attempt left, and a tree whose work was not measured, are saved
                # before the baseline comes back; a save that fails ends the run with the tree as it is.
                if (
                    work_unmeasured is not None
                    or ignored_before is None
                    or earlier_edits(root, baseline, ctx, run_clearings, ignored_before=ignored_before)
                ):
                    try:
                        if ignored_before is None:
                            raise OSError("ignored-file baseline is unavailable")
                        current_ignored = ignored_snapshot(root)
                        changed_ignored = (
                            path for path, state in current_ignored.items() if ignored_before.get(path) != state
                        )
                        saved = save_attempt(
                            root,
                            baseline,
                            ctx.change,
                            f"{verb}-attempt-{attempt}",
                            stray=(path.as_posix() for path in changed_ignored),
                        )
                    except OSError as save_error:
                        saved = f"saving the attempt failed ({save_error})"
                    found_ref = re.match(r"the attempt is saved at (\S+) \(", saved)
                    if found_ref is None:
                        raise CallFailed(
                            f"the attempt reported a stop, but {saved}; the worktree was not restored and stands "
                            f"as the attempt left it; the attempt's protected answer is saved at {where}"
                        )
                    stop_ref = found_ref.group(1)
                    stop_recovery = (
                        f"the edits are saved at {stop_ref}; restore selected files with "
                        f"`git restore --source={stop_ref} --worktree -- <paths>`"
                    )
                parts = [
                    f"- the attempt stopped and reported why; the first {STOP_QUOTE_LINES} lines of its report:",
                    *stop_lines,
                    f"- the attempt's protected answer is saved at {where}",
                ]
                if work_unmeasured is not None:
                    parts.append(
                        f"- {NO_WORK}: the runner could not measure whether the attempt produced work "
                        f"({work_unmeasured})"
                    )
                parts.extend(
                    f"- {line}"
                    for line in [
                        *([FINDINGS_RESTORED] if findings_restored else []),
                        *(f"{LIFECYCLE_LABEL}: {line}" for line in lifecycle_report),
                        *(f"{FORMAT_LABEL}: {line}" for line in formatted),
                        *(f"{SCOPE_LABEL}: {line}" for line in scope_lines),
                        *(p for p in problems if p not in work_problems),
                    ]
                )
                if stop_recovery:
                    parts.append(f"- {stop_recovery}")
                stop_listing = protect_diagnostics("\n".join(parts), key)
                # No retry and no checkpoint: the baseline comes back through the existing safe
                # recovery, the runner's findings and the saved evidence stay.
                try:
                    restored = restore_baseline(root, baseline, allowed, ignored_before, verb=verb)
                except RestorationRefused as error:
                    if stop_recovery:
                        error.args = (f"{error}; {stop_recovery}",)
                        write_runner_record(quote_block(protect_diagnostics(f"- {error}", key), key, root=root))
                    raise
                restore_failed = restored.startswith("restoring the worktree to ") and " failed (" in restored
                if restore_failed:
                    failure = f"{restored}; {stop_recovery}" if stop_recovery else restored
                    failure_listing = protect_diagnostics(f"- {failure}", key)
                    write_runner_record(
                        quote_block(
                            attempt_block(
                                attempt, route, failure_listing, protect_files(files, key), restore_failed=True
                            ),
                            key,
                            root=root,
                        )
                    )
                    raise CallFailed(failure)
                write_runner_record(
                    quote_block(
                        attempt_block(attempt, route, stop_listing, protect_files(files, key), stopped=True),
                        key,
                        whole=[
                            line
                            for line in stop_listing.splitlines()
                            if (where and where in line) or (stop_ref and stop_ref in line)
                        ],
                        root=root,
                    )
                )
                ended_lines = [
                    f"attempt {attempt} ({route}) reported a stop; "
                    + (
                        f"work was not measured ({work_unmeasured}); "
                        if work_unmeasured is not None
                        else "left no work; "
                    )
                    + "no further attempt started "
                    "and no checkpoint was made.",
                    *stop_lines,
                    f"the attempt's protected answer is saved at {evidence}",
                    *([stop_recovery] if stop_recovery else []),
                    restored,
                ]
                raise StopReported("\n".join(ended_lines))
            if not problems:
                if findings_restored:
                    # The restore is part of this attempt's record: the quoted notice lands under its
                    # audit line and is committed with the checkpoint - never a failed label, never a
                    # fabricated review row (spec, criterion 9). Through the one writer, so a
                    # rollback's findings restore keeps it (criterion 1).
                    write_runner_record(quote_block(FINDINGS_RESTORED_NOTICE, key))
                if protect_lifecycle:
                    # The attempt's own record line, committed with the checkpoint: what moved, or
                    # that the fields stayed unchanged (status-fields-restore).
                    persist_lifecycle_report(lifecycle_report)
                if before_commit is not None:
                    before_commit()
                message = commit_message
                if record:
                    # The subject stays the subject; the format line of every attempt that ran the step
                    # stands below the heading, in the commit that holds the formatted bytes.
                    message = commit_message + "\n\n" + FORMAT_COMMIT_HEADING + "\n" + "\n".join(record)
                if scope_record:
                    message += "\n\n" + SCOPE_COMMIT_HEADING + "\n" + "\n".join(scope_record)
                try:
                    checkpoint(
                        root,
                        ctx.change,
                        baseline,
                        key,
                        ignored_before,
                        message=message,
                        keep=allowed,
                        repair_scope=repair_scope,
                        scope_baseline=scope_before,
                        scope_new=scope_new,
                        scope_rules=scope_rules,
                        scope_ignored=scope_ignored,
                        attempt_label=f"{verb}-attempt-{attempt}",
                        scan_seen=scan_seen,
                        write_scan_record=write_scan_record,
                        verb=verb,
                        assistant=checkpoint_contributors(root, baseline, contributions, endpoint[1]),
                    )
                except CheckpointRolledBack as error:
                    # `before_commit` may have written statuses (a repair's `fixed — <test>`) that the
                    # refused commit's restore just undid the work for; findings.md is kept by that
                    # restore, so it goes back here (bead coding-harness-rcyf). Only while no commit
                    # exists: after one, HEAD holds those statuses. A `Refused` stop (a credential, a
                    # recovery the maintainer decided writes nothing) is never followed by a write
                    # (runner review R-4). The explicit rollback signal excludes a failed `git commit`
                    # that left the fix in place (P240-1). Unrelated leftovers, such as nested Git
                    # repositories skipped by git clean, do not preserve statuses for removed fixes.
                    try:
                        moved = _git_output(root, "rev-parse", "HEAD").strip() != baseline
                    except Refused:
                        moved = True
                    if protect_lifecycle:
                        # The rollback's own restore already put the tree back; when it failed, the
                        # protected fields still go back before the run stops. A refusal propagates
                        # before the findings write below (status-fields-restore).
                        rollback_report, broken = restore_attempt_lifecycle()
                        # Keep both the pre-check restoration and the rollback outcome in the
                        # terminal diagnostic; the pre-check line now survives the findings
                        # restore below, so the diagnostic is the only place both stand together.
                        for line in [*lifecycle_report, *rollback_report, *broken]:
                            error.args = (f"{error}; {LIFECYCLE_LABEL}: {line}",)
                    if kept is not None and not moved:
                        # The accepted path's records - the restoration line written before the
                        # checkpoint, the restore notice, the scan records - go back on top of the
                        # snapshot. The `fixed —` status cells `before_commit` wrote are not among
                        # them: a rolled-back commit's statuses go (criterion 1's exceptions).
                        restore_attempt_input(ctx.findings)
                    if protect_lifecycle:
                        # The pre-check line survived the restore above and names the fields the
                        # model changed. A second line is written only for what the rollback itself
                        # moved or found broken: its "unchanged" entries would contradict the first
                        # line (criterion 6, decisions.md Q-4).
                        own = [line for line in rollback_report if not line.endswith(f" — {LIFECYCLE_UNCHANGED}")]
                        if own or broken:
                            persist_lifecycle_report([*own, *broken])
                    if isinstance(error, CheckpointStampRefused):
                        # Criterion 9 (stamp-day-source): the refused attempt's time line says
                        # rejected - rewritten where the restore kept the plan, persisted fresh
                        # where it put the plan back at the baseline.
                        reject_checkpoint_attempt(
                            root,
                            ctx.plan,
                            verb,
                            attempt,
                            route,
                            endpoint[1],
                            started_wall,
                            ended_wall,
                            max(0, round(ended_mono - started_mono)),
                            baseline_time,
                            inputs_before,
                            error,
                        )
                    raise
                if after_commit is not None:
                    after_commit()
                if retain_answer and evidence is not None:
                    print(f"{verb}: the attempt's protected answer is saved at {evidence}")
                print(f"{verb}: verified and committed · route {route} · attempt {attempt}")
                return
            if attempt < len(routes):
                # Failed edits stay in the attempt's evidence. Restore every differing snapshotted input
                # before the next attempt, comparing bytes so undecodable files are restored too.
                # The plan comes back at its pre-call bytes plus this attempt's runner entry.
                # Restoration never writes through a worktree path: whatever stands there (a symlink, a
                # directory or a file) is removed without being followed, then the bytes are written anew.
                # The batch stands rechecked at this recovery boundary; a refusal leaves it unwritten.
                preflight_recovery(root, inputs_before, aliases=aliases)
                for path, content in inputs_before.items():
                    restore_attempt_input(path, content)
                stamp_updated(ctx.plan)
                run_clearings.clear()
        except BaseException as error:
            # Include interrupts: an exceptional departure of a completed attempt logs first,
            # rejected, unless the verdict's own write already ran - and the original refusal
            # or failure then stands as it was. Logging itself failing fails closed, with the
            # attempt's own failure as the cause. A restoration safety refusal is the explicit
            # exception: persisting time or findings after it would write against the no-write
            # stop, so it propagates without an entry (spec, criterion 5).
            if isinstance(error, RestorationRefused) and call_error is not None:
                preserve_attempt_failure(error, call_error)
            if protect_lifecycle and not isinstance(error, RestorationRefused):
                # A terminal failure can precede restoration or follow it (for example a
                # verifier refusal). Keep the original report: restoring twice would replace
                # actual changes with an inaccurate "unchanged" result.
                try:
                    if not lifecycle_report:
                        lifecycle_report, broken = restore_attempt_lifecycle()
                        put_findings_back(original=error)
                    if not lifecycle_report_persisted:
                        persist_lifecycle_report([*lifecycle_report, *broken])
                except RestorationRefused as safety_error:
                    preserve_attempt_failure(safety_error, error)
                    raise
            if completed and not logged and not isinstance(error, RestorationRefused):
                try:
                    preflight_recovery(root, {**inputs_before, ctx.findings: findings_before}, aliases=aliases)
                except RestorationRefused as safety_error:
                    preserve_attempt_failure(safety_error, error)
                    raise
                ended_wall, ended_mono = utc_now(), monotonic_now()
                persist_time_entry(
                    root,
                    ctx.plan,
                    time_entry(
                        verb,
                        attempt,
                        route,
                        endpoint[1],
                        False,
                        started_wall,
                        ended_wall,
                        max(0, round(ended_mono - started_mono)),
                    ),
                    baseline_time,
                    inputs_before,
                    accepted=False,
                    retry=False,
                    original=error,
                )
            raise
    raise CallFailed(closing)


RESTART_IMPLEMENT_ADVICE = (
    "the model call failed; start the implement run again - the next run begins at its first route"
)


def implement(root: Path, change: str, stage2_off: str | None = None) -> None:
    """Phase 4: Sonnet, then a fresh writable Codex session after a failed post-run check, checked and committed by the runner.

    No route needs the Z.ai credential (bead coding-harness-364q); a stored one is still
    scanned for and kept out of files and records:
    the endpoints are the Claude plan and Codex, admitted by their own
    declarations, so an expired subscription or a missing key cannot stop the
    run. A failed model call stops; only a failed post-run check advances, and an attempt that left no work and
    answers with a complete stop report ends the run as stopped (exit 4) with no later route.
    """
    ctx = preflight(root, change, SONNET, required=("plan.md",))
    allowed = {ctx.findings.relative_to(root)}
    refuse_preexisting(root, allowed)
    baseline = _git_output(root, "rev-parse", "HEAD").strip()
    time_log(ctx.plan)  # Require the initial time heading before a model call starts.
    ignored_before = ignored_snapshot(root)
    # The class statement and the current spec review (bead coding-harness-ttic): one admission
    # for every route, checked before a model starts; a spike reaches the existing checks.
    admission = review_admission(root, change)
    if admission.class_problem is not None:
        raise Refused(admission.class_problem)
    if admission.review_problem is not None:
        raise Refused(admission.review_problem)
    # Read only to scan for it: no route needs the Z.ai credential, and its absence blocks nothing.
    key = read_secret("GLM_KEY") if stage2_off is None else None
    if stage2_off is None:
        routes = [
            (SONNET, key, "sonnet", None),
            (CODEX, None, "codex", "first implement post-run check failed"),
        ]
    else:
        routes = [(SONNET, None, "stage-1", stage2_off)]
    # The starting-tree check (bead coding-harness-yv9i.3): once per invocation, after the cheaper
    # refusals and before any runner write or model call. A missing ADR answer is outside this
    # verb's scope; only the maintainer supplies one.
    refuse_unclean_tree(ctx)
    entry_reports = entry_preflight(
        root, change, "implement", implement_entry_scope(root, change), tolerate_missing_answer=False
    )
    standing: dict[str, str] = {}

    def snapshot() -> str:
        text = ctx.findings.read_text(encoding="utf-8") if ctx.findings.exists() else ""
        standing["text"] = text
        return text

    def check(_answer: str) -> list[str]:
        # The implementing model writes code, never loop state. The runner puts findings.md back
        # before this check (spec, criterion 8), so a model edit alone never fails here; the
        # comparison stays as the guard that the restore held (review row L3-2).
        now = ctx.findings.read_text(encoding="utf-8") if ctx.findings.exists() else ""
        problem = findings_body_problem(standing.get("text", ""), now)
        return [problem] if problem else []

    run_attempts(
        ctx,
        "implement",
        routes,
        lambda diagnostics, endpoint, inputs: implementation_prompt(ctx, baseline, diagnostics, inputs, endpoint),
        baseline,
        key,
        ignored_before,
        commit_message=f"feat({change}): implement accepted plan",
        closing=(
            "implementation post-run checks failed after the allowed attempts; why each attempt failed and "
            f"the files it changed: {ctx.findings.relative_to(root)}"
        ),
        answer_check=check,
        snapshot_findings=snapshot,
        restore_findings=lambda text: restore_work_input(root, ctx.findings, text.encode("utf-8")),
        # Every model route's post-run check is targeted when the coverage is safe (bead
        # coding-harness-0swp): the covered initial, retry and stage-1 routes alike. New production
        # code without a reachable test refuses before any test runs or a fallback is admitted.
        verify_mode="targeted",
        new_file_guard=True,
        # A normal route's model call failed: the run stops, and the caller starts implement again
        # (spec, criterion 13). The explicit Stage-1 override keeps its bare failure message.
        call_failure_advice=RESTART_IMPLEMENT_ADVICE if stage2_off is None else None,
        # Every answer is saved, and a complete stop report without work ends the run as stopped
        # (bead coding-harness-b46l).
        stop_report=True,
        entry_reports=entry_reports,
    )
    publish_next_step(root, change, "prepare-loop", "implement")
    print(f"next: prepare-loop {change}")


# ---------------------------------------------------------------------------
# The draft - Codex writes phases 2, 2b and 3
# ---------------------------------------------------------------------------


def draft_prompt(ctx: Context, diagnostics: list[str], entry_reports: Sequence[str] = ()) -> str:
    """The spec prompt with the design and plan prompts, the drafting rules and earlier diagnostics."""
    extra = []
    for heading, name in (("## Phase 2b prompt", "02b-design.md"), ("## Phase 3 prompt", "03-plan.md")):
        body = (ctx.root / "prompts" / name).read_text(encoding="utf-8")
        extra.append(f"{heading}\n\n{body.rstrip()}")
    extra.append(DRAFT_RULES.replace("<change>", ctx.change))
    if entry_reports:
        extra.append(f"{ENTRY_HEADING}\n\n" + "\n\n".join(entry_reports))
    if diagnostics:
        extra.append("## Earlier attempts' diagnostics\n\n" + "\n\n".join(diagnostics))
    return work_prompt(ctx.root, "02-spec.md", ctx.change, "\n\n".join(extra))


def put_back(root: Path, baseline: str, keep: set[Path]) -> list[str]:
    """Put every changed path but `keep` back at the baseline; name what was put back, sorted.

    The same restore and clean as `restore_baseline`, without its ignored-file bookkeeping: a draft's
    leftover is what git sees. A git that refuses is a failed call, not a refusal of this run.
    """
    # Draft rollback is outside restore-symlink-parent's scope (spec non-goal); unlike the
    # implementation/repair restore_baseline, it has no restoration-parent preflight.
    changed = sorted(changed_paths(root) - keep, key=lambda path: path.as_posix())
    if not changed:
        return []
    spec = [f":(exclude){path.as_posix()}" for path in sorted(keep, key=lambda path: path.as_posix())]
    try:
        _git_output(root, "restore", f"--source={baseline}", "--staged", "--worktree", "--", ".", *spec)
        _git_output(root, "clean", "-fdq", "--", ".", *spec)
    except Refused as error:
        raise CallFailed(f"putting the paths back at {baseline[:12]} failed ({error})") from error
    return changed


def draft_keep(root: Path, ctx: Context, baseline: str) -> tuple[set[Path], list[str]]:
    """What a draft attempt may keep changed, and the new ADR files among what it may not.

    A keep is every changed path under the change folder except its `decisions.md` - the
    maintainer's answers stand there (spec, criterion 9) - plus every changed path that a new ADR
    file is and the merge base of the baseline and `origin/main` does not hold, so the ADR an
    earlier draft of the same change committed stays the one new ADR file a later draft may edit
    (spec, criterion 8, and 2a's F-3). The new ADR files are counted across the whole change -
    against that merge base, what an earlier draft committed included - not only among this
    attempt's changes against HEAD: a second draft that keeps the first ADR and adds another still
    leaves two (2a's F-5).
    """
    prefix = Path("plans") / "changes" / ctx.change
    changed = changed_paths(root)
    keep = {path for path in changed if path.is_relative_to(prefix) and path != prefix / "decisions.md"}
    base = _git_output(root, "merge-base", baseline, "origin/main").strip()
    whole = changed_paths(root, against=base) | changed
    new_adrs: list[str] = []
    for path in sorted(whole - keep, key=lambda path: path.as_posix()):
        posix = path.as_posix()
        if not NEW_ADR.fullmatch(posix):
            continue
        try:
            held = _adr_held_in_base(root, base, posix)
        except subprocess.TimeoutExpired:
            held = True  # unmeasured: not a keep, so the file goes back to the baseline
        if not held:
            # Deleting the draft's own unmerged ADR is allowed, so the path stays a keep; only a
            # file that exists now counts, or a rename would read as two new ADRs (F-11).
            keep.add(path)
            if (root / path).exists():
                new_adrs.append(posix)
    return keep, new_adrs


def answer_is_owed(root: Path, change: str) -> bool:
    """Whether `change` is a feature whose ADR answer file does not exist in `root` now."""
    try:
        return any(feature.change == change for feature in check_adr_answers.examine(root).missing)
    except (OSError, ValueError):
        return False


def refuse_unreadable_statements(root: Path, change: str) -> None:
    """The draft's early statement check (bead coding-harness-nr6h): no model call starts on an
    interview whose answered records the question-context gate cannot read.

    The document job finds a missing statement only after a model call, and a retry cannot repair
    the answers — the drafter may not edit `decisions.md`. This reads this change's own file
    through the gate's statement reader; other changes' records stay the repository-wide gate's
    business, which still runs later. A read failure refuses too: the interview owns its records,
    and the runner neither repairs nor replaces them.
    """
    path = folder_of(root, change) / "decisions.md"
    rel = path.relative_to(root).as_posix()
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(
            f"{rel} cannot be read ({getattr(error, 'strerror', None) or error}); complete the interview first — "
            "the runner neither repairs nor replaces decisions.md."
        ) from error
    problems = check_question_context.statement_problems(text, rel)
    if problems:
        raise Refused(
            f"{rel} holds answered records whose decision statement cannot be read; complete the "
            "interview first — the runner does not edit decisions.md:\n"
            + "\n".join(f"- {problem}" for problem in problems)
        )


CARD_PROBLEM = "`plan.md` does not open with the plan card (For you:, Done when:, Appetite:, Not now:, Pre-mortem:)"


def card_problem(text: str) -> str | None:
    """Why a plan.md does not open with its card, or None (spec, criterion 15).

    Below the frontmatter, before the first level-two heading, the first fenced block must hold
    lines beginning with the five `CARD_LABELS` in that order.
    """
    body = re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S)
    head = re.split(r"^## ", body, maxsplit=1, flags=re.M)[0]
    lines = head.splitlines()
    opening = next((i for i, line in enumerate(lines) if re.match(r"^(```|~~~)", line)), None)
    if opening is None:
        return CARD_PROBLEM
    block = []
    for line in lines[opening + 1 :]:
        if re.match(r"^(```|~~~)", line):
            break
        block.append(line)
    walk = 0
    for label in CARD_LABELS:
        found = next((i for i in range(walk, len(block)) if block[i].startswith(label)), None)
        if found is None:
            return CARD_PROBLEM
        walk = found + 1
    return None


# The draft's post-run check is the verify job's locally runnable document subset, selected through
# the one gate list CI uses - never a gate list of this caller's own (decisions/gates.yaml, bead
# coding-harness-77qj), and since coding-harness-0swp run through the shared gate executor without
# the machine-wide verify admission: a draft rewrites documents, so it starts no pytest, no admitted
# shell runner and no kit probe. Implement and repair take the targeted check
# (`verify_attempt`, mode "targeted"), with the admitted full `make verify` as the fallback and the
# fresh full check before phase 6.
def document_gates() -> list[dict]:
    """The locally runnable document subset of the one gate list, in registry order.

    Selected through `ci_gates`, never a list of this caller's own: the verify job's local gates
    whose subsets name the documents. A draft rewrites plan, findings and index text, so it runs
    these and nothing else - no pytest, no code or kit gate (bead coding-harness-0swp).
    """
    return [
        gate
        for gate in ci_gates.gates()
        if gate["job"] == "verify"
        and gate["local_runnable"]
        and ci_gates.misst_in(gate, "lokal")
        and "docs" in gate["subsets"]
    ]


def document_gate_env(root: Path, change: str, *, tolerate_missing_answer: bool = True) -> dict[str, str]:
    """The environment of a document check: the runner's, without any verify-admission marker.

    Shared by the draft's check, the repair hand-off's check and the starting-tree check. The one
    tolerance of a draft is the gate's own, set by this runner alone: with `TOLERATE_ENV`
    `adr-answers` reports this change's missing answer and passes, so the exit code decides and no
    output is read (spec, criterion 13; F-9, F-10). The starting-tree check of implement and
    model-backed repair passes `tolerate_missing_answer=False` (bead coding-harness-yv9i.3): a
    named missing ADR answer is a fault outside those verbs' scope, and only the maintainer
    supplies one. Nothing a document check starts carries or claims the verify admission: its
    ownership, token and context variables are stripped, and `run_gates` enters no admission.
    """
    own = {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "commit.gpgsign", "GIT_CONFIG_VALUE_0": "false"}
    if tolerate_missing_answer:
        own[check_adr_answers.TOLERATE_ENV] = change
    env = runner_env(foreign_env(own), root)
    return {
        name: value
        for name, value in env.items()
        if name
        not in (
            verify_lock.LOCK_ENV,
            verify_lock.TOKEN_ENV,
            verify_lock.ADMISSION_ID_ENV,
            verify_lock.ADMISSION_WAIT_ENV,
        )
    }


# The starting-tree check of draft, implement and model-backed repair (bead coding-harness-yv9i.3):
# before any runner write or model call, the locally runnable cheap document gates run to completion
# once on the entry tree, so a fault the attempt cannot fix refuses the invocation instead of
# spending model calls on it. `STAGE2_ENTRY_PREFLIGHT` marks the check's gate children, so the
# runner's own records and the test doubles can tell the check's launches apart from a post-run
# check's; no gate reads it.
STAGE2_ENTRY_PREFLIGHT = "STAGE2_ENTRY_PREFLIGHT"
PREFLIGHT_LABEL = "preflight:"
PREFLIGHT_TAG = "Runner starting-tree check"
# The one heading under which every verb's prompt carries the check's findings.
ENTRY_HEADING = "## Starting-tree check findings (the runner reported them before the first call)"
# The one deadline of all selected gates together. It stands above `TOOL_SECONDS`, so a single hung
# gate still meets its own limit and refuses the run.
ENTRY_SECONDS = TOOL_SECONDS + 60


def entry_gate_selection() -> list[dict]:
    """The entry check's gates: the document subset whose declared cost is cheap.

    The established selection: `document_gates()` intersected with `ci_gates.declared_cheap`,
    report-only gates included - the list the registry declares, never one of this caller's own.
    An empty selection refuses (`entry_preflight`).
    """
    return [gate for gate in document_gates() if ci_gates.declared_cheap(gate)]


_FIX_COMMAND = re.compile(r"(?:^|; |\s)fix: ([^\n;]+)", re.IGNORECASE)

# One reader per blocking gate, each for that gate's own output format. A reader returns the file
# each finding is about; a path a finding merely cites (an anchor, a neighbour, a remedy) and any
# prose token is never returned.
_FRONTMATTER_KINDS = (
    check_frontmatter_current.NO_FRONTMATTER,
    check_frontmatter_current.MISSING,
    check_frontmatter_current.DUPLICATE,
    check_frontmatter_current.UNREADABLE,
    check_frontmatter_current.STALE,
    check_frontmatter_current.FUTURE,
)
_FRONTMATTER_FINDING = re.compile(r"^([^(\s][^:]*): (?:" + "|".join(_FRONTMATTER_KINDS) + r")(?: |$)")
# The path that opens a finding below `plans/`, its optional line number left out.
_PLANS_FINDING = re.compile(r"^(plans/\S+?)(?::\d+)?: ")
_REGISTRY_FINDING = re.compile(r"^  - (plans/[^\s:]+)")
_DANGLING_FINDING = re.compile(r"^  - (\S+?): haengende ID ")
_CONTINUITY_MISSING_ADR = re.compile(r"^ADR missing: (docs/adr/\S+)")
_CONTINUITY_ADR = re.compile(r"^(docs/adr/\S+?): ")
_CONTINUITY_TARGET = re.compile(
    r"^(?:Target file missing: (?:\S*/)?|decision-continuity NICHT GEMESSEN \(not measured\): )?"
    r"([^\s/:]+\.md)(?:: | is missing|$)"
)
_ADR_ANCHOR = re.compile(r"^(plans/changes/\S+?): ")
_ADR_CHANGE = re.compile(r"^([^\s/:]+): (?:no answer |decisions/answers/)")
_MINIMUM_CLASSES = "|".join(("ADR change", *check_interview_minimums.CLASSES))
_MINIMUM_FINDING = re.compile(r"^([^\s/:]+) \((?:" + _MINIMUM_CLASSES + r")\): ")
_CLAIM_ANSWER_FINDING = re.compile(r"^([^\s/:]+): answers (?:yes|no) to the ADR question")
_CLAIM_PATH_FINDING = re.compile(r"^((?:plans|docs)/\S+?)(?:: adr_files cannot be read| changed, but | is claimed by )")
_HANDOFF_FINDING = re.compile(r"^research-handoff: (?:not measured - )?((?:archive/)?[^\s/:]+)(?=:| Q-| run )(.*)$")
_HANDOFF_RECORD = re.compile(r"^(?: Q-|: Q-\S+ and Q-\S+ give |: open research item |: decisions\.md )")
_HANDOFF_SPEC = (": spec.md ", ": the neighbours header", ": criterion ")


def _repo_rel(token: str) -> str | None:
    """The token as a relative repository path, or None: empty, absolute or holding `..`."""
    if not token or token.startswith(("/", "\\")):
        return None
    if any(part in ("", ".", "..") for part in token.split("/")):
        return None
    return token


def _line_matches(output: str, pattern: re.Pattern) -> list[str]:
    """The first group of every output line the pattern matches."""
    return [match.group(1) for line in output.splitlines() if (match := pattern.match(line))]


def _bullets(output: str) -> list[str]:
    """The text of every `  - ` finding bullet."""
    return [line.strip()[2:] for line in output.splitlines() if line.strip().startswith("- ")]


def _registry_paths(_root: Path, output: str) -> list[str]:
    """`plans-registry`: only the bullets below a BLOCK heading make the gate red."""
    blocking = False
    paths: list[str] = []
    for line in output.splitlines():
        if re.match(r"^(?:BLOCK|DRIFT|INFO)\s*\(", line):
            blocking = line.startswith("BLOCK")
        elif blocking and (match := _REGISTRY_FINDING.match(line)):
            paths.append(match.group(1))
    return paths


def _frontmatter_paths(_root: Path, output: str) -> list[str]:
    return _line_matches(output, _FRONTMATTER_FINDING)


def _dangling_beads_paths(_root: Path, output: str) -> list[str]:
    """`dangling-beads` names its files relative to `docs/`, its scan basis."""
    return [f"docs/{path}" for path in _line_matches(output, _DANGLING_FINDING)]


def _continuity_paths(_root: Path, output: str) -> list[str]:
    """`decision-continuity` names an ADR by its path and its target document by name alone."""
    paths: list[str] = []
    for line in output.splitlines():
        text = line.strip().removeprefix("- ")
        if match := _CONTINUITY_MISSING_ADR.match(text) or _CONTINUITY_ADR.match(text):
            paths.append(match.group(1))
        elif match := _CONTINUITY_TARGET.match(text):
            paths.append(f"docs/architecture/{match.group(1)}")
    return paths


def _adr_answers_paths(_root: Path, output: str) -> list[str]:
    """`adr-answers`: a missing or refused answer is about the answer file, an anchor fault about the anchor."""
    paths: list[str] = []
    for line in output.splitlines():
        if not line.startswith("adr-answers: "):
            continue
        text = line.removeprefix("adr-answers: ")
        if match := _ADR_ANCHOR.match(text):
            paths.append(match.group(1))
        elif match := _ADR_CHANGE.match(text):
            paths.append(check_adr_answers.answer_rel(match.group(1)))
    return paths


def _change_folders(root: Path, name: str) -> list[str]:
    """The folder a change's bare name stands for: the active one, else its dated archive folders."""
    active = f"plans/changes/{name}"
    if (root / active).is_dir():
        return [active]
    dated = re.compile(rf"\d{{4}}-\d{{2}}-\d{{2}}-{re.escape(name)}")
    archive = root / "plans" / "changes" / "archive"
    found = [path.name for path in sorted(archive.glob("*")) if dated.fullmatch(path.name)]
    return [f"plans/changes/archive/{folder}" for folder in found] or [active]


def _interview_paths(root: Path, output: str) -> list[str]:
    """`interview-minimums`: owed records stand in `decisions.md`, a claim in the spec header."""
    paths: list[str] = []
    for text in _bullets(output):
        if match := _CLAIM_PATH_FINDING.match(text):
            paths.append(match.group(1))
        elif match := _MINIMUM_FINDING.match(text):
            paths.extend(f"{folder}/decisions.md" for folder in _change_folders(root, match.group(1)))
        elif match := _CLAIM_ANSWER_FINDING.match(text):
            paths.extend(f"{folder}/spec.md" for folder in _change_folders(root, match.group(1)))
    return paths


def _question_context_paths(_root: Path, output: str) -> list[str]:
    return [match.group(1) for text in _bullets(output) if (match := _PLANS_FINDING.match(text))]


def _ledger_paths(_root: Path, output: str) -> list[str]:
    return _line_matches(output, _PLANS_FINDING)


def _research_handoff_paths(_root: Path, output: str) -> list[str]:
    """`research-handoff` names the change, not a file: the finding's kind decides which of its files."""
    paths: list[str] = []
    for line in output.splitlines():
        match = _HANDOFF_FINDING.match(line)
        if not match or match.group(1).endswith(".md"):
            continue
        label, rest = match.groups()
        if _HANDOFF_RECORD.match(rest):
            name = "decisions.md"
        elif rest.startswith(_HANDOFF_SPEC):
            name = "spec.md"
        else:
            name = "research.md"
        paths.append(f"plans/changes/{label}/{name}")
    return paths


_GATE_PATH_READERS = {
    "plans-registry": _registry_paths,
    "frontmatter-current": _frontmatter_paths,
    "dangling-beads": _dangling_beads_paths,
    "decision-continuity": _continuity_paths,
    "adr-answers": _adr_answers_paths,
    "interview-minimums": _interview_paths,
    "question-context": _question_context_paths,
    "criterion-ledger": _ledger_paths,
    "research-handoff": _research_handoff_paths,
}


def _gate_failure_paths(root: Path, gate_id: str, output: str) -> list[str]:
    """The failing files a red gate's own output names, in that gate's format; nothing is guessed.

    A gate without a reader, and an output its reader finds no file in, name none.
    """
    reader = _GATE_PATH_READERS.get(gate_id)
    if reader is None:
        return []
    try:
        found = reader(root, output)
    except OSError:
        return []
    return list(dict.fromkeys(path for path in found if _repo_rel(path)))


# The gates' own words for "I could not measure". Every gate exits 3 for it; these two say it with
# an ordinary red exit instead.
_UNMEASURED_LINES = {
    "plans-registry": re.compile(
        r"^  - (?:Tracker state not measurable|Tracker render .+ missing or empty)$", re.MULTILINE
    ),
    "dangling-beads": re.compile(r"^  - der Export .+ die Pruefung misst nichts$", re.MULTILINE),
}


def _gate_unmeasured(gate_id: str, returncode: int, output: str) -> bool:
    """Whether a red gate reports that it could not measure, rather than a fault it found."""
    pattern = _UNMEASURED_LINES.get(gate_id)
    return returncode == 3 or bool(pattern and pattern.search(output))


def _gate_fix_commands(output: str) -> list[str]:
    """The fix commands a gate's output names, deduplicated in order, as the gate states them.

    A command the gate quotes in backticks is taken from the quotes, without the prose after it.
    """
    found: list[str] = []
    for match in _FIX_COMMAND.finditer(output):
        command = match.group(1).strip()
        if command.startswith("`") and "`" in command[1:]:
            command = command[1:].split("`", 1)[0]
        if command and command not in found:
            found.append(command)
    return found


def _adr_held_in_base(root: Path, base: str, posix: str) -> bool:
    """Whether the merge-base commit already holds the file: the one measurement of `draft_keep` and the entry scope.

    Exit 128 also means an unreadable tree. Only the exact missing-path diagnostic establishes
    absence; added warnings or fatal lines must refuse (`run_git`'s `allow`). A read that timed
    out measured nothing: `subprocess.TimeoutExpired` reaches the caller, which decides what an
    unmeasured file means for it.
    """
    missing = (
        rf"fatal: path '{re.escape(posix)}' "
        rf"(?:does not exist in|exists on disk, but not in) '{re.escape(base)}'"
    )
    held = run_git(root, "cat-file", "-e", f"{base}:{posix}", allow={128: missing})
    return held.returncode == 0


def draft_entry_scope(root: Path, change: str, baseline: str) -> Callable[[str], bool]:
    """The paths a draft may fix: its change folder except `decisions.md`, plus its permitted new ADR.

    The rule is `draft_keep`'s: a new ADR file is one the merge base of the baseline and
    `origin/main` does not hold, so the ADR an earlier draft of the same change committed stays
    writable. A merge base that cannot be read refuses the run: the route could not keep its own
    files either.
    """
    prefix = f"plans/changes/{change}/"
    try:
        base = _git_output(root, "merge-base", baseline, "origin/main").strip()
    except (Refused, OSError, subprocess.TimeoutExpired) as error:
        raise Refused(f"draft entry scope: cannot read merge base ({error})") from error

    def writable(posix: str) -> bool:
        if posix == prefix + "decisions.md":
            return False
        if posix.startswith(prefix):
            return True
        if not NEW_ADR.fullmatch(posix):
            return False
        try:
            return not _adr_held_in_base(root, base, posix)
        except (Refused, OSError, subprocess.TimeoutExpired) as error:
            raise Refused(f"draft entry scope: cannot read the merge base's tree ({error})") from error

    return writable


def implement_entry_scope(root: Path, change: str) -> Callable[[str], bool]:
    """The paths implement may fix: every path except change statements and held documents.

    Each change's `decisions.md` and `research.md` stay out, and so do the ADR
    answers without reading the provenance map: only the maintainer supplies an answer (Q-2), so
    the exclusion holds in a tree whose committed map declares no `human-decided` prefix at all.
    Outside the change folder, a `human-decided` or runner-held prefix stays held, as the
    checkpoint holds it. The provenance map is read only when a red gate names such a path, so an
    unreadable map still fails a green start at the checkpoint, where it always did.
    """
    folder = f"plans/changes/{change}/"

    def writable(posix: str) -> bool:
        if re.fullmatch(r"plans/changes/(?:.+/)?(?:decisions|research)\.md", posix):
            return False
        if posix.startswith("decisions/answers/"):
            return False
        if posix.startswith(folder):
            return True
        try:
            return not posix.casefold().startswith(tuple(_held_prefixes(root)))
        except (Refused, OSError, ValueError, yaml.YAMLError) as error:
            raise Refused(f"implement entry scope: cannot read held paths ({error})") from error

    return writable


def repair_entry_scope(root: Path, change: str, cells: list[str]) -> Callable[[str], bool]:
    """The paths a model-backed repair may fix: its frozen eligible-row scope, minus the statements.

    The scope is `repair_scope`'s - the change folder, `tests/` and the taken rows' Where grants,
    frozen from the rows before any call; every change's `decisions.md`, `research.md` and the ADR
    answers stay outside it however wide the grants run.
    """
    scope = repair_scope(cells, change, root)

    def writable(posix: str) -> bool:
        if re.fullmatch(r"plans/changes/(?:.+/)?(?:decisions|research)\.md", posix):
            return False
        if posix.startswith("decisions/answers/"):
            return False
        return within_scope(Path(posix), scope)

    return writable


def refuse_unclean_tree(ctx: Context) -> None:
    """The leak check over the tree and history alone, ahead of the starting-tree check.

    A refusal that costs nothing comes before one that starts gates: a tree the leak check refuses
    runs none. Every call still gets its own check of its exact prompt (`checked_prompt`).
    """
    result = leakcheck.check(ctx.change, leakcheck.default_denylist(), ctx.root, [("prompt", "")])
    if result.verdict.exit_code() != 0:
        print(result.verdict.render())
        raise Refused("the leak check is not clean; the call does not start.")


def entry_preflight(
    root: Path, change: str, verb: str, writable: Callable[[str], bool], *, tolerate_missing_answer: bool
) -> list[str]:
    """The shared read-only starting-tree check before draft, implement and model-backed repair (bead coding-harness-yv9i.3).

    The cheap locally runnable document gates run to completion once on the entry tree, before
    any runner write or model call, and exactly one `preflight:` line identifies the check; a
    route's retries do not repeat it. A blocking gate's fault is fixable when every failing path
    its own output names stands inside `writable` or is a runner-derived file the runner refreshes
    itself; a red gate whose failing paths cannot be read from its output counts as fixable and is
    reported, never refused on a guess. A blocking gate that reports it could not measure is
    reported on standard error and is no fault for the attempt to fix; it refuses only where its
    output names a file outside `writable`. Faults in runner-derived files are reported on
    standard error alone. Report-only findings keep their report-only enforcement.
    An out-of-scope fault, an empty or invalid selection, and a blocking gate that cannot run to
    the end refuse the invocation before its admission, the refusal showing the fix commands of
    the gates that cause it; the other fixable faults are reported on standard error and returned
    for the attempt prompt. The gates share one deadline of `ENTRY_SECONDS`; a blocking gate it
    leaves unfinished refuses by name. Nothing is written, derived or stamped here.
    """
    try:
        gates = entry_gate_selection()
    except (Refused, OSError, ValueError, yaml.YAMLError) as error:
        raise Refused(f"{PREFLIGHT_LABEL} {verb} · the document gates cannot be selected ({error}).") from error
    if not gates:
        raise Refused(f"{PREFLIGHT_LABEL} {verb} · no cheap document gate is selected; refusing before any call.")
    env = document_gate_env(root, change, tolerate_missing_answer=tolerate_missing_answer)
    run = RunEveryGate(PREFLIGHT_TAG, STAGE2_ENTRY_PREFLIGHT, monotonic_now() + ENTRY_SECONDS)
    broken, notes = run_gates(root, env, None, gates, every=run)
    reports: list[str] = []
    derived_reports: list[str] = []
    unmeasured_reports: list[str] = []
    refusals: list[str] = []
    fix_commands: list[str] = []
    for gate, output, returncode in run.red:
        unmeasured = _gate_unmeasured(str(gate["id"]), returncode, output)
        if unmeasured:
            unmeasured_reports.append(
                f"gate `{gate['id']}` could not measure; this is no fault for the attempt to fix:\n"
                + output.strip()[:2000]
            )
            # One rule for the mechanism (L2-3, phase-6 F-1 of both re-checks): an unmeasured gate never
            # becomes work for the attempt, but a file it names outside the verb's writable scope still
            # refuses the start - no attempt could fix it.
            try:
                named_outside = sorted(
                    {path for path in _gate_failure_paths(root, str(gate["id"]), output) if not writable(path)}
                )
            except OSError as error:
                raise Refused(f"{PREFLIGHT_LABEL} {verb} · a failing path cannot be examined ({error}).") from error
            if named_outside:
                refusals.append(
                    f"gate `{gate['id']}` could not measure and names a file outside this verb's writable scope: "
                    + ", ".join(f"`{path}`" for path in named_outside)
                )
            continue
        commands = _gate_fix_commands(output)
        paths = _gate_failure_paths(root, str(gate["id"]), output)
        derived = [path for path in paths if derived_leftover(root, Path(path))]
        paths = [path for path in paths if path not in derived]
        if derived:
            derived_reports.append(
                f"gate `{gate['id']}` reports runner-derived paths: " + ", ".join(f"`{path}`" for path in derived)
            )
        try:
            outside = sorted({path for path in paths if not writable(path)})
        except OSError as error:
            raise Refused(f"{PREFLIGHT_LABEL} {verb} · a failing path cannot be examined ({error}).") from error
        if outside:
            fix_commands.extend(command for command in commands if command not in fix_commands)
            refusals.append(
                f"gate `{gate['id']}` names a fault outside this verb's writable scope: "
                + ", ".join(f"`{path}`" for path in outside)
            )
        elif paths:
            reports.append(
                f"gate `{gate['id']}` exited red on fixable paths: " + ", ".join(f"`{path}`" for path in paths)
            )
        elif not derived:
            reports.append(
                f"gate `{gate['id']}` exited red; its failing paths cannot be read from its output, "
                "so the fault counts as fixable"
            )
    if run.not_run:
        skipped = [gate for gate in run.not_run if gate["enforcement"] == "block"]
        if skipped:
            refusals.append(
                "the starting-tree deadline expired; blocking gates not run: "
                + ", ".join(f"`{gate['id']}`" for gate in skipped)
            )
        notes.extend(
            f"`{gate['id']}` did not run before the deadline" for gate in run.not_run if gate["enforcement"] != "block"
        )
    result = "green"
    if refusals or broken:
        result = "refused"
    elif reports or derived_reports:
        result = "fixable faults reported"
    elif unmeasured_reports:
        result = "unmeasured gates reported"
    line = (
        f"{PREFLIGHT_LABEL} {verb} · document gates over the starting tree, before any model call; "
        f"result: {result}; gates " + ", ".join(f"`{gate['id']}` ({gate['enforcement']})" for gate in gates)
    )
    if notes:
        line += "; reported without blocking: " + ", ".join(notes)
    if refusals or broken:
        message = line
        for report in derived_reports + unmeasured_reports:
            message += f"\n{report}"
        for refusal in refusals:
            message += f"\n{refusal}"
        if broken:
            message += "\na selected gate did not run to the end:\n" + "\n".join(broken)
        if fix_commands:
            message += "\na fix exists: " + "; ".join(f"`{command}`" for command in fix_commands)
        raise Refused(message)
    print(line, file=sys.stderr)
    for report in derived_reports + unmeasured_reports + reports:
        print(report, file=sys.stderr)
    return [protect_diagnostics(report, None) for report in reports]


def hand_step_gate_problems(root: Path, change: str, key: str | None = None) -> tuple[list[str], str]:
    """The document gates over a held-only hand-off before its commit: (blocking problems, scope line).

    The hand-off makes a repository commit but runs no model and no test, so the document subset
    of the one gate list is its only check; a red gate blocks the commit (L3-2). The scope line
    says plainly that nothing was repaired.
    """
    try:
        gates = document_gates()
    except (Refused, OSError, ValueError, yaml.YAMLError) as error:
        return [f"the document gates could not be selected ({error})"], ""
    gates = [gate for gate in gates if not gate["admission"]]
    if not gates:
        return ["no locally runnable document gates were selected; the hand-off check cannot run"], ""
    problems, notes = run_gates(root, document_gate_env(root, change), key, gates)
    scope = "hand-off only, no model call, nothing repaired; " + document_scope_text(
        gates, "red" if problems else "green", notes
    )
    return problems, scope


def document_scope_text(gates: Sequence[dict], result: str, notes: Sequence[str] = ()) -> str:
    """The runner-owned evidence line of a draft's document check: gates only, never tests, never full green."""
    named = ", ".join(f"`{gate['id']}` ({gate['enforcement']})" for gate in gates) or "none"
    line = (
        f"document checks only, no tests ran; result: {result}; gates {named}; not the full `make verify`; "
        "a fresh full `make verify` is still required before phase 6"
    )
    if notes:
        line += "; reported without blocking: " + ", ".join(notes)
    return line


def verify_draft(
    root: Path, ctx: Context, key: str | None, new_adrs: list[str], tools: dict[str, str] | None = None
) -> tuple[list[str], bool, str]:
    """A draft attempt's post-run checks: the problems, whether the answer is owed, and the scope evidence.

    The order is the spec's (criteria 10 to 16): the ADR count, the derived files, the document gates
    through `run_gates` - each gate's exit code decides, never its prose - the two artefacts, the plan
    card and the `## Time used` heading. The gates run outside the machine-wide verify admission: the
    child environment carries none of its ownership, token or context variables (bead
    coding-harness-0swp). The one missing answer a document gate tolerates is the gate's own, asked
    for through `check_adr_answers.TOLERATE_ENV`, never read from its output.
    """
    owed = False
    not_completed = document_scope_text([], "not completed")
    if len(new_adrs) > 1:
        problems = ["the attempt left more than one new ADR file: " + ", ".join(f"`{path}`" for path in new_adrs)]
        return problems, owed, not_completed
    tampered = tool_problem(root, tools)
    if tampered:
        return [tampered], owed, not_completed
    env = document_gate_env(root, ctx.change)
    preparation = prepare_derived(root, env, key)
    if preparation:
        return preparation, owed, not_completed
    try:
        gates = document_gates()
    except (Refused, OSError, ValueError, yaml.YAMLError) as error:
        return [f"the document gates could not be selected ({error})"], owed, not_completed
    if not gates:
        return ["no locally runnable document gates were selected; the draft check cannot run"], owed, not_completed
    deferred = [gate for gate in gates if gate["admission"]]
    gates = [gate for gate in gates if not gate["admission"]]
    problems, notes = run_gates(root, env, key, gates)
    if not problems:
        owed = answer_is_owed(root, ctx.change)
    plan_missing = not ctx.plan.is_file()
    for name in ("spec.md", "plan.md"):
        if not (ctx.folder / name).is_file():
            problems.append(f"plans/changes/{ctx.change}/{name} is missing after the draft.")
    if not plan_missing:
        # An absent plan.md is one problem of its own: the card and Time-used checks would read an
        # empty string and name two faults a missing file cannot have (repair L3-4).
        plan_text = _read_quietly(ctx.plan)
        if card_problem(plan_text) is not None:
            problems.append(CARD_PROBLEM)
        if not TIME_HEADING.search(plan_text):
            problems.append(f"plans/changes/{ctx.change}/plan.md has no `## Time used` heading.")
    # The scope line is the check's own record of its outcome, so it stands only once the
    # artefact guards have spoken: a draft they refuse is never reported as green (bead
    # coding-harness-0swp, criterion 8).
    scope = document_scope_text(gates, "red" if problems else "green", notes)
    if deferred:
        scope += "; deferred to full check: " + ", ".join(f"`{gate['id']}`" for gate in deferred)
    return problems, owed, scope


def draft(root: Path, change: str) -> None:
    """Phases 2, 2b and 3: Codex drafts the change; GLM 5.3 after two failed Codex attempts (ADR 0016).

    The guards are `implement`'s - the preflight, the pre-existing-change refusal, the early
    statement check on this change's `decisions.md`, the leak check before each call, the
    credential scans, the one commit - plus what a writing Codex call needs:
    each attempt puts back what a draft may not change, and the one red gate a draft tolerates is
    its own missing ADR answer, which only the maintainer can record.
    """
    # `decisions.md` is read by the early statement check below, which refuses an unreadable file
    # with the remedy; the preflight does not read it a second time with a bare message.
    ctx = preflight(root, change, CODEX, bead_file="research.md")
    allowed = {ctx.findings.relative_to(root)}
    refuse_preexisting(root, allowed)
    refuse_unreadable_statements(root, change)
    baseline = _git_output(root, "rev-parse", "HEAD").strip()
    # The starting-tree check (bead coding-harness-yv9i.3): once per invocation, before any
    # runner write or model call - the route loop's retries do not repeat it. The one tolerance
    # stays the draft's own: a missing ADR answer is the maintainer's to record.
    refuse_unclean_tree(ctx)
    entry_reports = entry_preflight(
        root, change, "draft", draft_entry_scope(root, change, baseline), tolerate_missing_answer=True
    )
    # The derived leftovers the run started with: put back with the rest, but never blamed on the model.
    started_with = {path for path in changed_paths(root) if derived_leftover(root, path)}
    ignored_before = ignored_snapshot(root)
    tools = tool_state(root)  # before any model runs (R-21)
    routes = [
        (CODEX, "codex", None),
        (CODEX, "codex-repair", "the first draft attempt failed"),
        (GLM, "glm", "two Codex draft attempts failed"),
    ]
    diagnostics: list[str] = []
    # Record every model called on this tree, including attempts later rewritten (Q-5).
    draft_contributions: list[Contribution] = []
    for attempt, (endpoint, route, reason) in enumerate(routes, 1):
        key = None
        if endpoint == GLM:
            # The key is read only when the GLM attempt is due (spec, criteria 23 and 24).
            key = read_secret("GLM_KEY")
            if key is None:
                raise Refused(f"GLM_KEY is not in the secrets file {secrets_path()}.")
        prior_plan = ctx.plan.read_text(encoding="utf-8") if ctx.plan.exists() else ""
        prior_time = prior_plan if TIME_HEADING.search(prior_plan) else "## Time used\n"
        started_wall, started_mono = utc_now(), monotonic_now()
        prompt = draft_prompt(ctx, diagnostics, entry_reports)
        minutes = call_limit(root, "draft")
        begin_work_call(ctx, "draft", endpoint, prompt, attempt, route, ctx.findings, reason)
        unmeasured: str | None = None
        try:
            before = worktree_tree(root)
        except (Refused, OSError) as error:
            before, unmeasured = "", str(error)
        call_error: CallFailed | None = None
        try:
            draft_contributions.append((endpoint[1], "", ""))
            # A timeout leaves its record directly after the call line, before any scan or stop below.
            with covered_call(ctx.root, ctx.findings, "draft", route, "draft", minutes):
                if endpoint == CODEX:
                    run_codex(ctx, prompt, writable=True, verb="draft")
                else:
                    run_work_model(ctx, prompt, endpoint, writable=True, verb="draft", key=key)
        except CallFailed as error:
            call_error = error
        if key is not None:
            # Before any stop, the moved-HEAD one below included: a call that wrote the key and moved
            # HEAD must not leave the key in the tree and in the model's commit - the runner removes
            # it and refuses (spec, criterion 25). This is also before the second snapshot below can
            # write the changed files into the object store, a dead call included. The comparison is
            # the baseline, not the model's new HEAD: a file the call committed reads as clean
            # against its own commit and must still be found (2a's F-4).
            exposed = remove_changed_credential(root, key, ignored_before, against=baseline, findings=ctx.findings)
            if exposed:
                raise Refused(credential_message(exposed))
        try:
            head_now = _git_output(root, "rev-parse", "HEAD").strip()
        except Refused as error:
            raise CallFailed(f"the draft call's HEAD could not be read ({error})") from error
        if head_now != baseline:
            # A moved HEAD stops the run without a rewrite: resetting a commit the model made would
            # rewrite history, and the decision is a person's (spec, criterion 11).
            raise CallFailed(
                f"the draft call moved HEAD from {baseline[:12]} to {head_now[:12]}; nothing was put back or committed"
            )
        if call_error is not None:
            saved = save_attempt(root, baseline, ctx.change, f"draft-attempt-{attempt}")
            put = put_back(root, baseline, allowed)
            if isinstance(call_error, CallTimedOut):
                # The outcome is told apart from an ordinary failed call: verb, route and minutes.
                outcome = (
                    f"the {call_error.verb} call on route {route} timed out at its limit of "
                    f"{call_error.minutes} minutes"
                )
                listing = f"- {outcome}: {call_error}\n- {saved}"
                block = f"Attempt {attempt} ({route}) timed out: {outcome}: {call_error}\n\n{saved}."
            else:
                listing = f"- the call failed: {call_error}\n- {saved}"
                block = f"Attempt {attempt} ({route}) failed its call: {call_error}\n\n{saved}."
            diagnostics.append(f"Attempt {attempt} ({route}):\n{listing}")
            if put:
                block += "\n\nThe runner put back:\n" + "\n".join(put_back_lines(put))
            append(ctx.findings, quote_block(block, key, put_back_lines(put), root=root))
            continue
        if unmeasured is None:
            # Both snapshots stand around the model call alone: the runner's own writes - the audit
            # line, the block below - fall outside both of them.
            try:
                after = worktree_tree(root)
                files: list[str] | str = attempt_files(root, before, after)
            except (Refused, OSError) as error:
                files = str(error)
        else:
            files = unmeasured
        keep, new_adrs = draft_keep(root, ctx, baseline)
        blocked = [path for path in uncommittable(root, change, keep) if path.casefold().startswith("docs/journal/")]
        if blocked:
            reason = "the attempt changed paths a stage-2 run does not commit: " + ", ".join(
                f"`{path}`" for path in blocked
            )
            restored = restore_baseline(root, baseline, allowed, ignored_before)
            raise CheckpointRolledBack(f"{reason}; {restored}")
        put = put_back(root, baseline, keep)
        put = [path for path in put if Path(path) not in started_with]
        if put:
            restored = protect_files(put_back_lines(put), key)
            listing = "\n".join(restored)
            append(
                ctx.findings,
                quote_block(
                    f"Attempt {attempt} ({route}): the runner put back what a draft may not change:\n{listing}",
                    key,
                    restored,
                    root=root,
                ),
            )
        problems, owed, scope = verify_draft(root, ctx, key, new_adrs, tools)
        if problems:
            # The scope evidence stands first, as in every verb's block; the next attempt starts on
            # the tree this one left, its files and diagnostics quoted below the audit line (criterion 21).
            listing = protect_diagnostics(
                "\n".join([f"- {SCOPE_LABEL}: {scope}", *(f"- {problem}" for problem in problems)]), key
            )
            files = protect_files(files, key)
            diagnostics.append(f"Attempt {attempt} ({route}):\n{listing}")
            append(ctx.findings, quote_block(attempt_block(attempt, route, listing, files), key, root=root))
        if key is not None:
            # The gate runs repository code the model just edited: scan again after it, against the
            # baseline as before (2a's F-4).
            exposed = remove_changed_credential(root, key, ignored_before, against=baseline, findings=ctx.findings)
            if exposed:
                raise Refused(credential_message(exposed))
        if not problems:
            if owed:
                append(
                    ctx.findings,
                    f"ADR answer owed: decisions/answers/{ctx.change}/adr.yaml does not exist and the gate "
                    "tolerated that for this run; the answer is the maintainer's (python3 scripts/harness.py decide adr).",
                )
            ended_wall, ended_mono = utc_now(), monotonic_now()
            persist_time_entry(
                root,
                ctx.plan,
                time_entry(
                    "draft",
                    attempt,
                    route,
                    endpoint[1],
                    True,
                    started_wall,
                    ended_wall,
                    max(0, round(ended_mono - started_mono)),
                    [protect_diagnostics(scope, key)],
                ),
                prior_time,
                {ctx.plan: prior_plan.encode("utf-8")},
                accepted=True,
                retry=False,
            )
            # The runner's own evidence of what the draft's check ran: never a model's claim, and
            # never worded as tests or as the full verification (bead coding-harness-0swp). A passing
            # attempt leaves it in the time line and checkpoint message, nothing after its audit line.
            scope_line = f"- Attempt {attempt} ({route}): {scope}"
            try:
                checkpoint(
                    root,
                    ctx.change,
                    baseline,
                    key,
                    ignored_before,
                    message=(
                        f"docs({change}): draft spec and plan — route {route}\n\n"
                        + SCOPE_COMMIT_HEADING
                        + "\n"
                        + scope_line
                    ),
                    keep=keep,
                    attempt_label=f"draft-attempt-{attempt}",
                    assistant=checkpoint_contributors(root, baseline, draft_contributions, endpoint[1]),
                )
            except CheckpointStampRefused as error:
                # Criterion 9 (stamp-day-source): the refusal saves the draft attempt (S-5, inside
                # `checkpoint`) and its persisted time line is rewritten - the keep holds the change
                # folder, so the accepted verdict stands where it is and flips to rejected.
                reject_checkpoint_attempt(
                    root,
                    ctx.plan,
                    "draft",
                    attempt,
                    route,
                    endpoint[1],
                    started_wall,
                    ended_wall,
                    max(0, round(ended_mono - started_mono)),
                    prior_time,
                    {ctx.plan: prior_plan.encode("utf-8")},
                    error,
                )
                raise
            print(f"draft: verified and committed · route {route} · attempt {attempt}")
            return
    raise CallFailed(
        "the draft failed after the allowed attempts; why each attempt failed and the files each changed: "
        f"{ctx.findings.relative_to(root)}"
    )


# Stated in words, not as a resolved path list (S-5): the guard is the enforcement, the prompt the
# warning. Both repair endpoints share this block, so both variants carry the same rule.
REPAIR_SCOPE_RULE = (
    "## Repair scope\n\n"
    "Your new files stay inside this change's own folder (`plans/changes/{change}/`), inside `tests/`, "
    "and at the paths the taken rows' Where cells name - a named file grants that file, a directory "
    "grants the files below it only when the cell writes it with a trailing `/`, and a trailing "
    "`:line` selector is dropped. Create no new file outside this scope: at the checkpoint the runner "
    "compares every new file against that scope and refuses the attempt, saves it under a local ref, "
    "restores the baseline and stops the run. Editing an existing tracked file outside the scope is "
    "not restricted by this rule; only new files are. Never write handover or journal files - "
    "`docs/journal/` is the orchestrator's record - nor any other held path, and do not enlarge the "
    "scope by editing the plan or your own findings rows. An untracked file git ignores (a test or "
    "tool cache) is not a new file; an ignored file explicitly added to the index is."
)


def repair_prompt(
    ctx: Context,
    baseline: str,
    taken: list[tuple[str, list[str]]],
    diagnostics: list[str],
    endpoint: tuple[str, str, str | None] = CODEX,
    inputs: dict[Path, bytes] | None = None,
    held_rows: list[tuple[str, list[str], list[str]]] | None = None,
) -> str:
    """The implement contract with the repair block: the format, the must-runs, the baseline, the rows."""
    rows = "\n".join(f"- {row[0]} [{row[1]}, {row[2]}] {row[4]}: {row[5]} — Status: {row[7]}" for _, row in taken)
    spec = prompt_input(ctx.folder / "spec.md", inputs)
    plan = prompt_input(ctx.plan, inputs)
    extra = [
        REPAIR_FORMAT if endpoint == CODEX else REPAIR_FORMAT_FILE_TOOLS,
        REPAIR_SCOPE_RULE.format(change=ctx.change),
        # A command-capable Codex runs the must-runs itself; the file-tools route delegates the same
        # checks to the runner. The repair owes its findings' proofs and the written ledger entries;
        # missing unwritten tests are named without being owed, and no missing id reaches its pytest
        # list. The references come from the accepted plan's cached snapshot, so a retry rereads
        # nothing the attempt may have edited (spec, criteria 13, 14 and 16).
        "## Must-run checks before handback\n\n"
        + (MUST_RUN_COMMANDS if endpoint == CODEX else MUST_RUN_DELEGATED_REPAIR)
        + "\n\nLedger tests:\n"
        + repair_must_run_refs(ctx.root, plan.encode("utf-8")),
        f"Repair baseline: {baseline}",
        f"## Taken rows\n\n{rows}",
        f"## Accepted spec\n\n{spec}",
        f"## Accepted plan\n\n{plan}",
    ]
    if held_rows:
        # The model is told the held rows are not its work (spec, criterion 18); the rows stay
        # readable in the findings record it already receives.
        ids = ", ".join(row[0] for _, row, _ in held_rows)
        extra.append(
            "## Held rows — not your work\n\n"
            f"The runner handed {ids} to the orchestrator before your call: each row's `Where` names "
            "a path the runner does not commit. They are not your work: do not repair, answer or "
            "book them, and answer only the taken rows above."
        )
    if diagnostics:
        extra.append("## Earlier post-run diagnostics\n\n" + "\n\n".join(diagnostics))
    return work_prompt(ctx.root, "04-implement.md", ctx.change, "\n\n".join(extra), inputs)


def repair(root: Path, change: str, stage2_off: str | None = None) -> None:
    """Phase 4b and 6: Codex repairs every taken finding in one call, checked and committed by the runner.

    The attempts are Codex, one fresh Codex repair attempt with the first one's diagnostics, and one
    Sonnet 5.5 stage-1 fallback after two failed post-run checks; a failed call or a leak-check BLOCK
    stops without a fallback (ADR 0017). The orchestrator decides taken or rejected and re-checks with
    the loop's next round and `review`, a fresh read-only Opus 5.5 call; the verb writes no
    `Broke a test` and starts no review. Every selected row's `Origin` is checked before any call
    or write, an older block's selected row included (bead coding-harness-3h96). A taken Status that
    already names a fix in the old hand-written form (`; fixed by`, `; fixed:`, `; repaired by`)
    refuses before any call.

    A selected row whose `Where` names a path the checkpoint cannot commit is handed to the
    orchestrator before any model call: the runner reports it with the reason `runner-held path`,
    appends the dated hand-step listing to findings.md once, and leaves the row's Status and
    `Broke a test` cells unchanged (bead coding-harness-0zhf). Every row held, the existing
    checkpoint commits that listing and the run exits 0 with no model call; a mixed batch dispatches
    only the committable rows, names the held ones in the commit body, and ignores answer lines that
    mention them.
    """
    first = SONNET if stage2_off is not None else CODEX
    ctx = preflight(root, change, first, required=("plan.md",))
    allowed = {ctx.findings.relative_to(root)}
    refuse_preexisting(root, allowed)
    record = read_record(change, root)
    current = ctx.findings.read_text(encoding="utf-8") if ctx.findings.exists() else ""
    state = None
    if not restarted_fresh(record, current) and STATE_LINE.search(record or current):
        state = read_state(record, current)
    if _focused_lenses_pending(state):
        raise Refused("the focused round is incomplete; finish every lens before repairing its findings.")
    resolved = resolve_finding_rows(record, current)
    taken, waiting = repair_targets(ctx, record, current, resolved=resolved)
    if waiting:
        raise Refused(f"rows are waiting for a decision ({', '.join(waiting)}); decide them first.")
    # Both checks share the resolver's current rows. The target check covers older selected
    # rows too; the shared check retains its scope without re-admitting superseded history.
    target_refusal = target_origin_refusal(record, current, resolved=resolved)
    if target_refusal:
        raise Refused(target_refusal)
    refusal = origin_refusal(record, current, resolved=resolved)
    if refusal:
        raise Refused(refusal)
    if not taken:
        raise Refused("no row is taken; nothing to repair.")
    legacy = [row[0] for _, row in taken if legacy_completed(row[7])]
    if legacy:
        # A legacy marker may name a completed fix or merely occur in an unrepaired reason.
        # Refuse without rewriting and explain both corrections (spec, criterion 7).
        raise Refused(
            f"rows carry a taken status that already names a fix ({', '.join(legacy)}); book the hand repair "
            "by replacing the Status with `fixed — tests/<path>::<function>` or "
            "`fixed — not a test — <reason>` and setting the loop row's `Broke a test` mark, then run "
            "repair again; if the row is not repaired yet, reword its reason so it names no fix instead "
            "of marking it fixed."
        )
    # A repair of rows that share a recorded defective mechanism fixes the mechanism, never only the
    # latest case (criterion 16).
    link_refusal = mechanism_link_refusal(root, change, taken)
    if link_refusal:
        raise Refused(link_refusal)
    # The waiting, origin and legacy refusals above bind every selected row before any row is
    # classified or handed off (spec, criterion 9).
    hand = repair_hand_rows(root, change, taken)
    hand_ids = [row[0] for _, row, _ in hand]
    handed = set(hand_ids)
    eligible = [(place, row) for place, row in taken if row[0] not in handed]
    ids = [row[0] for _, row in eligible]  # the commit subject names only the repaired rows
    # The starting-tree check (bead coding-harness-yv9i.3): once per invocation, before any
    # runner write, after the read-only hand-only classification - a repair with no eligible row
    # makes no model call and skips it (criterion 9). A missing ADR answer is outside this
    # verb's scope; only the maintainer supplies one.
    entry_reports: list[str] = []
    if eligible:
        time_log(ctx.plan)  # Require the initial time heading before any gate runs or a model call starts.
        refuse_unclean_tree(ctx)
        entry_reports = entry_preflight(
            root,
            change,
            "repair",
            repair_entry_scope(root, change, [row[4] for _, row in eligible]),
            tolerate_missing_answer=False,
        )
    # Before anything can change the record: the instruction written before this repair is stale from here.
    drop_next_step(root, change)
    baseline = _git_output(root, "rev-parse", "HEAD").strip()
    # The scope is frozen from the rows as they stand, before any model runs: the plan is never a
    # source and an attempt's own plan, findings or row writes cannot enlarge it (spec, criteria 7
    # and 8; bead coding-harness-t83). Held paths keep their precedence at the checkpoint.
    scope = repair_scope([row[4] for _, row in eligible], change, root)
    ignored_before = ignored_snapshot(root)

    # A row already listed with the same held paths in an earlier block of this findings.md is
    # reported again but never listed again, so a retry adds no duplicate block (L3-5).
    listed = listed_hand_steps(current)
    fresh = [item for item in hand if (item[1][0], tuple(item[2])) not in listed]
    # "Already listed" for a held-only run is judged against the committed findings.md: a listing a
    # failed mixed run left uncommitted in the tree still has to be committed by the next run (P6-1).
    try:
        committed = _git_output(root, "show", f"HEAD:{ctx.findings.relative_to(root).as_posix()}")
    except Refused:
        committed = ""
    committed_listed = listed_hand_steps(committed)
    fresh_committed = [item for item in hand if (item[1][0], tuple(item[2])) not in committed_listed]

    def report_hand_steps() -> None:
        for _, row, held_paths in hand:
            print(f"repair: hand step {row[0]} — held path {', '.join(held_paths)} — {HAND_STEP_REASON}")

    def write_hand_listing(producer: str) -> None:
        # One dated listing of the rows not yet listed, appended once before the attempt snapshot:
        # a retry and a checkpoint rollback put findings.md back to bytes that already carry it, so
        # neither duplicates nor loses it (spec, criteria 5 and 10).
        if fresh:
            if not ctx.findings.exists():
                ctx.findings.write_text(findings_header(ctx, producer), encoding="utf-8")
            append(
                ctx.findings,
                hand_step_listing(
                    fresh,
                    today(),
                    f"{FINDINGS_STATE_FORM}/coding-harness/stage2/{record_key(change, root)}/loop.md",
                    root=root,
                ),
            )
        report_hand_steps()

    if hand and not eligible:
        # Every selected row is held: no model call and no attempt. The listing is checked by the
        # document gates before the one commit, and its time line is written when the plan carries a
        # `## Time used` heading (L3-2). The existing checkpoint commits it after preflight, with its
        # existing allowances for this change's findings and derived leftovers and its refusal of
        # other dirty work (spec, criteria 4, 11 and 16), and the run exits 0.
        if not fresh_committed:
            report_hand_steps()
            print("repair: every held row is already listed in findings.md · nothing new committed, no model call")
            return
        findings_before = ctx.findings.read_bytes() if ctx.findings.exists() else None
        plan_before = ctx.plan.read_bytes() if ctx.plan.is_file() else None
        started_wall, started_mono = utc_now(), monotonic_now()
        try:
            write_hand_listing("stage2-runner")
            problems, scope = hand_step_gate_problems(root, change)
            if problems:
                raise CallFailed(
                    "the hand-step listing failed the document gates; nothing was committed and no row was "
                    "repaired:\n" + "\n".join(problems)
                )
            plan_text = ctx.plan.read_text(encoding="utf-8") if ctx.plan.is_file() else ""
            if TIME_HEADING.search(plan_text):
                persist_time_entry(
                    root,
                    ctx.plan,
                    time_entry(
                        "repair",
                        1,
                        "hand-off",
                        "none",
                        True,
                        started_wall,
                        utc_now(),
                        max(0, round(monotonic_now() - started_mono)),
                        [scope],
                    ),
                    plan_text,
                    {},
                    accepted=True,
                    retry=False,
                )
            checkpoint(
                root,
                change,
                baseline,
                None,
                ignored_before,
                message=f"docs({change}): hand steps for the orchestrator {', '.join(hand_ids)}",
                keep=allowed,
            )
        except (CallFailed, Refused):
            # A red gate, a failed time write or a failed checkpoint leaves no uncommitted listing
            # behind: findings.md and the plan's time line return to their state before the run, so
            # the next repair is not refused on them and lists and commits afresh (L5-1). Nothing is
            # restored once a commit has landed.
            if _git_output(root, "rev-parse", "HEAD").strip() == baseline:
                if findings_before is None:
                    ctx.findings.unlink(missing_ok=True)
                else:
                    restore_work_input(root, ctx.findings, findings_before)
                if plan_before is not None:
                    restore_work_input(root, ctx.plan, plan_before)
            raise
        print("repair: hand steps committed for the orchestrator · no model call · nothing repaired")
        return
    # No route reads the GLM credential: the repair is Codex, then Sonnet (ADR 0017).
    key = None
    if stage2_off is None:
        routes = [
            (CODEX, None, "codex", None),
            (CODEX, None, "codex-repair", "first Codex post-run check failed"),
            (SONNET, None, "stage-1", "two Codex post-run checks failed"),
        ]
    else:
        routes = [(SONNET, None, "stage-1", stage2_off)]
    if hand:
        write_hand_listing(producer_for(routes[0][0]))
    fixes: dict[str, str] = {}
    marks: dict[str, str] = {}
    rows_before = findings_rows(current)
    standing: dict[str, str] = {}
    tools = tool_state(root)  # before any model runs; the answer check and the attempts share it (R-21)

    def snapshot() -> str:
        text = ctx.findings.read_text(encoding="utf-8") if ctx.findings.exists() else ""
        standing["text"] = text
        return text

    def check(answer: str) -> list[str]:
        # The last audit line of the snapshot is this attempt's own: it was appended just before it.
        # Answer lines for handed-off rows are ignored: they neither fail the attempt nor book the
        # row - the orchestrator books it from the listing (spec, criterion 17).
        audits = [line for line in standing.get("text", "").splitlines() if line.startswith("Stage-2 call,")]
        kept_answer, mixed = without_held_answer_lines(answer, hand_ids, ids)
        found, proven, problems = check_repair_answer(
            ctx,
            kept_answer,
            eligible,
            baseline,
            key,
            rows_before,
            audits[-1] if audits else None,
            standing["text"],
            tools,
        )
        problems = [*mixed, *problems]
        if not problems:
            fixes.clear()
            fixes.update(found)
            marks.clear()
            marks.update(proven)
        return problems

    def before_commit() -> None:
        # Held rows keep the unchanged-cell guarantee: an attempt that edits one is refused.
        require_unchanged_repair_rows(ctx, taken, resolved)
        mark_repaired_findings(ctx, eligible, fixes, resolved=resolved)

    commit_message = f"fix({change}): repair taken findings {', '.join(ids)}"
    if hand:
        # The subject names only the repaired rows; the body names the held ones as hand steps
        # (spec, criterion 14).
        commit_message += "\n\nHand steps for the orchestrator: " + "; ".join(
            f"{row[0]} — {HAND_STEP_REASON} {', '.join(held_paths)}" for _, row, held_paths in hand
        )
    run_attempts(
        ctx,
        "repair",
        routes,
        lambda diagnostics, endpoint, inputs: repair_prompt(
            ctx, baseline, eligible, diagnostics, endpoint, inputs, held_rows=hand or None
        ),
        baseline,
        key,
        ignored_before,
        commit_message=commit_message,
        closing=(
            "repair post-run checks failed after the allowed attempts; why each attempt failed and "
            f"the files it changed: {ctx.findings.relative_to(root)}"
        ),
        answer_check=check,
        before_commit=before_commit,
        after_commit=lambda: mark_repaired_record(
            change, eligible, fixes, root, marks, lock_held=True, resolved=resolved
        ),
        snapshot_findings=snapshot,
        restore_findings=lambda text: restore_work_input(root, ctx.findings, text.encode("utf-8")),
        tools=tools,
        retain_answer=True,
        verify_mode="targeted",
        protect_lifecycle=True,
        repair_scope=scope,
        entry_reports=entry_reports,
    )
    # The repair is committed and its rows are marked: a loop repair returns to `review-loop`,
    # while a repair of phase-6 rows names `review`, the documented re-check (decisions S-22).
    next_verb = "review" if any(place == "phase-6" for place, _ in eligible) else "review-loop"
    publish_next_step(root, change, next_verb, "repair")


def prepare_loop(root: Path, change: str) -> None:
    """Check reachable admitted reviewers and return the main-conversation report."""
    import stage2_availability

    stage2_availability.prepare(root, change, sys.modules[__name__])


_RATE_LIMITED = re.compile(r"(?<![\w-])429(?![\w-])|rate[ _-]?limit|too many requests|\bunavailable\b", re.IGNORECASE)


class FreeStageUnavailable(Exception):
    """Every member of a free round failed with a rate-limit or unavailability error (bead coding-harness-pj98)."""


def rate_limited(outcome: object) -> bool:
    """Whether a member's failure is a rate limit or an unavailable endpoint, not a time-out or another exit."""
    # Only a failed exit counts: an empty answer carries the last stderr line too, and a warning that
    # names 429 beside an empty answer is no rate limit (pre-review row P247-1).
    return (
        isinstance(outcome, CallFailed)
        and not isinstance(outcome, StepTimedOut)
        and str(outcome).startswith("pi call failed: exit ")
        and _RATE_LIMITED.search(str(outcome)) is not None
    )


# ---------------------------------------------------------------------------
# Focused review: the central `review_loop` declaration (review-fewer-rounds)
# ---------------------------------------------------------------------------


def _changed_paths(root: Path) -> list[str]:
    """Every file the change's whole diff touches, read from the diff headers."""
    paths: list[str] = []
    for line in change_diff(root).splitlines():
        if line.startswith(("+++ ", "--- ")):
            path = diff_header_path(line)
            if path is not None:
                paths.append(path)
    return sorted(set(paths))


def _revision(root: Path) -> str:
    """The input revision a run freezes: the hash of the whole change diff."""
    return "sha256:" + hashlib.sha256(change_diff(root).encode("utf-8")).hexdigest()


def _input_revision(diff: str, change: str) -> str:
    """The hash of what the seats of a round review: the diff without the change's own `findings.md`.

    The runner appends its audit line there on every call, so the file would make each resume look like a new input.
    """
    own = f"diff --git a/plans/changes/{change}/findings.md "
    sections = re.split(r"(?m)^(?=diff --git )", diff)
    kept = "".join(section for section in sections if not section.startswith(own))
    return "sha256:" + hashlib.sha256(kept.encode("utf-8")).hexdigest()


def _implementer_families(root: Path, change: str, policy: dict) -> set[str]:
    """The families of every model whose phase-4 implement attempt left edits in the reviewed diff.

    Only verb `implement` entries count, and only accepted ones: the runner
    restores the baseline after a rejected attempt, so its edits never reach
    the reviewed diff (Q-38). Repair models do not widen the restriction. An
    implementer whose family is undeclared refuses: an unknown implementer
    family makes the seat rules uncheckable (spec, [DETAIL]).
    """
    plan = folder_of(root, change) / "plan.md"
    try:
        text = plan.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(
            f"plan.md cannot be read ({error}); the seat rules need its record of the implementers."
        ) from None
    match = time_records.TIME_HEADING.search(text)
    if match is None:
        raise Refused("plan.md has no `## Time used` heading; the seat rules need its record of the implementers.")
    rest = text[match.end() :]
    following = time_records.FOLLOWING_HEADING.search(rest)
    section = rest[: following.start()] if following else rest
    families: set[str] = set()
    for line in section.splitlines():
        record = time_records.parse_entry(line)
        if record is None or record.verb != "implement" or record.result != "accepted":
            continue
        family = stage2_review_policy.family_of(policy, record.model)
        if family is None:
            raise Refused(
                f"the implementer model {record.model} has no declared family; the seat rules are uncheckable."
            )
        families.add(family)
    return families


def _reachable_models(root: Path, policy: dict) -> set[str]:
    """The policy's models admission admits right now; reachability is evaluated fresh, never frozen."""
    try:
        entry = endpoint_entry(root)
    except Refused:
        return set()
    named = {policy["seat1_model"], *policy["challenger_pool"], *policy["free_pool"], *policy["free_substitutes"]}
    for lens in policy["lenses"]:
        named |= set(lens["substitutes"])
    return {model for model in named if model_admission_problem(root, entry, model) is None}


def _seat_lens(
    policy: dict, lens_id: str, reachable: set[str], seed: int, implementers: set[str]
) -> tuple[dict, list[str], bool]:
    """One lens's drawn roster: (lens state, substitution notes, whether the lens waits for a seat).

    The challenger is drawn with a recorded seed from the reachable pool; the
    seats are filled to `lens_seats` from the lens's substitutes; an unreachable
    seat 1 and a family-ineligible sole seat fall to the first eligible
    substitute, reported. A seat still missing or unreachable makes the lens wait.
    """
    roster = stage2_review_lenses.focused_roster(policy, lens_id, reachable, seed)
    seats = roster["seats"][: policy["lens_seats"]]
    substitutions: list[str] = []

    def eligible(model: str) -> bool:
        return model in reachable and model not in seats and stage2_review_policy.family_of(policy, model) is not None

    while len(seats) < policy["lens_seats"]:
        candidate = next((model for model in roster["substitutes"] if eligible(model)), None)
        if candidate is None:
            break
        seats.append(candidate)
    if seats and seats[0] == policy["seat1_model"] and policy["seat1_model"] not in reachable:
        replacement = next(
            (
                model
                for model in roster["substitutes"]
                if eligible(model)
                and (
                    len(seats) == 1
                    or not stage2_review_policy.seat_family_problems(policy, [model, *seats[1:]], implementers)
                )
            ),
            None,
        )
        if replacement is not None:
            substitutions.append(f"{lens_id}: seat 1 {policy['seat1_model']} replaced by {replacement}")
            seats = [replacement, *[model for model in seats[1:] if model != replacement]]
    if policy["lens_seats"] == 1 and len(seats) == 1:
        problem = stage2_review_policy.sole_seat_family_problem(policy, seats[0], implementers)
        if problem is not None:
            replacement = next(
                (
                    model
                    for model in roster["substitutes"]
                    if model in reachable
                    and stage2_review_policy.sole_seat_family_problem(policy, model, implementers) is None
                ),
                None,
            )
            if replacement is not None:
                substitutions.append(f"{lens_id}: sole seat {seats[0]} replaced by {replacement} (family rule)")
                seats = [replacement]
            else:
                # Absent an eligible substitute the run waits (policy contract), never refuses outright.
                substitutions.append(f"{lens_id}: sole seat {seats[0]} unseated, no eligible substitute (family rule)")
                seats = []
    problems = (
        stage2_review_policy.seat_family_problems(policy, seats, implementers)
        if len(seats) > 1 or policy["lens_seats"] == 1
        else []
    )
    if problems:
        raise Refused(f"lens {lens_id}: {'; '.join(problems)}.")
    waiting = len(seats) != policy["lens_seats"] or any(model not in reachable for model in seats)
    return {**roster, "seats": seats}, substitutions, waiting


def _focused_snapshot(root: Path, change: str, policy: dict, reported: dict | None = None) -> dict:
    """A fresh run's focused snapshot: the frozen policy, drawn rosters, an undecided free round.

    `reported` is the availability report the maintainer saw (`prepare-loop`'s
    receipt): when given, only the models it names reachable are drawn or
    seated, and the report is recorded with the run (criterion 2, Q-30).
    Every lens draws its challenger with a recorded seed and eligible pool
    (criterion 2); the seats are trimmed and filled to `lens_seats` from the
    lens's substitute list. A seat-1 model admission no longer admits falls to
    the first eligible substitute and the substitution is reported, never
    silent (criterion 17). A lens with no reachable candidate persists the
    waiting state instead of calling; the run stops five hours after it was
    persisted. A bounded change or `rounds: 1` never schedules the free round;
    a full change leaves the decision open until its focused rounds are
    triaged (criteria 9, 26).
    """
    klass = declared_class(root, change, None)
    text_only = stage2_review_lenses.text_only_change(_changed_paths(root))
    schedule = stage2_review_policy.seat_plan(policy, klass, text_only=text_only)
    if not schedule["rounds"]:
        raise CleanStop("a text-only change skips the focused loop and goes straight to phase 6 (criterion 30).")
    implementers = _implementer_families(root, change, policy)
    reachable = _reachable_models(root, policy)
    if reported is not None:
        reachable &= {str(model) for model in reported.get("reachable") or []}
    seed = secrets.randbits(32)
    state = stage2_review_lenses.new_run_state(
        policy,
        stage2_review_policy.policy_digest(policy),
        _revision(root),
        {"class": klass, "text_only": text_only},
    )
    state["run_id"] = secrets.token_hex(8)
    if reported is not None:
        state["availability"] = {
            "checked_at": reported.get("checked_at"),
            "reachable": sorted(str(model) for model in reported.get("reachable") or []),
            "failed": dict(reported.get("failed") or {}),
        }
    lenses: dict[str, dict] = {}
    unreachable: list[str] = []
    substitutions: list[str] = []
    for lens in schedule["rounds"][0]["lenses"]:
        lens_id = lens["lens"]
        lenses[lens_id], notes, waiting = _seat_lens(policy, lens_id, reachable, seed, implementers)
        substitutions.extend(notes)
        if waiting:
            unreachable.append(lens_id)
    state["lens"] = lenses
    state["free_round"] = {
        "scheduled": None if any(r["kind"] == "free-round" for r in schedule["rounds"]) else False,
        "seats": [],
        "shortfall": None,
    }
    state["substitutions"] = substitutions
    if unreachable:
        state["waiting_since"] = clock_now().utc.timestamp()
        persist_run_state(change, {"free": {}, "paid": {}, "consumed": [], "lenses_run": state}, root)
        raise Refused(
            "no reachable candidate for the lens(es) "
            + ", ".join(unreachable)
            + "; the run persists its waiting state and resumes without replaying completed seats."
        )
    for note in substitutions:
        print(f"review-loop: substituted seat: {note}", file=sys.stderr)
    return {"free": {}, "paid": {}, "consumed": [], "lenses_run": state}


def _focused_lenses_pending(state: dict | None) -> bool:
    """The focused round ends only after every scheduled lens has answered."""
    lenses = (state or {}).get("lenses_run")
    if not isinstance(lenses, dict):
        return False
    consumed = set(state["consumed"])
    return any(f"lens:{name}" not in consumed for name in lens_order(lenses))


def _focused_round_pending(state: dict | None) -> bool:
    """Whether a focused run still owes a round: an undecided free round or any unconsumed stage.

    A legacy state has no focused part and is never pending, so the clean-round
    stop keeps its exact legacy behavior.
    """
    lenses_run = (state or {}).get("lenses_run")
    if lenses_run is None:
        return False
    free_round = lenses_run.get("free_round") or {}
    if free_round.get("scheduled") is None:
        return True
    if free_round.get("scheduled") and not free_round.get("seats"):
        return True  # a due free round still waiting for its roster
    return next_stage(state) is not None


def _round_lens(lenses_run: dict) -> dict[int, dict]:
    """The stage and lens each written round of a focused run recorded, by round number."""
    recorded = lenses_run.get("round_lens")
    rounds: dict[int, dict] = {}
    if not isinstance(recorded, dict):
        return rounds
    for number, item in recorded.items():
        if isinstance(item, dict) and str(number).isdigit():
            rounds[int(number)] = item
    return rounds


def _decision_rows(
    history: dict[int, list[list[str]]],
    floor: int,
    ordered_lenses: list[str],
    round_lens: dict[int, dict] | None = None,
) -> dict[str, list[list[str]]]:
    """The released focused rounds read back per lens.

    Each round a focused run writes records its stage and lens
    (`round_lens`), so a clean round that left no row or a restart floor never
    shifts a row to another lens (criterion 11). The free round's rows belong
    to no lens. A state without that record - a hand-built one - maps the
    rounds by their order, stray rounds joining the last lens.
    """
    lens_rounds: dict[str, list[list[str]]] = {}
    numbers = [number for number in sorted(history) if number > floor]
    if round_lens:
        for number in numbers:
            item = round_lens.get(number)
            if item is None or not str(item.get("stage") or "").startswith("lens:"):
                continue
            lens_rounds.setdefault(str(item.get("lens")), []).extend(history[number])
        return lens_rounds
    for position, number in enumerate(numbers):
        lens_id = ordered_lenses[position] if position < len(ordered_lenses) else ordered_lenses[-1]
        lens_rounds.setdefault(lens_id, []).extend(history[number])
    return lens_rounds


def _status_category(status: str) -> str | None:
    """The defect category the orchestrator's Status names first, or None when it names none.

    The orchestrator classifies a MINOR by its nature when it triages it
    (criterion 13); a status such as `taken — logic: …` or `deferred — clean-up
    — clear style` carries that classification.
    """
    normal = status.replace("clear style", "clear-style").replace("false statement", "false-statement")
    known = (*stage2_review_lenses.DEFERRED_CATEGORIES, *stage2_review_lenses.REPAIR_CATEGORIES)
    found: list[tuple[int, str]] = []
    for name in known:
        match = re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", normal)
        if match is not None:
            found.append((match.start(), name))
    return min(found)[1] if found else None


def _decision_row(item: list[str]) -> dict | None:
    """One triaged loop row as the focused decisions read it, or None when it is not accepted.

    A taken row counts as accepted and open, a fixed one as accepted and
    repaired, a deferred one (`deferred — clean-up`) as accepted and deferred.
    The category comes from what the loop record really holds (criterion 13):
    the orchestrator's classification in the Status cell first, then the
    answer format's Dimension, where `MAINT` reads as maintainability. A
    `SPEC` row without a classification keeps the conservative repair path
    (criteria 9 and 13).
    """
    status = (item[7] if len(item) > 7 else "").strip().lower()
    if not status.startswith(("taken", "fixed", "deferred")):
        return None
    dimension = (item[2] if len(item) > 2 else "").strip().upper()
    category = _status_category(status)
    if category is None and (dimension == "MAINT" or status.startswith("deferred")):
        category = "maintainability"
    if status.startswith("fixed"):
        detail = "repaired"
    elif status.startswith("deferred"):
        detail = "deferred"
    else:
        detail = "open"
    return {
        "id": item[0],
        "severity": (item[1] if len(item) > 1 else "MINOR").upper(),
        "disposition": "accepted",
        "disposition_detail": detail,
        "category": category,
    }


def final_repair_refusal(record: str | None, findings_text: str) -> str | None:
    """Why phase 6 may not start yet: a required repair of the free round is still open (criterion 12).

    The free round's triaged findings lead to one final repair before phase 6;
    a MAJOR or BLOCKER, or a MINOR whose nature requires repair, is never
    deferred to a later round or a follow-up. A legacy run, or a focused run
    without a written free round, is never refused here.
    """
    if record is None:
        return None
    try:
        state = read_state(record, findings_text)
    except Refused:
        return None
    lenses_run = state.get("lenses_run") if isinstance(state, dict) else None
    if not isinstance(lenses_run, dict):
        return None
    free_rounds = [number for number, item in _round_lens(lenses_run).items() if item.get("stage") == "free-round"]
    if not free_rounds:
        return None
    history = history_rounds(record, findings_text)
    rows = [row for number in sorted(free_rounds) for item in history.get(number, []) if (row := _decision_row(item))]
    pending = stage2_review_lenses.pending_final_repairs({"rounds": {"free-round": {"seats": [{"admitted": rows}]}}})
    if not pending:
        return None
    return (
        f"the free round accepted {', '.join(row['id'] for row in pending)}, and each takes the run's one final "
        "repair before phase 6; a required repair is never deferred (criterion 12). Run `repair` and make "
        "`make verify` green, then run review."
    )


def mechanism_link_refusal(root: Path, change: str, taken: list[tuple[str, list[str]]]) -> str | None:
    """Why the repair may not start: a linked row's instruction names only the latest case (criterion 16).

    The orchestrator records that confirmed phase-6 rows share one defective
    mechanism (`record_mechanism_link`); the next repair of any of them must
    demand a mechanism fix naming it. A broken link store refuses too: it is
    never read as no link.
    """
    try:
        links = stage2_review_lenses.load_links(record_dir(change, root))
    except ValueError as error:
        return f"the mechanism-link store is broken ({error}); no repair starts and the runner never resets it."
    problems: list[str] = []
    for _place, row in taken:
        for link in links:
            if row[0] in link["rows"]:
                problems.extend(
                    f"{row[0]}: {problem}"
                    for problem in stage2_review_lenses.repair_instruction_problems(
                        row[7], link["mechanism"], link["rows"]
                    )
                )
    if not problems:
        return None
    return "; ".join(problems) + ". Rewrite each linked row's Status as the mechanism fix, then run repair again."


def record_mechanism_link(root: Path, change: str, mechanism: str, rows: list[str]) -> None:
    """Record that two or more confirmed phase-6 rows share one defective mechanism (criterion 16).

    Each id must name a phase-6 row of findings.md that was not rejected. The
    write holds the record's lock and goes to the link store `repair` reads.
    """
    named = [row.strip() for row in rows if row.strip()]
    with holding_record(change, root):
        findings = folder_of(root, change) / "findings.md"
        text = findings.read_text(encoding="utf-8") if findings.exists() else ""
        _released, phase6 = findings_rows(text)
        confirmed = {row[0] for row in phase6 if not row[7].strip().lower().startswith("rejected")}
        unknown = [row for row in named if row not in confirmed]
        if unknown:
            raise Refused(
                f"{', '.join(unknown)} name no confirmed phase-6 row of findings.md; only confirmed phase-6 "
                "findings share a recorded mechanism."
            )
        directory = record_dir(change, root)
        try:
            links = stage2_review_lenses.add_link(stage2_review_lenses.load_links(directory), mechanism, named)
            stage2_review_lenses.save_links(directory, links)
        except ValueError as error:
            raise Refused(str(error)) from None
    print(f"mechanism link recorded for {change}: {mechanism} — {', '.join(named)}")


def _focused_run_state(root: Path, change: str) -> tuple[str | None, str, dict, dict]:
    """The focused run's record, findings text, state and `lenses_run`; refuses for any other run."""
    record = read_record(change, root)
    findings = folder_of(root, change) / "findings.md"
    text = findings.read_text(encoding="utf-8") if findings.exists() else ""
    state = read_state(record, text)
    lenses_run = state.get("lenses_run") if isinstance(state, dict) else None
    if not isinstance(lenses_run, dict):
        raise Refused(f"`{change}` has no focused review run whose rows this verb could read.")
    return record, text, state, lenses_run


def record_defect_group(
    root: Path, change: str, ids: list[str], *, mechanism: str, trigger: str, invariant: str
) -> None:
    """Record one orchestrator-assigned defect group in the run's own source rows (criterion 7).

    The rows are the ones the run kept with their seat, lens and admission when
    it wrote each round; the group joins them only on the same recorded
    mechanism, trigger and violated invariant (`group_defects`).
    """
    with holding_record(change, root):
        record, _text, state, lenses_run = _focused_run_state(root, change)
        if record is None:
            raise Refused("the loop record is released; its groups are recorded before phase 6.")
        try:
            stage2_review_lenses.group_defects(lenses_run.setdefault("rows", []), ids, mechanism, trigger, invariant)
        except ValueError as error:
            raise Refused(str(error)) from None
        persist_run_state(change, state, root)
    print(f"defect group recorded for {change}: {', '.join(item.strip() for item in ids if item.strip())}")


def focused_report(root: Path, change: str) -> dict:
    """What the focused run measured, read from what it wrote (criterion 18).

    Per model and per lens the accepted share over the triaged rows with their
    counts, each model's unique accepted yield, the fixed seat's comparison
    with its challengers since `seat1_since`, every round's call measurements
    with the gaps named, and the free round's provenance labels.
    """
    record, text, _state, lenses_run = _focused_run_state(root, change)
    history = history_rounds(record, text)
    statuses = {item[0]: (item[7] if len(item) > 7 else "") for rows in history.values() for item in rows}
    rounds = _round_lens(lenses_run)
    rows: list[dict] = []
    owners: dict[str, set[str]] = {}
    for source in lenses_run.get("rows") or []:
        if not isinstance(source, dict) or not source.get("admitted") or not source.get("id"):
            continue
        status = statuses.get(source["id"], "").strip()
        lowered = status.lower()
        if lowered.startswith(("taken", "fixed", "deferred")):
            disposition = "accepted"
            owners.setdefault(source.get("group") or source["id"], set()).add(source["seat"])
        elif lowered.startswith("rejected"):
            disposition = "rejected"
        else:
            disposition = "undecided"
        duplicate = stage2_review_lenses.DUPLICATE_STATUS.match(status)
        if duplicate:
            owners.setdefault(duplicate.group(1), set()).add(source["seat"])
        rows.append(
            {
                "run": lenses_run.get("run_id"),
                "source_row": source["id"],
                "model": source["seat"],
                "lens": source["lens"],
                "date": str((rounds.get(int(source.get("round") or 0)) or {}).get("date") or ""),
                "disposition": disposition,
            }
        )
    unique: dict[str, int] = {}
    for seats in owners.values():
        if len(seats) == 1:
            (model,) = seats
            unique[model] = unique.get(model, 0) + 1
    frozen = lenses_run["frozen_policy"]
    return {
        "run": lenses_run.get("run_id"),
        "shares": stage2_review_lenses.model_lens_shares(rows),
        "unique_accepted_yield": dict(sorted(unique.items())),
        "seat1_overtake": stage2_review_lenses.seat1_overtake(rows, frozen),
        "measurements": lenses_run.get("measurements") or [],
        "provenance": {
            source["id"]: source.get("provenance")
            for source in lenses_run.get("rows") or []
            if isinstance(source, dict) and source.get("stage") == "free-round" and source.get("id")
        },
    }


def _lens_state_for_decision(lenses_run: dict, history: dict[int, list[list[str]]], floor: int) -> dict:
    """The focused evidence the free-round decision reads, rebuilt from the run's released rounds.

    A taken row counts as accepted and open, a fixed one as accepted and
    repaired; every other status stays unaccepted. A row without a readable
    category keeps the conservative repair path, so the minor-only early end
    never fires on unreadable evidence (criterion 9). Each lens also carries
    its overlap panel for the seats that served it, built from the rows'
    reviewers and the recorded `duplicate of` links (`lens_panel`); the live
    mode reads it (criterion 11).
    """
    ordered = lens_order(lenses_run)
    lens_rounds = _decision_rows(history, floor, ordered, _round_lens(lenses_run))
    lenses: dict[str, dict] = {}
    for lens_id in ordered:
        seats = []
        lens_state = lenses_run["lens"].get(lens_id) or {}
        served = len(lens_state.get("answered_seats", lens_state.get("seats") or []))
        triaged = [
            {
                "id": item[0],
                "reviewer": item[6] if len(item) > 6 else "",
                "status": item[7] if len(item) > 7 else "",
            }
            for item in lens_rounds.get(lens_id, [])
        ]
        panel = stage2_review_lenses.lens_panel(triaged, served) if served else None
        rows = [row for item in lens_rounds.get(lens_id, []) if (row := _decision_row(item)) is not None]
        seats.append({"rows": rows, "admitted": rows, "status": "done"})
        lenses[lens_id] = {"seats": seats, "panel": panel}
    return {"rounds": {"focused": {"lenses": lenses}}}


def preparation_refusal(record: str | None, findings_text: str) -> str | None:
    """Why `prepare-loop` may not prepare this run, or None.

    A fresh run, a run after the maintainer's restart and a focused run are
    prepared: the focused run takes the report for its free round and after its
    waiting stop, and the report changes only its reachability, never its
    snapshot or its stops. A legacy run with history is refused.
    """
    if restarted_fresh(record, findings_text):
        return None
    state = read_state(record, findings_text)
    if state is not None and isinstance(state.get("lenses_run"), dict):
        return None
    if state is not None or rounds_run(record, findings_text):
        return "this review run already has history; preparation cannot reset its snapshot or stops."
    return None


def _availability_configured(root: Path) -> bool:
    """Whether the central file declares the availability preparation; an unreadable file declares none."""
    try:
        entry = endpoint_entry(root)
    except Refused:
        return False
    return "availability_preflight" in entry


def _prepare_again(change: str) -> str:
    """The one documented way a focused run gets a fresh availability report."""
    return (
        f"run `python3 scripts/stage2.py prepare-loop {change}`, report its selection in the main conversation, "
        f"then `python3 scripts/stage2.py review-loop {change} --availability-reported <id>`"
    )


def _redraw_waiting_lenses(root: Path, change: str, state: dict) -> list[str]:
    """Redraw the missing seats of every waiting lens not yet reviewed; returns the lenses still waiting.

    Only a lens whose seats are short or no longer reachable is redrawn, with a
    new recorded seed; a lens whose round saved answers keeps its roster, so no
    completed seat is replaced (criterion 6). The draw reads the models
    admission admits now, within the run's latest availability report.
    """
    lenses_run = state["lenses_run"]
    frozen = lenses_run["frozen_policy"]
    consumed = set(state["consumed"])
    reachable = _reachable_models(root, frozen)
    reported = (lenses_run.get("availability") or {}).get("reachable")
    if reported is not None:
        reachable &= {str(model) for model in reported}
    saved = lenses_run.get("seat_answers") or {}
    implementers: set[str] | None = None
    waiting: list[str] = []
    for lens_id in lens_order(lenses_run):
        key = f"lens:{lens_id}"
        lens = lenses_run["lens"][lens_id]
        seats = list(lens.get("seats") or [])
        short = len(seats) != frozen["lens_seats"] or any(model not in reachable for model in seats)
        if key in consumed or not short or key in saved:
            continue
        if implementers is None:
            implementers = _implementer_families(root, change, frozen)
        redrawn, notes, still = _seat_lens(frozen, lens_id, reachable, secrets.randbits(32), implementers)
        lenses_run["lens"][lens_id] = {**redrawn, "redrawn_from": seats}
        lenses_run.setdefault("substitutions", []).extend(notes)
        print(f"review-loop: lens {lens_id} redrawn: {', '.join(redrawn['seats']) or 'no seat'}", file=sys.stderr)
        if still:
            waiting.append(lens_id)
    return waiting


def _draw_free_round(root: Path, change: str, state: dict, fresh: dict | None) -> None:
    """Draw the due free round's roster from fresh reachability, or wait for it (criterion 25).

    Where the central file declares the availability preparation, the roster is
    drawn only from the models a fresh report (consumed with this call) lists as
    reachable; without one the run waits for it. Distinct families only, at most
    one implementer-family seat, a recorded seed, and a family shortfall
    reported, never silently filled.
    """
    lenses_run = state["lenses_run"]
    frozen = lenses_run["frozen_policy"]
    reachable = _reachable_models(root, frozen)
    report: dict | None = None
    if _availability_configured(root):
        if fresh is None:
            lenses_run["free_round"] = {"scheduled": True, "seats": [], "shortfall": None}
            persist_run_state(change, state, root)
            raise Refused(
                "the free round is due and draws its roster only from a fresh availability report: "
                + _prepare_again(change)
                + "."
            )
        reachable &= {str(model) for model in fresh.get("reachable") or []}
        report = {"checked_at": fresh.get("checked_at"), "reachable": sorted(reachable)}
    roster = stage2_review_lenses.free_roster(
        frozen, reachable, secrets.randbits(32), _implementer_families(root, change, frozen)
    )
    seats = roster["seats"]
    shortfall = roster["shortfall"] or None
    if not seats:
        if lenses_run.get("waiting_since") is None:
            lenses_run["waiting_since"] = clock_now().utc.timestamp()
        lenses_run["free_round"] = {"scheduled": True, **roster, "availability": report}
        persist_run_state(change, state, root)
        raise Refused(
            "the free round is due but the reachable pool offers no eligible distinct family; the run persists "
            "its waiting state, every later call draws the roster again, and the run stops five hours after the "
            "waiting state was persisted."
        )
    if shortfall:
        print(
            f"review-loop: the free round seats {len(seats)} of {frozen['free_seats']} distinct families; "
            "the reachable pool has no further eligible family (shortfall reported, not filled).",
            file=sys.stderr,
        )
    lenses_run["free_round"] = {"scheduled": True, **roster, "shortfall": shortfall, "availability": report}
    lenses_run["waiting_since"] = None


def _guard_focused_run(
    root: Path,
    change: str,
    state: dict,
    history: dict[int, list[list[str]]],
    floor: int,
    fresh: dict | None = None,
) -> None:
    """The focused run's stops before any stage: the waiting state and the one free-round decision.

    `fresh` is the availability report this call consumed, if any; it becomes
    the run's reachability. A waiting run redraws its missing seats or its free
    roster on every call and leaves the waiting state once they are filled; five
    hours after the waiting state was persisted it stops, and only a fresh
    availability report prepares it anew (policy contract, `_prepare_again`).
    Once every lens round is consumed, the undecided free round is decided once
    from the run's own history; when it is due, its roster is drawn from fresh
    reachability (`_draw_free_round`).
    """
    lenses_run = state["lenses_run"]
    if fresh is not None:
        earlier = lenses_run.get("availability")
        if earlier is not None:
            lenses_run.setdefault("availability_earlier", []).append(earlier)
        lenses_run["availability"] = {
            "checked_at": fresh.get("checked_at"),
            "reachable": sorted(str(model) for model in fresh.get("reachable") or []),
            "failed": dict(fresh.get("failed") or {}),
        }
    if stage2_review_lenses.waiting_stop_due(lenses_run, clock_now().utc.timestamp()):
        if fresh is None:
            raise Refused(
                "the focused run's waiting state is older than five hours; the run stopped and a fresh "
                "preparation is required before it continues: " + _prepare_again(change) + "."
            )
        lenses_run["waiting_since"] = None
        print("review-loop: the stopped run is prepared anew from the fresh availability report", file=sys.stderr)
    changed = fresh is not None
    if lenses_run.get("waiting_since") is not None or fresh is not None:
        still = _redraw_waiting_lenses(root, change, state)
        changed = True
        if still:
            if lenses_run.get("waiting_since") is None:
                lenses_run["waiting_since"] = clock_now().utc.timestamp()
            persist_run_state(change, state, root)
            raise Refused(
                "no reachable candidate for the lens(es) "
                + ", ".join(still)
                + "; the run keeps its waiting state, every later call draws the missing seats again, and the "
                "run stops five hours after the waiting state was persisted."
            )
    consumed = set(state["consumed"])
    ordered = lens_order(lenses_run)
    lens_keys_done = bool(ordered) and all(f"lens:{lens_id}" in consumed for lens_id in ordered)
    free_round = lenses_run.get("free_round") or {}
    if free_round.get("scheduled") is None and lens_keys_done:
        frozen = lenses_run["frozen_policy"]
        plan = lenses_run.get("plan") or {}
        evidence = _lens_state_for_decision(lenses_run, history, floor)
        # Each lens's observation, for the seats that served it, stays with the
        # run: the decision and its evidence are read back, never recomputed (criterion 8).
        lenses_run["observations"] = {
            lens_id: lens.get("panel") for lens_id, lens in evidence["rounds"]["focused"]["lenses"].items()
        }
        due = stage2_review_lenses.free_round_due(
            evidence, frozen, str(plan.get("class") or ""), text_only=bool(plan.get("text_only"))
        )
        lenses_run["free_round"] = {"scheduled": bool(due), "seats": [], "shortfall": None}
        changed = True
    free_round = lenses_run.get("free_round") or {}
    if free_round.get("scheduled") and not free_round.get("seats") and lens_keys_done:
        _draw_free_round(root, change, state, fresh)
        changed = True
    if changed:
        persist_run_state(change, state, root)


def _fresh_run_state(root: Path, change: str, availability_reported: str | None) -> tuple[dict, bool]:
    """The snapshot of a run that has none, and whether it consumed an availability receipt.

    Only the central `review_loop` declaration starts a run: a missing,
    malformed or contradictory declaration refuses before any model call
    (criterion 5), never falling back to the legacy ladder, which remains
    solely for snapshots that already exist (spec, Boundary). The start checks
    of `stage2_review_start` come first: an endpoint the declaration does not
    clear refuses, and a skipped paid model is named (decisions.md#Q-47).
    """
    import stage2_review_start

    stage2_review_start.check_start(root, sys.modules[__name__])
    try:
        policy = stage2_review_policy.load_policy(root)
    except stage2_review_policy.PolicyRefused as error:
        raise Refused(f"the central review declaration is invalid; no call is started: {error}") from None
    if policy is None:
        raise Refused("the central review declaration review_loop is missing; no call is started.")
    import stage2_availability

    reported = None
    receipt_taken = False
    if stage2_availability.settings(root, sys.modules[__name__]) is not None:
        receipt = stage2_availability.consume(root, change, availability_reported, sys.modules[__name__])
        reported = receipt["availability"]
        receipt_taken = True
    require_pi()
    return _focused_snapshot(root, change, policy, reported), receipt_taken


@capture_terms_warnings()
def review_loop(root: Path, change: str, availability_reported: str | None = None) -> None:
    """One round of phase 4b, until clean or a consumed ladder names the next step (ADR 0021).

    A fresh run discovers its free members through a forced live refresh and
    pins the stage snapshot; every later call takes the run's next unconsumed
    stage. The stops come before any stage: undecided or evidence-incomplete
    rows first, then a clean previous round, then the repair brake (two
    consecutive rounds whose accepted findings all begin `fix-r`), then spent
    stages - none reset by a release or an edited configuration (ADR 0021,
    decision 9). A spent ladder with a completed round since the last restart
    starts nothing: it prints `next: repair <change>` while a taken row of that
    run awaits its repair and `next: review <change>` otherwise, publishes the
    same instruction to `next.json`, and exits 0; a spent run without a
    completed round refuses. One call completes one round; a swarm's members
    run concurrently and merge into one heading and one id series; an attempt
    whose every member failed completes no round and consumes no stage.
    """
    # The previous instruction is stale from the moment this call starts, whatever it reports.
    drop_next_step(root, change)
    record = read_record(change, root)
    # A taken row without its `Broke a test` mark waits for a repair, not for a decision: it holds the
    # loop as before, except on a consumed ladder, which names `repair` (next-step rule).
    awaiting_repair: str | None = None
    findings_text = ""
    findings_path = folder_of(root, change) / "findings.md"
    if findings_path.exists():
        findings_text = findings_path.read_text(encoding="utf-8")
    refusal = origin_refusal(record, findings_text)
    if refusal:
        raise Refused(refusal)
    if record is not None:
        refusal = released_overlap_refusal(record, findings_text)
        if refusal:
            raise Refused(refusal)
    if record is None:
        refusal = lost_record_refusal(change, root, findings_text)
        if refusal:
            raise Refused(refusal)
    # The snapshot before the stops: a released block without the runner's snapshot is refused here,
    # never read as a finished run (DL-A-2 of the deep review).
    state = None if restarted_fresh(record, findings_text) else read_state(record, findings_text)
    focused_pending = _focused_lenses_pending(state)
    if record is not None and not focused_pending:
        awaiting_repair = taken_awaiting_refusal(record_rows(record), "decide them first")
    # After a maintainer's restart the stops read only the rounds that followed it (restart amendment).
    floor = restart_floor(findings_text)
    history = {number: rows for number, rows in history_rounds(record, findings_text).items() if number > floor}
    for rows in history.values():
        if not focused_pending:
            awaiting_repair = taken_awaiting_refusal(rows, "decide them first") or awaiting_repair
    # A round that found nothing has a heading but no row: it is counted by its heading.
    last = max(max(history, default=0), rounds_run(record, findings_text))
    if last > floor:
        if (
            clean_round(history.get(last, []), last)
            and not round_was_cut(record, last, findings_text)
            and not _focused_round_pending(state)
        ):
            raise CleanStop(f"round {last} was clean: every row was decided and none accepted; the loop stops.")
        if (
            not focused_pending
            and last in history
            and last - 1 in history
            and fix_r_only(history[last], last)
            and fix_r_only(history[last - 1], last - 1)
        ):
            raise Refused(
                f"rounds {last - 1} and {last} accepted only findings whose Origin begins `fix-r`; "
                "the repair brake stops the loop; the maintainer decides what continues."
            )
    # Warn before admission and leak checks can refuse a call, including saved runs.
    for warning in retain_terms_warnings(terms_warnings(endpoint_entry(root))):
        print(f"review-loop: Notice: {warning}.", file=sys.stderr)
    receipt_taken = False
    if state is None:
        # One choke point for a run without a snapshot - a fresh run and a run after the maintainer's
        # restart alike: it takes the focused policy or refuses; no legacy ladder starts here.
        state, receipt_taken = _fresh_run_state(root, change, availability_reported)
    if state is not None and isinstance(state.get("lenses_run"), dict):
        # Every invocation of a focused run reads its frozen policy, never the
        # central file; a frozen copy that no longer hashes to the digest pinned
        # at preparation refuses before any stage (criterion 6).
        frozen_policy = state["lenses_run"].get("frozen_policy")
        try:
            frozen_digest = stage2_review_policy.policy_digest(frozen_policy) if isinstance(frozen_policy, dict) else ""
        except (TypeError, ValueError):
            frozen_digest = ""
        drift = stage2_review_lenses.resume_problems(state["lenses_run"], frozen_digest)
        if drift:
            raise Refused(f"{'; '.join(drift)}. No reviewer was called; the maintainer decides how the run continues.")
        fresh: dict | None = None
        if availability_reported is not None and not receipt_taken:
            # A focused run with history takes a fresh report for its free round
            # or after the waiting stop (criteria 17 and 25); the snapshot stays.
            import stage2_availability

            receipt = stage2_availability.consume(root, change, availability_reported, sys.modules[__name__])
            fresh = receipt["availability"]
            receipt_taken = True
        _guard_focused_run(root, change, state, history, floor, fresh)
    while True:
        stage = next_stage(state)
        free_input = None
        free_cut: str | None = None
        if stage is not None and stage["kind"] == "free":
            # The legacy free swarm reviews the implementation source diff
            # alone, within its own bounds; a change with no implementation
            # diff skips the stage instead of spending its seats.
            free_input, free_cut = free_diff(root)
            if not free_input.strip():
                state["free"]["skipped"] = "free stage skipped: no implementation source diff"
                print(f"review-loop: {state['free']['skipped']}")
                stage = next_stage(state)
        elif stage is not None and stage["kind"] == "free-round":
            # The focused run's free second round reviews the whole
            # post-repair change diff (criterion 9, Q-14), without evidence
            # sidecars, bounded by the prompt's own bounds.
            free_input, free_cut = lens_input(change_diff(root)), None
            if not free_input.strip():
                raise Refused("the free round has no whole diff to read: the change diff is empty.")
        if (
            stage is not None
            and stage["kind"] in ("focused", "free-round")
            and state["lenses_run"].get("waiting_since") is not None
        ):
            # A stage is about to run, so the run is no longer waiting; a fresh
            # failure re-persists the waiting state with a new timestamp.
            state["lenses_run"]["waiting_since"] = None
        try:
            declared_entry: dict | None = endpoint_entry(root)
        except Refused:
            declared_entry = None
        consumed_keys = set(state["consumed"])
        spent = last > floor and not any(
            stage_is_eligible(root, declared_entry, state, item)
            for item in stages_of(state)
            if item["key"] not in consumed_keys
        )
        if spent:
            # A consumed ladder names the next step and starts nothing (next-step rule): `repair` while a
            # taken row of this run awaits its repair, `review` once every one is repaired.
            _name_next_step(root, change, state, declared_entry, history)
            return
        if awaiting_repair:
            raise Refused(awaiting_repair)
        passed_notes: list[str] = []
        if declared_entry is not None and stage is not None:
            for candidate in stages_of(state):
                if candidate["key"] in consumed_keys:
                    continue
                if stage_is_eligible(root, declared_entry, state, candidate):
                    stage = candidate
                    break
                for model in candidate["members"]:
                    problem = model_admission_problem(root, declared_entry, model)
                    if problem is not None:
                        print(f"review-loop: passed over {model}: {problem}", file=sys.stderr)
                        passed_notes.append(f"Notice: passed over {model}: {problem}.")
        if stage is None:
            if isinstance(state.get("lenses_run"), dict):
                raise Refused(
                    "every focused stage of this run is consumed; the loop's part is done and the change "
                    "goes to phase 6 (`review`) once its repairs are decided and green."
                )
            message = (
                "every stage of this run is consumed and the last round was not clean; the loop stops and "
                "reports to the maintainer. No model is substituted."
            )
            # A run whose declaration names paid models while its snapshot holds no paid stage would
            # stop without saying why: every reading was excluded at snapshot time (spec criteria 3
            # and 9). Name each exclusion, so the spent run reports the expiry, not a bare stop.
            try:
                entry = endpoint_entry(root)
            except Refused:
                entry = None
            if entry is not None:
                declared = review_members(root, entry)
                paid = state["paid"]
                if declared and not (paid.get("ladder") or paid.get("flash") or paid.get("rungs")):
                    problems = "; ".join(
                        reason
                        for model in dict.fromkeys(declared)
                        if (reason := terms_problem(entry, model)) is not None
                    )
                    if problems:
                        message = (
                            "every stage of this run is consumed and the last round was not clean; no paid "
                            f"model of the declaration is admissible: {problems}. The loop stops and reports "
                            "to the maintainer. No model is substituted."
                        )
            raise Refused(message)
        # The orchestrator decides and repairs before another review (ADR 0021, decision 6): a taken row of
        # this run that no repair has marked `fixed` holds the next round (DL-A-8 of the deep review). Spent
        # stages stop first: there is no next round to hold.
        unrepaired = [
            row[0] for number in sorted(history) for row in history[number] if row[7].lower().startswith("taken")
        ]
        if unrepaired and stage["kind"] != "focused":
            raise Refused(
                f"taken rows are not repaired yet ({', '.join(unrepaired)}); run `repair` and make `make verify` "
                "green before the next round starts."
            )
        try:
            _review_round(
                root,
                change,
                record,
                findings_text,
                state,
                stage,
                free_input,
                free_cut,
                receipt_taken,
                passed_notes=passed_notes,
            )
            return
        except FreeStageUnavailable as dropped:
            # Every free member was rate-limited or unavailable at review size: the run drops the free
            # stage and the next stage takes this call's round; the snapshot written with that round
            # holds the drop, so no later call starts the free members again (bead coding-harness-pj98).
            state["free"]["skipped"] = f"free stage skipped: {dropped}"
            print(f"review-loop: {state['free']['skipped']}")
            if isinstance(state.get("lenses_run"), dict):
                # A focused run has no drop: its free round persists a waiting
                # state through the CallFailed path below, it never loses the stage.
                raise
            if next_stage(state) is None:
                # Without a paid stage the drop has no round to be written with (pre-review row P247-3).
                raise Refused(
                    f"{dropped}; no paid stage of this run is left to take the round, so nothing is written "
                    "and the next call starts the free members again. The maintainer decides what continues."
                ) from None
        except CallFailed:
            # A focused stage or free round whose members all failed persists
            # the waiting state on an existing record: the next invocation
            # resumes without replaying completed seats, and stops five hours
            # after the persistence (policy contract). A first attempt without
            # a record leaves none, as before.
            if (
                stage["kind"] in ("focused", "free-round")
                and isinstance(state.get("lenses_run"), dict)
                and state["lenses_run"].get("waiting_since") is None
                and record is not None
            ):
                state["lenses_run"]["waiting_since"] = clock_now().utc.timestamp()
                persist_run_state(change, state, root)
            raise


def _name_next_step(
    root: Path, change: str, state: dict, entry: dict | None, history: dict[int, list[list[str]]]
) -> None:
    """Report a consumed ladder's next step: diagnostics on standard error, the instruction on standard output.

    `repair` when any round since the last restart holds a taken row no repair has marked `fixed`,
    otherwise `review`. The instruction is published to `next.json` first; when that fails, nothing is
    printed on standard output and the call fails with exit 1. No model starts and no history changes.
    """
    if entry is not None:
        declared = review_members(root, entry)
        paid = state.get("paid") or {}
        if declared and paid and not (paid.get("ladder") or paid.get("flash") or paid.get("rungs")):
            # The declaration names paid models while the snapshot holds no paid stage: the reasons come
            # from the declaration as it stands now, never from the snapshot's time. A focused run has
            # no paid stage by design and stays out of this diagnostic.
            problems = "; ".join(
                reason for model in dict.fromkeys(declared) if (reason := paid_problem(root, entry, model)) is not None
            )
            if problems:
                print(f"review-loop: no paid model of the declaration is admissible: {problems}", file=sys.stderr)
    for model, reason in passed_over_models(root, entry, state):
        print(f"review-loop: passed over {model}: {reason}", file=sys.stderr)
    unrepaired = any(row[7].lower().startswith("taken") for number in sorted(history) for row in history[number])
    verb = "repair" if unrepaired else "review"
    publish_next_step(root, change, verb, "review-loop")
    print(f"next: {verb} {change}")


def _retry_and_substitute(
    root: Path,
    change: str,
    state: dict,
    stage: dict,
    members: list[str],
    answers: dict,
    notes: list[str],
    call_seat: Callable[[str, str], None],
    prompt_for: Callable[[str], str],
    endpoints: dict[str, tuple[str, str, str]],
    prompts: dict[str, str],
    deadline: float,
) -> list[str]:
    """A failed focused or free-round seat: one retry on the same input, then an eligible substitute (criterion 17).

    A seat whose call failed is called once more on its own prompt; a malformed
    answer already had its one second call, and a seat admission passed over is
    not called again. Then the substitutes are tried, each once, on the same
    whole input: seat 1 of a lens takes the lens's substitutes in declared
    order, a challenger is redrawn with a recorded seed from the union of the
    challenger pool and the lens's substitutes, and a free-round seat takes
    `free_substitutes` in declared order. A candidate is eligible when the
    declaration admits it, the run's availability report named it reachable,
    its family is declared, the lens's implementer-family rule holds and, in
    the free round, its family is not seated yet. Every retry, draw, order and
    outcome goes to the round's notes and to the run's `attempts`. Returns the
    substitutes called, for the round's heading and statements.
    """
    lenses_run = state["lenses_run"]
    frozen = lenses_run["frozen_policy"]
    implementers = _implementer_families(root, change, frozen)
    reported = (lenses_run.get("availability") or {}).get("reachable")
    try:
        entry: dict | None = endpoint_entry(root)
    except Refused:
        entry = None
    lens = next((item for item in frozen["lenses"] if item["id"] == stage.get("lens")), None)
    attempts = lenses_run.setdefault("attempts", [])
    used = set(members)
    seated = list(members)
    called: list[str] = []

    def say(note: str) -> None:
        notes.append(note)
        print(f"review-loop: {note}", file=sys.stderr)

    def eligible(model: str, others: list[str]) -> bool:
        if model in used:
            return False
        if entry is not None and model_admission_problem(root, entry, model) is not None:
            return False
        if reported is not None and model not in reported:
            return False
        family = stage2_review_policy.family_of(frozen, model)
        if family is None:
            return False
        seated_families = {stage2_review_policy.family_of(frozen, other) for other in others}
        if stage["kind"] == "free-round" and family in seated_families:
            return False
        return not stage2_review_policy.seat_family_problems(frozen, [*others, model], implementers)

    def run_one(model: str, prompt: str) -> None:
        try:
            call_seat(model, prompt)
        except AdmissionRefused as refusal:
            answers[model] = refusal

    for index, member in enumerate(list(members)):
        failure = answers.get(member)
        if not isinstance(failure, BaseException):
            continue
        log: dict = {
            "lens": stage.get("lens") or stage["key"],
            "seat": member,
            "failure": str(failure),
            "retried": False,
            "seed": None,
            "order": [],
        }
        if not isinstance(failure, MalformedAnswer | AdmissionRefused) and monotonic_now() < deadline:
            say(f"{member} failed: {failure}; retried once on the same input")
            log["retried"] = True
            run_one(member, prompts[member])
            if not isinstance(answers[member], BaseException):
                attempts.append({**log, "substitute": None, "outcome": "the retry answered"})
                continue
            failure = answers[member]
        others = [model for model in seated if model != member]
        if stage["kind"] == "free-round":
            order = [model for model in frozen["free_substitutes"] if eligible(model, others)]
        elif index == 0 or lens is None:
            order = [model for model in (lens or {}).get("substitutes", []) if eligible(model, others)]
        else:
            seed = secrets.randbits(32)
            log["seed"] = seed
            union = dict.fromkeys([*frozen["challenger_pool"], *lens["substitutes"]])
            order = [model for model in union if eligible(model, others)]
            random.Random(f"redraw:{lens['id']}:{seed}").shuffle(order)
        log["order"] = list(order)
        replaced: str | None = None
        for candidate in order:
            if monotonic_now() >= deadline:
                say(f"{member} failed: {failure}; the round time limit expired; no substitute starts")
                break
            used.add(candidate)
            endpoints[candidate] = (OPENCODE, candidate, "max")
            prompts[candidate] = prompt_for(candidate)
            called.append(candidate)
            run_one(candidate, prompts[candidate])
            if isinstance(answers[candidate], BaseException):
                say(f"substitute {candidate} for {member} failed: {answers[candidate]}")
                continue
            replaced = candidate
            break
        if replaced is not None:
            seated[seated.index(member)] = replaced
            drawn = f" (redrawn with seed {log['seed']})" if log["seed"] is not None else ""
            say(f"{member} failed: {failure}; replaced by {replaced}{drawn}")
        else:
            say(f"{member} failed: {failure}; no eligible substitute answered")
        attempts.append({**log, "substitute": replaced, "outcome": "substituted" if replaced else "unfilled"})
    return called


def _resumed_seats(
    state: dict, stage: dict, members: list[str], revision: str
) -> tuple[list[str], dict[str, str], list[str]]:
    """The round's seats with the answers an earlier attempt saved on the same input (criterion 6).

    Returns the members - a saved substitute stands in its failed seat's place -,
    the saved answers by model, and the round's notes. Saved answers of another
    input revision are discarded: one round never mixes revisions.
    """
    lenses_run = state.get("lenses_run")
    store = lenses_run.get("seat_answers") if isinstance(lenses_run, dict) else None
    entry = store.get(stage["key"]) if isinstance(store, dict) else None
    if not isinstance(entry, dict) or not isinstance(entry.get("seats"), dict):
        return members, {}, []
    if entry.get("revision") != revision:
        store.pop(stage["key"], None)
        return (
            members,
            {},
            [
                "Notice: the input changed since an earlier attempt of this round; its saved answers are discarded "
                "and every seat reads the current input."
            ],
        )
    members = list(members)
    saved: dict[str, str] = {}
    for model, item in entry["seats"].items():
        if not isinstance(item, dict) or not isinstance(item.get("answer"), str):
            continue
        replaces = item.get("replaces")
        if model not in members:
            if replaces in members:
                members[members.index(replaces)] = model
            else:
                members.append(model)
        saved[model] = item["answer"]
    if not saved:
        return members, {}, []
    return (
        members,
        saved,
        [
            f"Resumed: {', '.join(saved)} answered in an earlier attempt of this round on the same input; "
            "they are not called again."
        ],
    )


def _save_answered_seats(
    change: str,
    root: Path,
    state: dict,
    stage: dict,
    members: list[str],
    answers: dict,
    revision: str,
) -> list[str]:
    """Save the seats that answered with the run's state before an aborted round ends; returns their names.

    A substitute is saved with the seat it replaces, so the resumed round seats
    it in that place. A write that fails is reported and saves nothing.
    """
    lenses_run = state.get("lenses_run")
    if not isinstance(lenses_run, dict):
        return []
    answered = {model: answers[model] for model in members if isinstance(answers.get(model), str)}
    if not answered:
        return []
    lens_key = stage.get("lens") or stage["key"]
    replaces = {
        item.get("substitute"): item.get("seat")
        for item in lenses_run.get("attempts") or []
        if isinstance(item, dict) and item.get("lens") == lens_key and item.get("substitute")
    }
    store = lenses_run.setdefault("seat_answers", {})
    entry = store.get(stage["key"])
    seats = dict(entry["seats"]) if isinstance(entry, dict) and entry.get("revision") == revision else {}
    for model, answer in answered.items():
        seats[model] = {"answer": answer, "replaces": replaces.get(model)}
    store[stage["key"]] = {"revision": revision, "seats": seats}
    try:
        persist_run_state(change, state, root)
    except OSError as error:
        print(f"review-loop: answered seats not saved ({error}); they are called again", file=sys.stderr)
        return []
    return list(answered)


def _record_round_evidence(
    root: Path,
    lenses_run: dict,
    stage: dict,
    round_number: int,
    source_rows: list[dict],
    calls: list[dict],
) -> None:
    """Keep what one focused or free round produced with the run, in the write that records the round.

    The round's stage, lens, head and day (`round_lens`): the per-lens
    decisions read rows by it, never by round position (criterion 11). Every
    reviewer row with its seat, lens and admission (criterion 7), a free-round
    row with its provenance label (criterion 9's report). Every physical call
    with its outcome and batch time, the unmeasured quantities named
    (criterion 18).
    """
    try:
        head: str | None = _git_output(root, "rev-parse", "HEAD").strip() or None
    except Refused:
        head = None
    lens_name = str(stage.get("lens") or stage["key"])
    if stage["kind"] == "free-round":
        for row in source_rows:
            if row["admitted"]:
                row["provenance"] = stage2_review_lenses.round2_provenance(row, None)
    lenses_run.setdefault("round_lens", {})[str(round_number)] = {
        "stage": stage["key"],
        "lens": lens_name,
        "head": head,
        "date": today(),
    }
    lenses_run.setdefault("rows", []).extend(source_rows)
    lenses_run.setdefault("measurements", []).append(
        {
            "round": round_number,
            "stage": stage["key"],
            "lens": lens_name,
            "call_count": len(calls),
            "calls": list(calls),
            "unmeasured": stage2_review_lenses.measurement_problems({"tokens": None, "verification": None}),
        }
    )


@capture_address_notices()
def _review_round(
    root: Path,
    change: str,
    record: str | None,
    findings_text: str,
    state: dict,
    stage: dict,
    free_input: str | None,
    free_cut: str | None,
    receipt_taken: bool,
    *,
    passed_notes: list[str] | None = None,
) -> None:
    """One round of `review_loop` on its chosen stage: prompts, calls, the written round."""
    round_number = highest_assigned_round(record, findings_text, root=root, change=change) + 1
    members: list[str] = list(stage["members"])
    free = stage["kind"] in ("free", "free-round")
    legacy_free = stage["kind"] == "free"
    cut_note: str | None = None
    # A focused or free-round seat reads the whole diff: above the bound it reads it in chunks,
    # one physical call per chunk, and the seat counts only when every chunk answered
    # (criterion 17 and the spec's chunk detail). The legacy stages keep their cut.
    chunked = stage["kind"] in ("focused", "free-round")
    chunks: list[dict] = []
    expected_units: list[str] = []
    input_revision: str | None = None
    saved: dict[str, str] = {}
    resume_notes: list[str] = []
    if chunked:
        if stage["kind"] == "focused":
            lenses_run = state["lenses_run"]
            if "focused_input" not in lenses_run:
                lenses_run["focused_input"] = lens_input(change_diff(root))
            # An input stored earlier stays as stored; it is filtered where it is consumed.
            whole = lens_input(lenses_run["focused_input"])
        else:
            whole = free_input
        chunks, expected_units = review_diff_chunks(whole or "")
        diff = chunks[0]["text"]
        cut_note = free_cut or None
        input_revision = _input_revision(whole or "", change)
        # The seats an earlier attempt of this round completed on the same input
        # are kept, never called again (criterion 6); a changed input discards them,
        # so one round never mixes revisions.
        members, saved, resume_notes = _resumed_seats(state, stage, members, input_revision)
    elif free:
        diff, cut_note = bounded_review_diff(free_input)
        # The free diff's own bounds cut before the prompt's bound does; both cuts belong to the round.
        cut_note = "; ".join(note for note in (free_cut, cut_note) if note) or None
    else:
        diff, cut_note = paid_review_diff(root)
    multi = len(chunks) > 1
    # The legacy free swarm carries its own static instructions; the focused
    # free round reads the whole diff with the loop's ordinary body — its focus
    # is free, so it carries no lens questions (criterion 9).
    body = "" if legacy_free else (root / "prompts" / "04b-review-loop.md").read_text(encoding="utf-8")
    if stage["kind"] == "free-round" and state.get("lenses_run"):
        body = focused_free_review_body(body)
    prompts: dict[str, str] = {}
    endpoints: dict[str, tuple[str, str, str]] = {}
    calls_measured: list[dict] = []

    def measured_swarm(ctx_: Context, models: list[str], texts: dict[str, str], key_: str, **options):
        """`run_swarm`, with every physical call's outcome and its batch's wall time kept (criterion 18).

        The calls of one batch run in parallel, so each carries the batch's
        time, named as such; the provider reports no tokens, so none are
        invented. A batch that raises is kept as failed calls too.
        """
        started = monotonic_now()
        try:
            result = run_swarm(ctx_, models, texts, key_, **options)
        except BaseException:
            elapsed = round(monotonic_now() - started, 3)
            calls_measured.extend(
                {"model": model, "batch_seconds": elapsed, "tokens": None, "outcome": "failed"} for model in models
            )
            raise
        elapsed = round(monotonic_now() - started, 3)
        for model in models:
            outcome = "failed" if isinstance(result.get(model), BaseException) else "answered"
            calls_measured.append({"model": model, "batch_seconds": elapsed, "tokens": None, "outcome": outcome})
        return result

    def prompt_for(member: str, part: int = 0) -> str:
        head = f"This is round {round_number}; you are `{member}`."
        if legacy_free:
            return free_round_prompt(head, diff)
        text = chunks[part]["text"] if chunked else diff
        if multi:
            head += (
                f" The diff is read in {len(chunks)} parts; this call reads part {part + 1} of {len(chunks)}. "
                "Report findings in this part; every other part is read by its own call."
            )
        if stage["kind"] == "focused":
            frozen = state["lenses_run"]["frozen_policy"]
            lens = next(item for item in frozen["lenses"] if item["id"] == stage["lens"])
            questions = "\n".join(f"- {question['text']}" for question in lens["questions"])
            return "\n\n".join(
                [
                    "You review one defect class. Answer only this lens.\n\n"
                    f"Lens: {lens['id']}\nCheck questions:\n{questions}",
                    focused_review_requirements(frozen),
                    head,
                    MECHANISM_ROW_INSTRUCTIONS,
                    ANSWER_FORMAT,
                    READ_REQUEST,
                    f"## The diff\n\n{text}",
                    READ_REQUEST,
                ]
            )
        # The request comes before the diff and again after it: a long diff would bury it.
        # A focused run's free round states its frozen cap; a legacy stage has no frozen policy.
        lenses_run = state.get("lenses_run")
        requirements = [focused_review_requirements(lenses_run["frozen_policy"])] if lenses_run else []
        return "\n\n".join(
            [
                body.rstrip(),
                *requirements,
                head,
                MECHANISM_ROW_INSTRUCTIONS,
                ANSWER_FORMAT,
                READ_REQUEST,
                f"## The diff\n\n{text}",
                READ_REQUEST,
            ]
        )

    for member in members:
        endpoints[member] = (OPENCODE, member, "max")
        prompts[member] = prompt_for(member)
    pre_refused: dict[str, AdmissionRefused] = {}
    if stage["kind"] in ("paid-swarm", "focused"):
        # A focused seat the declaration no longer admits is passed over with
        # its reason. The other seats run, but every required seat must answer
        # or be replaced before the round can complete (criterion 17).
        try:
            swarm_entry: dict | None = endpoint_entry(root)
        except Refused:
            swarm_entry = None
        if swarm_entry is not None:
            for member in members:
                if member in saved:
                    continue  # it answered already; nothing is called for it
                problem = model_admission_problem(root, swarm_entry, member)
                if problem is not None:
                    pre_refused[member] = AdmissionRefused(problem)
                    print(f"review-loop: passed over {member}: {problem}", file=sys.stderr)
    dispatched = [member for member in members if member not in pre_refused and member not in saved]
    if dispatched:
        preflight_ep = endpoints[dispatched[0]]
    elif stage["kind"] in ("focused", "free-round"):
        # Every seat was passed over (the round fails below) or answered in an earlier attempt.
        preflight_ep = (OPENCODE, members[0], "max")
    else:
        spent_rungs = {k[len("rung:") :] for k in state["consumed"] if k.startswith("rung:")}
        admissible_rung = next(
            (
                m
                for m in state["paid"]["rungs"]
                if m not in spent_rungs and model_admission_problem(root, swarm_entry or {}, m) is None
            ),
            members[0],
        )
        preflight_ep = (OPENCODE, admissible_rung, "max")
    ctx = preflight(root, change, preflight_ep, admission_problem=_free_admission(legacy_free, state))
    ctx.models_store = state["free"].get("models_store")
    # Every member is checked in the parent before any starts; one BLOCK aborts
    # the round without a fallback (criterion 3).
    checked = {
        member: checked_prompt(ctx, endpoints[member], prompts[member], _free_admission(legacy_free, state))
        for member in dispatched
    }
    # A chunked seat's every physical call is leak-checked before any call starts, like its first.
    checked_parts: dict[tuple[str, int, str], object] = {}
    for member in dispatched if multi else []:
        checked_parts[(member, 0, "")] = checked[member]
        for part in range(1, len(chunks)):
            checked_parts[(member, part, "")] = checked_prompt(
                ctx, endpoints[member], prompt_for(member, part), _free_admission(legacy_free, state)
            )
    if ctx.models_store is None and isinstance(state.get("lenses_run"), dict) and dispatched:
        # A focused run pins no catalog in its snapshot: reachability is
        # evaluated per preparation, never frozen (policy contract). Each round
        # refreshes the provider definitions its reviewer calls are assessed
        # against, after every member's leak check and before any call starts.
        ctx.models_store = discover_free(root, allow_empty=True).get("models_store")
    audited = 0
    notes: list[str] = [*(passed_notes or []), *resume_notes]
    for note in resume_notes:
        print(f"review-loop: {note}", file=sys.stderr)
    malformed_blocks: list[str] = []
    answers: dict[str, str | BaseException] = {}
    try:
        key = reviewer_key()
        if not state["consumed"]:
            if state["free"].get("skipped"):
                notes.append(f"Notice: {state['free']['skipped']}.")
            if state["free"].get("dropped"):
                notes.append(f"Notice: free ids dropped: {dropped_notice(state['free']['dropped'])}.")
            for notice in state["free"].get("notices") or []:
                # A same-host path move observed at discovery stays in the
                # round's notes: the move is evidence, not a transient line.
                notes.append(f"Notice: {notice}.")
                print(f"review-loop: {notes[-1]}", file=sys.stderr)
            skipped = skipped_models(root)
            if skipped:
                notes.append(f"Notice: paid models skipped: {'; '.join(skipped)}.")
            gap = unread_catalog_ids(endpoint_entry(root), state["free"])
            if gap:
                notes.append(f"Notice: in the live catalog without a terms reading: {', '.join(gap)}.")
                print(f"review-loop: {notes[-1]}", file=sys.stderr)
        if stage["kind"] in ("paid-swarm", "paid") and not any(
            key == "flash" or key.startswith("rung:") for key in state["consumed"]
        ):
            entry = endpoint_entry(root)
            if stage["kind"] == "paid-swarm":
                notice = cheapest_notice(entry, state["paid"]["ladder"], members)
                if notice:
                    notes.append(f"Notice: {notice}.")
            missing = unvalued_models(entry, state["paid"]["ladder"])
            if missing:
                notes.append(f"Notice: no anfragen_5h declared, ordered last: {', '.join(missing)}.")
            for note in notes:
                print(f"review-loop: {note}", file=sys.stderr)
        # Terms are evaluated on every round, fresh, legacy or resumed ([DETAIL],
        # 2026-10-26): review_loop prints advance notice before admission checks.
        # Keep current warnings in the round notes too, so the record and the
        # released findings carry them. A warning neither admits nor refuses a member.
        for warning in retain_terms_warnings(terms_warnings(endpoint_entry(root))):
            notes.append(f"Notice: {warning}.")
        # Expiry once more, immediately before the launch: a member whose terms
        # expired after the batch checks above refuses the round here, without a
        # call and without touching the run's history (spec criterion 5). A
        # focused round checked its seats at round start instead: an
        # unadmitted seat was passed over there, so one stale challenger never
        # blocks the lens's other seat.
        if not free and stage["kind"] != "focused":
            entry = endpoint_entry(root)
            for member in dispatched:
                problem = terms_problem(entry, member)
                if problem:
                    raise Refused(problem)
        # Audit only after the final admission check allows the initial dispatch.
        if not ctx.findings.exists():
            ctx.findings.write_text(findings_header(ctx, producer_for(preflight_ep)), encoding="utf-8")
        for member in dispatched if not multi else []:
            append(ctx.findings, call_line("review-loop", endpoints[member], checked[member]))
            audited += 1
        # One deadline for the round: a replacement must live inside it, or a round could take a member
        # limit per call (R-8 of the review-swarm review).
        deadline = monotonic_now() + REVIEWER_MINUTES * 60
        answers.update(pre_refused)
        answers.update(saved)

        def run_parts(models: list[str], suffix: str = "") -> dict[str, str | BaseException]:
            """Each seat reads every chunk in its own physical call; a seat answers only when all chunks did.

            Each call is checked (once, cached) and audited immediately before it starts; a seat whose
            chunk fails stops there and keeps that chunk's failure as its outcome, so it is never
            counted clean. The answered chunks' rows merge into one seat answer; the coverage of every
            seat goes to the run's `chunk_coverage` with its input revision.
            """
            nonlocal audited
            admission = _free_admission(legacy_free, state)
            alive = list(models)
            got: dict[str, list[str]] = {model: [] for model in models}
            outcome: dict[str, str | BaseException] = {}
            read: dict[str, list[dict]] = {model: [] for model in models}
            for part, chunk in enumerate(chunks):
                texts = {model: prompt_for(model, part) + suffix for model in alive}
                for model in list(alive):
                    cache = (model, part, suffix)
                    if cache not in checked_parts:
                        try:
                            checked_parts[cache] = checked_prompt(ctx, endpoints[model], texts[model], admission)
                        except AdmissionRefused as refusal:
                            outcome[model] = refusal
                            alive.remove(model)
                            continue
                    append(ctx.findings, call_line("review-loop", endpoints[model], checked_parts[cache]))
                    audited += 1
                if not alive:
                    break
                label = f"part {part + 1} of {len(chunks)}"
                answered = measured_swarm(
                    ctx, alive, {model: texts[model] for model in alive}, key, free=legacy_free, deadline=deadline
                )
                for model in list(alive):
                    answer = answered[model]
                    failed = isinstance(answer, BaseException)
                    status = "failed" if failed else "done"
                    read[model].append({"label": label, "files": chunk["units"], "status": status})
                    if failed:
                        notes.append(f"{model} failed on {label} of the diff: {answer}; the seat did not read it all")
                        print(f"review-loop: {notes[-1]}", file=sys.stderr)
                        outcome[model] = answer
                        alive.remove(model)
                    else:
                        got[model].append(answer)
            coverage = state["lenses_run"].setdefault("chunk_coverage", [])
            for model in models:
                coverage[:] = [
                    item
                    for item in coverage
                    if (item.get("round"), item.get("stage"), item.get("seat")) != (round_number, stage["key"], model)
                ]
                problems = stage2_review_lenses.chunk_coverage_problems(read[model], expected_units)
                if model not in outcome:
                    if problems:
                        outcome[model] = CallFailed("; ".join(problems))
                    else:
                        found = [answer for answer in got[model] if answer.strip() != "No finding."]
                        outcome[model] = "\n\n".join(found) if found else "No finding."
                coverage.append(
                    {
                        "round": round_number,
                        "stage": stage["key"],
                        "seat": model,
                        "revision": state["lenses_run"].get("revision"),
                        "parts": read[model],
                        "complete": not problems and not isinstance(outcome[model], BaseException),
                    }
                )
            return outcome

        if multi:
            notes.append(
                f"The diff is read in {len(chunks)} parts of at most {REVIEW_DIFF_MAX_LINES} lines each; "
                "a seat counts only when every part answered."
            )
        if dispatched and multi:
            answers.update(run_parts(dispatched))
        elif dispatched:
            answers.update(
                measured_swarm(
                    ctx,
                    dispatched,
                    {m: prompts[m] for m in dispatched},
                    key,
                    free=legacy_free,
                    deadline=deadline,
                )
            )
        replaced: list[str] = []

        def ask_malformed_again(member: str) -> None:
            """Retry each initial or replacement member once, before replacing a failure."""
            nonlocal audited
            first = answers[member]
            if not isinstance(first, MalformedAnswer):
                return

            def expired() -> bool:
                if monotonic_now() < deadline:
                    return False
                notes.append(f"{member} failed: {first}; the round time limit expired; no second call starts")
                print(f"review-loop: {notes[-1]}", file=sys.stderr)
                return True

            if expired():
                return
            if multi:
                # A chunked seat is asked again on every chunk with the same reminder: the seat still
                # answers only when all its chunks answered.
                notes.append(f"{member} was asked again with the format reminder: the first answer was malformed")
                print(f"review-loop: {notes[-1]}", file=sys.stderr)
                malformed_blocks.append(
                    f"From {member}:\n\n{member}'s first answer, which was not in the required format:\n\n"
                    f"{NOT_ROWS_NOTE}\n\n{quote_reviewer(first.answer.strip())}"
                )
                answers.update(run_parts([member], "\n\n" + FORMAT_REMINDER + "\n\n" + ANSWER_FORMAT))
                second = answers[member]
                if isinstance(second, MalformedAnswer):
                    malformed_blocks.append(
                        f"From {member}:\n\n{member}'s second answer, which was not in the required format:\n\n"
                        f"{NOT_ROWS_NOTE}\n\n{quote_reviewer(second.answer.strip())}"
                    )
                return
            retry_prompt = "\n\n".join([prompts[member], FORMAT_REMINDER, ANSWER_FORMAT])
            checked_retry = checked_prompt(ctx, endpoints[member], retry_prompt, _free_admission(legacy_free, state))
            # Checking the prompt must neither claim a call nor buy extra round time.
            if expired():
                return
            append(ctx.findings, call_line("review-loop", endpoints[member], checked_retry))
            audited += 1
            notes.append(f"{member} was asked again with the format reminder: the first answer was malformed")
            print(f"review-loop: {notes[-1]}", file=sys.stderr)
            malformed_blocks.append(
                f"From {member}:\n\n{member}'s first answer, which was not in the required format:\n\n"
                f"{NOT_ROWS_NOTE}\n\n{quote_reviewer(first.answer.strip())}"
            )
            answers.update(
                measured_swarm(ctx, [member], {member: retry_prompt}, key, free=legacy_free, deadline=deadline)
            )
            second = answers[member]
            if isinstance(second, MalformedAnswer):
                malformed_blocks.append(
                    f"From {member}:\n\n{member}'s second answer, which was not in the required format:\n\n"
                    f"{NOT_ROWS_NOTE}\n\n"
                    f"{quote_reviewer(second.answer.strip())}"
                )

        def call_seat(model: str, prompt: str) -> None:
            """One checked, audited call of one seat on its prompt; its answer or failure lands in `answers`.

            A chunked seat reads every chunk of the same whole input instead, one call per chunk.
            """
            nonlocal audited
            if multi:
                answers.update(run_parts([model]))
                return
            checked[model] = checked_prompt(ctx, endpoints[model], prompt, _free_admission(legacy_free, state))
            append(ctx.findings, call_line("review-loop", endpoints[model], checked[model]))
            audited += 1
            answers.update(measured_swarm(ctx, [model], {model: prompt}, key, free=False, deadline=deadline))

        for member in members:
            ask_malformed_again(member)
        if stage["kind"] in ("focused", "free-round"):
            members = members + _retry_and_substitute(
                root,
                change,
                state,
                stage,
                members,
                answers,
                notes,
                call_seat,
                prompt_for,
                endpoints,
                prompts,
                deadline,
            )
        if stage["kind"] == "paid-swarm":
            # A failed Flash member is replaced by the cheapest admitted ladder model
            # not in this round and not consumed, on the same paid prompt; each model
            # at most once, until one answers or the ladder is spent (Q-13).
            used = set(members)
            spent = {key_[len("rung:") :] for key_ in state["consumed"] if key_.startswith("rung:")}
            reasons: dict[str, str] = {}
            for member in list(members):
                current = member
                while isinstance(answers[current], BaseException):
                    reasons[current] = str(answers[current])
                    if monotonic_now() >= deadline:
                        notes.append(
                            f"{current} failed: {reasons[current]}; the round time limit expired; no replacement starts"
                        )
                        print(f"review-loop: {notes[-1]}", file=sys.stderr)
                        break
                    options = [m for m in state["paid"]["rungs"] if m not in used and m not in spent]
                    if not options:
                        notes.append(f"{current} failed: {reasons[current]}; no replacement is left on the ladder")
                        print(f"review-loop: {notes[-1]}", file=sys.stderr)
                        break
                    nxt = options[0]
                    used.add(nxt)
                    endpoints[nxt] = (OPENCODE, nxt, "max")
                    prompts[nxt] = prompt_for(nxt)
                    try:
                        checked[nxt] = checked_prompt(ctx, endpoints[nxt], prompts[nxt], None)
                    except AdmissionRefused as refusal:
                        # A rung the declaration now refuses is named and passed over: the members' answers
                        # stand, and the rung is neither called nor consumed (DL-B-1 of the loop's deep review).
                        notes.append(f"{nxt} not admitted: {refusal}")
                        print(f"review-loop: {notes[-1]}", file=sys.stderr)
                        continue
                    if monotonic_now() >= deadline:
                        # The leak check can outlast the round: a replacement that cannot start writes no
                        # call line and is not consumed (DL-B-10).
                        notes.append(
                            f"{current} failed: {reasons[current]}; the round time limit expired; no replacement starts"
                        )
                        print(f"review-loop: {notes[-1]}", file=sys.stderr)
                        break
                    notes.append(f"{current} failed: {reasons[current]}; replaced by {nxt}")
                    print(f"review-loop: {notes[-1]}", file=sys.stderr)
                    append(ctx.findings, call_line("review-loop", endpoints[nxt], checked[nxt]))
                    audited += 1
                    answers.update(measured_swarm(ctx, [nxt], prompts, key, free=False, deadline=deadline))
                    if isinstance(answers[nxt], NotStarted):
                        notes.append(f"{nxt} did not start: {answers[nxt]}; it is not consumed")
                        print(f"review-loop: {notes[-1]}", file=sys.stderr)
                        break
                    replaced.append(nxt)
                    ask_malformed_again(nxt)
                    current = nxt
            members = [*members, *replaced]
        succeeded = [member for member in members if not isinstance(answers[member], BaseException)]
        if stage["kind"] == "free" and not succeeded and all(rate_limited(answers[member]) for member in members):
            raise FreeStageUnavailable(
                "every free member was rate-limited or unavailable: "
                + "; ".join(f"{member} failed: {answers[member]}" for member in members)
            )
        if not succeeded:
            raise CallFailed("; ".join(f"{member} failed: {answers[member]}" for member in members))
        if stage["kind"] in ("focused", "free-round") and len(succeeded) < len(stage["members"]):
            raise CallFailed("required review seats remain unfilled; the round waits for replacements")
        if stage["kind"] in ("focused", "free-round"):
            seat_results = [{"status": "done", "rows": parse_rows(answers[member])[0]} for member in succeeded]
            shared = stage2_review_lenses.shared_answer_problems(seat_results)
            if shared:
                # Shared answers are no evidence: none is saved for a resume, or every later call would
                # replay them and refuse again without asking a seat (criteria 2 and 6).
                for member in succeeded:
                    answers.pop(member, None)
                if (state["lenses_run"].get("seat_answers") or {}).pop(stage["key"], None) is not None:
                    persist_run_state(change, state, root)
                raise Refused("; ".join(shared) + "; the answers are not kept and the next call asks the seats again")
        numbered: list[list[str]] = []
        statements: list[str] = []
        reviewer_blocks: list[tuple[str, str]] = []
        # Every reviewer row the round produced, admitted or not, with its seat
        # and its lens: the run keeps them for triage and grouping (criterion 7).
        source_rows: list[dict] = []
        lens_name = str(stage.get("lens") or stage["key"])
        for member in members:
            outcome = answers[member]
            if isinstance(outcome, BaseException):
                # A replaced member's failure is already stated with its replacement.
                if stage["kind"] != "paid-swarm":
                    statements.append(f"{member} failed: {outcome}")
                continue
            widened: list[str] = []
            rows, rest = parse_rows(outcome, notes=widened)
            not_admitted: list[tuple[list[str], str]] = []
            if stage["kind"] in ("focused", "free-round"):
                # The answer form of the focused loop (criteria 27 and 28): a row
                # without file and line, or a MINOR beyond the frozen cap, is not
                # admitted - reported with its reason, never sent to triage.
                rows, not_admitted = stage2_review_lenses.admit_loop_rows(
                    rows, state["lenses_run"]["frozen_policy"]["finding_cap"]
                )
                for raw, why in not_admitted:
                    statements.append(
                        f"{member}'s row {raw[0]} was not admitted ({why}): "
                        + " · ".join(cell.replace("\n", " ") for cell in raw[1:])
                    )
                    source_rows.append(
                        stage2_review_lenses.source_row(
                            ident=None,
                            round_number=round_number,
                            stage=stage["key"],
                            lens=lens_name,
                            seat=member,
                            cells=raw,
                            reason=why,
                        )
                    )
            member_rows = []
            for row in rows:
                ident = f"L{round_number}-{len(numbered) + 1}"
                numbered.append([ident, *row[1:], member, "", ""])
                member_rows.append(numbered[-1])
                if stage["kind"] in ("focused", "free-round"):
                    source_rows.append(
                        stage2_review_lenses.source_row(
                            ident=ident,
                            round_number=round_number,
                            stage=stage["key"],
                            lens=lens_name,
                            seat=member,
                            cells=row,
                        )
                    )
            if rows:
                statements.append(render_table(ROW_COLUMNS, member_rows))
                if widened:
                    # A row that needed the widening may have been widened by an unescaped `|` before the
                    # finding: the row is kept as it came, and the round says that its columns may have moved
                    # (R-25 of the review-swarm review).
                    statements.append(
                        f"{member} wrote {len(widened)} row(s) with more than six cells; the cells after the "
                        "fifth were joined into the finding, so an unescaped `|` before it moves the columns."
                    )
            elif not_admitted:
                statements.append(f"{member} reported no admitted finding.")
            elif any(split_row(line) is not None for line in rest.splitlines()):
                statements.append(
                    f"{member} answered in table lines that are not six-cell rows; they are kept as they came."
                )
            else:
                statements.append(f"{member} reported no finding.")
            # An answer with no row is kept whole, blank lines included; beside rows, what is not a row.
            kept = rest if rows else outcome
            if kept.strip():
                reviewer_blocks.append((member, kept.strip()))
        # A mechanism an earlier round of this change already named is reported, against the
        # pre-round findings and record only (spec, criterion 8); the round text stays as it was.
        for notice in returning_mechanism_notices(numbered, findings_text, record):
            print(f"review-loop: {notice}")
            notes.append(notice)
        if cut_note:
            statements.append(
                f"{CUT_LINE} {cut_note}. A clean answer over a cut diff does not end the loop; the rest of "
                "the change needs a round of its own."
            )
        # Include warnings emitted at dispatch, including retries/replacements
        # that crossed UTC midnight after the round's earlier terms checks.
        for warning in retain_terms_warnings([]):
            note = f"Notice: {warning}."
            if note not in notes:
                notes.append(note)
        for notice in retain_address_notices([]):
            notes.append(f"Address notice: {notice}")
        parts = [f"## Round {round_number} — {', '.join(members)}, {today()}", *notes, *statements]
        for member, block in reviewer_blocks:
            # The runner's line names whose words follow (DL-B-3); the note stays the switch `_record_lines` reads.
            parts.append(f"From {member}:\n\n{NOT_ROWS_NOTE}\n\n{quote_reviewer(block)}")
        parts.extend(malformed_blocks)
        path = record_dir(change, root) / "loop.md"
        # A continued run after a release starts a fresh record: `write_round` writes its heading and the
        # run's snapshot line with the round, in one write.
        # A replacement is consumed too: it is no later rung. Both land in the same write as the round.
        if stage["kind"] == "focused":
            state["lenses_run"]["lens"][stage["lens"]]["answered_seats"] = succeeded
        if stage["kind"] in ("focused", "free-round"):
            _record_round_evidence(root, state["lenses_run"], stage, round_number, source_rows, calls_measured)
        if chunked:
            # The round is written whole: the saved seats of its earlier attempts are spent with it.
            (state["lenses_run"].get("seat_answers") or {}).pop(stage["key"], None)
        state["consumed"] = [*state["consumed"], *(f"rung:{model}" for model in replaced), stage["key"]]
        write_round(change, "\n\n".join(parts), state, root)
    except BaseException:
        for notice in retain_address_notices([]):
            note = f"Address notice: {notice}"
            if note not in notes:
                notes.append(note)
        if chunked and input_revision is not None:
            # The seats that answered before the round ended are saved with the
            # run's state, so the next invocation calls only the missing seats
            # (criterion 6).
            kept = _save_answered_seats(change, root, state, stage, members, answers, input_revision)
            if kept:
                notes.append(
                    f"The answers of {', '.join(kept)} are saved with the run; the next call resumes this round "
                    "on the same input without calling them again."
                )
        if audited:
            # The calls above wrote no round: say so in findings.md, so their audit lines read as an
            # attempt that consumed nothing and not as a lost record (DL-A-6 of the deep review).
            # This bookkeeping also follows Refused: an explicit exception to runner review R-4's
            # no-write-after-refusal rule. It accounts only for this attempt's already-written audit
            # calls; without it, a refused replacement would make the permitted retry look lost.
            with contextlib.suppress(OSError):
                append(
                    ctx.findings,
                    f"{NO_ROUND_KEY}{today()} — no round was written; the review-loop calls above consumed no stage; "
                    f"audit calls: {audited}"
                    + ("\n\n" + "\n\n".join([*notes, *malformed_blocks]) if notes or malformed_blocks else ""),
                )
        raise
    if receipt_taken:
        import stage2_availability

        stage2_availability.spend(root, change, sys.modules[__name__])
    print(
        f"review-loop: round {round_number} written to {path}: {len(numbered)} rows "
        f"from {len(succeeded)} of {len(members)} members"
    )


def _free_admission(free: bool, state: dict) -> Callable[[Path, str], str | None] | None:
    """The free class's admission check, or None for the paid stages' strict declaration."""
    if not free:
        return None
    return lambda root_, model: free_admission_problem(root_, model, state["free"]["selected"])


def probe(root: Path, change: str) -> None:
    """The compatibility probe: every discovered free member and every eligible paid model, once each.

    The calls measure
    whether the ids are accepted at the address the one record admits
    (`model-endpoints.yaml`'s `opencode-go` `adresse`, through `stage2_go`): a
    different path on the recorded host runs on with a notice, a foreign
    destination is refused before its call. The pinned Pi is checked once
    before the first call; the free members come from a forced live refresh
    and its listing, and each free call runs through the free path - no tools,
    the implementation diff as its only content - while every paid call keeps
    the read tools. Each call is recorded in the change's findings: a free
    call's line is appended there directly and a paid call's line through
    `begin_call`; each id and the answer's first line are printed for the pull
    request body, and skipped paid models are named.
    A failed member is reported without stopping later checks; the final
    summary lists answered and failed members and any failure makes the probe
    exit nonzero (spec, criterion 14). No second address, no substituted model.
    """
    folder_of(root, change)
    key = reviewer_key()
    problem = entry_problem(root, OPENCODE)
    if problem:
        raise Refused(problem)
    require_pi()
    free = discover_free(root, allow_empty=True)
    discovery = free
    diff, _cut = free_diff(root)
    if not free["selected"]:
        # The probe measures the ids the declaration admits; a free rule that selects nothing is a
        # finding about the catalog, not a reason to skip the paid ids (R-27 of the review-swarm review).
        print("probe: free stage skipped: the live catalog holds no model for the free rule")
    answered: list[str] = []
    failed: list[str] = []

    def check_member(ctx: Context, model: str, prompt: str, *, free: bool = False) -> None:
        # Declaration and leak checks stay outside this handler. A member's
        # refused destination, like a failed call, must not skip valid peers.
        ctx.models_store = discovery.get("models_store")
        try:
            answer = run_reviewer(ctx, model, prompt, key, free=free)
        except (CallFailed, Refused) as error:
            print(f"probe: {model} failed: {scrub(str(error), key)}")
            failed.append(model)
            return
        first = answer.strip().splitlines()[0]
        print(f"probe: {model} · {scrub(first, key)}")
        answered.append(model)

    if not diff.strip():
        print("probe: free stage skipped: no implementation source diff")
    for model in free["selected"] if diff.strip() else []:
        endpoint = (OPENCODE, model, "max")
        ctx = preflight(root, change, endpoint, admission_problem=_free_admission(True, {"free": free}))
        prompt = "\n\n".join(
            [
                "Compatibility probe of this repository's stage-2 runner, free class. Answer in one short "
                "line: name the model id you answer as.",
                f"You are `{model}`.",
                ANSWER_FORMAT,
                f"## The implementation diff\n\n{diff}",
            ]
        )
        result = checked_prompt(ctx, endpoint, prompt, _free_admission(True, {"free": free}))
        if not ctx.findings.exists():
            ctx.findings.write_text(findings_header(ctx, producer_for(endpoint)), encoding="utf-8")
        append(ctx.findings, call_line("probe", endpoint, result))
        check_member(ctx, model, prompt, free=True)
    for model in ladder(root):
        endpoint = (OPENCODE, model, "max")
        ctx = preflight(root, change, endpoint)
        prompt = "\n\n".join(
            [
                "Compatibility probe of this repository's stage-2 runner. Answer in one short line: "
                "name the model id you answer as.",
                READ_REQUEST,
            ]
        )
        begin_call(ctx, "probe", endpoint, prompt)
        check_member(ctx, model, prompt)
    skipped = skipped_models(root)
    if skipped:
        print(f"probe: paid models skipped: {'; '.join(skipped)}")
    print(f"probe: {len(answered)} members answered: {', '.join(answered) or 'none'}")
    print(f"probe: {len(failed)} members failed: {', '.join(failed) or 'none'}")
    if failed:
        raise CallFailed(f"probe: {len(failed)} members failed: {', '.join(failed)}")


# ---------------------------------------------------------------------------
# The ask rule on `codex`, and the entry point
# ---------------------------------------------------------------------------


def codex_rule_problems(settings: dict) -> list[str]:
    """What keeps Claude Code from asking before a bare `codex`; empty when it asks."""
    permissions = settings.get("permissions") or {}
    rule, reason = CODEX_ASK_RULE
    found = []
    if rule not in (permissions.get("ask") or []):
        found.append(f".claude/settings.json lacks the ask rule {rule} - {reason}")
    for kind in ("deny", "allow"):
        for other in permissions.get(kind) or []:
            if merge_guard.covers(other, "Bash(codex exec x)"):
                found.append(f".claude/settings.json has the {kind} rule {other}, which covers a bare codex call")
    return found


def session(root: Path, change: str, model: str | None, handover: str | None) -> None:
    """One checked interactive session in the change's own Terminal window."""
    import stage2_session

    stage2_session.run(root, change, model or "", handover, sys.modules[__name__])


VERBS = {
    "explore": explore,
    "draft": draft,
    "implement": implement,
    "repair": repair,
    "triage": triage,
    "spec-review": spec_review,
    "review-loop": review_loop,
    "release-loop": release_loop,
    "review": review,
    "probe": probe,
    "prepare-loop": prepare_loop,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    parser.add_argument(
        "verb", nargs="?", default="", help="the runner verb (`--spec-review-inventory` runs without one)"
    )
    parser.add_argument("change", nargs="?", default="", help="folder name under plans/changes/")
    parser.add_argument(
        "row_status",
        nargs="?",
        default=None,
        metavar="ROW=STATUS",
        help=(
            "triage only: the loop row and its new status, e.g. 'L1-1=taken — not a test'; "
            "refuses ordinary taken for test-only locations: use taken — not a test — <reason>"
        ),
    )
    parser.add_argument(
        "reason_text",
        nargs="?",
        default=None,
        metavar="REASON",
        help=(
            "triage only: the decision's own single-line reason; "
            "the Broke a test proof mark stays the runner's; triage supplies no repair evidence"
        ),
    )
    parser.add_argument(
        "--origin",
        default=None,
        metavar="VALUE",
        help="triage only: the Origin of a taken row, `base` or `fix-r<N>`",
    )
    parser.add_argument(
        "--stage2-off",
        default=None,
        metavar="REASON",
        help="use the Stage-1 route for explore, implement or repair and record the reason",
    )
    parser.add_argument(
        "--model",
        default=None,
        help="session only: the model id, exactly as model-endpoints.yaml lists it",
    )
    parser.add_argument(
        "--class",
        dest="klass",
        default=None,
        choices=CLASSES,
        help="explore only: the change class before a spec exists, agreeing with every stated one",
    )
    parser.add_argument(
        "--availability-reported",
        dest="availability_reported",
        default=None,
        metavar="ID",
        help=(
            "the id printed by prepare-loop (review-loop) or prepare-explore (explore, swarm classes) "
            "after its selection was reported to the maintainer"
        ),
    )
    parser.add_argument(
        "--seats",
        action="append",
        default=None,
        metavar="TRIO=MODELS",
        help="prepare-explore only: the maintainer's Go models for a trio, e.g. repository=a,b",
    )
    parser.add_argument(
        "--handover",
        default=None,
        help="session only: a handover file inside the worktree (default: the change's handover.md)",
    )
    parser.add_argument(
        "--stage-failed",
        default=None,
        metavar="MODEL",
        help="release-loop only: retire the stage this model belongs to, so the loop can go on",
    )
    parser.add_argument(
        "--reason",
        default=None,
        metavar="TEXT",
        help="release-loop only: why the stage is retired or the loop restarted; lands in the record",
    )
    parser.add_argument(
        "--restart",
        action="store_true",
        help="release-loop only, on the maintainer's request: restart a completed loop as a fresh run",
    )
    parser.add_argument(
        "--spec-review-inventory",
        action="store_true",
        help="no verb: report which changes lack a current spec review (the morning inventory)",
    )
    parser.add_argument(
        "--supersedes",
        action="append",
        default=None,
        metavar="KEY",
        help=(
            "release-loop --restart only: archive the named other worktree's active loop record and "
            "restart here; repeat for every active other-worktree key a refusal names"
        ),
    )
    parser.add_argument(
        "--night",
        action="store_true",
        help="review only: run this re-check under the run's single night exception (criterion 15)",
    )
    parser.add_argument(
        "--authorization",
        default=None,
        metavar="ID",
        help="review only: the recorded maintainer authorization this re-check spends; single-use",
    )
    parser.add_argument("--root", default=str(REPO_ROOT), help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    _LAUNCH_STOPPED.clear()
    # SIGTERM, SIGHUP and SIGQUIT stop the run like Ctrl-C: the running programs' groups are
    # killed before the exit (DL-B-5, F6-8). The handlers are the runner's only while main runs,
    # and only from the main thread.
    previous = {}
    if threading.current_thread() is threading.main_thread():
        for signum in TERMINATING_SIGNALS:
            previous[signum] = signal.signal(signum, _terminate)
    try:
        return _run(args)
    except (KeyboardInterrupt, Terminated) as error:
        killed = kill_live()
        what = "terminated" if isinstance(error, Terminated) else "interrupted"
        print(f"{what}: the run stopped; {killed} running program group(s) killed.", file=sys.stderr)
        if isinstance(error, KeyboardInterrupt):
            raise  # Ctrl-C keeps its own exit; only the programs it could not reach are killed first.
        return 128 + error.signum
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)


def _terminate(signum: int, _frame: object) -> None:
    raise Terminated(signum)


def _run(args: argparse.Namespace) -> int:
    """The verb `main` parsed, with the runner's refusals mapped to their exit codes."""
    try:
        if args.spec_review_inventory:
            if args.verb or args.change:
                raise Refused("--spec-review-inventory takes no verb and no change; it measures every change itself.")
            if (
                any(
                    value is not None
                    for value in (
                        args.stage2_off,
                        args.klass,
                        args.seats,
                        args.availability_reported,
                        args.model,
                        args.handover,
                        args.stage_failed,
                        args.reason,
                        args.row_status,
                        args.reason_text,
                        args.origin,
                    )
                )
                or args.restart
            ):
                raise Refused("--spec-review-inventory takes no other option.")
            refuse_repository_git(Path(args.root))
            return spec_review_inventory(Path(args.root))
        if not args.verb:
            raise Refused("name a verb, or run --spec-review-inventory for the morning inventory.")
        # Validate verbs here, after the verb-less inventory option has been handled.
        known = sorted([*VERBS, "session", "prepare-explore"])
        if args.verb not in known:
            raise Refused(
                f"`{args.verb}` is no verb of this runner; choose from {', '.join(known)}, "
                "or run --spec-review-inventory without one."
            )
        if args.stage2_off is not None and args.verb not in {"explore", "implement", "repair"}:
            raise Refused("--stage2-off applies only to explore, implement and repair.")
        if args.klass is not None and args.verb not in {"explore", "prepare-explore"}:
            raise Refused("--class belongs to the explore and prepare-explore verbs alone.")
        if args.seats is not None and args.verb != "prepare-explore":
            raise Refused("--seats belongs to prepare-explore alone.")
        if args.availability_reported is not None and args.verb not in {"explore", "review-loop"}:
            raise Refused("--availability-reported belongs to the explore and review-loop verbs alone.")
        if (args.night or args.authorization is not None) and args.verb != "review":
            raise Refused("--night and --authorization belong to the review verb alone.")
        refuse_repository_git(Path(args.root))
        if (args.stage_failed is not None or args.reason is not None or args.restart) and args.verb != "release-loop":
            raise Refused("--stage-failed, --restart and --reason belong to release-loop alone.")
        if args.supersedes is not None and args.verb != "release-loop":
            raise Refused("--supersedes belongs to release-loop --restart alone.")
        if args.verb != "triage" and (args.row_status is not None or args.reason_text is not None):
            raise Refused("the ROW=STATUS and REASON operands belong to the triage verb alone.")
        if args.origin is not None and args.verb != "triage":
            raise Refused("--origin belongs to the triage verb alone.")
        if args.verb == "session":
            if not args.model:
                raise Refused("session needs --model <id>: name the model exactly as model-endpoints.yaml lists it.")
        elif args.model is not None or args.handover is not None:
            raise Refused("--model and --handover belong to the session verb alone.")
        if args.verb in {"review-loop", "release-loop", "prepare-loop", "review", "repair", "triage"}:
            # The name is checked before the lock: the lock's path is built from it, and a name that
            # escapes the state directory must create nothing there (DL-A-9 of the deep review).
            folder_of(Path(args.root), args.change)
        if args.verb == "repair":
            # Repair reads the record's taken rows and marks them after its commit: it owns the record from
            # the first read to the marking, so no release removes it in between (DL-A-5 of the deep review).
            with holding_record(args.change, Path(args.root)):
                repair(Path(args.root), args.change, args.stage2_off)
        elif args.verb == "triage":
            # A local record write, dispatched before any preflight or model call: no endpoint, no leak
            # check, no credential - the record lock is triage's only shared resource.
            triage(Path(args.root), args.change, args.row_status, args.reason_text, args.origin)
        elif args.verb == "prepare-explore":
            prepare_explore(Path(args.root), args.change, args.klass, args.seats)
        elif args.verb == "explore":
            explore(Path(args.root), args.change, args.stage2_off, args.klass, args.availability_reported)
        elif args.verb == "implement":
            VERBS[args.verb](Path(args.root), args.change, args.stage2_off)
        elif args.verb == "session":
            session(Path(args.root), args.change, args.model, args.handover)
        elif args.verb == "review-loop":
            # The four verbs that own the loop record hold it for their whole run (R-14): review
            # reads it and releases it too (bead coding-harness-751).
            with holding_record(args.change, Path(args.root)):
                review_loop(Path(args.root), args.change, args.availability_reported)
        elif args.verb == "release-loop":
            if args.restart and args.supersedes:
                # Supersession holds this worktree's and every selected worktree's lock itself, in one
                # deterministic order (criterion 6); the single-record lock below is not held for it,
                # and flock would refuse a second descriptor of the same file in this process.
                release_loop(
                    Path(args.root), args.change, args.stage_failed, args.reason, args.restart, args.supersedes
                )
            else:
                with holding_record(args.change, Path(args.root)):
                    release_loop(
                        Path(args.root), args.change, args.stage_failed, args.reason, args.restart, args.supersedes
                    )
        elif args.verb == "prepare-loop":
            with holding_record(args.change, Path(args.root)):
                VERBS[args.verb](Path(args.root), args.change)
        elif args.verb == "review":
            # The verdict reads the record and its release removes it, so review owns the record's
            # lock from its first read through the release (R-14, bead coding-harness-751).
            with holding_record(args.change, Path(args.root)):
                review(Path(args.root), args.change, night=args.night, authorization=args.authorization)
        else:
            VERBS[args.verb](Path(args.root), args.change)
    except CleanStop as error:
        # A finished loop is not a refusal: its own exit code, and no `refused:` on stderr.
        print(f"the loop is finished: {error}", file=sys.stderr)
        return CLEAN_CODE
    except StopReported as error:
        # A stop the attempt itself reported is neither a failure nor a refusal (bead coding-harness-b46l).
        print(f"stopped: {error}", file=sys.stderr)
        return STOP_CODE
    except RestorationRefused as error:
        prefix = "failed" if error.exit_code == 1 else "refused"
        print(f"{prefix}: {error}", file=sys.stderr)
        return error.exit_code
    except Refused as error:
        print(f"refused: {error}", file=sys.stderr)
        return 2
    except CallFailed as error:
        # A call that failed names its cause on standard error (spec, criterion 14):
        # a round that did not review must say so where the caller reads it.
        print(f"failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
