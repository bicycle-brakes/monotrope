#!/usr/bin/env python3
"""ci_gates.py — die eine Gate-Liste und ihre Ableitungen (D-10/O-4, bead bo0).

**Es gibt genau eine Gate-Liste, und sie steht in `decisions/gates.yaml`.**
Dieses Modul ist ihr einziger Leser und leitet daraus alles ab:

  --list            menschenlesbare Uebersicht (auch nicht-lokale Gates)
  --format=json     maschinenlesbar
  --commands        nur die ausfuehrbaren Kommandos eines Jobs; unter Schema 3
                    ordnet `--placement lokal` sie billig-zuerst (cost:
                    seconds vor minutes), alles andere bleibt in
                    Deklarationsordnung (bead coding-harness-bxxt.1)
  --report          Commit-SHAs + Konfigurations-Hash: der Lauf bindet sich
  --check-schema    prueft die Gate-Datei gegen ihr eigenes Schema
  --generate-ci     erzeugt `.github/workflows/ci.yml` aus der Liste
  --check-ci        schlaegt Alarm, wenn die committete ci.yml abweicht
  --catalog         the one list as a Markdown table on stdout — the
                    inventory of docs/governance/gate-catalog.md (bead i0l)

`ci.yml` wird nie von Hand editiert: der Gate `ci-drift` haelt die committete
Datei an die Ableitung. Der Runner (`verify_all.sh`) haelt seinerseits keine
einzigen Kommandos — er fragt hier nach. Zwei gepflegte Listen driften, und
die Divergenz faellt erst auf, wenn jemand sich auf die falsche verlassen hat.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import venv_guard  # noqa: F401
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
GATE_FILE = REPO_ROOT / "decisions" / "gates.yaml"
CI_FILE = REPO_ROOT / ".github" / "workflows" / "ci.yml"

# Geschlossenes Vokabular (bead bo0). Was hier fehlt, ist kein viertes Wort,
# sondern ein Schemafehler.
ENFORCEMENT: tuple[str, ...] = ("advisory", "report", "block")
JOBS: tuple[str, ...] = ("verify", "drift")
# Local subsets of the verify job (bead coding-harness-77qj): a gate names the ones it
# also belongs to under `subsets:`; `--job docs` selects them. No CI job derives from one.
SUBSETS: tuple[str, ...] = ("docs",)

# The generated workflow's names (bead coding-harness-ei0). The verify gates run
# in the matrix job, one leg per declared interpreter; a summary job named
# SUMMARY_JOB sums the legs up. Its id is the check's context, so it keeps the
# name the ruleset on `main` requires — `verify` — and has no `name:` of its own.
MATRIX_JOB = "gates"
SUMMARY_JOB = "verify"

# The one branch whose pushes start the workflow; every other branch is checked
# through its pull request (bead coding-harness-cac).
MAIN_BRANCH = "main"

# The one line that installs the toolchain in every CI job: the hash-checked
# lock and nothing else. The package versions live in `pyproject.toml` and, with
# their hashes, in `requirements-ci.txt` — never in this file.
INSTALL = "python3 -m pip install --require-hashes -r requirements-ci.txt"

# A declared interpreter is a minor version of Python 3: "3.11", never "3.x".
_INTERPRETER = re.compile(r"3\.(?:0|[1-9][0-9]*)")

# Wo ein Gate misst — geschlossen seit bead 1jg.2. both = lokaler Laeufer und
# gehostete CI; writer = nur an einer Schreibmaschine (die abgeleitete ci.yml
# haelt ihn deklariert raus); hosted = nur in der gehosteten CI (der lokale
# Laeufer laesst ihn deklariert aus). Eine deklarierte Auslassung ist eine
# Aussage, kein Schweigen. SCHEMA_VERSION gehoert zur Gate-Datei: ein
# Schemawechsel ist sichtbar, kein stiller.
PLACEMENT: tuple[str, ...] = ("hosted", "writer", "both")
# Schema 3 (bead coding-harness-bxxt.1): jeder Gate erklaert seine
# Kostenklasse — das geschlossene Vokabular, aus dem der lokale Lauf seine
# billig-zuerst-Ordnung ableitet. SCHEMA_VERSION gehoert zur Gate-Datei: ein
# Schemawechsel ist sichtbar, kein stiller.
SCHEMA_VERSION = 3
# Schema 4 (bead coding-harness-a6ns.10) adds the optional `runners` and `workdir`
# fields: a command gate with `runners` runs as a job of its own, one leg per
# listed hosted runner. Schema 3 files stay valid; they just may not use them.
RUNNERS_SCHEMA_VERSION = 4
SCHEMA_VERSIONS: tuple[int, ...] = (SCHEMA_VERSION, RUNNERS_SCHEMA_VERSION)
RUNNER_VOCABULARY: tuple[str, ...] = ("macos-latest", "ubuntu-latest", "windows-latest")
_WORKDIR = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]*(?:/[A-Za-z0-9_][A-Za-z0-9_.-]*)*")
COST_CLASSES: tuple[str, ...] = ("seconds", "minutes")

# Scripts ohne Aufrufer in der erzeugten ci.yml — mit dem Grund, warum das
# richtig ist (RB-G3). Jedes Script unter `scripts/` steht entweder als Gate-
# Schritt in ci.yml, wird vom Runner gefahren, oder steht hier mit Grund.
# Wer hier einen Eintrag streicht, braucht einen Schritt in der Gate-Datei;
# tests/test_ci.py haelt beide Seiten zusammen.
OHNE_AUFRUFER: dict[str, str] = {
    "lanes.py": (
        "Operator and night-run lane driver (`python3 scripts/lanes.py advance`); "
        "tested by tests/test_lanes.py, not run as a CI gate (bead coding-harness-z40g)."
    ),
    "enqueue_pr.py": "Operator command for guarded queue admission; the orchestrator runs it, not CI.",
    "_verdict.py": ("Bibliothek — das gemeinsame Exit-Vokabular der Scripts, kein eigenstaendiges Werkzeug"),
    "adoption.py": (
        "Library — reads the day a repository adopted a gate for the gates that exempt older changes; "
        "tests/test_adoption.py runs it"
    ),
    "archive_closed_changes.py": (
        "Local command — `make archive` and the post-merge procedure in prompts/07-commit.md run it; "
        "it moves completed change folders by design, so CI never does "
        "(tests/test_archive_closed_changes.py runs it)"
    ),
    "venv_guard.py": (
        "Library — imported by every script before its first third-party import (bead coding-harness-s55e); "
        "tests/test_venv_guard.py runs it"
    ),
    "bead_render.py": (
        "Bibliothek — der EINE Zugriffspunkt des Tracker-Stands (bead 1jg.3); "
        "die Leser importieren ihn, ein eigener CI-Schritt haette keinen Gegenstand"
    ),
    "outcome_test.py": (
        "On-demand administrator measurement — a fresh session answers `questions`, the administrator records it with `record` "
        "(docs/WORKFLOW.md, 'The outcome test'); it runs only read-only git, never on a schedule, so CI never runs it (tests/test_outcome_test.py runs it)"
    ),
    "close_merged_beads.py": (
        "Local tracker-writer command — `make close-merged` and the repository session-start hook run it; "
        "it writes the tracker, so CI never does (tests/test_close_merged_beads.py runs it)"
    ),
    "findings_per_model.py": (
        "Local command, not a gate — `make findings-per-model` runs it to count accepted review findings per "
        "model at one commit for the morning handover; it measures and decides nothing "
        "(bead coding-harness-qut1; tests/test_findings_per_model.py runs it)"
    ),
    "findings_reader.py": (
        "Library — the one reader of findings.md rows, imported by scripts/findings_per_model.py and by "
        "scripts/check_finding_duplicates.py (the gate finding-duplicates); tests/test_findings_per_model.py "
        "imports it"
    ),
    "gate_record.py": (
        "Bibliothek — der Zustandsautomat des Gate-Records. Er wird von "
        "tests/test_gate_record.py gefahren; ein eigener CI-Schritt haette "
        "keinen Gegenstand, solange hier keine echten Records liegen"
    ),
    "handover_schema.py": (
        "Bibliothek — die eine Feldliste der Uebergaben. Sie wird von "
        "tests/test_feedback_channel.py importiert; ein eigener CI-Schritt "
        "prueft nichts, was der Test nicht schon prueft"
    ),
    "leakcheck.py": (
        "Run before every foreign call by scripts/stage2.py and by hand as make leakcheck; it needs "
        "the denylist each machine keeps outside the repository, which no CI step holds"
    ),
    "mutation_evidence.py": (
        "Library — the gate ratchet's analyzer (RB-G4); tests/test_ci.py imports it, and the "
        "pytest gate runs it there (bead coding-harness-diic)"
    ),
    "pr_sync.py": (
        "Entry point, not a gate - the supported local merge (merge-main) and the on-request sync "
        "(sync) that the day session and the night orchestrator call explicitly; "
        "tests/test_pr_sync.py runs both offline"
    ),
    "research_capture.py": (
        "Entry point, not a gate - the maintainer-attended F-1 offline capture of the research swarm's free-context "
        "isolation (real pinned Pi against a loopback mock, synthetic canaries, no external request); it needs the "
        "installed Pi and a present maintainer, which no CI step has; tests/test_research_capture.py runs it "
        "against a stand-in. Framework-only, not part of the kit"
    ),
    "research_handoff.py": (
        "Library - the one derivation of a research run's obligation inventory, imported by the research "
        "runner and by scripts/check_research_handoff.py (the gate research-handoff); "
        "tests/test_stage2_swarm.py and tests/test_research_handoff.py run it"
    ),
    "research_records.py": (
        "Library - the one strict reader of research run envelopes and evidence sidecars, imported by the "
        "handoff gate, the census and the research runner; tests/test_research_synthesis.py runs it"
    ),
    "research_census.py": (
        "Library - the research metadata census (explore-provenance); tests/test_explore_provenance.py "
        "imports it, and the pytest gate runs it there. It only reads research files, never rewrites them"
    ),
    "jobs.py": (
        "Entry point, not a gate — the detached job launcher (start, list, stop) that the night orchestrator "
        "calls on the maintainer's machine; it needs a live tmux server and real processes, which no CI "
        "checkout can stand in for; tests/test_jobs.py runs it against isolated state roots (bead "
        "coding-harness-a6ns.1)"
    ),
    "job_containment.py": (
        "Library - the one owner of finding and ending a detached job's processes; scripts/jobs.py stop "
        "imports it, and tests/test_jobs.py runs it against real processes and a stand-in backend (bead "
        "coding-harness-a6ns.1)"
    ),
    "machine_facts.py": (
        "Entry point, not a gate — the local, read-only machine-facts snapshot shown at night-run start "
        "(docs/orchestration.md); it reads the maintainer's live disk, swap, worktrees and processes, "
        "which no CI checkout can stand in for; tests/test_machine_facts.py runs it against stand-ins"
    ),
    "run_report.py": (
        "Entry point, not a gate — the local, read-only run report (make report); it snapshots the "
        "maintainer's working tree and live system figures, which no CI checkout can stand in for; "
        "tests/test_run_report.py runs it against stand-ins"
    ),
    "split_compare.py": (
        "Entry point, not a gate - run by hand when a module is cut out of the runner: it compares the cut "
        "with its base revision; tests/test_runner_modules_contract.py runs it on planted faults"
    ),
    "split_rename.py": (
        "Entry point, not a gate - run by hand when a module is cut out of the runner: it rewrites the test "
        "patch sites; tests/test_runner_modules_contract.py runs it on planted sources"
    ),
    "stage2.py": (
        "Entry point, not a gate — starts the stage-2 reviewers on the maintainer's machine, with a "
        "subscription and a credential no CI step holds; tests/test_stage2.py runs it against stand-ins"
    ),
    "stage2_runs.py": (
        "Entry point, not a gate - a person counts what stage-2 runs left in their change folders and pastes "
        "the output into a research note; it decides nothing; tests/test_stage2_runs.py runs it"
    ),
    "stage2_session.py": (
        "Helper of scripts/stage2.py session, never an entry point of its own — it opens a macOS Terminal "
        "window for an interactive model session; tests/test_stage2_session.py runs it against stand-ins"
    ),
    "terminal_dispatch.py": (
        "Library of scripts/stage2_session.py and scripts/night_session.py, never an entry point of its own: "
        "the one macOS Terminal dispatch — the fixed AppleScript and the osascript call — both launch paths "
        "share; tests/test_stage2_session.py runs it against stand-ins"
    ),
    "night_session.py": (
        "Entry point of the installed /night command (tools/claude-code/commands/night.md), not a gate: it "
        "checks the checkout's origin, opens the night launcher of the calling profile in a new terminal "
        "through the shared dispatch and starts no foreign model; tests/test_stage2_session.py runs it "
        "against stand-ins"
    ),
    "stage2_availability.py": (
        "Helper of scripts/stage2.py (prepare-loop and review-loop; prepare-explore and explore "
        "--availability-reported), never an entry point of its own; it probes models through the runner's "
        "stand-in-testable launch path. tests/test_stage2_availability.py exercises the review loop's preparation "
        "and consumption against synthetic models, tests/test_stage2_research_availability.py the research "
        "swarm's against stand-ins and a fixture catalog"
    ),
    "model_admission.py": (
        "Library of scripts/stage2.py, stage2_swarm.py, stage2_availability.py and stage2_session.py, never an "
        "entry point of its own: the one fail-closed model admission decision and central endpoint list reader; "
        "tests/test_model_registry_admission.py runs it"
    ),
    "model_registry.py": (
        "Library - the validated reader of model-registry.yaml, never an entry point of its own; "
        "tests/test_model_registry_admission.py runs it"
    ),
    "stage2_free.py": (
        "Helper imported by scripts/stage2.py and scripts/stage2_swarm.py for the shared free-model "
        "selection of the review loop and the research swarm; never an entry point of its own. "
        "tests/test_stage2_free.py runs it, tests/test_pi_contract.py checks both preparations offline"
    ),
    "stage2_research_refs.py": (
        "Pure frozen-reference library, not a CLI gate; the amended research map/report pipeline consumes it. "
        "Direct structural and claim-cap contracts live in tests/test_stage2_research_refs.py; "
        "legacy dispatcher integration remains pending during the research-swarm implementation."
    ),
    "stage2_research_map.py": (
        "Pure finder-union and neighbour preparation library, not a CLI gate; the amended explore pipeline "
        "consumes it. tests/test_stage2_research_map.py exercises exact union and frozen neighbour boundaries; "
        "actual scheduler integration remains pending."
    ),
    "stage2_research_snapshot.py": (
        "Transient frozen-input library, not a CLI gate; the amended research pipeline will own its "
        "context-managed copies and drift checks. tests/test_stage2_research_snapshot.py exercises "
        "working bytes, untracked inputs, cleanup and exact runner-owned appends. Scheduler integration is pending."
    ),
    "stage2_research_history.py": (
        "Local frozen-HEAD history library, not a CLI gate; stage2_research_snapshot.py shares its "
        "local-only Git boundary. tests/test_stage2_research_history.py exercises history bounds and failures; "
        "the amended topic-6 dispatcher still needs to consume the packet."
    ),
    "stage2_research_report.py": (
        "Pure topic-report and runner-evidence validation library, not a CLI gate; the amended research "
        "dispatcher will consume it. tests/test_stage2_research_report.py exercises raw syntax, local/history/"
        "page evidence, namespaces and topic-specific fields; actual dispatcher integration remains pending."
    ),
    "stage2_research_judge.py": (
        "Pure whole-packet sizing and independent claim-score library, not a CLI gate; the amended "
        "judge pipeline will consume it. tests/test_stage2_research_judge.py exercises exact size limits, "
        "claim coverage and terminal-outcome precedence. Dispatch/reconciliation integration remains pending."
    ),
    "stage2_research_dispatch.py": (
        "Pure cancellable stage-dispatch library, not a CLI gate; the amended swarm runner will consume it. "
        "tests/test_stage2_research_dispatch.py exercises provider queues, ordering, gate serialization, "
        "deadlines and cancel/reap with real child processes; scheduler integration remains pending."
    ),
    "stage2_research_limits.py": (
        "Library of scripts/stage2_research_run.py, never an entry point of its own: loads and checks the "
        "research swarm's time limits from research-swarm-limits.yaml (bead coding-harness-ht1b); "
        "tests/test_stage2_research_limits.py runs it"
    ),
    "stage2_research_run.py": (
        "Helper of scripts/stage2.py explore (through stage2_swarm.run), never an entry point of its own: the "
        "phase-1 research run - frozen inputs, finder trio, map merge, public sentence, history, eleven topics "
        "and the judge over the dispatcher and the resumable store. tests/test_stage2_swarm.py runs it against "
        "stand-ins that contact nothing."
    ),
    "stage2_research_store.py": (
        "Pure resumable-state library, not a CLI gate; the amended swarm runner will consume it (Q-13). "
        "tests/test_stage2_research_store.py exercises durable atomic records, SIGKILL survival, owner-only "
        "placement, exact-binding reuse, refused runs, scrubbing and the per-change lock with real files "
        "and subprocesses; the run wiring (lookup, copy-forward, marking) remains pending."
    ),
    "stage2_swarm.py": (
        "Helper of scripts/stage2.py explore, never an entry point of its own — it runs the phase-1 "
        "research swarm only through the runner; tests/test_stage2_swarm.py runs it against stand-ins"
    ),
    "stage2_go.py": (
        "Library of scripts/stage2.py, stage2_swarm.py, stage2_availability.py and stage2_session.py, never an "
        "entry point of its own: the one address policy of every OpenCode Go launch (bead coding-harness-4tr4); "
        "tests/test_stage2_go_access.py runs it against synthetic address records"
    ),
    "next_step.py": (
        "Library of scripts/stage2.py, never an entry point of its own: the one validator against "
        "scripts/next_step_schema.json and the one atomic writer of the `next.json` instruction beside the "
        "loop record; tests/test_next_step.py runs it"
    ),
    "time_records.py": (
        "Library — the one writer, parser and inserter of the fixed time records under `## Time used`; "
        "scripts/harness.py time-log and scripts/stage2.py persist through it and the run report reads "
        "through it; tests/test_time_records.py runs it"
    ),
    "verify_lock.py": (
        "Helper of the runner, never a gate of its own: the machine-wide verification admission "
        "(flock queue, free-memory check) that scripts.verify_run holds in-process around the "
        "protected gates and scripts.stage2 reaches through the same scheduler; tests/test_verify_lock.py "
        "runs it against isolated state roots (bead coding-harness-p6mu)"
    ),
    "verify_duration.py": (
        "Helper of the runner, never a gate of its own: the run history the shared scheduler "
        "scripts.verify_run writes through (one run identity, per-gate active seconds, completion "
        "context); tests/test_verify_duration.py runs it (bead coding-harness-bxxt.6)"
    ),
    "harness.py": (
        "Entry point, not a gate — a person, or an agent on the maintainer's word, records an ADR "
        "answer with it, or logs one measured time span into a change's plan (time-log); "
        "tests/test_harness_decide_adr.py and tests/test_harness_time_log.py run it"
    ),
    "agent_policy_hooks.py": (
        "Hook adapter - Claude Code and Antigravity start it before a tool call on the agent's machine, "
        "which no CI step can do; tests/test_agent_policy.py runs it"
    ),
    "merge_guard.py": (
        "Library — the one list of ask rules that stop an agent before it merges; "
        "tests/test_merge_guard.py compares .claude/settings.json against it, which "
        "is all a CI step could do"
    ),
    "new_change.py": (
        "Einstieg, kein Gate — legt plans/changes/<name>/ an und wird von "
        "einem Menschen mit einer Vorgangs-ID gerufen; tests/test_workflow_entry.py "
        "faehrt es (Bead cke)"
    ),
    "check_worktree_state.sh": (
        "Vorbedingung — new_change.py ruft es vor dem Schreiben auf; ein "
        "eigenes Gate haette keinen Gegenstand, denn die CI faehrt ohnehin "
        "von einem sauberen Checkout aus"
    ),
    "omnigent_policy.py": (
        "Library and maintainer tool - the one list of denied Omnigent tools and everything rendered "
        "from it. tests/test_omnigent_deny_layers.py runs it (the render, the merge, and under "
        "Omnigent's own Python the offline policy tests); tools/omnigent/install.sh calls it on the "
        "maintainer's machine, which no CI step can do"
    ),
    "touch_map.py": (
        "Entry point, not a gate — an agent runs it before a pull request and pastes its output "
        "(prompts/07-commit.md); tests/test_touch_map.py runs it"
    ),
    "verify_all.sh": (
        "Der lokale Lauf fuer Menschen — make verify ruft ihn. Die CI faehrt "
        "jedes Gate als eigenen Schritt; der Runner haelt selbst keine "
        "Kommandos, er fragt ci_gates.py"
    ),
    "stage2_review_policy.py": (
        "Library and `--check` validator of the central `review_loop` declaration in "
        "model-endpoints.yaml; scripts/stage2.py loads its policy through it and "
        "tests/test_stage2_review_policy.py runs it; its registration as a blocking document "
        "gate follows with the review-fewer-rounds orchestrator bootstrap"
    ),
    "stage2_review_lenses.py": (
        "Library of scripts/stage2.py — run evidence, diagnostics, budgets and reports of the "
        "focused review loop; tests/test_stage2_review_lenses.py runs it against plain dicts and "
        "small files; the orchestrator calls its report, authorize, night and export verbs by hand"
    ),
    "stage2_review_start.py": (
        "Library of scripts/stage2.py — the two checks every start of a review-loop run makes before "
        "its first call (an uncleared endpoint refuses, a skipped paid model is named); "
        "tests/test_stage2.py runs it through the review-loop verb"
    ),
    "check_review_formalities.py": (
        "Changed-line formalities gate of review-fewer-rounds; its registration in "
        "decisions/gates.yaml follows with that change's orchestrator bootstrap, until then it has "
        "no gate step; tests/test_check_review_formalities.py runs its parser offline"
    ),
}

# Scripts ohne Test — mit dem Grund. Die Sperrklinke darf schrumpfen, nie
# wachsen (tests/test_ci.py::test_the_test_exemption_list_only_shrinks).
# Leer seit cke (2026-09-22): der letzte Grund war der fehlende Waechter
# ("check_worktree_state.sh fehlt in diesem Checkout") — der Waechter reist
# jetzt mit, und tests/test_workflow_entry.py faehrt den Einstieg.
OHNE_TEST: dict[str, str] = {}

# Marketplace-Actions, deren Werkzeug es auch lokal gibt. Die Argumente werden
# NICHT hier gepflegt — sie stammen aus dem `with`-Block der Gate-Datei.
# Schriebe man die Globs hier nochmal hin, gaebe es zwei Listen von Globs.
LOKALE_ENTSPRECHUNG: dict[str, Any] = {
    "DavidAnson/markdownlint-cli2-action": lambda w: [
        "npx",
        "--yes",
        "markdownlint-cli2",
        *[g for g in str(w.get("globs", "")).split("\n") if g.strip()],
    ],
    # lychee bekommt bewusst keine: Es fragt fremde Server. Ein lokaler Lauf
    # sagt etwas ueber die Netzverbindung, nicht ueber diesen Pull Request.
}


def _lokales_kommando(action: str, with_block: dict[str, Any] | None) -> str | None:
    """Das lokale Aequivalent einer Marketplace-Action, aus ihrer eigenen Konfiguration."""
    bauer = LOKALE_ENTSPRECHUNG.get(action.split("@", 1)[0])
    if bauer is None:
        return None
    teile = bauer(with_block or {})
    return " ".join(f'"{t}"' if " " in t or "*" in t else t for t in teile)


def _tools_fehler(tools: Any) -> list[str]:
    """The `tools` block: only `python`, a non-empty list of distinct `3.<n>` texts.

    Package versions are not a gate-file fact — `pyproject.toml` and the lock hold
    them — so a key besides `python` is refused, not ignored (bead
    coding-harness-ei0).
    """
    if not isinstance(tools, dict):
        return ["tools: missing or not a mapping — it must hold `python`, a list of interpreter versions"]
    fehler = [
        f"tools.{key}: only `python` belongs here; package versions live in pyproject.toml and requirements-ci.txt"
        for key in tools
        if key != "python"
    ]
    versionen = tools.get("python")
    if not isinstance(versionen, list) or not versionen:
        fehler.append('tools.python: must be a non-empty list of versions, e.g. ["3.11", "3.12"]')
        return fehler
    for v in versionen:
        if not isinstance(v, str) or not _INTERPRETER.fullmatch(v):
            fehler.append(f'tools.python: {v!r} is not a quoted version of the form "3.<n>"')
    texte = [v for v in versionen if isinstance(v, str)]
    if len(set(texte)) != len(texte):
        fehler.append(f"tools.python: a version appears twice in {versionen!r}")
    return fehler


def _runners_fehler(gid: str, g: dict[str, Any], version: Any) -> list[str]:
    """The schema-4 fields `runners` and `workdir` of one gate (bead coding-harness-a6ns.10).

    `runners` is a non-empty list without repeats from RUNNER_VOCABULARY, only on
    a command gate of the verify job with `placement: hosted`; `workdir` is
    required with it and allowed only with it, a relative path of plain
    segments. Neither is allowed under schema 3. The checks are pure: no file
    system is read here (a missing workdir is a repository test's finding).
    """
    fehler: list[str] = []
    hat_runners = "runners" in g
    hat_workdir = "workdir" in g
    if not (hat_runners or hat_workdir):
        return fehler
    if version != RUNNERS_SCHEMA_VERSION:
        fehler.append(
            f"{gid}: runners and workdir need schema_version {RUNNERS_SCHEMA_VERSION}, the file has {version!r}"
        )
    if hat_workdir and not hat_runners:
        fehler.append(f"{gid}: workdir is allowed only together with runners")
    if hat_runners:
        runners = g.get("runners")
        if not isinstance(runners, list) or not runners:
            fehler.append(f"{gid}: runners must be a non-empty list drawn from {RUNNER_VOCABULARY}, is {runners!r}")
        else:
            if any(r not in RUNNER_VOCABULARY for r in runners):
                fehler.append(f"{gid}: runners must be drawn from {RUNNER_VOCABULARY}, is {runners!r}")
            if len({str(r) for r in runners}) != len(runners):
                fehler.append(f"{gid}: runners names one runner twice")
        if g.get("action") or not g.get("command"):
            fehler.append(f"{gid}: runners belong to command gates only")
        if g.get("job") != "verify":
            fehler.append(f"{gid}: runners belong to verify gates only, never to the drift job")
        if g.get("placement") != "hosted":
            fehler.append(f"{gid}: a gate with runners measures only in hosted CI — placement must be hosted")
        workdir = g.get("workdir")
        if not isinstance(workdir, str) or not _WORKDIR.fullmatch(workdir) or ".." in workdir.split("/"):
            fehler.append(f"{gid}: runners need a workdir, a relative path of plain segments; is {workdir!r}")
    return fehler


def validate_schema(doc: dict[str, Any] | None = None) -> list[str]:
    """Prueft die Gate-Datei gegen ihr Schema. Liefert Fehler, leer = ok."""
    if doc is None:
        if not GATE_FILE.is_file():
            return [f"Gate-Datei fehlt: {GATE_FILE}"]
        doc = yaml.safe_load(GATE_FILE.read_text(encoding="utf-8"))
    fehler: list[str] = []
    if not isinstance(doc, dict):
        return ["die Gate-Datei ist kein Mapping"]
    version = doc.get("schema_version")
    if type(version) is not int or version not in SCHEMA_VERSIONS:
        erlaubt = " oder ".join(str(v) for v in SCHEMA_VERSIONS)
        fehler.append(f"schema_version muss {erlaubt} sein, ist {version!r}")
    fehler.extend(_tools_fehler(doc.get("tools")))
    gate_liste = doc.get("gates")
    if not isinstance(gate_liste, list) or not gate_liste:
        fehler.append("'gates' fehlt oder ist leer")
        return fehler
    bekannt: set[str] = set()
    for g in gate_liste:
        gid = g.get("id")
        if not gid:
            fehler.append("ein Gate ohne id")
            continue
        if gid in bekannt:
            fehler.append(f"doppelte id: {gid}")
        bekannt.add(gid)
        if not g.get("title"):
            fehler.append(f"{gid}: ohne title")
        if bool(g.get("command")) == bool(g.get("action")):
            fehler.append(f"{gid}: genau eins von command/action ist noetig")
        if g.get("job") not in JOBS:
            fehler.append(f"{gid}: job muss eins von {JOBS} sein, ist {g.get('job')!r}")
        if g.get("enforcement") not in ENFORCEMENT:
            fehler.append(f"{gid}: enforcement muss eins von {ENFORCEMENT} sein")
        if g.get("cost") not in COST_CLASSES:
            fehler.append(
                f"{gid}: cost muss eins von {COST_CLASSES} sein, ist {g.get('cost')!r} (bead coding-harness-bxxt.1)"
            )
        if not isinstance(g.get("floor"), bool):
            fehler.append(f"{gid}: floor fehlt oder ist kein Boolean")
        if g.get("placement") not in PLACEMENT:
            fehler.append(f"{gid}: placement muss eins von {PLACEMENT} sein, ist {g.get('placement')!r} (bead 1jg.2)")
        elif (
            g.get("action")
            and _lokales_kommando(g["action"], g.get("with") if isinstance(g.get("with"), dict) else None) is None
            and g.get("placement") != "hosted"
        ):
            # Eine Action ohne lokale Entsprechung misst nur in der gehosteten
            # CI. Stuende sie auf both, liesse der lokale Laeufer sie trotzdem
            # aus — still, ueber local_runnable statt ueber die Deklaration.
            fehler.append(f"{gid}: Action ohne lokale Entsprechung misst nur gehostet — placement muss hosted sein")
        if "needs_tracker" in g and not isinstance(g.get("needs_tracker"), bool):
            fehler.append(f"{gid}: needs_tracker muss ein Boolean sein")
        if "needs_history" in g and not isinstance(g.get("needs_history"), bool):
            fehler.append(f"{gid}: needs_history muss ein Boolean sein")
        if "needs_admission" in g and not isinstance(g.get("needs_admission"), bool):
            fehler.append(f"{gid}: needs_admission muss ein Boolean sein")
        if g.get("needs_tracker") and bool(g.get("action")):
            # Seit bead 1jg.3 liest auch der drift-Job den Tracker (plans-registry-strict):
            # ohne committete Kopie braucht jeder Job mit einem Tracker-Leser die Hydratation.
            fehler.append(f"{gid}: needs_tracker gilt nur fuer Kommando-Gates (bead 4t8)")
        if "subsets" in g:
            mengen = g.get("subsets")
            if not isinstance(mengen, list) or not mengen or any(m not in SUBSETS for m in mengen):
                fehler.append(f"{gid}: subsets must be a non-empty list drawn from {SUBSETS}, is {mengen!r}")
            elif len(set(mengen)) != len(mengen):
                fehler.append(f"{gid}: subsets names one subset twice")
            if g.get("job") != "verify":
                fehler.append(f"{gid}: subsets belong to verify gates only (a subset is a part of the verify job)")
        fehler.extend(_runners_fehler(gid, g, version))
        if not g.get("reason"):
            fehler.append(f"{gid}: ohne reason — ein Gate ohne Warum wird nicht gepflegt")
        if g.get("action") and not isinstance(g.get("with"), dict | None):
            fehler.append(f"{gid}: 'with' muss ein Mapping sein")
    return fehler


def misst_in(gate: dict[str, Any], umfeld: str) -> bool:
    """Ob ein Gate in diesem Umfeld misst (bead 1jg.2) — die eine Stelle der Regel.

    lokal: alles ausser hosted-only. ci: alles ausser writer-only.
    """
    if umfeld == "lokal":
        return gate["placement"] != "hosted"
    if umfeld == "ci":
        return gate["placement"] != "writer"
    raise ValueError(f"unbekanntes Umfeld {umfeld!r}")


def in_job(gate: dict[str, Any], job: str) -> bool:
    """Whether a gate runs under `--job job`: its own job, or a subset of verify it names."""
    if job in SUBSETS:
        return gate["job"] == "verify" and job in gate["subsets"]
    return gate["job"] == job


def _gatedatei(root: Path | str) -> Path:
    """Die eine Gate-Datei eines Checkouts — der Wurzel-Parameter, nie der des Importeurs."""
    return Path(root) / "decisions" / "gates.yaml"


def _gates_aus(datei: Path) -> list[dict[str, Any]]:
    """Alle Gates einer Gate-Datei, in ihrer Reihenfolge, mit den abgeleiteten Feldern."""
    if not datei.is_file():
        raise FileNotFoundError(f"Gate-Datei fehlt: {datei}")
    doc = yaml.safe_load(datei.read_text(encoding="utf-8"))
    fehler = validate_schema(doc)
    if fehler:
        raise ValueError("Gate-Datei verletzt das Schema: " + "; ".join(fehler))
    out: list[dict[str, Any]] = []
    for g in doc["gates"]:
        aktion = g.get("action")
        kommando = g.get("command")
        ersatz = _lokales_kommando(aktion, g.get("with")) if aktion else None
        out.append(
            {
                "id": g["id"],
                "name": g["title"],
                "job": g["job"],
                "command": kommando if kommando else ersatz,
                "action": aktion,
                "with": g.get("with") or {},
                "enforcement": g["enforcement"],
                "floor": g["floor"],
                "placement": g["placement"],
                "cost": g["cost"],
                "needs_tracker": bool(g.get("needs_tracker")),
                "needs_history": bool(g.get("needs_history")),
                "needs_admission": bool(g.get("needs_admission")),
                "admission": not declared_cheap(g),
                "subsets": list(g.get("subsets") or []),
                "runners": list(g.get("runners") or []),
                "workdir": g.get("workdir"),
                "reason": g.get("reason", ""),
                "local_runnable": kommando is not None or ersatz is not None,
                "via_local_equivalent": ersatz is not None,
            }
        )
    return out


def declared_cheap(gate: dict) -> bool:
    """Only explicitly seconds-cost gates without the exception are cheap."""
    return gate.get("cost") == "seconds" and gate.get("needs_admission") is not True


def gates() -> list[dict[str, Any]]:
    """Alle Gates der einen Liste, in ihrer Reihenfolge."""
    return _gates_aus(GATE_FILE)


def gates_at(root: Path | str) -> list[dict[str, Any]]:
    """Alle Gates der einen Liste EINES Checkouts — fuer den Scheduler (bead coding-harness-bxxt.6).

    Der lokale Lauf misst den Checkout, in dem er steht. `gates()` folgt dem
    Modul-Pfad dieses Moduls; ein Importeur in einem anderen Checkout liesse
    damit versehentlich seine eigene Liste messen. `gates_at` bindet dieselbe
    Ableitung an eine Wurzel, damit der Scheduler und seine Pruefen den
    Checkout benennen, den sie meinen.
    """
    return _gates_aus(_gatedatei(root))


def runs_in_own_job(gate: dict[str, Any]) -> bool:
    """A gate with runners runs only in its own generated job."""
    return bool(gate.get("runners"))


def selection_at(root: Path | str, job: str, ci: bool = False) -> list[dict[str, Any]]:
    """Die Gate-Auswahl eines Laufs in einem Checkout — dieselbe Kette wie `--commands --tsv`.

    lokal: `--placement lokal` und die billig-zuerst-Ordnung. ci:
    `--placement ci` ohne die Action-Entsprechungen (`--skip-equivalents`,
    die CI faehrt die Actions selbst), in Deklarationsordnung. Der Scheduler
    und seine Pruefen ziehen dieselben Gates hierher, statt das CLI zu
    umgehen oder eine zweite Liste zu pflegen.
    """
    alle = gates_at(root)
    umfeld = "ci" if ci else "lokal"
    auswahl = [
        g
        for g in alle
        if in_job(g, job)
        and g["local_runnable"]
        and misst_in(g, umfeld)
        and not runs_in_own_job(g)
        and not (ci and g["via_local_equivalent"])
    ]
    return auswahl if ci else kostenordnung(auswahl)


def kostenordnung(alle: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Die stabile Zwei-Klassen-Ordnung des lokalen Laufs (bead coding-harness-bxxt.1).

    Jeder `seconds`-Gate vor jedem `minutes`-Gate, innerhalb einer Klasse die
    Deklarationsordnung — die Entscheidung Q-1 nennt keine feinere Rangfolge,
    also bleibt jeder Gleichstand bewahrt. Sie gilt nur fuer
    `--commands --placement lokal` unter Schema 3; `gates()`, die CI-Ableitung
    und alle anderen Ausgaben bleiben in Deklarationsordnung.
    """
    return sorted(alle, key=lambda g: g["cost"] != "seconds")


def interpreters() -> list[str]:
    """The declared interpreters, oldest first — `tools.python` of the gate file.

    The generated workflow runs the verify gates once per entry, and the drift job
    once on the last (bead coding-harness-ei0). The schema is checked first, like
    `gates()` does, so a malformed list never reaches the generator.
    """
    fehler = validate_schema()
    if fehler:
        raise ValueError("Gate-Datei verletzt das Schema: " + "; ".join(fehler))
    doc = yaml.safe_load(GATE_FILE.read_text(encoding="utf-8"))
    return list(doc["tools"]["python"])


def _zelle(text: Any) -> str:
    """One Markdown table cell: a pipe or newline in the content cannot break the row."""
    return str(text).replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")


def catalog_rows(alle: list[dict[str, Any]] | None = None) -> str:
    """The one list as a Markdown table — the inventory of docs/governance/gate-catalog.md.

    Deterministic and unfiltered: every declared gate, in list order, with the
    fields the catalog promises (id, title, command or action, job,
    enforcement, cost, admission, floor, placement, reason — the cost column
    since schema 3, bead coding-harness-bxxt.1; the admission column since
    the cheap-before-admission order, bead coding-harness-bxxt.6, naming the
    gates that wait for the machine's slot). A command gate and a hosted
    action are rendered distinctly, and an action with a local equivalent
    names it — the reader must see what runs where.
    `tests/test_gate_catalog.py` holds the committed inventory to this
    rendering.
    """
    if alle is None:
        alle = gates()
    zeilen = [
        "| id | title | command / action | job | enforcement | cost | admission | floor | placement | runners | reason |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for g in alle:
        if g["action"]:
            einsatz = f"action `{g['action']}` (hosted CI only)"
            if g["via_local_equivalent"]:
                einsatz = f"action `{g['action']}`; locally: `{g['command']}`"
        else:
            einsatz = f"`{g['command']}`"
        kosten_zelle = f"{_zelle(g['cost'])} | "
        admission_zelle = "yes" if g["admission"] else "no"
        zeilen.append(
            f"| {_zelle(g['id'])} | {_zelle(g['name'])} | {_zelle(einsatz)} | {_zelle(g['job'])} | "
            f"{_zelle(g['enforcement'])} | {kosten_zelle}{admission_zelle} | {'yes' if g['floor'] else 'no'} | "
            f"{_zelle(g['placement'])} | {_zelle(', '.join(g.get('runners', [])))} | {_zelle(g['reason'])} |"
        )
    return "\n".join(zeilen)


def _git(*args: str, cwd: Path = REPO_ROOT) -> str | None:
    try:
        erg = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True, timeout=10.0)
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
        return None
    return erg.stdout.strip() or None


def report_at(root: Path | str, job: str) -> dict[str, Any]:
    """Bindet einen Lauf in einem Checkout an einen Weltzustand: Commit, Basis, Gate-Konfiguration."""
    wurzel = Path(root)
    konfig = _gatedatei(wurzel).read_bytes()
    alle = gates_at(wurzel)
    return {
        "job": job,
        "candidate": _git("rev-parse", "HEAD", cwd=wurzel),
        "base": _git("merge-base", "origin/main", "HEAD", cwd=wurzel),
        "config_sha256": hashlib.sha256(konfig).hexdigest(),
        "gates_total": len(alle),
        "gates_job": sum(1 for g in alle if in_job(g, job)),
    }


def report(job: str) -> dict[str, Any]:
    """Bindet den Lauf an einen Weltzustand: Commit, Basis, Gate-Konfiguration."""
    return report_at(REPO_ROOT, job)


def _enforcement_tail(g: dict[str, Any]) -> list[str]:
    """Advisory and report steps do not block the job."""
    return ["        continue-on-error: true"] if g["enforcement"] in ("advisory", "report") else []


def _schritt(g: dict[str, Any]) -> list[str]:
    """Ein YAML-Schritt fuer einen Gate — id, name, run/uses, with, enforcement.

    Jeder Gate-Schritt traegt `if: ${{ !cancelled() }}` (bead
    coding-harness-bl2): wird ein frueherer Gate rot, setzt dieser Schritt
    dadurch nicht stumm aus — die CI uebt jeden spaeteren Gate noch aus und
    faellt am Ende insgesamt. So sagen CI und der lokale Lauf dasselbe.
    checkout und setup-deps tragen das `if` bewusst nicht: ohne sie hat kein
    Gate einen Gegenstand.
    """
    zeilen = [
        f"      - name: {g['name']}",
        f"        id: {g['id']}",
        "        if: ${{ !cancelled() }}",
    ]
    if g["action"]:
        zeilen.append(f"        uses: {g['action']}")
    else:
        zeilen.append(f"        run: {g['command']}")
    with_block = g.get("with") or {}
    if with_block:
        zeilen.append("        with:")
        for schluessel, wert in with_block.items():
            teil_zeilen = str(wert).split("\n")
            if len(teil_zeilen) > 1:
                # Block-Literal: ein Wert wie `**/*.md` waere als YAML-Alias
                # invalid. Das Literal nimmt alles wortwoertlich.
                zeilen.append(f"          {schluessel}: |")
                for extra in teil_zeilen:
                    if extra.strip():
                        zeilen.append(f"            {extra}")
            else:
                zeilen.append(f"          {schluessel}: {teil_zeilen[0]}")
    zeilen.extend(_enforcement_tail(g))
    return zeilen


def _tracker_hydratation() -> list[str]:
    """Der Schritt, der den Tracker-Stand in der CI messbar macht (4t8, 1jg.3).

    Installiert den gepinnten bd checksummverifiziert, holt den Tracker-Stand
    ueber refs/dolt/data — und rendert EINMAL, bevor der erste Gate laeuft.
    `BEAD_RENDER` zeigt auf genau dieses Render: alle Leser des Laufs nehmen
    denselben Stand statt je einer eigenen Messung (D-52, Bedingung 2). Der
    Schritt ist eine Vorbedingung und traegt deshalb wie checkout und
    setup-deps kein `if` (siehe _schritt). `bd bootstrap` klont via git+https
    in einem eigenen Verzeichnis: der Credential-Header von actions/checkout
    gilt nur lokal im Checkout, darum hebt der Schritt ihn nach --global.
    Beim Bootstrap beruehrt bd ausserdem .beads/.gitignore und
    .beads/config.yaml im Checkout — genau dafuer ist dieser Schritt die
    Stelle, an der das passieren darf.
    """
    return [
        "      - name: Hydrate the tracker (pinned bd, checksum-verified)",
        "        id: setup-tracker",
        "        run: |",
        "          bash tools/beads/install.sh",
        "          git fetch origin refs/dolt/data:refs/dolt/data",
        '          header="$(git config --local http.https://github.com/.extraheader || true)"',
        '          if [ -n "$header" ]; then',
        '            git config --global http.https://github.com/.extraheader "$header"',
        # Lokal UND global gesetzt schickt git den Header doppelt ("Duplicate
        # header: Authorization"), und bd bootstrap fiel still auf die
        # committete Kopie zurueck — bis bead 1jg.3 las die CI den Tracker nie
        # aus refs/dolt/data. Der lokale Eintrag geht, der globale bleibt.
        "            git config --local --unset-all http.https://github.com/.extraheader",
        "          fi",
        "          bash tools/bd bootstrap --yes",
        "          mkdir -p .beads",
        "          python3 scripts/render_beads_export.py",
        '          echo "BEAD_RENDER=$PWD/.beads/issues.jsonl" >> "$GITHUB_ENV"',
    ]


def _checkout(job_gates: list[dict[str, Any]]) -> list[str]:
    """Der Checkout eines Jobs — mit voller Historie nur, wenn ein Gate sie braucht.

    Der gehostete Checkout holt einen Commit. Ein Gate, das den letzten
    Aenderungstag einer Datei fragt (`frontmatter-current`), bekaeme fuer jede
    Datei den ausgecheckten Commit zurueck. Es deklariert deshalb `needs_history`,
    und der Job dieses Gates holt alles; kein anderer Job (bead coding-harness-qd7).
    """
    if any(g["needs_history"] for g in job_gates):
        return ["      - uses: actions/checkout@v4", "        with:", "          fetch-depth: 0"]
    return ["      - uses: actions/checkout@v4"]


def _toolchain(python_version: str) -> list[str]:
    """The toolchain steps: Python everywhere, pinned Pi where tools/pi exists — in this order.

    `actions/setup-python` first: `python3` after it is the declared interpreter,
    and `INSTALL` then installs the hash-checked lock into exactly that one
    (bead coding-harness-ei0). `actions/setup-node` reads the exact runtime from
    `tools/pi/.node-version`, and `tools/pi/install.sh` installs the locked Pi
    that both jobs' pytest then runs the offline contracts against (ADR 0019).
    Like checkout, none of these steps carries the `if` of a gate: without them
    no gate has a subject.
    """
    steps = [
        "      - name: Set up the declared interpreter",
        "        id: setup-python",
        "        uses: actions/setup-python@v5",
        "        with:",
        f"          python-version: {python_version}",
        "      - name: Install the pinned toolchain",
        "        id: setup-deps",
        f"        run: {INSTALL}",
    ]
    if not (REPO_ROOT / "tools" / "pi").is_dir():
        return steps
    return steps + [
        "      - name: Set up the declared Node runtime",
        "        id: setup-node",
        "        uses: actions/setup-node@v4",
        "        with:",
        "          node-version-file: tools/pi/.node-version",
        "      - name: Install the pinned Pi",
        "        id: setup-pi",
        "        run: bash tools/pi/install.sh",
    ]


_EVENTS_IF = "github.event_name == 'push' || github.event_name == 'pull_request' || github.event_name == 'merge_group'"


def runners_step_condition(workdir: str) -> str:
    """The `if:` of a runners job's one leg step — skipped where `<workdir>/Cargo.toml` is absent.

    GitHub's `hashFiles(...)` returns the empty string when no file matches
    (docs: "Functions", `hashFiles`), so in a repository without the crate the
    step is skipped, the job succeeds and the summary accepts it.
    """
    return f"${{{{ !cancelled() && hashFiles('{workdir}/Cargo.toml') != '' }}}}"


def _runners_job(g: dict[str, Any], python_version: str) -> list[str]:
    """The job of a gate with `runners`: one leg per runner, checkout, Python, and one leg step.

    Same event admission and `fail-fast: false` as the matrix job. No toolchain
    install (the leg script uses the standard library only) and no `_toolchain`.
    """
    zeilen = [
        f"  {g['id']}:",
        f"    if: {_EVENTS_IF}",
        "    strategy:",
        "      fail-fast: false",
        "      matrix:",
        f"        os: [{', '.join(g['runners'])}]",
        "    runs-on: ${{ matrix.os }}",
        "    steps:",
        "      - uses: actions/checkout@v4",
        "      - name: Set up the declared interpreter",
        "        id: setup-python",
        "        uses: actions/setup-python@v5",
        "        with:",
        f"          python-version: {python_version}",
        f"      - name: {g['name']}",
        f"        id: {g['id']}",
        f"        if: {runners_step_condition(g['workdir'])}",
        f"        run: {g['command']} {g['workdir']}",
    ]
    zeilen.extend(_enforcement_tail(g))
    return zeilen


def _summary_job(extra_jobs: list[str] | None = None) -> list[str]:
    """The check `verify`: red unless every leg of the matrix job passed.

    `extra_jobs` are the ids of the generated runners jobs; the summary needs
    them next to the matrix job and tests each result for exactly `success`.

    The ruleset on `main` requires one check, `verify`, and it counts a skipped job
    as passed. So the job needs the matrix job, runs under `always()` (without it a
    failed or skipped `needs` skips this job too, and a skipped job reports
    success), and fails unless the legs' aggregate result is exactly `success` —
    not merely "not failure": `cancelled` and `skipped` are red too (bead
    coding-harness-ei0). The event condition keeps it off the schedule runs, where
    the matrix job is skipped on purpose.
    """
    ids = [MATRIX_JOB, *(extra_jobs or [])]
    needs = ids[0] if len(ids) == 1 else "[" + ", ".join(ids) + "]"
    # One `test … && test …` line: a shell without `-e` must not let a later
    # success hide an earlier failure.
    tests = " && ".join(f'test "${{{{ needs.{i}.result }}}}" = success' for i in ids)
    return [
        f"  {SUMMARY_JOB}:",
        f"    needs: {needs}",
        f"    if: always() && ({_EVENTS_IF})",
        "    runs-on: ubuntu-latest",
        "    steps:",
        "      - name: Every leg of the gates passed",
        "        run: |",
        *(f'          echo "{i}: ${{{{ needs.{i}.result }}}}"' for i in ids),
        f"          {tests}",
    ]


def generate_ci() -> str:
    """Die abgeleitete ci.yml — deterministisch, aus der einen Liste."""
    alle = gates()
    versionen = interpreters()
    # Quoted: an unquoted `3.10` is the number 3.1 to YAML. Built outside the f-string
    # below, which may not reuse its own quotes before Python 3.12.
    matrix = ", ".join(f'"{v}"' for v in versionen)
    # Bead 1jg.2: writer-only Gates misst nur die Schreibmaschine — die
    # abgeleitete ci.yml haelt sie deklariert raus, statt sie dort unmoeglich
    # laufen zu lassen. Ein writer-only Gate mit needs_tracker stoesst folglich
    # auch keine Hydratation an.
    in_ci = [g for g in alle if g["job"] == "verify" and misst_in(g, "ci")]
    # Bead coding-harness-a6ns.10: a gate with `runners` is a job of its own, one
    # leg per declared runner; it leaves the matrix job.
    runner_gates = [g for g in in_ci if runs_in_own_job(g)]
    pruefe = [g for g in in_ci if not runs_in_own_job(g)]
    drift = [g for g in alle if g["job"] == "drift" and misst_in(g, "ci")]
    aktionen = [g for g in pruefe if g["action"]]
    kommandos = [g for g in pruefe if not g["action"]]
    zeilen: list[str] = [
        "name: verify",
        "",
        "# GENERATED by `python3 scripts/ci_gates.py --generate-ci` from decisions/gates.yaml (D-10).",
        "# Hand-edits fail the ci-drift gate on purpose.",
        "",
        "on:",
        "  push:",
        f"    branches: [{MAIN_BRANCH}]",
        "  pull_request:",
        # The merge queue (bead coding-harness-eh42) builds a group's merge ref and asks for the
        # required check `verify` there; without this trigger a queued PR waits forever.
        "  merge_group:",
        "    types: [checks_requested]",
        "  schedule:",
        '    - cron: "23 4 * * *"',
        "  workflow_dispatch:",
        "",
        "concurrency:",
        "  group: verify-${{ github.event_name }}-${{ github.ref }}",
        "  cancel-in-progress: ${{ github.event_name == 'pull_request' }}",
        "",
        "jobs:",
        f"  {MATRIX_JOB}:",
        "    if: github.event_name == 'push' || github.event_name == 'pull_request' || github.event_name == 'merge_group'",
        # One leg per declared interpreter, and no fail-fast: a red leg must not
        # cancel the other, for the reason bead coding-harness-bl2 gave for steps.
        "    strategy:",
        "      fail-fast: false",
        "      matrix:",
        f"        python: [{matrix}]",
        "    runs-on: ubuntu-latest",
        "    steps:",
        *_checkout(pruefe),
        *_toolchain("${{ matrix.python }}"),
    ]
    # Bead coding-harness-4t8: der Schritt gehoert nur in Jobs, die einen Gate
    # mit needs_tracker haben — dort, wo niemand ihn braucht, waere er Dekoration.
    if any(g["needs_tracker"] for g in pruefe):
        zeilen.extend(_tracker_hydratation())
    for g in aktionen:
        zeilen.extend(_schritt(g))
    for g in kommandos:
        zeilen.extend(_schritt(g))
    for g in runner_gates:
        zeilen.extend(_runners_job(g, '"' + versionen[-1] + '"'))
    zeilen.extend(_summary_job([g["id"] for g in runner_gates]))
    # The drift gates read the outside world, not the interpreter: one run, under
    # the last declared interpreter.
    zeilen.extend(
        [
            "  drift:",
            "    if: github.event_name == 'schedule' || github.event_name == 'workflow_dispatch'",
            "    runs-on: ubuntu-latest",
            "    steps:",
            *_checkout(drift),
            *_toolchain('"' + versionen[-1] + '"'),
        ]
    )
    if any(g["needs_tracker"] for g in drift):
        zeilen.extend(_tracker_hydratation())
    for g in drift:
        zeilen.extend(_schritt(g))
    return "\n".join(zeilen) + "\n"


def check_ci() -> int:
    """0 = die committete ci.yml ist genau die Ableitung; 1 = Handgriff gesehen."""
    if not CI_FILE.is_file():
        print(f"ci.yml fehlt: {CI_FILE}")
        print("neu erzeugen: python3 scripts/ci_gates.py --generate-ci > .github/workflows/ci.yml")
        return 1
    soll = generate_ci()
    ist = CI_FILE.read_text(encoding="utf-8")
    if ist == soll:
        print("ci.yml ist genau die Ableitung der Gate-Datei.")
        return 0
    print("ci.yml weicht von der Ableitung ab — Handgriff gesehen (D-10).")
    print("neu erzeugen: python3 scripts/ci_gates.py --generate-ci > .github/workflows/ci.yml")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Liest die eine Gate-Liste und leitet alles daraus ab.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    ap.add_argument("--list", action="store_true", help="menschenlesbare Uebersicht")
    ap.add_argument("--commands", action="store_true", help="nur die ausfuehrbaren Kommandos")
    ap.add_argument(
        "--tsv",
        action="store_true",
        help="zu --commands: id<TAB>enforcement<TAB>kommando — fuer den Runner",
    )
    ap.add_argument("--job", choices=JOBS + SUBSETS, default="verify")
    ap.add_argument(
        "--skip-equivalents",
        action="store_true",
        help="Action-Aequivalente auslassen (die CI faehrt die Actions selbst)",
    )
    ap.add_argument(
        "--placement",
        choices=("lokal", "ci"),
        default=None,
        help="nur Gates, die in diesem Umfeld messen (bead 1jg.2): lokal "
        "schliesst hosted-only aus, ci schliesst writer-only aus",
    )
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--report", action="store_true", help="Commit-SHAs und Konfigurations-Hash")
    ap.add_argument("--check-schema", action="store_true", help="Gate-Datei gegen ihr Schema pruefen")
    ap.add_argument("--generate-ci", action="store_true", help="ci.yml auf stdout erzeugen")
    ap.add_argument("--check-ci", action="store_true", help="committete ci.yml gegen die Ableitung pruefen")
    ap.add_argument(
        "--catalog",
        action="store_true",
        help="the one list as a Markdown table on stdout (docs/governance/gate-catalog.md)",
    )
    args = ap.parse_args()

    if args.check_schema:
        try:
            doc = yaml.safe_load(GATE_FILE.read_text(encoding="utf-8"))
            fehler = validate_schema(doc)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            print(f"FEHLER: {exc}", file=sys.stderr)
            return 2
        if fehler:
            print("Gate-Datei verletzt das Schema:")
            for f in fehler:
                print(f"  - {f}")
            return 1
        print(f"Gate-Datei ok: {len(doc['gates'])} Gates, Schema {doc['schema_version']}.")
        return 0

    try:
        alle = gates()
    except (FileNotFoundError, ValueError, yaml.YAMLError) as exc:
        print(f"FEHLER: {exc}", file=sys.stderr)
        return 2

    if args.check_ci:
        return check_ci()

    if args.generate_ci:
        sys.stdout.write(generate_ci())
        return 0

    if args.report:
        print(json.dumps(report(args.job), indent=2))
        return 0

    if args.catalog:
        print(catalog_rows())
        return 0

    if args.format == "json":
        print(json.dumps(alle, indent=2, ensure_ascii=False))
        return 0

    if args.commands:
        auswahl = [
            g
            for g in alle
            if in_job(g, args.job)
            and g["local_runnable"]
            and (not args.placement or misst_in(g, args.placement))
            and not (args.skip_equivalents and g["via_local_equivalent"])
            # A runners gate runs only in its own generated job; filtered and TSV
            # output drops it as `selection_at` does (bead coding-harness-a6ns.10).
            and not (runs_in_own_job(g) and (args.placement or args.tsv))
        ]
        # Nur der lokale Lauf sortiert (bead coding-harness-bxxt.1): seconds
        # vor minutes, stabil — innerhalb einer Klasse bleibt die
        # Deklarationsordnung. Die Auswahl wird vorher gefiltert: Sortieren
        # veraendert nie, WER misst, nur wann. `gates()`, die CI-Ableitung und
        # jede andere Ausgabe bleiben in Deklarationsordnung.
        if args.placement == "lokal":
            auswahl = kostenordnung(auswahl)
        for g in auswahl:
            if args.tsv:
                print(f"{g['id']}\t{g['enforcement']}\t{g['command']}")
            elif g["runners"]:
                print(f"{g['command']} {g['workdir']} — runners: {', '.join(g['runners'])}")
            else:
                print(g["command"])
        return 0

    lokal = [g for g in alle if g["local_runnable"]]
    print(f"{len(alle)} Gates in {GATE_FILE.relative_to(REPO_ROOT)} — {len(lokal)} lokal ausfuehrbar\n")
    for g in alle:
        marke = "~" if g["via_local_equivalent"] else (" " if g["local_runnable"] else "*")
        takt = " ⏱" if g["job"] == "drift" else ""
        print(f"{marke}{takt} [{g['id']}] {g['name']} (cost: {g['cost']})")
        if g["local_runnable"]:
            zusatz = "  (lokales Aequivalent der Action)" if g["via_local_equivalent"] else ""
            if g["placement"] == "writer":
                zusatz += " — laeuft nur lokal (make verify), nicht in der CI"
            if g["runners"]:
                zusatz += f" — runners: {', '.join(g['runners'])}; workdir: {g['workdir']}"
            print(f"      {g['command']}{zusatz}")
        else:
            print(f"      (Marketplace-Action: {g['action']}) — laeuft nur in der CI")
    print("\n~ = lokal ueber ein Ersatzwerkzeug · * = gar nicht lokal · ⏱ = Drift-Job (Timer).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
