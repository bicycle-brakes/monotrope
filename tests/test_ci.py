"""Tests about the CI itself — the gates that guard the gates.

Two failure shapes are meant to snag here, both measured:

1. **A gate whose trigger is narrower than its input is green because it never
   ran.** Until 2026-08-31, `.claude/**` and `.github/**` triggered not a single
   gate in this repo — a pull request that changed only a hook was merged
   unchecked.

2. **A copied gate list is the drift it was written against.**
   `verify_all.sh` must hold no commands of its own; it asks `ci_gates.py`,
   and that reads `ci.yml`.
"""

from __future__ import annotations

import ast
import builtins
import contextlib
import copy
import fcntl
import functools
import hashlib
import io
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import time
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
CI_FILE = REPO_ROOT / ".github" / "workflows" / "ci.yml"
RUNNER = REPO_ROOT / "scripts" / "verify_all.sh"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
import ci_gates  # noqa: E402
import verify_duration  # noqa: E402
import verify_lock  # noqa: E402
from ci_gates import gates, misst_in  # noqa: E402
from mutation_evidence import evidence, pruefling  # noqa: E402


def _einschraenkungen() -> dict[str, list[str]]:
    """Which path restrictions the triggers carry — per trigger, empty if none.

    Until 2026-09-08 there was an allowlist here (`paths:`), and this file
    checked whether it covers everything the gates read. It did not: nine
    tracked files triggered no run, among them `model-endpoints.yaml`, which
    RB-A6 rests on. The derivation could not see that, because it drew
    directories from string literals in the gate scripts — a root file does not
    appear in them.
    """
    doc = yaml.safe_load(CI_FILE.read_text(encoding="utf-8"))
    # `on` is parsed by PyYAML as the boolean True (YAML 1.1) — allow both forms.
    trigger = doc.get("on") or doc.get(True)
    gefunden: dict[str, list[str]] = {}
    for name in ("push", "pull_request"):
        block = trigger.get(name) or {}
        if not isinstance(block, dict):
            continue
        for schluessel in ("paths", "paths-ignore"):
            werte = block.get(schluessel) or []
            if werte:
                gefunden[f"{name}.{schluessel}"] = list(werte)
    return gefunden


# --------------------------------------------------------------------------
# 1 · The trigger covers what the gates read
# --------------------------------------------------------------------------


def test_ci_exists_and_has_gates() -> None:
    assert CI_FILE.is_file(), "There is no CI definition."
    assert len(gates()) >= 10, "The verification list is suspiciously short."


def test_the_trigger_does_not_restrict_paths() -> None:
    """Every change to a tracked file runs the gates.

    An allowlist ages with every new file — `model-endpoints.yaml` was added in
    a later PR, and nobody updated the filter. An exception list would be empty:
    `scripts/kit/probe.py` classifies EVERY tracked file via `git ls-files`, and
    `.gitignore` even changes which files it sees. There is no file whose change
    can touch no gate.
    """
    gefunden = _einschraenkungen()
    assert not gefunden, (
        "The CI trigger restricts paths: "
        + "; ".join(f"{k} = {v}" for k, v in sorted(gefunden.items()))
        + ". A file that triggers no run is merged unchecked — and the next "
        "uninvolved PR goes red for it."
    )


def _oberste_verzeichnisse() -> set[str]:
    """The tracked top-level directories.

    From `git ls-files`, not from `iterdir()`: a local `.venv/` or `htmlcov/`
    would otherwise have changed the set and made the test differ between CI
    and a developer machine.
    """
    ergebnis = subprocess.run(["git", "ls-files"], cwd=REPO_ROOT, capture_output=True, text=True, check=True)
    return {p.split("/", 1)[0] for p in ergebnis.stdout.splitlines() if "/" in p}


def _verzeichnisse_aus_quelltext(quelltext: str, oberste: set[str]) -> set[str]:
    """Which directories does this source text name as a path?

    Two spellings, and the second is the reason this function exists at all:

    1. as a literal with a slash — `"docs/journal/"`
    2. **segment by segment** — `REPO_ROOT / ".beads" / "issues.jsonl"`

    The first version of this check knew only (1). But the real read path of the
    `dangling-beads` gate is in form (2), and `.beads` came out only because it
    also happens to be in `SKIP_PREFIXES` — the list of directories the gate
    explicitly does **not** read. The check was green, and it was green on the
    token with the opposite meaning.

    Over-detection is harmless here and intended: a hit that is not a path makes
    the set larger and the test therefore stricter. Under-detection is the
    failure this is written against.
    """
    gefunden: set[str] = set()
    for zitat in re.findall(r"""["']([^"'\n]{1,200})["']""", quelltext):
        kopf = zitat.split("/", 1)[0]
        if kopf in oberste and (kopf == zitat or zitat.startswith(kopf + "/")):
            gefunden.add(kopf)
    return gefunden


def _verzeichnisse_die_die_gates_lesen() -> dict[str, set[str]]:
    """Derives from the gate commands which directories are read.

    The parametrisation above is a hand list: it checks that a known directory
    is in the filter, but not that the list is complete. A hand list is only as
    good as its last maintainer — and `.beads/` was missing from it, although
    `check_dangling_bead_ids.py` reads from it. Since bead 1jg.3 no reader opens
    `.beads/` itself any more — the ONE access point does. So the derivation
    follows the import: a gate script that loads `bead_render` reads what the
    access point reads.
    """
    oberste = _oberste_verzeichnisse()
    zugriffspunkt = REPO_ROOT / "scripts" / "bead_render.py"
    gelesen: dict[str, set[str]] = {}
    for gate in gates():
        for treffer in re.finditer(r"([A-Za-z0-9_./-]+\.py)\b", gate.get("command") or ""):
            rel = treffer.group(1)
            quelle = REPO_ROOT / rel
            if not quelle.is_file():
                continue
            quellen = [quelle.read_text(encoding="utf-8")]
            if "bead_render" in quellen[0] and zugriffspunkt.is_file():
                quellen.append(zugriffspunkt.read_text(encoding="utf-8"))
            for text in quellen:
                for verzeichnis in _verzeichnisse_aus_quelltext(text, oberste):
                    gelesen.setdefault(verzeichnis, set()).add(rel)
    return gelesen


def _deckt(muster: list[str], verzeichnis: str) -> bool:
    """Segment by segment, not as a string prefix.

    `scripts/**` does not cover `script/`, even though `startswith` claims it does.
    """
    return any(p == verzeichnis or p.startswith(verzeichnis + "/") for p in muster)


def test_no_directory_a_gate_reads_is_excluded() -> None:
    """No gate reads from a directory that an exception excludes.

    As long as `_einschraenkungen()` is empty, this is trivially true — the test
    stays anyway: it is the ratchet for the day someone adds an exception. The
    derivation below deliberately over-detects.
    """
    ausnahmen = [p for werte in _einschraenkungen().values() for p in werte]
    if not ausnahmen:
        gelesen = _verzeichnisse_die_die_gates_lesen()
        assert gelesen, "the derivation finds not a single directory that is read (RB-G7)"
        return
    getroffen = {
        verzeichnis: sorted(skripte)
        for verzeichnis, skripte in _verzeichnisse_die_die_gates_lesen().items()
        if _deckt(ausnahmen, verzeichnis)
    }
    assert not getroffen, "Exceptions exclude directories that gates read: " + "; ".join(
        f"{d}/ (read by {', '.join(s)})" for d, s in sorted(getroffen.items())
    )


def test_die_ableitung_sieht_die_segmentweise_schreibweise() -> None:
    """Control test on the form the first version failed on.

    `REPO_ROOT / ".beads" / "issues.jsonl"` — no slash in the literal. That is
    exactly how the read path stands in `check_dangling_bead_ids.py`.
    """
    quelle = 'EXPORT = REPO_ROOT / ".beads" / "issues.jsonl"'
    assert _verzeichnisse_aus_quelltext(quelle, {".beads", "docs"}) == {".beads"}


def test_die_ableitung_sieht_die_literale_schreibweise() -> None:
    """And the other form, so that the extension does not lose the first."""
    quelle = 'SKIP = ("docs/lessons/_rohbefunde/",)\nP = "scripts/x.py"'
    assert _verzeichnisse_aus_quelltext(quelle, {"docs", "scripts"}) == {"docs", "scripts"}


def test_die_ableitung_erfindet_nichts() -> None:
    """A source text without paths yields the empty set.

    Without this check, the detection could report everything quoted, and the
    test built on it would be mere noise.
    """
    assert _verzeichnisse_aus_quelltext('x = "hallo"\ny = "ein Satz mit Leerzeichen"', {"docs"}) == set()


def test_der_echte_lesepfad_des_bead_gates_wird_erkannt() -> None:
    """Not via SKIP_PREFIXES, but via the line that actually reads.

    The old test was green because `.beads/` happened to be in the list of
    excluded prefixes as well. Since bead 1jg.3 (step two), no gate opens the
    copy any more: the state travels as a render — BEAD_RENDER in CI, a temp
    render locally. What remains is exactly one place with the path literal, the
    synthetic-repo seam of the plans-registry gate (monkeypatch contract); the
    ratchet says: there must never be more than this one.
    """
    gelesen = _verzeichnisse_die_die_gates_lesen()
    assert gelesen.get(".beads") == {"scripts/plans_registry.py"}, (
        "more than the known test seam depends on the copy — a second path "
        "opens .beads/ beside the synthetic-repo shim of the plans-registry gate: "
        f"{gelesen.get('.beads')}"
    )


def test_die_ableitung_findet_ueberhaupt_etwas() -> None:
    """If it found nothing, the test above would be empty and therefore always green.

    Since bead 1jg.3 (step two), `.beads` is deliberately NOT part of it any
    more — the test above sets the ratchet against that.
    """
    gelesen = _verzeichnisse_die_die_gates_lesen()
    assert len(gelesen) >= 5, f"Only {len(gelesen)} directories derived: {sorted(gelesen)}"
    assert "docs" in gelesen


def test_every_gate_has_a_name_and_an_id() -> None:
    """The name is for humans, the id is the key of the local runner."""
    ohne_id = [g["name"] for g in gates() if not g["id"]]
    assert not ohne_id, f"Gates without an id: {ohne_id}"


def test_every_step_after_a_failing_gate_still_runs() -> None:
    """A step behind a valve needs `if:`, otherwise it drops out silently.

    `ramp_valves.py` deliberately returns `exit 1` as soon as a transition valve
    is due — that is its function, not a fault. GitHub Actions then skips every
    following step of the same job that carries no `if:`. A timer job whose
    checks fall silent from some date on keeps reporting green: not over a clean
    tree, but over a set from which the checks have disappeared.

    That is exactly what W-11 was: `provenance-history` stood without `if:`
    behind `ramp-valves` and would never have run again from 2026-10-31. The
    finding was visible a year ahead and still no test noticed it — because
    there was none that reads the order.
    """
    doc = yaml.safe_load(CI_FILE.read_text(encoding="utf-8"))
    verletzt: list[str] = []
    ventile = 0
    for job_name, job in (doc.get("jobs") or {}).items():
        gesehen = False
        for schritt in job.get("steps") or []:
            if gesehen and "if" not in schritt:
                verletzt.append(f"{job_name}.{schritt.get('id') or schritt.get('name')}")
            # `ramp_valves.py` is the one step that turns red on schedule.
            # Recognised by its command, not by its id: an id is renamed before
            # anyone reads this test.
            if "ramp_valves.py" in str(schritt.get("run", "")):
                gesehen = True
                ventile += 1
    # Without this line the test is silently green as soon as `ramp_valves.py`
    # occurs in no job any more — renamed, moved, pulled into another script. It
    # would then run over the empty set and report a pass, which is exactly the
    # class of failure it is written against.
    assert ventile, (
        "No step runs ramp_valves.py — this test ran over the empty set. Either "
        "the script was renamed, then the test follows it; or the valve is gone, "
        "then this test belongs deleted."
    )
    assert not verletzt, (
        f"Steps behind the valve without `if:` — they drop out as soon as a transition valve falls due: {verletzt}"
    )


def test_a_gate_that_needs_the_tracker_gets_a_hydration_step() -> None:
    """4t8, 1jg.3: tracker-reading gates measure in CI against ONE render.

    The hydration step (pinned bd, checksum-verified, refs/dolt/data) sits
    before the first gate that needs it, renders once and sets BEAD_RENDER — all
    readers of the run take the same state (D-52, condition 2). And only in jobs
    that have such a gate — since 1jg.3 the drift job too, because
    plans-registry-strict reads the tracker. A job without a tracker reader does
    not get the step: there it would be decoration.
    """
    import ci_gates

    ci = ci_gates.generate_ci()
    assert "tools/beads/install.sh" in ci, "the checksum-verified bd installation is missing"
    assert "refs/dolt/data" in ci, "the tracker transport is missing in the derivation"
    assert "git config --local --unset-all http.https://github.com/.extraheader" in ci, (
        "the checkout header sits locally and globally — git sends it twice, and "
        "bd bootstrap silently falls back instead of reading refs/dolt/data"
    )
    assert 'echo "BEAD_RENDER=$PWD/.beads/issues.jsonl" >> "$GITHUB_ENV"' in ci, (
        "the hydration does not render once up front — a render of its own per "
        "reader would be exactly the double measurement that D-52 stands against"
    )
    assert ci.index("id: setup-tracker") < ci.index("id: bead-export"), (
        "the hydration must come BEFORE the first tracker-reading gate"
    )

    drift_teil = ci[ci.index("\n  drift:") :]
    assert "setup-tracker" in drift_teil, (
        "plans-registry-strict reads the tracker — without a committed copy (bead 1jg.3) "
        "the drift job measures only with a hydration of its own"
    )
    assert drift_teil.index("id: setup-tracker") < drift_teil.index("id: plans-registry-strict")


def test_a_gate_that_needs_history_gets_a_full_checkout_only_in_its_job(monkeypatch: pytest.MonkeyPatch) -> None:
    """qd7: a hosted checkout holds one commit, so a gate that asks when a file last changed needs all of them.

    `frontmatter-current` declares `needs_history`: the derived `verify` job checks out with
    `fetch-depth: 0`, and the `drift` job, which has no such gate, does not. Without the flag
    no job may carry it, or the full clone would be a default and not a declaration.
    """
    import ci_gates

    ci = ci_gates.generate_ci()
    verify_teil, drift_teil = ci.split("\n  drift:", 1)
    assert "fetch-depth: 0" in verify_teil, "the verify job runs frontmatter-current on one commit of history"
    assert "fetch-depth: 0" not in drift_teil, "a job without such a gate must not pay for the full history"
    assert "        with:\n          fetch-depth: 0" in verify_teil.split("id: setup-deps")[0], (
        "the flag belongs to the checkout step"
    )

    alle = ci_gates.gates()
    monkeypatch.setattr(ci_gates, "gates", lambda: [{**g, "needs_history": False} for g in alle])
    assert "fetch-depth" not in ci_gates.generate_ci(), "with no gate asking, no job gets the full history"

    monkeypatch.setattr(ci_gates, "gates", lambda: [{**g, "needs_history": g["job"] == "drift"} for g in alle])
    verify_teil, drift_teil = ci_gates.generate_ci().split("\n  drift:", 1)
    assert "fetch-depth: 0" in drift_teil and "fetch-depth" not in verify_teil, "the flag follows its gate's job"


def test_the_schema_rejects_a_non_boolean_needs_history() -> None:
    """qd7: `needs_history: "yes"` is a schema error, and a boolean is not."""
    import ci_gates

    doc = yaml.safe_load(ci_gates.GATE_FILE.read_text(encoding="utf-8"))
    assert ci_gates.validate_schema(doc) == []
    ziel = next(g for g in doc["gates"] if g["id"] == "frontmatter-current")
    assert ziel["needs_history"] is True

    ziel["needs_history"] = "yes"
    fehler = ci_gates.validate_schema(doc)
    assert any("frontmatter-current" in f and "needs_history" in f for f in fehler), fehler


DOCS_SUBSET = {
    "plans-registry",
    "docs-links",
    "frontmatter-current",
    "dangling-beads",
    "decision-continuity",
    "adr-answers",
    "interview-minimums",
    "question-context",
    "criterion-ledger",
    "research-handoff",
    "markdownlint",
}


def test_the_docs_subset_holds_the_document_gates_and_no_code_gate() -> None:
    """77qj: `--job docs` selects exactly the declared document gates, each still in verify."""
    done = subprocess.run(
        [sys.executable, "scripts/ci_gates.py", "--commands", "--job", "docs", "--tsv"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    chosen = {line.split("\t", 1)[0] for line in done.stdout.splitlines() if line.strip()}
    assert chosen == DOCS_SUBSET, chosen
    assert not chosen & {"pytest", "ruff-check", "ruff-format", "leerprobe", "ruleset"}
    verify = {g["id"] for g in gates() if g["job"] == "verify"}
    assert verify >= DOCS_SUBSET, "a subset adds a selection; it never moves a gate out of verify"


def test_the_docs_subset_derives_no_ci_job() -> None:
    """77qj: the generated workflow is the same with and without the subset markers."""
    doc = yaml.safe_load(ci_gates.GATE_FILE.read_text(encoding="utf-8"))
    assert "docs" not in yaml.safe_load(ci_gates.generate_ci())["jobs"]
    assert any(g.get("subsets") for g in doc["gates"])


@pytest.mark.parametrize(
    ("gate_id", "value", "words"),
    [
        ("question-context", ["nightly"], "subsets must be"),
        ("question-context", [], "subsets must be"),
        ("question-context", "docs", "subsets must be"),
        ("question-context", ["docs", "docs"], "twice"),
        ("plans-registry-strict", ["docs"], "verify gates only"),
    ],
)
def test_the_schema_rejects_a_malformed_subset(gate_id: str, value: object, words: str) -> None:
    """77qj: an unknown, empty, scalar or doubled subset, or one on a drift gate, is a schema error."""
    doc = yaml.safe_load(ci_gates.GATE_FILE.read_text(encoding="utf-8"))
    assert ci_gates.validate_schema(doc) == [], "the control: the real gate file passes"
    ziel = next(g for g in doc["gates"] if g["id"] == gate_id)
    ziel["subsets"] = value
    fehler = ci_gates.validate_schema(doc)
    assert any(gate_id in f and words in f for f in fehler), fehler


def test_every_gate_step_runs_even_after_a_failing_gate() -> None:
    """bl2: a red gate does not silently switch off the later gates.

    The test above guards the one valve that is red on schedule
    (`ramp_valves.py`). The same dropout shape holds for EVERY gate stage:
    without `if: ${{ !cancelled() }}`, GitHub Actions skips all following steps
    as soon as a blocking gate is red — CI still fails, but over a set from
    which the later gates have disappeared, and it contradicts the local run.
    Two latent bugs (the lychee report against the strict kit probe;
    export-identity with a wrapper without a binary) had stayed hidden in
    exactly this way until the suite turned greener.

    checkout and setup-deps deliberately do not carry the `if`: without them no
    gate has a subject.

    A gate with `placement: writer` is left out of the workflow by declaration
    (`misst_in`), so it is not counted here; the count is of the gates the
    hosted run measures (rb-m6-one-account: the gate `ruleset`).
    """
    doc = yaml.safe_load(CI_FILE.read_text(encoding="utf-8"))
    gate_ids = {g["id"] for g in gates() if misst_in(g, "ci")}
    # A gate with `runners` is a job of its own (bead coding-harness-a6ns.10): its one leg step
    # carries the crate-presence condition next to `!cancelled()`, checked below.
    runner_gates = {g["id"]: g for g in gates() if misst_in(g, "ci") and g.get("runners")}
    fehlen: list[str] = []
    geprueft = 0
    for job_name, job in (doc.get("jobs") or {}).items():
        if job_name in runner_gates:
            legs = [s for s in job.get("steps") or [] if s.get("id") == job_name]
            assert len(legs) == 1, f"{job_name}: expected exactly one leg step, found {len(legs)}"
            geprueft += 1
            expected_if = ci_gates.runners_step_condition(runner_gates[job_name]["workdir"])
            if legs[0].get("if") != expected_if:
                fehlen.append(f"{job_name}.{job_name}")
            continue
        im_job = [s for s in job.get("steps") or [] if s.get("id") in gate_ids]
        if job_name == ci_gates.SUMMARY_JOB:
            # The summary job sums up the legs of the matrix job and measures
            # nothing itself — a gate step here would be a second measurement.
            assert not im_job, f"{job_name}: the summary job holds gate steps: {[s['id'] for s in im_job]}"
            continue
        assert im_job, f"{job_name}: no gate step — this test ran over the empty set."
        for schritt in im_job:
            geprueft += 1
            if schritt.get("if") != "${{ !cancelled() }}":
                fehlen.append(f"{job_name}.{schritt.get('id')}")
    assert geprueft == len(gate_ids), (
        f"{geprueft} of {len(gate_ids)} gates appear as steps — the test would have skipped some silently."
    )
    assert not fehlen, (
        "Gate steps without `if: ${{ !cancelled() }}` — as soon as an earlier "
        f"gate is red, they drop out silently and CI says less than the local run: {fehlen}"
    )


def test_every_step_with_an_id_also_carries_a_name() -> None:
    """W-7: the name half that `test_every_gate_has_a_name_and_an_id` cannot check.

    That test reads `gates()`, and `ci_gates.py:152` discards every step without
    `name` there before the list comes back — deliberately, since nameless steps
    are infrastructure. Exactly for that reason it *cannot* see the half it
    carries in its name: a gate step that someone creates without a name
    disappears silently from `ci_gates.py --list`, from the local runner and from
    every count, and no test goes red.

    So this test reads `ci.yml` directly. The criterion is the `id`: one assigns
    it in order to reference a step — whoever does that means a gate and not
    infrastructure.
    """
    doc = yaml.safe_load(CI_FILE.read_text(encoding="utf-8"))
    ohne_name = []
    mit_id = 0
    for job_name, job in (doc.get("jobs") or {}).items():
        for schritt in job.get("steps") or []:
            if not schritt.get("id"):
                continue
            mit_id += 1
            if not schritt.get("name"):
                ohne_name.append(f"{job_name}.{schritt['id']}")
    assert mit_id, "No step carries an id — this test ran over the empty set."
    assert not ohne_name, (
        f"Steps with an id but without a name — they drop out of ci_gates.py --list and the local runner: {ohne_name}"
    )


def test_the_makefile_runs_what_the_one_list_runs() -> None:
    """W-6: nothing pinned the Makefile, although it duplicates gate commands verbatim.

    `make test` and `make staleness` repeat what stands in `ci.yml` as a gate.
    If the step there changes its flags, the two drift apart silently — and
    being green locally while CI is red is exactly the state `verify_all.sh`
    argues against by holding no list of its own.

    What is compared is the **whole recipe line**, not a substring. The first
    version of this test asked `command in makefile` and stayed green when the
    control test appended `--tb=short` — an appended flag leaves the substring
    standing and is exactly the drift that is meant to be noticed here.
    """
    zeilen = {
        z.strip() for z in (REPO_ROOT / "Makefile").read_text(encoding="utf-8").splitlines() if z.startswith("\t")
    }
    aus_ci = {g["command"] for g in gates() if g.get("command")}
    verdoppelt = {
        "python3 -m pytest tests/ -q -n auto": "make test",
        "python3 scripts/plans_registry.py --check": "make staleness",
    }
    fehlt = []
    for befehl, target in verdoppelt.items():
        if befehl not in zeilen:
            fehlt.append(f"{target}: no recipe line reads exactly '{befehl}'")
        elif befehl not in aus_ci:
            fehlt.append(f"{target}: '{befehl}' is no longer in the one list (ci.yml)")
    assert not fehlt, "Makefile and the one list have drifted apart:\n  " + "\n  ".join(fehlt)


def test_concurrency_group_carries_the_event() -> None:
    """Otherwise a late run kills the one that executes the suite.

    What remains is a run reported green with the suite never run.
    """
    doc = yaml.safe_load(CI_FILE.read_text(encoding="utf-8"))
    gruppe = doc["concurrency"]["group"]
    assert "event_name" in gruppe, f"Concurrency group without an event: {gruppe}"


# --------------------------------------------------------------------------
# 1a · The verification runs against the merge ref (RB-G7)
#
# The names below avoid the forms `MUTATIONS_NAMEN` counts as mutation evidence
# (it is matched against names in this file): the planted-fault test is called
# `..._flags_...`, never `..._goes_red_...`. Otherwise it would count as the
# mutation evidence of some gate that has none.
# --------------------------------------------------------------------------

# Keys on `pull_request` that would narrow which pull requests are checked.
PR_TRIGGER_FILTERS = ("branches", "branches-ignore", "paths", "paths-ignore", "types")
# Git's global options (`-C <dir>`, `-c <k=v>`, `--git-dir=...`) may stand
# before the subcommand (phase 6, F-1); `gh pr checkout` moves the tree too.
_GIT_GLOBAL_OPTION = r"(?:\s+(?:-[Cc]\s+\S+|--?[\w-]+(?:=\S+)?))*"
_MOVES_THE_TREE = re.compile(
    r"\bgit" + _GIT_GLOBAL_OPTION + r"\s+(?:checkout|switch|reset|restore|pull|merge|rebase)\b"
    r"|\bgh\s+pr\s+checkout\b"
)


def _merge_ref_findings(doc: dict) -> list[str]:
    """What keeps the workflow from checking the pull request's merge ref; empty when nothing does.

    On `pull_request`, `actions/checkout` without `ref:` checks out
    `refs/pull/<n>/merge` (RB-G7, MG-2). The ruleset's freshness requirement
    makes that the merge which happens — the up-to-date flag, or, since
    2026-10-30, the merge queue that checks each group's candidate
    (`tests/test_repo_settings.py`).
    """
    findings: list[str] = []
    trigger = doc.get("on") or doc.get(True) or {}
    if not isinstance(trigger, dict) or "pull_request" not in trigger:
        findings.append("no `pull_request` trigger")
    else:
        block = trigger["pull_request"]
        if isinstance(block, dict):
            for key in PR_TRIGGER_FILTERS:
                if key in block:
                    findings.append(f"`pull_request` carries the filter `{key}`")
    if isinstance(trigger, dict) and "pull_request_target" in trigger:
        findings.append("a `pull_request_target` trigger checks the base, not the merge ref")

    jobs = doc.get("jobs") or {}
    matrix_job = jobs.get(ci_gates.MATRIX_JOB)
    if not isinstance(matrix_job, dict):
        findings.append(f"no job `{ci_gates.MATRIX_JOB}`")
    else:
        if "pull_request" not in str(matrix_job.get("if", "")):
            findings.append(f"job `{ci_gates.MATRIX_JOB}` does not run on `pull_request` (its `if`)")
        gate_ids = {g["id"] for g in gates()}
        before_gates = []
        for step in matrix_job.get("steps") or []:
            if step.get("id") in gate_ids:
                break
            before_gates.append(step)
        if not any(str(s.get("uses", "")).startswith("actions/checkout@") for s in before_gates):
            findings.append(f"job `{ci_gates.MATRIX_JOB}` has no `actions/checkout` step before its first gate")

    for job_name, job in jobs.items():
        for step in (job or {}).get("steps") or []:
            label = f"job `{job_name}`, step `{step.get('name') or step.get('id') or step.get('uses') or '?'}`"
            if str(step.get("uses", "")).startswith("actions/checkout@"):
                given = step.get("with") or {}
                for key in ("ref", "repository"):
                    if key in given:
                        findings.append(f"{label}: the checkout sets `{key}`, so it is not the merge ref")
            if _MOVES_THE_TREE.search(str(step.get("run", ""))):
                findings.append(f"{label}: a `run` moves the checked-out tree")
    return findings


def test_the_verification_runs_against_the_merge_ref() -> None:
    sources = [
        ("ci.yml", CI_FILE.read_text(encoding="utf-8")),
        ("generate_ci()", ci_gates.generate_ci()),
    ]
    for source, text in sources:
        findings = _merge_ref_findings(yaml.safe_load(text))
        assert findings == [], f"{source} does not check the merge ref:\n  " + "\n  ".join(findings)


def _checkout_of(doc: dict, job: str) -> dict:
    return next(s for s in doc["jobs"][job]["steps"] if str(s.get("uses", "")).startswith("actions/checkout@"))


def _trigger_of(doc: dict) -> dict:
    return doc["on"] if "on" in doc else doc[True]


def _plant_head_sha(doc: dict) -> None:
    _checkout_of(doc, ci_gates.MATRIX_JOB).setdefault("with", {})["ref"] = "${{ github.event.pull_request.head.sha }}"


def _plant_head_ref(doc: dict) -> None:
    _checkout_of(doc, "drift").setdefault("with", {})["ref"] = "${{ github.head_ref }}"


def _plant_repository(doc: dict) -> None:
    _checkout_of(doc, ci_gates.MATRIX_JOB).setdefault("with", {})["repository"] = "someone/else"


def _plant_no_pull_request(doc: dict) -> None:
    del _trigger_of(doc)["pull_request"]


def _plant_pull_request_target(doc: dict) -> None:
    trigger = _trigger_of(doc)
    trigger["pull_request_target"] = trigger.pop("pull_request")


def _plant_branches_filter(doc: dict) -> None:
    _trigger_of(doc)["pull_request"] = {"branches": ["main"]}


def _plant_matrix_job_off_pull_request(doc: dict) -> None:
    doc["jobs"][ci_gates.MATRIX_JOB]["if"] = "github.event_name == 'push'"


def _plant_no_checkout(doc: dict) -> None:
    steps = doc["jobs"][ci_gates.MATRIX_JOB]["steps"]
    steps.remove(_checkout_of(doc, ci_gates.MATRIX_JOB))


def _plant_git_checkout_step(doc: dict) -> None:
    steps = doc["jobs"][ci_gates.MATRIX_JOB]["steps"]
    steps.insert(1, {"name": "Move to the head", "run": "git checkout ${{ github.head_ref }}"})


def _plant_git_checkout_with_a_global_option(doc: dict) -> None:
    steps = doc["jobs"][ci_gates.MATRIX_JOB]["steps"]
    steps.insert(1, {"name": "Move to the head", "run": "git -C . checkout ${{ github.event.pull_request.head.sha }}"})


def _plant_gh_pr_checkout(doc: dict) -> None:
    steps = doc["jobs"][ci_gates.MATRIX_JOB]["steps"]
    steps.insert(1, {"name": "Move to the head", "run": "gh pr checkout ${{ github.event.number }}"})


def _plant_git_pull_step(doc: dict) -> None:
    steps = doc["jobs"][ci_gates.MATRIX_JOB]["steps"]
    steps.insert(1, {"name": "Pull the head", "run": "git pull origin ${{ github.head_ref }}"})


@pytest.mark.parametrize(
    "plant",
    [
        pytest.param(_plant_head_sha, id="head-sha-on-the-matrix-checkout"),
        pytest.param(_plant_head_ref, id="head-ref-on-the-drift-checkout"),
        pytest.param(_plant_repository, id="another-repository"),
        pytest.param(_plant_no_pull_request, id="no-pull-request-trigger"),
        pytest.param(_plant_pull_request_target, id="pull-request-target"),
        pytest.param(_plant_branches_filter, id="branches-filter"),
        pytest.param(_plant_matrix_job_off_pull_request, id="matrix-job-off-pull-request"),
        pytest.param(_plant_no_checkout, id="no-checkout"),
        pytest.param(_plant_git_checkout_step, id="git-checkout-step"),
        pytest.param(_plant_git_pull_step, id="git-pull-step"),
        pytest.param(_plant_git_checkout_with_a_global_option, id="git-c-checkout-step"),
        pytest.param(_plant_gh_pr_checkout, id="gh-pr-checkout-step"),
    ],
)
def test_the_merge_ref_check_flags_a_planted_fault(plant: Callable[[dict], None]) -> None:
    doc = copy.deepcopy(_ci_doc())
    assert _merge_ref_findings(doc) == [], "the committed workflow must be clean before a fault is planted"
    plant(doc)
    assert _merge_ref_findings(doc), f"{plant.__name__} left no finding"


def test_the_merge_ref_check_flags_a_ref_the_generator_emits(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        ci_gates,
        "_checkout",
        lambda _gates: [
            "      - uses: actions/checkout@v4",
            "        with:",
            "          ref: ${{ github.head_ref }}",
        ],
    )
    assert _merge_ref_findings(yaml.safe_load(ci_gates.generate_ci()))


# --------------------------------------------------------------------------
# 1b · One leg per declared interpreter, and one check that sums them up
#      (bead coding-harness-ei0)
# --------------------------------------------------------------------------

# Criterion 5 states the install command literally, and so does this test: if
# the generator's own constant drifted, comparing against it alone would stay
# green on the very fault it is meant to catch.
LOCK_INSTALL = "python3 -m pip install --require-hashes -r requirements-ci.txt"
_PIP_INSTALL = re.compile(r"\bpip3?\s+install\b")


def _ci_doc(text: str | None = None) -> dict:
    return yaml.safe_load(CI_FILE.read_text(encoding="utf-8") if text is None else text)


GATE_FILE_PATH = REPO_ROOT / "decisions" / "gates.yaml"


def _declared() -> list[str]:
    """`tools.python`, read from the gate file here and not through `ci_gates.interpreters()`.

    The generator reads the same key; a yardstick taken from the function under
    test moves with it, so a generator that reordered or invented interpreters
    would be measured against its own output (project-lock findings F-4).
    """
    return list(yaml.safe_load(GATE_FILE_PATH.read_text(encoding="utf-8"))["tools"]["python"])


def _matrix(job: dict) -> list[str]:
    """The interpreters of a job's matrix — and nothing else may be in it.

    A key besides `python` (`include`, `exclude`, a second axis) adds or removes
    legs that `tools.python` does not declare, and reading only `python` would
    never show it.
    """
    matrix = job["strategy"]["matrix"]
    assert set(matrix) == {"python"}, f"the matrix holds keys besides python: {sorted(matrix)}"
    return list(matrix["python"])


def _install_runs(job: dict) -> list[str]:
    return [s["run"] for s in job.get("steps") or [] if _PIP_INSTALL.search(str(s.get("run", "")))]


def _setup_python_index(job: dict) -> int | None:
    for i, s in enumerate(job.get("steps") or []):
        if str(s.get("uses", "")).startswith("actions/setup-python@"):
            return i
    return None


def _install_index(job: dict) -> int | None:
    for i, s in enumerate(job.get("steps") or []):
        if _PIP_INSTALL.search(str(s.get("run", ""))):
            return i
    return None


def test_every_declared_interpreter_gets_a_leg(monkeypatch: pytest.MonkeyPatch) -> None:
    """The matrix is `tools.python`, not a copy of it — and every verify gate runs in it.

    The second half is read off a generated file after the declaration changed:
    a matrix written as a literal in the generator would pass the first half and
    fail here.
    """
    declared = _declared()
    assert ci_gates.interpreters() == declared, "the generator reads another list than tools.python"
    assert declared, "tools.python declares no interpreter — the matrix would be empty"
    job = _ci_doc()["jobs"][ci_gates.MATRIX_JOB]
    assert _matrix(job) == declared, f"matrix {_matrix(job)} differs from tools.python {declared}"
    assert job["strategy"].get("fail-fast") is False, "a red leg must not cancel the other"

    in_ci = [g["id"] for g in gates() if g["job"] == "verify" and ci_gates.misst_in(g, "ci") and not g.get("runners")]
    assert in_ci, "no verify gate measures in CI — this test ran over the empty set"
    steps = {s.get("id") for s in job["steps"]}
    assert not [i for i in in_ci if i not in steps], f"verify gates missing from the matrix job: {set(in_ci) - steps}"
    # A gate with runners is a job of its own, with exactly its declared runner matrix.
    for g in gates():
        if g["job"] == "verify" and ci_gates.misst_in(g, "ci") and g.get("runners"):
            own = _ci_doc()["jobs"][g["id"]]
            assert own["strategy"]["matrix"] == {"os": g["runners"]}, own["strategy"]
            assert g["id"] not in steps, f"{g['id']} runs in the matrix job as well as in its own job"

    monkeypatch.setattr(ci_gates, "interpreters", lambda: ["3.11", "3.12", "3.13"])
    generated = _ci_doc(ci_gates.generate_ci())
    assert _matrix(generated["jobs"][ci_gates.MATRIX_JOB]) == ["3.11", "3.12", "3.13"]


def test_push_starts_the_workflow_only_on_main() -> None:
    """A branch without a pull request costs no hosted minutes; its pull request is its check."""
    assert ci_gates.MAIN_BRANCH == "main"
    for doc in (_ci_doc(), _ci_doc(ci_gates.generate_ci())):
        trigger = _trigger_of(doc)
        assert trigger["push"] == {"branches": ["main"]}, f"push trigger: {trigger['push']!r}"
        assert trigger["pull_request"] is None, f"pull_request is filtered: {trigger['pull_request']!r}"


def test_one_version_is_the_interpreter_floor() -> None:
    """`requires-python`, the ruff target and the oldest declared interpreter name one version."""
    import tomllib

    # The oldest by version, not the first entry: ["3.12", "3.11"] adds a leg below the floor (phase 6, F-3)
    oldest = min(_declared(), key=lambda v: tuple(int(part) for part in v.split(".")))
    project = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    ruff = tomllib.loads((REPO_ROOT / "ruff.toml").read_text(encoding="utf-8"))
    assert project["project"]["requires-python"] == f">={oldest}"
    assert ruff["target-version"] == "py" + oldest.replace(".", "")


def test_the_cloud_environment_builds_the_venv_with_the_floor() -> None:
    """The cloud setup script builds this repository's `.venv` with the oldest declared interpreter."""
    oldest = _declared()[0]
    script = (REPO_ROOT / "tools" / "cloud-env" / "setup.sh").read_text(encoding="utf-8")
    # The block ends at its own closing `fi` line, not at any word that starts with "fi" (L3-2)
    block = re.split(r"^fi$", script.split("R=/home/user/coding-harness", 1)[1], maxsplit=1, flags=re.M)[0]
    venv = [line for line in block.splitlines() if "uv venv" in line]
    assert len(venv) == 1, f"expected one `uv venv` in the coding-harness block, found {venv!r}"
    assert f"--python {oldest} " in venv[0], f"venv built with another interpreter than {oldest}: {venv[0]!r}"


def test_only_pull_request_runs_cancel_superseded_runs() -> None:
    """`cancel-in-progress` is true for a pull request and for nothing else: a push run is never cancelled."""
    for doc in (_ci_doc(), _ci_doc(ci_gates.generate_ci())):
        cancel = doc["concurrency"]["cancel-in-progress"]
        assert isinstance(cancel, str), f"a literal {cancel!r} holds for every event"
        assert re.fullmatch(r"\$\{\{\s*github\.event_name == 'pull_request'\s*\}\}", cancel), cancel
        # Exact: a group with `${{ github.run_id }}` separates the runs it should cancel (phase 6, F-2)
        assert doc["concurrency"]["group"] == "verify-${{ github.event_name }}-${{ github.ref }}", doc["concurrency"]


def test_the_schedule_runs_only_the_drift_job() -> None:
    """The matrix job and the summary job admit `push`, `pull_request` and `merge_group`, never `schedule` or a
    manual start."""
    events = "github.event_name == 'push' || github.event_name == 'pull_request' || github.event_name == 'merge_group'"
    # Exact conditions, not substrings: an appended `|| true` keeps every event name in place and
    # still runs the matrix on schedule and manual start (phase 6, F-1)
    expected = {ci_gates.MATRIX_JOB: events, ci_gates.SUMMARY_JOB: f"always() && ({events})"}
    for doc in (_ci_doc(), _ci_doc(ci_gates.generate_ci())):
        for name, condition in expected.items():
            assert doc["jobs"][name]["if"] == condition, doc["jobs"][name]["if"]
        drift = [job for job in doc["jobs"].values() if "schedule" in str(job.get("if", ""))]
        assert drift and all(
            job["if"] == "github.event_name == 'schedule' || github.event_name == 'workflow_dispatch'" for job in drift
        ), [job.get("if") for job in drift]


def test_the_toolchain_comes_only_from_the_lock() -> None:
    """Every install in the workflow is the one hash-checked install of the lock."""
    assert ci_gates.INSTALL == LOCK_INSTALL, f"the generator installs {ci_gates.INSTALL!r}"
    installing = {name: _install_runs(job) for name, job in _ci_doc()["jobs"].items() if _install_runs(job)}
    assert set(installing) >= {ci_gates.MATRIX_JOB, "drift"}, f"jobs that install: {sorted(installing)}"
    for name, runs in installing.items():
        assert runs == [LOCK_INSTALL], f"{name}: installs {runs}, not exactly once the lock"


def test_every_job_sets_a_declared_interpreter_before_installing() -> None:
    declared = _declared()
    checked = 0
    for name, job in _ci_doc()["jobs"].items():
        install = _install_index(job)
        if install is None:
            continue
        checked += 1
        setup = _setup_python_index(job)
        assert setup is not None, f"{name}: installs without actions/setup-python"
        assert setup < install, f"{name}: setup-python (step {setup}) comes after the install (step {install})"
        version = job["steps"][setup]["with"]["python-version"]
        if name == ci_gates.MATRIX_JOB:
            assert version == "${{ matrix.python }}", f"{name}: python-version is {version!r}"
            assert set(_matrix(job)) <= set(declared)
        else:
            assert version in declared, f"{name}: python-version {version!r} is not declared ({declared})"
    assert checked >= 2, f"only {checked} job(s) install — this test ran over too few jobs"


def test_real_pi_is_provisioned_before_contracts() -> None:
    """Criterion 12 (pi-pin): both toolchain jobs set up the exact declared Node and install the locked Pi with the shared installer, before pytest runs.

    Planted faults: dropping the Node step, duplicating the runtime version as a
    literal, a job-local installer instead of `tools/pi/install.sh`, or letting
    the install fail softly — each turned this red. The order anchor is each
    job's first gate step: the drift job runs neither pytest nor ramp_valves.
    """
    declared_node = (REPO_ROOT / "tools" / "pi" / ".node-version").read_text(encoding="utf-8").strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", declared_node), "the Node runtime declaration is not an exact version"
    checked = 0
    for name, job in _ci_doc()["jobs"].items():
        if _install_index(job) is None:
            continue
        checked += 1
        steps = job["steps"]
        node = next((step for step in steps if step.get("id") == "setup-node"), None)
        assert node is not None, f"{name}: no declared Node runtime is set up"
        assert node["uses"] == "actions/setup-node@v4", f"{name}: the Node runtime comes from {node.get('uses')!r}"
        assert node["with"]["node-version-file"] == "tools/pi/.node-version", (
            f"{name}: the runtime is not read from the repository's declaration"
        )
        assert "if" not in node and "continue-on-error" not in node, f"{name}: the Node setup can fail softly"
        pi = next((step for step in steps if step.get("id") == "setup-pi"), None)
        assert pi is not None, f"{name}: the pinned Pi is not installed"
        assert pi["run"] == "bash tools/pi/install.sh", (
            f"{name}: the installer is {pi.get('run')!r}, not the shared one"
        )
        assert "if" not in pi and "continue-on-error" not in pi, f"{name}: the Pi install can fail softly"
        # The anchor is the job's first gate-shaped step — one that runs a
        # command under `!cancelled()`. In the matrix job that is the pytest
        # step the contracts ride on; the drift job runs neither pytest nor a
        # ramp_valves step, so its first gate anchors the same order there.
        first_gate = next(
            (index for index, step in enumerate(steps) if "run" in step and step.get("if") == "${{ !cancelled() }}"),
            None,
        )
        assert first_gate is not None, f"{name}: the job runs no gate the provisioning must precede"
        assert steps.index(node) < first_gate, f"{name}: contracts could run before their Node existed"
        assert steps.index(pi) < first_gate, f"{name}: contracts could run before the pinned Pi existed"
    assert checked >= 2, f"only {checked} job(s) provision — this test ran over too few jobs"
    assert ci_gates.generate_ci() == CI_FILE.read_text(encoding="utf-8"), (
        "the committed ci.yml is not the generated one"
    )


def test_the_summary_check_passes_only_when_every_leg_passed() -> None:
    """The ruleset requires `verify`, and GitHub counts a skipped job as passed.

    So the check must need the matrix job, survive its failure (`always()`), and
    pass only on `success` — run here, through the shell GitHub would use, with
    the one good result, the three bad ones the ruleset's wording names and two
    more GitHub produces live (`abandoned`, an empty result). A step that
    refuses a list of bad results passes the last two; a step that refuses too
    much fails the first. Neither the step nor the job it sits in, nor the
    matrix job, may carry `continue-on-error`: it would keep a red leg from
    turning the check red.
    """
    doc = _ci_doc()
    assert ci_gates.SUMMARY_JOB == "verify", "the ruleset on main requires the check `verify`"
    job = doc["jobs"][ci_gates.SUMMARY_JOB]
    needs = job.get("needs")
    runner_ids = [g["id"] for g in gates() if g["job"] == "verify" and misst_in(g, "ci") and g.get("runners")]
    assert (needs if isinstance(needs, list) else [needs]) == [ci_gates.MATRIX_JOB, *runner_ids], f"needs: {needs!r}"
    condition = job["if"]
    assert "always()" in condition, (
        f"without always() a red leg skips this job, and a skipped job reports success: {condition}"
    )
    assert "push" in condition and "pull_request" in condition, condition
    assert "schedule" not in condition, condition
    assert "name" not in job, "the id of the job is the check's context; a `name:` would rename the check"
    names = [j for j, d in doc["jobs"].items() if d.get("name", j) == "verify"]
    assert names == ["verify"], f"exactly one job may report the check `verify`, found {names}"
    assert doc["jobs"][ci_gates.MATRIX_JOB]["strategy"]["fail-fast"] is False

    assert len(job["steps"]) == 1, "the summary job holds one step"
    step = job["steps"][0]
    for where, holder in (
        ("the summary step", step),
        ("the summary job", job),
        ("the matrix job", doc["jobs"][ci_gates.MATRIX_JOB]),
    ):
        assert "continue-on-error" not in holder, (
            f"{where} carries continue-on-error: a red leg would no longer turn the check `verify` red"
        )
    run = step["run"]
    placeholder = "${{ needs." + ci_gates.MATRIX_JOB + ".result }}"
    assert placeholder in run, f"the step does not read the matrix job's result: {run!r}"
    # Exactly one result passes. A list of the bad ones cannot keep up: `abandoned`
    # was seen live in run 37375079831, and an empty result is what a missing
    # `needs` entry would hand over.
    for result, expected in (
        ("success", 0),
        ("failure", 1),
        ("cancelled", 1),
        ("skipped", 1),
        ("abandoned", 1),
        ("", 1),
    ):
        filled = run.replace(placeholder, result)
        for other in runner_ids:  # every other needed job succeeded; only the matrix job's result varies
            filled = filled.replace("${{ needs." + other + ".result }}", "success")
        done = subprocess.run(["sh", "-c", filled], capture_output=True, text=True)
        assert done.returncode == expected, (
            f"result {result!r}: exit {done.returncode}, expected {expected}\n{done.stdout}"
        )


# --------------------------------------------------------------------------
# 1b-2 · A gate with `runners` is a job of its own, one leg per platform
#        (bead coding-harness-a6ns.10, the supervisor crate's three systems)
#
# The tests build the gate as a fixture on top of the real gate list, so they
# hold whether or not the repository's own list already declares it, and they
# name no script outside the generator.
# --------------------------------------------------------------------------

_RUNNERS_ID = "supervisor-platforms"
_RUNNERS_GATE = {
    "id": _RUNNERS_ID,
    "title": "The supervisor crate builds and tests on three systems",
    "command": "python3 scripts/supervisor_leg.py",
    "job": "verify",
    "cost": "minutes",
    "enforcement": "block",
    "floor": False,
    "placement": "hosted",
    "runners": ["macos-latest", "ubuntu-latest", "windows-latest"],
    "workdir": "tools/supervisor",
    "reason": "The skeleton must build and test on every supported system before later slices rely on it.",
}
_EVENTS = "github.event_name == 'push' || github.event_name == 'pull_request' || github.event_name == 'merge_group'"


def _runners_gate_file(tmp_path: Path, **override: object) -> Path:
    """A schema-4 gate file: the real list, with the runners gate declared once, as given."""
    doc = yaml.safe_load(GATE_FILE_PATH.read_text(encoding="utf-8"))
    doc["schema_version"] = 4
    doc["gates"] = [g for g in doc["gates"] if g["id"] != _RUNNERS_ID]
    doc["gates"].append({**_RUNNERS_GATE, **override})
    path = tmp_path / "decisions" / "gates.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    return path


def _generated_with_runners(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, **override: object) -> dict:
    monkeypatch.setattr(ci_gates, "GATE_FILE", _runners_gate_file(tmp_path, **override))
    return yaml.safe_load(ci_gates.generate_ci())


def _summary_exit(run: str, results: dict[str, str]) -> int:
    """Run a summary step through `sh` with each `${{ needs.<id>.result }}` replaced by its result."""
    filled = run
    for job_id, result in results.items():
        filled = filled.replace("${{ needs." + job_id + ".result }}", result)
    assert "${{" not in filled, f"a needed job's result is left unfilled: {filled!r}"
    return subprocess.run(["sh", "-c", filled], capture_output=True, text=True).returncode


def test_supervisor_matrix_covers_platforms_and_events(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Criterion 5: three platforms, the three events, and exactly one leg step that runs the leg script in the crate.

    The leg script's two locked commands are held by `tests/test_supervisor_skeleton.py`; here
    the generated job must start it once, in the declared workdir, on every platform and event.
    """
    doc = _generated_with_runners(monkeypatch, tmp_path)
    job = doc["jobs"][_RUNNERS_ID]
    platforms = ["macos-latest", "ubuntu-latest", "windows-latest"]
    assert job["strategy"] == {"fail-fast": False, "matrix": {"os": platforms}}
    assert job["runs-on"] == "${{ matrix.os }}"
    assert job["if"] == _EVENTS, job["if"]
    assert "schedule" not in job["if"] and "workflow_dispatch" not in job["if"]
    trigger = _trigger_of(doc)
    assert trigger["push"] == {"branches": ["main"]} and "pull_request" in trigger and "merge_group" in trigger

    steps = job["steps"]
    assert [s.get("uses") for s in steps[:2]] == ["actions/checkout@v4", "actions/setup-python@v5"]
    assert steps[1]["with"]["python-version"] == _declared()[-1]
    legs = [s for s in steps if s.get("id") == _RUNNERS_ID]
    assert len(legs) == 1, "exactly one leg step"
    assert legs[0]["run"] == "python3 scripts/supervisor_leg.py tools/supervisor", legs[0]["run"]
    assert "working-directory" not in legs[0], "the script takes the workdir as its argument"
    assert "continue-on-error" not in legs[0], "a blocking gate's leg must be able to turn the check red"
    others = [s for s in steps if s is not legs[0]]
    assert not [s for s in others if "cargo" in json.dumps(s)], "cargo runs only inside the leg script"
    assert _RUNNERS_ID in doc["jobs"][ci_gates.SUMMARY_JOB]["needs"]


def test_verify_requires_supervisor_matrix_success(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Criterion 6: a failed, cancelled, skipped or missing platform job cannot give a green `verify`."""
    doc = _generated_with_runners(monkeypatch, tmp_path)
    summary = doc["jobs"][ci_gates.SUMMARY_JOB]
    assert summary["needs"] == [ci_gates.MATRIX_JOB, _RUNNERS_ID], summary["needs"]
    assert "always()" in summary["if"], "without always() a red platform job skips the summary, which reports success"
    run = summary["steps"][0]["run"]
    every_success = {ci_gates.MATRIX_JOB: "success", _RUNNERS_ID: "success"}
    assert _summary_exit(run, every_success) == 0
    for bad in ("failure", "cancelled", "skipped", "abandoned", ""):
        assert _summary_exit(run, {**every_success, _RUNNERS_ID: bad}) != 0, f"platform result {bad!r} passed"
        assert _summary_exit(run, {**every_success, ci_gates.MATRIX_JOB: bad}) != 0, f"matrix result {bad!r} passed"


def test_verify_summary_checks_every_needed_job(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Generic over job ids: each needed job set to `failure`, all others `success`, must be red.

    Run against the committed workflow and a generated one with a runners gate; it names no job id.
    """
    generated = _generated_with_runners(monkeypatch, tmp_path)
    for doc in (_ci_doc(), generated):
        summary = doc["jobs"][ci_gates.SUMMARY_JOB]
        needs = summary["needs"] if isinstance(summary["needs"], list) else [summary["needs"]]
        run = summary["steps"][0]["run"]
        assert _summary_exit(run, dict.fromkeys(needs, "success")) == 0
        for job_id in needs:
            results = {**dict.fromkeys(needs, "success"), job_id: "failure"}
            assert _summary_exit(run, results) != 0, f"{job_id} failed and the summary passed"


def test_supervisor_gate_is_hosted_only(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Criterion 7: local `make verify` and the matrix job never select the runners gate.

    `selection_at` (local and ci), `--commands --placement lokal` and `--commands --tsv` all drop it,
    so no local run needs cargo; the generated matrix job holds no step of it either.
    """
    path = _runners_gate_file(tmp_path)
    root = path.parent.parent
    for ci in (True, False):
        selected = {g["id"] for g in ci_gates.selection_at(root, "verify", ci=ci)}
        assert selected, "the selection is empty — this test ran over the empty set"
        assert _RUNNERS_ID not in selected, f"selection_at(ci={ci}) selects the runners gate"
    gate = next(g for g in ci_gates.gates_at(root) if g["id"] == _RUNNERS_ID)
    assert gate["placement"] == "hosted" and not misst_in(gate, "lokal")

    monkeypatch.setattr(ci_gates, "GATE_FILE", path)
    for flags in (["--placement", "lokal"], ["--placement", "ci"], ["--tsv"]):
        out = io.StringIO()
        monkeypatch.setattr(sys, "argv", ["ci_gates.py", "--commands", *flags])
        with contextlib.redirect_stdout(out):
            assert ci_gates.main() == 0
        assert out.getvalue().strip(), f"{flags}: no commands listed"
        assert "supervisor_leg" not in out.getvalue(), f"{flags} lists the runners gate"
    doc = yaml.safe_load(ci_gates.generate_ci())
    assert _RUNNERS_ID not in {s.get("id") for s in doc["jobs"][ci_gates.MATRIX_JOB]["steps"]}


def test_unfiltered_commands_shows_runners_and_workdir(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys) -> None:
    path = _runners_gate_file(tmp_path)
    gate = next(g for g in ci_gates.gates_at(path.parent.parent) if g["id"] == _RUNNERS_ID)
    monkeypatch.setattr(ci_gates, "GATE_FILE", path)
    monkeypatch.setattr(sys, "argv", ["ci_gates.py", "--commands"])
    assert ci_gates.main() == 0
    line = next(line for line in capsys.readouterr().out.splitlines() if gate["command"] in line)
    assert gate["workdir"] in line
    assert all(runner in line for runner in gate["runners"])


def test_supervisor_matrix_absent_from_kit(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Criterion 8: where `<workdir>/Cargo.toml` is absent, the one leg step is skipped and nothing else needs cargo.

    The job is declared in every copy and guards itself with the step condition, so a kit's
    ci-drift gate stays green. GitHub's `hashFiles(...)` returns the empty string when no file
    matches (documentation: "Contexts and expression syntax", function `hashFiles`), so for an
    absent crate the condition is false, the job succeeds, and the summary accepts it. This test
    compares the exact generated string for the real workdir and for one that does not exist; the
    crate-absent branch itself is evaluated by GitHub at run time.
    """
    for workdir in ("tools/supervisor", "tools/absent-crate"):
        doc = _generated_with_runners(monkeypatch, tmp_path, workdir=workdir)
        job = doc["jobs"][_RUNNERS_ID]
        leg = next(s for s in job["steps"] if s.get("id") == _RUNNERS_ID)
        assert leg["if"] == "${{ !cancelled() && hashFiles('" + workdir + "/Cargo.toml') != '' }}", leg["if"]
        assert leg["run"].endswith(f" {workdir}")
        others = [s for s in job["steps"] if s is not leg]
        assert not [s for s in others if "cargo" in json.dumps(s) or workdir in json.dumps(s)], (
            "a step besides the guarded leg touches the crate"
        )
        assert _RUNNERS_ID in doc["jobs"], "the job is declared in every copy"
    # The job reports success when its only step is skipped: the summary needs success, and gets it.
    run = doc["jobs"][ci_gates.SUMMARY_JOB]["steps"][0]["run"]
    assert _summary_exit(run, {ci_gates.MATRIX_JOB: "success", _RUNNERS_ID: "success"}) == 0


def test_the_job_of_a_runners_gate_is_generated_beside_the_matrix(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Without a runners gate the workflow is unchanged; with one, the matrix job and drift job stay intact."""
    plain = ci_gates.generate_ci()
    assert _RUNNERS_ID not in yaml.safe_load(plain)["jobs"] or any(g["id"] == _RUNNERS_ID for g in gates())
    doc = _generated_with_runners(monkeypatch, tmp_path)
    assert set(doc["jobs"]) >= {ci_gates.MATRIX_JOB, _RUNNERS_ID, ci_gates.SUMMARY_JOB, "drift"}
    assert doc["jobs"]["drift"]["if"] == "github.event_name == 'schedule' || github.event_name == 'workflow_dispatch'"


@pytest.mark.parametrize(
    ("override", "words"),
    [
        ({"runners": []}, "non-empty list"),
        ({"runners": ["macos-latest", "macos-latest"]}, "twice"),
        ({"runners": ["solaris-latest"]}, "drawn from"),
        ({"workdir": None}, "need a workdir"),
        ({"workdir": "/abs/path"}, "need a workdir"),
        ({"workdir": "tools/../etc"}, "need a workdir"),
        ({"workdir": "tools/it's"}, "need a workdir"),
        ({"placement": "both"}, "placement must be hosted"),
        ({"job": "drift"}, "never to the drift job"),
    ],
)
def test_the_schema_rejects_a_malformed_runners_gate(tmp_path: Path, override: dict, words: str) -> None:
    """Closed runner vocabulary, required plain workdir, hosted placement, verify job only."""
    doc = yaml.safe_load(_runners_gate_file(tmp_path).read_text(encoding="utf-8"))
    assert ci_gates.validate_schema(doc) == [], "the control: the fixture gate file passes"
    gate = next(g for g in doc["gates"] if g["id"] == _RUNNERS_ID)
    gate.update(override)
    fehler = ci_gates.validate_schema(doc)
    assert any(_RUNNERS_ID in f and words in f for f in fehler), fehler


def test_the_schema_ties_runners_to_schema_4_and_to_workdir(tmp_path: Path) -> None:
    """Schema 3 may not use the fields; `workdir` needs `runners` and `runners` needs `workdir`."""
    doc = yaml.safe_load(_runners_gate_file(tmp_path).read_text(encoding="utf-8"))
    v3 = copy.deepcopy(doc)
    v3["schema_version"] = 3
    assert any("schema_version 4" in f for f in ci_gates.validate_schema(v3)), "schema 3 accepted runners"
    no_workdir = copy.deepcopy(doc)
    next(g for g in no_workdir["gates"] if g["id"] == _RUNNERS_ID).pop("workdir")
    assert any("need a workdir" in f for f in ci_gates.validate_schema(no_workdir))
    stray = copy.deepcopy(doc)
    next(g for g in stray["gates"] if g["id"] == _RUNNERS_ID).pop("runners")
    assert any("only together with runners" in f for f in ci_gates.validate_schema(stray))
    v5 = copy.deepcopy(doc)
    v5["schema_version"] = 5
    assert ci_gates.validate_schema(v5), "an unknown schema version is rejected"


# --------------------------------------------------------------------------
# 1c · The merge queue checks its group's candidate (bead coding-harness-eh42)
#
# On `merge_group` (types: [checks_requested]) GitHub builds the group's merge
# candidate against current `main` and asks the required check there. The two
# tests hold the trigger, both jobs' admission and the exact-success summary
# in place, against the generated and the committed workflow.
# --------------------------------------------------------------------------


def _merge_group_findings(doc: dict) -> list[str]:
    """What keeps the workflow from checking a merge group's candidate; empty when nothing does.

    The queue builds each group's merge candidate and asks the required check
    for it: the trigger must admit `checks_requested`, the gate job must run on
    the event, and no checkout may point at anything but the candidate GitHub
    prepared.
    """
    findings: list[str] = []
    trigger = doc.get("on") or doc.get(True) or {}
    if not isinstance(trigger, dict) or "merge_group" not in trigger:
        findings.append("no `merge_group` trigger")
    else:
        # A bare `merge_group:` (None) or an empty mapping admits every activity type (rows L4-1, L4-2).
        group = trigger["merge_group"]
        if group is not None and not isinstance(group, dict):
            findings.append(f"`merge_group` is not a mapping ({type(group).__name__}): its filters cannot be read")
        elif isinstance(group, dict):
            for key in ("branches", "branches-ignore"):
                if key in group:
                    findings.append(f"`merge_group` sets `{key}`: a group on another branch never starts a run")
            if "types" in group:
                types = [str(t) for t in group.get("types") or []]
                if "checks_requested" not in types:
                    findings.append(
                        "`merge_group` narrows `types` without `checks_requested`: "
                        "the queue's request never starts a run"
                    )

    jobs = doc.get("jobs") or {}
    matrix_job = jobs.get(ci_gates.MATRIX_JOB)
    if not isinstance(matrix_job, dict):
        findings.append(f"no job `{ci_gates.MATRIX_JOB}`")
    elif "merge_group" not in str(matrix_job.get("if", "")):
        findings.append(f"job `{ci_gates.MATRIX_JOB}` does not run on `merge_group` (its `if`)")

    for job_name, job in jobs.items():
        for step in (job or {}).get("steps") or []:
            if not str(step.get("uses", "")).startswith("actions/checkout@"):
                continue
            for key in ("ref", "repository"):
                if key in (step.get("with") or {}):
                    label = f"job `{job_name}`, step `{step.get('name') or step.get('id') or step.get('uses') or '?'}`"
                    findings.append(f"{label}: the checkout sets `{key}`, so it is not the group's candidate")
    return findings


def _plant_no_merge_group(doc: dict) -> None:
    del _trigger_of(doc)["merge_group"]


def _plant_merge_group_types_without_checks_requested(doc: dict) -> None:
    _trigger_of(doc)["merge_group"] = {"types": ["destroyed"]}


def _plant_merge_group_branch_filter(doc: dict) -> None:
    _trigger_of(doc)["merge_group"] = {"types": ["checks_requested"], "branches": ["release"]}


def _plant_merge_group_not_a_mapping(doc: dict) -> None:
    _trigger_of(doc)["merge_group"] = ["checks_requested"]


def _plant_matrix_job_off_merge_group(doc: dict) -> None:
    doc["jobs"][ci_gates.MATRIX_JOB]["if"] = "github.event_name == 'push' || github.event_name == 'pull_request'"


@pytest.mark.parametrize("value", [None, {}], ids=["bare-trigger", "empty-mapping"])
def test_a_bare_or_empty_merge_group_trigger_admits_every_type(value: object) -> None:
    """Row L4-2: `merge_group:` with no value or an empty mapping admits every activity type,
    so it is not reported as a narrowing."""
    doc = _ci_doc(ci_gates.generate_ci())
    _trigger_of(doc)["merge_group"] = value
    assert _merge_group_findings(doc) == []


@pytest.mark.parametrize(
    "plant",
    [
        pytest.param(_plant_no_merge_group, id="no-merge-group-trigger"),
        pytest.param(_plant_merge_group_types_without_checks_requested, id="types-without-checks-requested"),
        pytest.param(_plant_merge_group_branch_filter, id="branch-filter-on-merge-group"),
        pytest.param(_plant_merge_group_not_a_mapping, id="merge-group-not-a-mapping"),
        pytest.param(_plant_matrix_job_off_merge_group, id="matrix-job-off-merge-group"),
        pytest.param(_plant_head_sha, id="pull-request-head-on-the-candidate-checkout"),
        pytest.param(_plant_repository, id="another-repository"),
    ],
)
def test_merge_groups_run_the_gates_on_their_candidate(plant: Callable[[dict], None]) -> None:
    """Criterion 5: the gates run on the group's merge candidate, not a pull-request head.

    Fault planted: a missing trigger, a `types` list without
    `checks_requested`, a gate job that skips the event, or a checkout aimed at
    a pull-request head or another repository.
    """
    for source, doc in (("the committed ci.yml", _ci_doc()), ("generate_ci()", _ci_doc(ci_gates.generate_ci()))):
        assert _merge_group_findings(doc) == [], f"{source} must be clean before a fault is planted"
        planted = copy.deepcopy(doc)
        plant(planted)
        findings = _merge_group_findings(planted)
        assert findings, f"{plant.__name__} left no finding in {source}"


def _merge_group_summary_findings(doc: dict) -> list[str]:
    """What keeps the check `verify` from gating a merge group; empty when nothing does.

    The queue waits for the required check on the group's candidate: a summary
    that skips `merge_group` leaves every queued pull request waiting, and one
    without `always()` would skip a red or cancelled leg into a pass. The step
    itself must pass only the result `success`, run here through the shell
    GitHub would use.
    """
    findings: list[str] = []
    job = (doc.get("jobs") or {}).get(ci_gates.SUMMARY_JOB)
    if not isinstance(job, dict):
        return [f"no job `{ci_gates.SUMMARY_JOB}`"]
    condition = str(job.get("if", ""))
    if "always()" not in condition:
        findings.append("the summary job loses `always()`: a red leg would skip it into a pass")
    if "merge_group" not in condition:
        findings.append(
            "the summary job does not run on `merge_group`: a queued group waits for a check that never comes"
        )
    run = next((str(s.get("run", "")) for s in job.get("steps") or [] if "run" in s), None)
    placeholder = "${{ needs." + ci_gates.MATRIX_JOB + ".result }}"
    if run is None or placeholder not in run:
        findings.append("the summary step does not read the matrix job's result")
        return findings
    # Every job the summary needs has its own placeholder ([DETAIL] S4-1 of
    # supervisor-skeleton): the green case sets all of them to `success`, and a
    # bad result is tried on one job at a time while the others stay green.
    needs = job.get("needs") or []
    ids = [needs] if isinstance(needs, str) else [str(n) for n in needs]

    def filled(results: dict[str, str]) -> str:
        text = run
        for job_id, result in results.items():
            text = text.replace("${{ needs." + job_id + ".result }}", result)
        return text

    cases = [("success", None, 0)]
    cases += [(result, job_id, 1) for job_id in ids for result in ("failure", "cancelled", "skipped")]
    for result, bad_id, code in cases:
        results = {job_id: (result if job_id == bad_id else "success") for job_id in ids}
        done = subprocess.run(["sh", "-c", filled(results)], capture_output=True, text=True)
        if done.returncode != code:
            where = f" on `{bad_id}`" if bad_id else ""
            findings.append(f"the summary step ends {result!r}{where} with exit {done.returncode}, expected {code}")
    return findings


def _plant_summary_off_merge_group(doc: dict) -> None:
    doc["jobs"][ci_gates.SUMMARY_JOB]["if"] = (
        "always() && (github.event_name == 'push' || github.event_name == 'pull_request')"
    )


def _plant_summary_without_always(doc: dict) -> None:
    doc["jobs"][ci_gates.SUMMARY_JOB]["if"] = (
        "github.event_name == 'push' || github.event_name == 'pull_request' || github.event_name == 'merge_group'"
    )


def _plant_summary_passes_a_red_leg(doc: dict) -> None:
    step = doc["jobs"][ci_gates.SUMMARY_JOB]["steps"][0]
    step["run"] = step["run"].replace("= success", "!= cancelled")


@pytest.mark.parametrize(
    "plant",
    [
        pytest.param(_plant_summary_off_merge_group, id="summary-off-merge-group"),
        pytest.param(_plant_summary_without_always, id="summary-without-always"),
        pytest.param(_plant_summary_passes_a_red_leg, id="a-red-leg-passes"),
    ],
)
def test_merge_groups_require_a_successful_summary(plant: Callable[[dict], None]) -> None:
    """Criterion 6: on `merge_group` the required check runs, and only a green group passes it.

    Fault planted: a summary that skips the event, one that a skipped leg
    would skip into a pass, and one that passes any result but `cancelled`.
    """
    for source, doc in (("the committed ci.yml", _ci_doc()), ("generate_ci()", _ci_doc(ci_gates.generate_ci()))):
        assert _merge_group_summary_findings(doc) == [], f"{source} must be clean before a fault is planted"
        planted = copy.deepcopy(doc)
        plant(planted)
        findings = _merge_group_summary_findings(planted)
        assert findings, f"{plant.__name__} left no finding in {source}"


def test_no_blocking_gate_step_carries_continue_on_error() -> None:
    """A blocking gate's step must turn its leg red when it fails.

    `continue-on-error` belongs to `advisory` and `report` gates only; on a
    `block` gate's step it would let the leg, and so the check `verify`, pass
    over a failing gate. Every `block` gate that runs in CI is checked, so an
    empty match is a failure, not a pass (finding F-7 of project-lock).
    """
    blocking = {g["id"] for g in gates() if g["enforcement"] == "block"}
    checked = []
    for job_id, job in _ci_doc()["jobs"].items():
        for step in job.get("steps", []):
            if step.get("id") in blocking:
                checked.append(step["id"])
                assert "continue-on-error" not in step, (
                    f"{job_id}: the blocking gate {step['id']} carries continue-on-error"
                )
    assert checked, "no blocking gate step found in ci.yml: the check would pass on nothing"


def test_the_drift_job_runs_once_on_the_last_interpreter(monkeypatch: pytest.MonkeyPatch) -> None:
    def drift_version(doc: dict) -> str:
        drift = doc["jobs"]["drift"]
        assert "strategy" not in drift, "the drift job reads the outside world, not the interpreter: one run"
        return drift["steps"][_setup_python_index(drift)]["with"]["python-version"]

    declared = _declared()
    assert drift_version(_ci_doc()) == declared[-1]
    monkeypatch.setattr(ci_gates, "interpreters", lambda: ["3.11", "3.12", "3.13"])
    assert drift_version(_ci_doc(ci_gates.generate_ci())) == "3.13"


def test_the_schema_rejects_a_malformed_interpreter_list(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys
) -> None:
    """`tools` holds `python`, a non-empty list of distinct quoted `3.<n>` — and nothing else."""
    doc = yaml.safe_load(ci_gates.GATE_FILE.read_text(encoding="utf-8"))
    assert ci_gates.validate_schema(doc) == [], "the control: the real gate file passes"

    def with_python(value) -> dict:
        d = copy.deepcopy(doc)
        d["tools"]["python"] = value
        return d

    for bad in ("3.12", [], ["3.x"], ["3.12", "3.12"], [3.12], ["3.12", 3.11], ["python3.12"], None):
        fehler = ci_gates.validate_schema(with_python(bad))
        assert any("tools.python" in f for f in fehler), (bad, fehler)

    extra = copy.deepcopy(doc)
    extra["tools"]["ruff"] = "0.9.10"
    assert any("tools.ruff" in f for f in ci_gates.validate_schema(extra))
    missing = copy.deepcopy(doc)
    del missing["tools"]
    assert ci_gates.validate_schema(missing), "a gate file without `tools` declares no interpreter"

    # And the command line says so too, not only the function.
    bad_file = tmp_path / "gates.yaml"
    bad_file.write_text(yaml.safe_dump(with_python(["3.x"]), sort_keys=False), encoding="utf-8")
    monkeypatch.setattr(ci_gates, "GATE_FILE", bad_file)
    monkeypatch.setattr(sys, "argv", ["ci_gates.py", "--check-schema"])
    assert ci_gates.main() != 0
    seen = capsys.readouterr()
    assert "tools.python" in seen.err + seen.out


def test_repository_gate_schema_is_v3() -> None:
    """Final activation test of verify-cheap-first (criteria 1 and 10 of its spec).

    The real gate list declares a cost on every gate: pytest, the kit probe and
    the supervisor's platform legs are the minutes class, every other current
    gate seconds. The obsolete claim that pytest must run first locally is gone
    — the declared cost order replaced it. And once schema 3 is active, a
    version-2 list is rejected, not accepted.

    The name is kept because the archived verify-cheap-first ledger names it.
    Since the supervisor-skeleton change (bead coding-harness-a6ns.10, [DETAIL]
    S1-2) the list is at schema 4, which adds `runners` and `workdir`.
    """
    doc = yaml.safe_load(ci_gates.GATE_FILE.read_text(encoding="utf-8"))
    assert doc["schema_version"] == 4, doc.get("schema_version")
    kosten = {g["id"]: g.get("cost") for g in doc["gates"]}
    assert set(kosten.values()) == {"seconds", "minutes"}, kosten
    assert kosten["pytest"] == "minutes", "pytest is the minutes class of the duration baseline (2026-11-05)"
    assert kosten["leerprobe"] == "minutes", "the kit probe is the minutes class"
    assert kosten["supervisor-platforms"] == "minutes", "three hosted cargo builds are the minutes class"
    uebrig = {gid: cost for gid, cost in kosten.items() if gid not in ("pytest", "leerprobe", "supervisor-platforms")}
    assert set(uebrig.values()) == {"seconds"}, uebrig
    pytest_gate = next(g for g in doc["gates"] if g["id"] == "pytest")
    assert "runs it first" not in pytest_gate["reason"], "the obsolete pytest-order claim must go with schema 3"

    v2 = copy.deepcopy(doc)
    v2["schema_version"] = 2
    for g in v2["gates"]:
        g.pop("cost", None)
    assert ci_gates.validate_schema(v2), "with schema 3 active, a version-2 list must be rejected, not accepted"


# --------------------------------------------------------------------------
# 2 · The local runner holds no list of its own
# --------------------------------------------------------------------------


def test_runner_holds_no_command_list_of_its_own() -> None:
    """`verify_all.sh` must not know the check commands itself.

    This is pinned negatively: the script must contain no call of the checked
    scripts — with exactly two exceptions, the call of `ci_gates.py`, through
    which it obtains the list, and the shared scheduler `verify_run.py`, which
    holds no gate command and reads no list of its own; it executes what the
    one reader selected, in two phases.
    """
    text = RUNNER.read_text(encoding="utf-8")
    aufrufe = set(re.findall(r"scripts/([a-z_]+\.py)", text))
    assert aufrufe <= {"ci_gates.py", "verify_run.py"}, (
        f"verify_all.sh calls scripts directly: {sorted(aufrufe - {'ci_gates.py', 'verify_run.py'})}. "
        "That way it holds a second list — exactly the drift it is written against."
    )


def test_runner_reports_what_it_cannot_run() -> None:
    """Omitting would be invisible; declaring is the difference.

    A list that conceals what it does not cover reads like completeness.
    """
    nicht_lokal = [g for g in gates() if not g["local_runnable"]]
    assert nicht_lokal, "Expected: at least one marketplace action in CI."

    ergebnis = subprocess.run(["bash", str(RUNNER), "--list"], cwd=REPO_ROOT, capture_output=True, text=True)
    assert ergebnis.returncode == 0, ergebnis.stderr
    for g in nicht_lokal:
        assert g["id"] in ergebnis.stdout, f"The runner conceals the gate '{g['id']}', which it cannot run."


# The runner tests below build a tree of their own — copies of the runner and of
# `ci_gates.py`, plus a one-gate file — and start the runner there with `HOME`
# set, `PYTHON` removed and a `PATH` of their own. Under `make verify` the outer
# runner exports `PYTHON`, and the developer's `.venv` must not decide the result
# (bead coding-harness-ei0).


def _git_in(root: Path, *args: str) -> None:
    """One git call in a copied tree, with a fixed identity — the tree measurement needs a commit."""
    env = dict(os.environ)
    env.update(
        {
            "GIT_CONFIG_COUNT": "1",
            "GIT_CONFIG_KEY_0": "commit.gpgsign",
            "GIT_CONFIG_VALUE_0": "false",
            "GIT_AUTHOR_NAME": "t",
            "GIT_AUTHOR_EMAIL": "t@example.com",
            "GIT_COMMITTER_NAME": "t",
            "GIT_COMMITTER_EMAIL": "t@example.com",
        }
    )
    subprocess.run(["git", *args], cwd=root, env=env, check=True, capture_output=True, text=True)


def _runner_tree_files(tree: Path) -> Path:
    """The copied runner, its gate reader, its scheduler, admission module and duration helper — one commit, no gates yet.

    The tree is a real git checkout with a commit: the scheduler measures the
    tree it runs in, and a checkout without a commit has no measurable tree.
    """
    (tree / "scripts").mkdir(parents=True)
    (tree / "decisions").mkdir()
    shutil.copy(RUNNER, tree / "scripts" / "verify_all.sh")
    shutil.copy(REPO_ROOT / "scripts" / "ci_gates.py", tree / "scripts" / "ci_gates.py")
    shutil.copy(REPO_ROOT / "scripts" / "verify_run.py", tree / "scripts" / "verify_run.py")
    shutil.copy(REPO_ROOT / "scripts" / "venv_guard.py", tree / "scripts" / "venv_guard.py")
    shutil.copy(REPO_ROOT / "scripts" / "verify_lock.py", tree / "scripts" / "verify_lock.py")
    shutil.copy(REPO_ROOT / "scripts" / "verify_duration.py", tree / "scripts" / "verify_duration.py")
    _git_in(tree, "init")
    _git_in(tree, "add", ".")
    _git_in(tree, "commit", "--quiet", "-m", "mechanism")
    return tree


def _write_gate_file(tree: Path, gate_list: list[dict]) -> None:
    gate_file = {
        "schema_version": 3,
        "tools": {"python": ["3.11", "3.12"]},
        "gates": gate_list,
    }
    (tree / "decisions" / "gates.yaml").write_text(yaml.safe_dump(gate_file, sort_keys=False), encoding="utf-8")


def _runner_tree(base: Path, gate_command: str, *, cost: str = "seconds") -> Path:
    tree = _runner_tree_files(base / "tree")
    _write_gate_file(
        tree,
        [
            {
                "id": "probe",
                "title": "The one gate of the runner tree",
                "command": gate_command,
                "job": "verify",
                "cost": cost,
                "enforcement": "block",
                "floor": True,
                "placement": "both",
                "reason": "a seed for the runner tests",
            }
        ],
    )
    return tree


def _interpreter_wrapper(path: Path, label: str, log: Path, *, with_pyyaml: bool = True) -> None:
    """An executable at `path` that logs its label, then is the real interpreter — or fails the import."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if with_pyyaml:
        body = f'#!/bin/sh\necho {label} >> "{log}"\nexec "{sys.executable}" "$@"\n'
    else:
        body = f'#!/bin/sh\necho {label} >> "{log}"\nexit 1\n'
    path.write_text(body, encoding="utf-8")
    path.chmod(0o755)


def _runner_env(tree: Path, home: Path, path_dirs: list[Path], extra: dict[str, str] | None = None) -> dict[str, str]:
    # `PYTHON` is left out on purpose, and so is everything else the outer run set.
    # Each fake runner queues against its own state root under a floor of zero,
    # so no copied runner ever reaches the machine lock of the run that started
    # this suite — it would queue behind its own ancestor and hang.
    (tree.parent / "tmp").mkdir(parents=True, exist_ok=True)
    env = {
        "HOME": str(home),
        "PATH": ":".join([*map(str, path_dirs), "/usr/bin", "/bin"]),
        "XDG_STATE_HOME": str(tree.parent / "state"),
        "PYTEST_DEBUG_TEMPROOT": str(tree.parent / "temproot"),
        "TMPDIR": str(tree.parent / "tmp"),
        verify_lock.FLOOR_ENV: "0",
        verify_lock.DISK_FLOOR_ENV: "0",
    }
    env.update(extra or {})
    return env


def _run_runner(
    tree: Path, home: Path, path_dirs: list[Path], *args: str, extra_env: dict[str, str] | None = None
) -> subprocess.CompletedProcess:
    bash = shutil.which("bash") or "/bin/bash"
    return subprocess.run(
        [bash, str(tree / "scripts" / "verify_all.sh"), *args],
        cwd=tree,
        env=_runner_env(tree, home, path_dirs, extra_env),
        capture_output=True,
        text=True,
    )


def test_the_runner_never_searches_other_environments(tmp_path: Path) -> None:
    """A virtual environment of another repository is not a candidate.

    The tree has no `.venv`, a `python3` on PATH without PyYAML, and an
    interpreter with PyYAML under `$HOME/.venvs/` — where the old runner looked
    and found one that was not the lock's. The new one exits 2 before any gate and
    says how to build the environment (criteria 11 and 12).
    """
    marker = tmp_path / "gate-ran"
    log = tmp_path / "log"
    tree = _runner_tree(tmp_path, f"touch {marker}")
    home = tmp_path / "home"
    _interpreter_wrapper(home / ".venvs" / "other" / "bin" / "python3", "home", log)
    _interpreter_wrapper(tmp_path / "bin" / "python3", "path", log, with_pyyaml=False)

    done = _run_runner(tree, home, [tmp_path / "bin"])
    assert done.returncode == 2, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "make venv" in done.stderr and "PYTHON" in done.stderr, done.stderr
    assert not marker.exists(), "a gate started although no interpreter with PyYAML was found"
    assert "home" not in log.read_text(encoding="utf-8").split(), "the runner looked into $HOME/.venvs"


@pytest.mark.parametrize("caller", ["tree", "outside"])
def test_the_runner_exports_a_relative_python_as_an_absolute_path(tmp_path: Path, caller: str) -> None:
    """A relative `$PYTHON` reaches every gate's children as an absolute path (bead coding-harness-4x2c).

    `PYTHON=.venv/bin/python3 make verify` exported the relative path; a test that starts the runner in
    another directory (the leerprobe gate's foreign repository) then found no interpreter there. The
    path is read against the caller's directory, before the runner changes to the repository root.
    """
    out = tmp_path / "python-seen"
    log = tmp_path / "log"
    tree = _runner_tree(tmp_path, f'printf %s "$PYTHON" > {out}')
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", log)
    cwd, relative = (tree, ".venv/bin/python3") if caller == "tree" else (tmp_path, "tree/.venv/bin/python3")
    env = _runner_env(tree, tmp_path, [], {"PYTHON": relative})
    bash = shutil.which("bash") or "/bin/bash"
    done = subprocess.run(
        [bash, str(tree / "scripts" / "verify_all.sh")], cwd=cwd, env=env, capture_output=True, text=True
    )
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert out.read_text(encoding="utf-8") == str(tree / ".venv" / "bin" / "python3")


def test_a_python_path_with_a_space_still_starts_the_gate(tmp_path: Path) -> None:
    """The absolute `$PYTHON` is quoted where it replaces `python3` in a gate command.

    A relative `.venv/bin/python3` used to reach the gate as one word; made absolute under a directory
    with a space, it split into two and the gate failed (pre-review row P237-1, 2026-10-25).
    """
    base = tmp_path / "with space"
    base.mkdir()
    log = tmp_path / "log"
    out = tmp_path / "gate-ran"
    tree = _runner_tree(base, f"python3 -c \"open('{out}', 'w').write('ran')\"")
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", log)
    env = _runner_env(tree, tmp_path, [], {"PYTHON": ".venv/bin/python3"})
    bash = shutil.which("bash") or "/bin/bash"
    done = subprocess.run(
        [bash, str(tree / "scripts" / "verify_all.sh")], cwd=tree, env=env, capture_output=True, text=True
    )
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert out.read_text(encoding="utf-8") == "ran"


@pytest.mark.parametrize("kind", ["absolute", "bare"])
def test_an_absolute_or_bare_python_reaches_the_gate_unchanged(tmp_path: Path, kind: str) -> None:
    """Criterion 2: an absolute `$PYTHON` and a bare name looked up on PATH pass through as given."""
    out = tmp_path / "python-seen"
    log = tmp_path / "log"
    tree = _runner_tree(tmp_path, f'printf %s "$PYTHON" > {out}')
    elsewhere = tmp_path / "elsewhere" / "bin"
    _interpreter_wrapper(elsewhere / "python3", "elsewhere", log)
    given = str(elsewhere / "python3") if kind == "absolute" else "python3"
    env = _runner_env(tree, tmp_path, [elsewhere], {"PYTHON": given})
    bash = shutil.which("bash") or "/bin/bash"
    done = subprocess.run(
        [bash, str(tree / "scripts" / "verify_all.sh")], cwd=tree, env=env, capture_output=True, text=True
    )
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert out.read_text(encoding="utf-8") == given


def test_the_runner_prefers_the_checkouts_own_environment(tmp_path: Path) -> None:
    """`.venv/bin/python3` of the checkout comes before the `python3` on PATH."""
    log = tmp_path / "log"
    tree = _runner_tree(tmp_path, "true")
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", log)
    _interpreter_wrapper(tmp_path / "bin" / "python3", "path", log)

    done = _run_runner(tree, tmp_path / "home", [tmp_path / "bin"])
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    ran = set(log.read_text(encoding="utf-8").split())
    assert ran == {"venv"}, f"the interpreters that ran: {sorted(ran)}"

    # And from another directory the same checkout's environment is the one used:
    # the runner changes into the root before it chooses.
    log.unlink()
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    env = _runner_env(tree, tmp_path / "home", [tmp_path / "bin"])
    bash = shutil.which("bash") or "/bin/bash"
    again = subprocess.run(
        [bash, str(tree / "scripts" / "verify_all.sh")], cwd=elsewhere, env=env, capture_output=True, text=True
    )
    assert again.returncode == 0, f"exit {again.returncode}\n{again.stdout}\n{again.stderr}"
    assert set(log.read_text(encoding="utf-8").split()) == {"venv"}


def test_the_runner_hands_its_interpreter_to_every_gate(tmp_path: Path) -> None:
    """The gate's own environment carries the chosen interpreter as `PYTHON` (criterion 13)."""
    log = tmp_path / "log"
    tree = _runner_tree(tmp_path, 'test -n "$PYTHON" && test -x "$PYTHON"')
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", log)

    done = _run_runner(tree, tmp_path / "home", [tmp_path / "bin"])
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "[probe] gruen" in done.stdout, done.stdout


def test_the_runner_puts_the_chosen_environments_tools_on_the_path(tmp_path: Path) -> None:
    """A gate that calls a tool by its bare name finds the locked environment's own.

    `scripts/ramp_valves.py` runs `ruff` without a path. A `.venv` that is not
    activated is not on PATH, so without this the same checkout would be green
    after `source .venv/bin/activate` and red without it.
    """
    tree = _runner_tree(tmp_path, 'test "$(locked-tool)" = from-the-venv')
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", tmp_path / "log")
    tool = tree / ".venv" / "bin" / "locked-tool"
    tool.write_text("#!/bin/sh\necho from-the-venv\n", encoding="utf-8")
    tool.chmod(0o755)

    done = _run_runner(tree, tmp_path / "home", [])
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "[probe] gruen" in done.stdout, done.stdout


# --------------------------------------------------------------------------
# 2c · The local worker default (bead coding-harness-l7sc)
# --------------------------------------------------------------------------

# Every test below starts the copied runner with PATH stubs that answer the
# machine's resource readings from baked-in values, and a gate that copies the
# inherited PYTEST_XDIST_AUTO_NUM_WORKERS out. `_runner_env` builds the child
# environment from scratch, so no worker setting of the outer run can leak
# into a default test.


def _probe_action(value: str | None) -> str:
    """The shell line for one resource reading: print it, or fail like a missing tool."""
    return "exit 127" if value is None else f"printf '%s\\n' '{value}'"


def _resource_stub(path: Path, value: str | None) -> None:
    """A PATH stub that prints `value` — or, for None, exits like a missing tool."""
    path.write_text(f"#!/bin/sh\n{_probe_action(value)}\n", encoding="utf-8")
    path.chmod(0o755)


def _fake_resource_tools(bin_dir: Path, *, system: str, cores: str | None, memory: str | None) -> Path:
    """Controlled machine readings on PATH: `uname -s` names `system`, the
    platform's own commands answer from `cores` and `memory`.

    The readings travel in each platform's raw unit — bytes on macOS
    (`sysctl hw.memsize`), KiB on Linux (`awk` over /proc/meminfo). `None`
    makes a command exit 127; any string is echoed verbatim, malformed
    readings included, so the runner's validation is measured, not the host.
    """
    bin_dir.mkdir(parents=True, exist_ok=True)
    _resource_stub(bin_dir / "uname", system)
    if system == "Darwin":
        (bin_dir / "sysctl").write_text(
            "#!/bin/sh\n"
            'case "$*" in\n'
            f"  *hw.logicalcpu*) {_probe_action(cores)} ;;\n"
            f"  *hw.memsize*) {_probe_action(memory)} ;;\n"
            "  *) exit 1 ;;\n"
            "esac\n",
            encoding="utf-8",
        )
        (bin_dir / "sysctl").chmod(0o755)
    else:
        _resource_stub(bin_dir / "nproc", cores)
        _resource_stub(bin_dir / "awk", memory)
    return bin_dir


def _worker_probe_tree(base: Path, out: Path) -> Path:
    """A runner tree whose one gate copies the worker setting it inherited to `out`.

    `<out>.value` carries the variable's content and `<out>.declared` carries
    `declared` when the gate saw the variable at all — so "left unset" and
    "exported empty" tell themselves apart.
    """
    gate = (
        f'printf %s "$PYTEST_XDIST_AUTO_NUM_WORKERS" > "{out}.value"; '
        f'printf %s "${{PYTEST_XDIST_AUTO_NUM_WORKERS+declared}}" > "{out}.declared"'
    )
    return _runner_tree(base, gate)


def _run_with_resources(
    tmp_path: Path,
    name: str,
    *,
    system: str,
    cores: str | None,
    memory: str | None,
    worker_env: dict[str, str] | None = None,
) -> subprocess.CompletedProcess:
    """One runner run under controlled readings; the gate reports what it inherited."""
    base = tmp_path / name
    _worker_probe_tree(base, base / "inherited")
    tree = base / "tree"
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    tools = _fake_resource_tools(tmp_path / f"{name}-tools", system=system, cores=cores, memory=memory)
    return _run_runner(tree, tmp_path / "home", [tools], extra_env=worker_env)


def _inherited(tmp_path: Path, name: str) -> tuple[str, str]:
    base = tmp_path / name
    return (
        (base / "inherited.value").read_text(encoding="utf-8"),
        (base / "inherited.declared").read_text(encoding="utf-8"),
    )


@pytest.mark.parametrize(
    ("system", "cores", "memory", "expected"),
    [
        pytest.param("Darwin", "8", "8589934592", "4", id="macos-half-the-cores"),
        pytest.param("Darwin", "16", "4294967296", "2", id="macos-memory-binds-first"),
        pytest.param("Darwin", "7", "8589934592", "3", id="macos-odd-cores-floored"),
        pytest.param("Darwin", "1", "8589934592", "1", id="macos-one-core-still-one"),
        pytest.param("Darwin", "8", "1073741824", "1", id="macos-under-2-gib-still-one"),
        pytest.param("Linux", "8", "8388608", "4", id="linux-half-the-cores"),
        pytest.param("Linux", "16", "4194304", "2", id="linux-memory-binds-first"),
        pytest.param("Linux", "3", "2097152", "1", id="linux-small-machine-still-one"),
    ],
)
def test_runner_derives_worker_default_from_machine_size(
    tmp_path: Path, system: str, cores: str, memory: str, expected: str
) -> None:
    """Criterion 1: without a caller value the default is the smaller of half
    the logical cores (floored, at least one) and the 2-GiB memory bound —
    derived on either platform from controlled readings, not from the host."""
    done = _run_with_resources(tmp_path, "run", system=system, cores=cores, memory=memory)
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert _inherited(tmp_path, "run") == (expected, "declared")


@pytest.mark.parametrize("caller_value", ["8", "not-a-number"])
def test_runner_preserves_explicit_worker_value(tmp_path: Path, caller_value: str) -> None:
    """Criterion 2: a non-empty caller value reaches the gate verbatim — never
    rewritten to the machine's default, never validated, whatever the machine."""
    # The control: this machine (8 cores, 8 GiB) derives 4 on its own, which
    # differs from the caller's 8 — so the run below can tell pass-through
    # from an overwrite.
    control = _run_with_resources(tmp_path, "control", system="Darwin", cores="8", memory="8589934592")
    assert control.returncode == 0, f"exit {control.returncode}\n{control.stdout}\n{control.stderr}"
    assert _inherited(tmp_path, "control") == ("4", "declared")
    done = _run_with_resources(
        tmp_path,
        "run",
        system="Darwin",
        cores="8",
        memory="8589934592",
        worker_env={"PYTEST_XDIST_AUTO_NUM_WORKERS": caller_value},
    )
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert _inherited(tmp_path, "run") == (caller_value, "declared")


def test_runner_defaults_empty_worker_value(tmp_path: Path) -> None:
    """Criterion 3: an exported empty value is treated exactly like an unset
    one — the same readable machine derives the same default for both."""
    unset_run = _run_with_resources(tmp_path, "unset", system="Darwin", cores="8", memory="8589934592")
    empty_run = _run_with_resources(
        tmp_path,
        "empty",
        system="Darwin",
        cores="8",
        memory="8589934592",
        worker_env={"PYTEST_XDIST_AUTO_NUM_WORKERS": ""},
    )
    for run in (unset_run, empty_run):
        assert run.returncode == 0, f"exit {run.returncode}\n{run.stdout}\n{run.stderr}"
    assert _inherited(tmp_path, "unset") == ("4", "declared")
    assert _inherited(tmp_path, "empty") == ("4", "declared")


@pytest.mark.parametrize(
    ("system", "cores", "memory", "expected"),
    [
        pytest.param("Darwin", "8", None, "4", id="macos-cpu-reading-only"),
        pytest.param("Darwin", None, "8589934592", "4", id="macos-memory-reading-only"),
        pytest.param("Linux", "8", None, "4", id="linux-cpu-reading-only"),
        pytest.param("Linux", None, "8388608", "4", id="linux-memory-reading-only"),
        pytest.param("Darwin", None, None, "", id="macos-nothing-readable"),
        pytest.param("Linux", None, None, "", id="linux-nothing-readable"),
        pytest.param("SunOS", "8", "8589934592", "", id="unknown-platform-has-no-commands"),
        pytest.param("Darwin", "abc", "-3", "", id="macos-malformed-and-negative"),
        pytest.param("Darwin", "0", "0", "", id="macos-zero-readings"),
        pytest.param("Darwin", "00", "0000", "", id="macos-multi-digit-zero-readings"),
        pytest.param("Linux", "0000", "00", "", id="linux-multi-digit-zero-readings"),
        pytest.param("Darwin", "00", "8589934592", "4", id="macos-zero-cpu-memory-only"),
        pytest.param("Linux", "00", "8388608", "4", id="linux-zero-cpu-memory-only"),
        pytest.param("Linux", "abc", "12.5", "", id="linux-malformed-readings"),
        pytest.param("Darwin", "9223372036854775808", "8589934592", "4", id="macos-oversized-cpu"),
        pytest.param("Linux", "9" * 100, "8388608", "4", id="linux-oversized-cpu"),
        pytest.param("Darwin", "8", "9223372036854775808", "4", id="macos-oversized-bytes"),
        pytest.param("Linux", "8", "18014398509481985", "4", id="linux-kib-conversion-overflows"),
        pytest.param("Linux", None, "9" * 100, "", id="linux-oversized-memory-only"),
        pytest.param("Darwin", "9" * 100, "9" * 100, "", id="macos-both-readings-oversized"),
    ],
)
def test_runner_worker_detection_degrades_without_failure(
    tmp_path: Path, system: str, cores: str | None, memory: str | None, expected: str
) -> None:
    """Criterion 4: partial or failed readings degrade to the remaining bound —
    or to no default at all — and never fail a run that would pass."""
    done = _run_with_resources(tmp_path, "run", system=system, cores=cores, memory=memory)
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "[probe] gruen" in done.stdout, done.stdout
    value, declared = _inherited(tmp_path, "run")
    assert (value, declared) == (expected, "declared" if expected else "")


def test_runner_worker_default_preserves_gate_verdicts(tmp_path: Path) -> None:
    """Criterion 5: with the default applied the run behaves as before — every
    gate inherits it, an advisory failure reports without blocking, and a
    blocking failure turns the run red and stops before the later gates
    (cheap-first, bead coding-harness-bxxt.1)."""
    tools = _fake_resource_tools(tmp_path / "tools", system="Darwin", cores="8", memory="8589934592")
    order = tmp_path / "order.txt"
    gelaufen: list[str] = []

    def gate(gid: str, enforcement: str, ending: str, cost: str = "seconds") -> dict:
        return {
            "id": gid,
            "title": f"The {gid} gate",
            "command": (
                f'printf %s "$PYTEST_XDIST_AUTO_NUM_WORKERS" > "{tmp_path / gid}.inherited"; '
                f'echo {gid} >> "{order}"; {ending}'
            ),
            "job": "verify",
            "cost": cost,
            "enforcement": enforcement,
            "floor": True,
            "placement": "both",
            "reason": "a verdict seed for the worker-default test",
        }

    # gamma is minutes-class in both scenarios: in the advisory run it is the
    # protected work that follows the cheap failures; in the blocking run it is
    # the gate the stop must reach first (cheap-first, bead
    # coding-harness-bxxt.1).
    for scenario, beta_enforcement, verdict, banner, walked in (
        ("advisory", "advisory", 0, "rot, aber nur advisory", ("alpha", "beta", "gamma")),
        ("blocking", "block", 1, "RED (block)", ("alpha", "beta")),
    ):
        base = tmp_path / f"{scenario}-run"
        tree = _runner_tree_files(base / "tree")
        _write_gate_file(
            tree,
            [
                gate("alpha", "block", "true"),
                gate("beta", beta_enforcement, "exit 1"),
                gate("gamma", "block", "true", cost="minutes"),
            ],
        )
        _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
        done = _run_runner(tree, tmp_path / "home", [tools])
        assert done.returncode == verdict, f"{scenario}: exit {done.returncode}\n{done.stdout}\n{done.stderr}"
        assert banner in done.stdout, done.stdout
        for gid in walked:
            assert (tmp_path / f"{gid}.inherited").read_text(encoding="utf-8") == "4", scenario
        gelaufen.extend(walked)
        if scenario == "blocking":
            assert "──   [gamma] not run" in done.stdout, "the stop did not name the gate it did not run"
    # The advisory run walked its gates in list order — an advisory failure
    # stops nothing. The blocking run stopped at beta: gamma did not start.
    assert order.read_text(encoding="utf-8") == "".join(f"{gid}\n" for gid in gelaufen)


# Generated per run: a literal token here reads as a key assignment to the leak check and blocks every review prompt
# whose diff shows this line (bead coding-harness-l7sc, 2026-10-31).
HOLDER_TOKEN = secrets.token_hex(16)


@contextlib.contextmanager
def _held_holder(state: Path, *, pid: int | None = None) -> Iterator[None]:
    """Hold the copied tree's machine lock the way a published admission does.

    A local duplicate of tests/test_verify_lock.py's helper: this file travels
    without it, and these few lines are the whole arrangement.
    """
    root = state / "coding-harness"
    root.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(root / verify_lock.LOCK_NAME, os.O_RDWR | os.O_CREAT | os.O_NONBLOCK, 0o600)
    holder = root / verify_lock.HOLDER_NAME
    holder.write_text(
        json.dumps(
            {
                "pid": os.getpid() if pid is None else pid,
                "token": HOLDER_TOKEN,
                "command": ["fake", "holder"],
                "start": "2026-10-29T00:00:00",
            }
        ),
        encoding="utf-8",
    )
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        yield
    finally:
        with contextlib.suppress(OSError):
            holder.unlink()
        with contextlib.suppress(OSError):
            fcntl.flock(descriptor, fcntl.LOCK_UN)
        os.close(descriptor)


def test_guarded_runner_preserves_gate_verdicts_and_ci_selection(tmp_path: Path) -> None:
    """Criterion 13: admission changes no verdict and no selection, and CI buys no bypass.

    Fault this pins: a wrapper that turns a failed check green, a `--ci` run
    that skips the machine queue, or a nested run that queues behind its own
    ancestor instead of reusing its admission.
    """
    log = tmp_path / "log"
    green = _runner_tree(tmp_path / "green", "true")
    _interpreter_wrapper(green / ".venv" / "bin" / "python3", "venv", log)
    done = _run_runner(green, tmp_path / "home", [])
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "[probe] gruen" in done.stdout, done.stdout

    red = _runner_tree(tmp_path / "red", "exit 3")
    _interpreter_wrapper(red / ".venv" / "bin" / "python3", "venv", log)
    done = _run_runner(red, tmp_path / "home", [])
    assert done.returncode == 1, f"a red gate came out {done.returncode}: {done.stdout}\n{done.stderr}"
    assert "RED (block)" in done.stdout, done.stdout

    # `--ci` selects the CI placement, but buys no bypass: while a holder owns
    # the admission, the run waits and starts no gate of its own. The gate is
    # minutes-class, so it belongs to the protected work that admission guards
    # — a seconds-only selection would run without any admission at all.
    gate_ran = tmp_path / "ci-gate-ran"
    ci_tree = _runner_tree(tmp_path / "ci", f"touch {gate_ran}", cost="minutes")
    _interpreter_wrapper(ci_tree / ".venv" / "bin" / "python3", "venv", log)
    with _held_holder(ci_tree.parent / "state"):
        bash = shutil.which("bash") or "/bin/bash"
        queued = subprocess.Popen(
            [bash, str(ci_tree / "scripts" / "verify_all.sh"), "--ci"],
            cwd=ci_tree,
            env=_runner_env(ci_tree, tmp_path / "home", []),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(1.5)
        assert queued.poll() is None, "a --ci run bypassed a held admission"
        assert not gate_ran.exists(), "a --ci run started its gates while another admission held the lock"
    assert queued.wait(timeout=60) == 0, "the queued run did not proceed after the holder released"
    assert gate_ran.exists(), "the queued run never ran its gates"

    # a valid inherited marker runs inside the holder's admission, without queueing behind it
    nested_gate_ran = tmp_path / "nested-gate-ran"
    nested_tree = _runner_tree(tmp_path / "nested", f"touch {nested_gate_ran}")
    _interpreter_wrapper(nested_tree / ".venv" / "bin" / "python3", "venv", log)
    with _held_holder(nested_tree.parent / "state", pid=os.getpid()):
        bash = shutil.which("bash") or "/bin/bash"
        nested = subprocess.run(
            [bash, str(nested_tree / "scripts" / "verify_all.sh")],
            cwd=nested_tree,
            env=_runner_env(
                nested_tree,
                tmp_path / "home",
                [],
                {verify_lock.LOCK_ENV: str(os.getpid()), verify_lock.TOKEN_ENV: HOLDER_TOKEN},
            ),
            capture_output=True,
            text=True,
            timeout=60,
        )
    assert nested.returncode == 0, (
        f"a validly nested run could not finish inside its ancestor's admission:\n{nested.stdout}\n{nested.stderr}"
    )
    assert nested_gate_ran.exists()


def _runner_report(stdout: str) -> dict:
    """The initial JSON report of a runner run, parsed where it starts.

    The report is the first thing the runner prints, but the gate banners and
    their output follow on the same stream; `raw_decode` takes exactly the one
    JSON document and never reads later gate output as more of it.
    """
    bericht, _ = json.JSONDecoder().raw_decode(stdout, stdout.index("{"))
    assert isinstance(bericht, dict), f"the runner's report did not parse as JSON: {stdout[:200]!r}"
    return bericht


def _report_gate(
    base: Path,
    gid: str,
    job: str,
    enforcement: str,
    *,
    cost: str = "seconds",
    subsets: list[str] | None = None,
    placement: str = "both",
    action: str | None = None,
    command: str | None = None,
) -> dict:
    """One fixture gate for the runner's report and verdict tests.

    Without `command` or `action` a gate writes its own `{gid}.ran` marker file
    beside `base` and passes. An `action` gate stands for a selected member the
    local runner never executes but the membership count still includes.
    """
    gate = {
        "id": gid,
        "title": f"The {gid} gate",
        "job": job,
        "cost": cost,
        "enforcement": enforcement,
        "floor": True,
        "placement": placement,
        "reason": "a seed for the report and verdict tests",
    }
    if action is not None:
        gate["action"] = action
    else:
        gate["command"] = command if command is not None else f"touch {base / f'{gid}.ran'}"
    if subsets:
        gate["subsets"] = subsets
    return gate


def test_runner_report_matches_selected_job(tmp_path: Path) -> None:
    """The initial report names the selected job and counts membership, not execution.

    Ledger criteria 1-3 of docs-job-report-header: a report that names `verify`
    under a docs or drift selection, confuses the subset, verify, drift and total
    counts, changes the field set, fills candidate or base from another checkout's
    refs, or digests other bytes than the gate file's — each goes red here. The
    fixture's counts are deliberately distinct (docs 2, verify 3, drift 1, total 4),
    and a selected hosted-only gate keeps the membership count (2) apart from the
    locally executed commands (1).
    """
    known_head = "a" * 40
    known_base = "b" * 40
    home = tmp_path / "home"

    def fixture(base: Path) -> list[dict]:
        return [
            _report_gate(base, "docs-local", "verify", "block", subsets=["docs"]),
            _report_gate(
                base,
                "docs-hosted",
                "verify",
                "report",
                subsets=["docs"],
                placement="hosted",
                action="example/ci-only-action@v1",
            ),
            _report_gate(base, "plain-verify", "verify", "block"),
            _report_gate(base, "drift-only", "drift", "block"),
        ]

    def fake_git(base: Path, *, answers: str = "all") -> Path:
        """A git on PATH ahead of the system's: all known answers, HEAD only, or none.

        Only the two report readings are special-cased; every other call — the
        tree measurement's `ls-files` among them — reaches the real git, so the
        run's refusal behavior is measured, not a stub's.
        """
        real = shutil.which("git") or "/usr/bin/git"
        bin_dir = base / "bin"
        bin_dir.mkdir(parents=True)
        shim = bin_dir / "git"
        body = "#!/bin/sh\n"
        if answers == "all":
            body += f'if [ "$1" = rev-parse ] && [ "$2" = HEAD ]; then echo {known_head}; exit 0; fi\n'
            body += (
                f'if [ "$1" = merge-base ] && [ "$2" = origin/main ] && [ "$3" = HEAD ]; '
                f"then echo {known_base}; exit 0; fi\n"
            )
        elif answers == "head-only":
            body += f'if [ "$1" = rev-parse ] && [ "$2" = HEAD ]; then echo {known_head}; exit 0; fi\n'
        else:
            body += 'if [ "$1" = rev-parse ] && [ "$2" = HEAD ]; then exit 1; fi\n'
            body += 'if [ "$1" = merge-base ] && [ "$2" = origin/main ]; then exit 1; fi\n'
        body += f'exec "{real}" "$@"\n'
        shim.write_text(body, encoding="utf-8")
        shim.chmod(0o755)
        return bin_dir

    memberships = {"verify": 3, "docs": 2, "drift": 1}
    selections = [
        ("default", (), "verify", {"docs-local", "plain-verify"}),
        ("explicit-verify", ("--job", "verify"), "verify", {"docs-local", "plain-verify"}),
        ("docs", ("--job", "docs"), "docs", {"docs-local"}),
        ("drift", ("--job", "drift"), "drift", {"drift-only"}),
    ]
    for label, args, job, expected_ran in selections:
        base = tmp_path / label
        tree = _runner_tree_files(base / "tree")
        _write_gate_file(tree, fixture(base))
        _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
        done = _run_runner(tree, home, [fake_git(base)], *args)
        assert done.returncode == 0, f"{label}: exit {done.returncode}\n{done.stdout}\n{done.stderr}"
        report = _runner_report(done.stdout)
        assert set(report) == {"job", "candidate", "base", "config_sha256", "gates_total", "gates_job"}, label
        assert report["job"] == job, f"{label}: the report named {report['job']!r}, not the {job!r} selection"
        assert report["gates_job"] == memberships[job], (
            f"{label}: gates_job said {report['gates_job']}, the {job!r} membership is {memberships[job]}"
        )
        assert report["gates_total"] == 4, f"{label}: gates_total said {report['gates_total']}, the list holds 4"
        assert report["candidate"] == known_head and report["base"] == known_base, label
        digest = hashlib.sha256((tree / "decisions" / "gates.yaml").read_bytes()).hexdigest()
        assert report["config_sha256"] == digest, label
        ran = {gid for gid in ("docs-local", "plain-verify", "drift-only") if (base / f"{gid}.ran").exists()}
        assert ran == expected_ran, (
            f"{label}: executed {sorted(ran)}, expected {sorted(expected_ran)} — "
            "the membership count is not the count of locally executed commands"
        )

    # An unmeasurable tree repeats cheap gates under admission before protected work.
    base = tmp_path / "git-unavailable"
    tree = _runner_tree_files(base / "tree")
    _write_gate_file(
        tree,
        [
            _report_gate(base, "plain-verify", "verify", "block", cost="minutes") if g["id"] == "plain-verify" else g
            for g in fixture(base)
        ],
    )
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    done = _run_runner(tree, home, [fake_git(base, answers="none")])
    assert done.returncode == 0, (done.stdout, done.stderr)
    assert "cannot be measured" in done.stderr, done.stderr
    assert done.stdout.count("── [docs-local] $") == 2, done.stdout
    assert (base / "plain-verify.ran").exists()

    # Per reference: a git that knows HEAD but has no merge base (no origin/main)
    # keeps the candidate and leaves only the base null.
    base = tmp_path / "base-unavailable"
    tree = _runner_tree_files(base / "tree")
    _write_gate_file(tree, fixture(base))
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    done = _run_runner(tree, home, [fake_git(base, answers="head-only")], "--job", "docs")
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    report = _runner_report(done.stdout)
    assert report["candidate"] == known_head and report["base"] is None, report
    assert report["job"] == "docs" and report["gates_job"] == memberships["docs"], report


def test_runner_report_keeps_gate_verdict(tmp_path: Path) -> None:
    """While the report names the selected job, gate selection and verdict rules hold.

    Ledger criterion 4 of docs-job-report-header, measured on a docs selection —
    the subset whose report used to name verify: an unselected gate stays out even
    when it would fail, a blocking failure turns the run red and stops before a
    later gate (cheap-first, bead coding-harness-bxxt.1), and solely advisory or
    report failures speak up without blocking.
    """
    home = tmp_path / "home"
    gitless = tmp_path / "bin"
    gitless.mkdir()
    shim = gitless / "git"
    # The merge-base reading fails — the base stays null, never another
    # checkout's ref — while the tree measurement reaches the real git behind
    # the shim: a git that cannot name the HEAD would refuse the whole run
    # (no measurable tree), which is the report test's scenario, not this one.
    real_git = shutil.which("git") or "/usr/bin/git"
    shim.write_text(
        f'#!/bin/sh\nif [ "$1" = merge-base ] && [ "$2" = origin/main ]; then exit 1; fi\nexec "{real_git}" "$@"\n',
        encoding="utf-8",
    )
    shim.chmod(0o755)

    # (gid, enforcement, outcome, cost) — the gate after a blocking failure is
    # minutes-class, because the cheap class runs to its last diagnostic even
    # past a blocking red; only the protected phase stops.
    selected_pass = [("docs-a", "block", "pass", "seconds"), ("docs-b", "block", "pass", "seconds")]
    blocking = [
        ("docs-a", "block", "pass", "seconds"),
        ("docs-b", "block", "fail", "seconds"),
        ("docs-c", "block", "pass", "minutes"),
    ]
    nonblocking = [
        ("docs-a", "advisory", "fail", "seconds"),
        ("docs-b", "report", "fail", "seconds"),
        ("docs-c", "block", "pass", "minutes"),
    ]
    # (label, expected exit, expected banner, expected execution order, gate shapes)
    scenarios = [
        ("selected-pass", 0, "VERIFY GREEN", ["docs-a", "docs-b"], selected_pass),
        ("blocking-failure", 1, "VERIFY RED", ["docs-a", "docs-b"], blocking),
        ("nonblocking-failures", 0, "VERIFY GREEN", ["docs-a", "docs-b", "docs-c"], nonblocking),
    ]
    for label, verdict, banner, ordered, listed in scenarios:
        base = tmp_path / label
        gates = []
        for gid, enforcement, outcome, cost in listed:
            ending = "exit 1" if outcome == "fail" else "true"
            gates.append(
                _report_gate(
                    base,
                    gid,
                    "verify",
                    enforcement,
                    cost=cost,
                    subsets=["docs"],
                    command=f"touch {base / f'{gid}.ran'}; echo {gid} >> {base / 'order.txt'}; {ending}",
                )
            )
        # An unselected gate that would fail: a leak into the verify job turns the run
        # red and leaves its marker — either one fails these runs.
        gates.append(
            _report_gate(
                base,
                "verify-other",
                "verify",
                "block",
                command=f"touch {base / 'verify-other.ran'}; exit 1",
            )
        )
        gates.append(
            _report_gate(
                base,
                "docs-hosted",
                "verify",
                "report",
                subsets=["docs"],
                placement="hosted",
                action="example/ci-only-action@v1",
            )
        )
        tree = _runner_tree_files(base / "tree")
        _write_gate_file(tree, gates)
        _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
        done = _run_runner(tree, home, [gitless], "--job", "docs")
        assert done.returncode == verdict, f"{label}: exit {done.returncode}\n{done.stdout}\n{done.stderr}"
        assert banner in done.stdout, done.stdout
        assert (base / "order.txt").read_text(encoding="utf-8") == "".join(f"{gid}\n" for gid in ordered), label
        for gid in ordered:
            assert (base / f"{gid}.ran").exists(), f"{label}: {gid} left no marker"
        assert not (base / "verify-other.ran").exists(), f"{label}: an unselected gate executed"
        assert _runner_report(done.stdout)["job"] == "docs", f"{label}: the report did not name the docs selection"
        if label == "blocking-failure":
            assert not (base / "docs-c.ran").exists(), "a blocking failure did not stop the docs selection"
            assert "──   [docs-c] not run" in done.stdout, "the stop did not name the gate it did not run"
        if label == "nonblocking-failures":
            assert "rot, aber nur advisory" in done.stdout and "rot, aber nur report" in done.stdout, done.stdout


# --------------------------------------------------------------------------
# 2d · Measured durations (bead coding-harness-1um6)
#
# The copied runner also carries `scripts/verify_duration.py`: it takes
# monotonic readings around the gates the runner already executes and appends
# one JSON line per event to the tree's own state root. `_tree_history` reads
# exactly what the run recorded, so the assertions measure the history and
# never the console alone.
# --------------------------------------------------------------------------


def _tree_history(tree: Path) -> list[dict]:
    """The duration history of one runner tree, as its run recorded it."""
    path = tree.parent / "state" / "coding-harness" / verify_duration.HISTORY_NAME
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_runner_reports_each_gate_duration_and_raw_result(tmp_path: Path) -> None:
    """Criterion 1: a finished gate shows its measured seconds beside its verdict.

    Fault this pins: an advisory failure reported without a duration or
    labelled passed, an unexecuted gate presented as measured, or a gate record
    losing its raw exit status in history. A blocking failure in the cheap
    class stops the run before the protected work — delta is minutes-class, is
    named as not run and leaves no history event (cheap-first, bead
    coding-harness-bxxt.1).
    """
    base = tmp_path / "durations"
    order = base / "order.txt"
    tree = _runner_tree_files(base / "tree")

    def gate(gid: str, enforcement: str, ending: str, cost: str = "seconds") -> dict:
        return {
            "id": gid,
            "title": f"The {gid} gate",
            "command": f'echo {gid} >> "{order}"; {ending}',
            "job": "verify",
            "cost": cost,
            "enforcement": enforcement,
            "floor": True,
            "placement": "both",
            "reason": "a duration seed for the runner tree",
        }

    _write_gate_file(
        tree,
        [
            gate("alpha", "block", "true"),
            gate("beta", "advisory", "exit 1"),
            gate("gamma", "block", "exit 1"),
            gate("delta", "block", "true", cost="minutes"),
        ],
    )
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    done = _run_runner(tree, tmp_path / "home", [])
    assert done.returncode == 1, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "VERIFY RED" in done.stdout, done.stdout
    assert "── [beta] rot, aber nur advisory" in done.stdout, done.stdout
    assert "── [gamma] RED (block)" in done.stdout, done.stdout
    # Every executed gate — passing, advisory-failing and blocking-failing
    # alike — shows its measured seconds beside its verdict. delta is not
    # executed: gamma's blocking failure stopped the run before it.
    for gid in ("alpha", "beta", "gamma"):
        assert re.search(rf"── \[{gid}\] [0-9]+\.[0-9]+s", done.stdout), done.stdout
    assert order.read_text(encoding="utf-8") == "alpha\nbeta\ngamma\n"
    assert "──   [delta] not run" in done.stdout, "the stop did not name the gate it did not run"

    events = _tree_history(tree)
    starts = [e for e in events if e["event"] == "run_start"]
    assert len(starts) == 1 and starts[0]["job"] == "verify" and starts[0]["placement"] == "local"
    run_id = starts[0]["run_id"]
    gate_events = [e for e in events if e["event"] == "gate"]
    assert len(gate_events) == 3, gate_events
    gate_rows = {e["gate"]: e for e in gate_events}
    assert set(gate_rows) == {"alpha", "beta", "gamma"}, gate_rows
    assert all(row["run_id"] == run_id for row in gate_rows.values())
    assert gate_rows["beta"]["exit"] == 1 and gate_rows["beta"]["enforcement"] == "advisory", gate_rows["beta"]
    assert gate_rows["gamma"]["exit"] == 1
    assert all(isinstance(row["seconds"], int | float) and row["seconds"] >= 0 for row in gate_rows.values())
    ends = [e for e in events if e["event"] == "run_end"]
    assert len(ends) == 1 and ends[0]["run_id"] == run_id and ends[0]["verdict"] == "red"


def test_runner_list_does_not_record_or_duplicate_runs(tmp_path: Path) -> None:
    """Criterion 3: `--list` records nothing, and the supervisor's re-exec starts exactly one run.

    Fault this pins: a listing-only invocation appending a run to history, or
    the admission re-exec creating a second identity so the history holds
    duplicate starts for one run.
    """
    base = tmp_path / "listing"
    tree = _runner_tree(base, "true")
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    history = tree.parent / "state" / "coding-harness" / verify_duration.HISTORY_NAME

    done = _run_runner(tree, tmp_path / "home", [], "--list")
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "probe" in done.stdout, done.stdout
    assert not history.exists(), "a listing-only invocation recorded a run"

    done = _run_runner(tree, tmp_path / "home", [])
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    events = _tree_history(tree)
    starts = [e for e in events if e["event"] == "run_start"]
    gates = [e for e in events if e["event"] == "gate"]
    ends = [e for e in events if e["event"] == "run_end"]
    assert len(starts) == 1 and len(gates) == 1 and len(ends) == 1, events
    assert starts[0]["run_id"] == gates[0]["run_id"] == ends[0]["run_id"]
    assert ends[0]["verdict"] == "green"


def test_runner_start_record_carries_the_full_run_comparison_context(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The real shell's start record captures the runner-owned context, and the reader pairs it.

    Fault this pins (loop row L2-4, bead coding-harness-bxxt.7): the copied
    `verify_all.sh` — not a stub of `make` — drops the comparison variables
    `full_verify` hands it, through an environment filter, the admission
    re-exec or another `--job`/`--placement` spelling, so every full run is
    stored as a legacy row and a real slip reads as not countable.
    """
    base = tmp_path / "pairing"
    tree = _runner_tree(base, "exit 1")
    # A run belongs to a repository only through its common Git directory (spec
    # Term "Repository", decisions Q-5): the copied tree must be a Git repository.
    subprocess.run(["git", "init", "-q", str(tree)], check=True, capture_output=True)
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    monkeypatch.setenv("XDG_STATE_HOME", str(tree.parent / "state"))
    receipt = verify_duration.begin_targeted_run(tree, "demo", "tree-x")
    assert receipt.run_id is not None, receipt.notes
    assert verify_duration.finish_targeted_run(receipt, "tree-x", "green") == []

    context = verify_duration.full_run_context("tree-x", "demo")
    done = _run_runner(tree, tmp_path / "home", [], extra_env=context)
    assert done.returncode == 1, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"

    starts = [e for e in _tree_history(tree) if e["event"] == "run_start" and e.get("check_kind") != "targeted"]
    assert len(starts) == 1, starts
    assert (starts[0]["job"], starts[0]["placement"]) == ("verify", "local"), starts[0]
    assert (starts[0]["check_kind"], starts[0]["change"], starts[0]["tree_id"]) == ("full", "demo", "tree-x")
    assert starts[0]["comparison_version"] == verify_duration.COMPARISON_VERSION
    # The targeted check sits in its own history, never among the full-run durations.
    assert all(e.get("check_kind") != "targeted" for e in _tree_history(tree))

    read = subprocess.run(
        [sys.executable, str(tree / "scripts" / "verify_duration.py"), "slips"],
        cwd=tree,
        env=_runner_env(tree, tmp_path / "home", []),
        capture_output=True,
        text=True,
    )
    assert read.returncode == 0, f"exit {read.returncode}\n{read.stdout}\n{read.stderr}"
    assert "slips: 1; incomplete/not countable runs: 0" in read.stdout, read.stdout


def test_duration_storage_failure_warns_without_changing_verdict(tmp_path: Path) -> None:
    """Criterion 7: unusable measurement storage warns, and gates and verdicts continue unchanged.

    Fault this pins: a failed append suppressing a gate or changing its
    enforcement, a hidden warning, or an append written through a substituted
    history symlink to its victim.
    """
    for scenario, ending, verdict, banner in (
        ("green", "true", 0, "VERIFY GREEN"),
        ("red", "exit 1", 1, "VERIFY RED"),
    ):
        base = tmp_path / scenario
        marker = base / "gate-ran"
        tree = _runner_tree(base, f"touch {marker}; {ending}")
        _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
        victim = base / "victim.jsonl"
        victim.write_text("do not write through me\n", encoding="utf-8")
        root = tree.parent / "state" / "coding-harness"
        root.mkdir(parents=True, exist_ok=True)
        (root / verify_duration.HISTORY_NAME).symlink_to(victim)
        done = _run_runner(tree, tmp_path / "home", [])
        assert done.returncode == verdict, f"{scenario}: exit {done.returncode}\n{done.stdout}\n{done.stderr}"
        assert banner in done.stdout, f"{scenario}: {done.stdout}"
        assert marker.exists(), f"{scenario}: the gate did not run although only measurement storage was broken"
        assert "measurement storage unusable" in done.stderr, f"{scenario}: {done.stderr}"
        assert victim.read_text(encoding="utf-8") == "do not write through me\n", scenario


def test_timing_preserves_job_selection_enforcement_and_nested_admission(tmp_path: Path) -> None:
    """Criterion 8: timing changes no selection, no enforcement, no worker forwarding, no admission.

    Fault this pins: a docs selection running verify gates, a later gate
    running after a local blocking failure (cheap-first, bead
    coding-harness-bxxt.1), a forwarded worker override rewritten, a
    seconds-only selection waiting for the machine slot, or a nested run
    queueing behind its own ancestor or inventing a fresh wait.
    """
    # Check the classification boundary itself as well as the copied runners
    # below: deleting or inverting it must fail even when no gates need a wait.
    source = (REPO_ROOT / "scripts" / "verify_all.sh").read_text(encoding="utf-8")
    boundary = re.search(r"^duration_admission_context\(\) \{\n.*?^\}", source, re.MULTILINE | re.DOTALL)
    assert boundary is not None, "the runner must expose its admission-context boundary"
    for parent, expected in [("42", "own-id:12.5"), ("43", "unset:unset")]:
        probe = subprocess.run(
            [
                "bash",
                "-c",
                boundary.group(0)
                + '\nduration_admission_context "$1"\n'
                + 'printf "%s:%s" "${HARNESS_VERIFY_ADMISSION_ID-unset}" "${HARNESS_VERIFY_ADMISSION_WAIT-unset}"',
                "probe",
                parent,
            ],
            env={
                **os.environ,
                verify_lock.LOCK_ENV: "42",
                verify_lock.ADMISSION_ID_ENV: "own-id",
                verify_lock.ADMISSION_WAIT_ENV: "12.5",
            },
            capture_output=True,
            text=True,
            timeout=5,
        )
        assert probe.returncode == 0 and probe.stdout == expected, probe

    home = tmp_path / "home"
    order = tmp_path / "sel-order.txt"

    def subset_gate(
        base: Path, gid: str, enforcement: str, *, docs: bool, ending: str = "true", cost: str = "seconds"
    ) -> dict:
        return _report_gate(
            base,
            gid,
            "verify",
            enforcement,
            cost=cost,
            subsets=["docs"] if docs else None,
            command=f"echo {gid} >> {order}; touch {base / f'{gid}.ran'}; {ending}",
        )

    # (A) A seconds-only docs selection with a forwarded worker override: only
    # the docs subset runs, the advisory failure speaks up without blocking,
    # the record carries the worker setting verbatim — and no admission is
    # requested at all, in the record and in words.
    base = tmp_path / "selection"
    tree = _runner_tree_files(base / "tree")
    _write_gate_file(
        tree,
        [
            subset_gate(base, "docs-pass", "block", docs=True),
            subset_gate(base, "docs-adv", "advisory", docs=True, ending="exit 1"),
            subset_gate(base, "verify-fail", "block", docs=False, ending="exit 1"),
        ],
    )
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    done = _run_runner(tree, home, [], "--job", "docs", extra_env={"PYTEST_XDIST_AUTO_NUM_WORKERS": "3"})
    assert done.returncode == 0, f"selection: exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "VERIFY GREEN" in done.stdout and "rot, aber nur advisory" in done.stdout, done.stdout
    assert order.read_text(encoding="utf-8") == "docs-pass\ndocs-adv\n", order.read_text(encoding="utf-8")
    assert (base / "docs-pass.ran").exists() and (base / "docs-adv.ran").exists()
    assert not (base / "verify-fail.ran").exists(), "an unselected gate executed under the docs selection"
    events = _tree_history(tree)
    starts = [e for e in events if e["event"] == "run_start"]
    assert len(starts) == 1 and starts[0]["job"] == "docs" and starts[0]["placement"] == "local"
    assert starts[0]["workers"] == "3", f"the forwarded worker override was not recorded verbatim: {starts[0]}"
    assert starts[0]["admission_id"] is None and starts[0]["admission_wait_seconds"] is None, starts[0]
    # The start record is written before any admission (bead coding-harness-bxxt.6): no context exists yet,
    # so it reads as the unknown it is; the completion record carries the final context.
    assert starts[0]["admission_reused"] is None, starts[0]
    gate_rows = sorted((e["gate"], e["exit"], e["enforcement"]) for e in events if e["event"] == "gate")
    assert gate_rows == [("docs-adv", 1, "advisory"), ("docs-pass", 0, "block")], gate_rows
    ends = [e for e in events if e["event"] == "run_end"]
    assert len(ends) == 1 and ends[0]["verdict"] == "green"
    assert ends[0]["admission_requested"] is False, ends[0]
    assert ends[0]["admission_id"] is None and ends[0]["admission_reused"] is None, ends[0]
    assert "no admission was requested" in done.stdout, done.stdout

    # (B) A blocking failure under the same timing: the run is red and stops
    # before the gate after it, naming it as not run (cheap-first, bead
    # coding-harness-bxxt.1). Since bead coding-harness-bxxt.6 the cheap phase
    # before admission runs through every seconds gate, so the stop is proved
    # where it still holds: among the protected (minutes) gates.
    order.unlink()
    base = tmp_path / "blocking"
    tree = _runner_tree_files(base / "tree")
    _write_gate_file(
        tree,
        [
            subset_gate(base, "docs-a", "block", docs=True, cost="minutes"),
            subset_gate(base, "docs-b", "block", docs=True, ending="exit 1", cost="minutes"),
            subset_gate(base, "docs-c", "block", docs=True, cost="minutes"),
        ],
    )
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    done = _run_runner(tree, home, [], "--job", "docs")
    assert done.returncode == 1, f"blocking: exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "VERIFY RED" in done.stdout and "RED (block)" in done.stdout, done.stdout
    assert order.read_text(encoding="utf-8") == "docs-a\ndocs-b\n", "the run did not stop at the blocking failure"
    assert not (base / "docs-c.ran").exists(), "the gate after the blocking failure executed anyway"
    assert "──   [docs-c] not run" in done.stdout, "the stop did not name the gate it did not run"
    ends = [e for e in _tree_history(tree) if e["event"] == "run_end"]
    assert len(ends) == 1 and ends[0]["verdict"] == "red"

    # (C) A nested run reuses its ancestor's admission: it finishes without
    # queueing behind the held lock, and its record marks the wait reused.
    # The fixture holder predates the context fields, so the id and the wait
    # read as the unknowns they are — never as a fresh measurement.
    base = tmp_path / "nested"
    nested_tree = _runner_tree(base, "true")
    _interpreter_wrapper(nested_tree / ".venv" / "bin" / "python3", "venv", base / "log")
    with _held_holder(base / "state", pid=os.getpid()):
        # Keep an intermediate parent alive: the runner is a descendant, not
        # the holder's directly admitted child (Bash must not tail-exec it).
        done = subprocess.run(
            [
                "/bin/bash",
                "-c",
                'bash "$1"; result=$?; exit "$result"',
                "nested",
                str(nested_tree / "scripts" / "verify_all.sh"),
            ],
            cwd=nested_tree,
            capture_output=True,
            text=True,
            timeout=20,
            env=_runner_env(
                nested_tree,
                home,
                [],
                {
                    verify_lock.LOCK_ENV: str(os.getpid()),
                    verify_lock.TOKEN_ENV: HOLDER_TOKEN,
                    verify_lock.ADMISSION_ID_ENV: "ancestor-admission",
                    verify_lock.ADMISSION_WAIT_ENV: "123.5",
                },
            ),
        )
    assert done.returncode == 0, f"nested: exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    events = _tree_history(nested_tree)
    starts = [e for e in events if e["event"] == "run_start"]
    assert len(starts) == 1, events
    assert starts[0]["admission_reused"] is True, starts[0]
    assert starts[0]["admission_id"] is None and starts[0]["admission_wait_seconds"] is None, starts[0]
    assert len([e for e in events if e["event"] == "run_end"]) == 1


# --------------------------------------------------------------------------
# 2e · The runner-owned temporary area (bead coding-harness-bxxt.3)
#
# Every test here copies the runner as in 2/2c/2d and gives the run its own
# `PYTEST_DEBUG_TEMPROOT`, so the managed parent and its areas live inside the
# test's tree — no probe ever touches the machine's real temporary root. A
# live sibling area in these probes is named after this very test process:
# alive by construction, untouched by the runner's process-id rule.
# --------------------------------------------------------------------------


def _tmp_runner_tree(base: Path, gate: str) -> tuple[Path, Path]:
    """A runner tree with one block gate, its interpreter, and an isolated temporary root.

    The temporary root is what the probe hands the run as `PYTEST_DEBUG_TEMPROOT`: the runner
    builds its managed parent under it, so areas never leave this test's own tree.
    """
    tree = _runner_tree(base / "tree", gate)
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    return tree, base / "temproot"


def _managed_parent(temproot: Path) -> Path:
    """Where the runner puts its private per-user parent for one temporary root."""
    return temproot / f"verify-runs-{os.geteuid()}"


def _tmp_run(
    tree: Path, temproot: Path, tmp_path: Path, *args: str, extra_env: dict[str, str] | None = None
) -> subprocess.CompletedProcess:
    """One runner run with the temporary root isolated to this test."""
    return _run_runner(
        tree,
        tmp_path / "home",
        [],
        *args,
        extra_env={**(extra_env or {}), "PYTEST_DEBUG_TEMPROOT": str(temproot)},
    )


def _marker_env(tree: Path, temproot: Path, tmp_path: Path, extra: dict[str, str] | None = None) -> dict[str, str]:
    """A copied runner's environment with a valid inherited admission, so it runs inline."""
    return _runner_env(
        tree,
        tmp_path / "home",
        [],
        {
            **(extra or {}),
            "PYTEST_DEBUG_TEMPROOT": str(temproot),
            verify_lock.LOCK_ENV: str(os.getpid()),
            verify_lock.TOKEN_ENV: HOLDER_TOKEN,
        },
    )


def _start_runner(tree: Path, env: dict[str, str], *args: str) -> subprocess.Popen[bytes]:
    """The runner as its own session leader, so a hard kill can take its whole group."""
    bash = shutil.which("bash") or "/bin/bash"
    return subprocess.Popen(
        [bash, str(tree / "scripts" / "verify_all.sh"), *args],
        cwd=tree,
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )


def _await_marker(marker: Path, deadline_seconds: float = 10.0) -> None:
    """Wait until a gate's marker appears — bounded, so a broken run fails fast."""
    deadline = time.monotonic() + deadline_seconds
    while time.monotonic() < deadline:
        if marker.exists():
            return
        time.sleep(0.05)
    pytest.fail(f"the gate never wrote its marker {marker}")


def _reaped_pid() -> int:
    """A pid that exists no more: a child, spawned and waited for.

    A concurrently spawning process could take the freed pid back in between;
    when that happened the caller would inject a live process's number, so the
    helper checks and, on an instant reuse, hands out another one.
    """
    child = subprocess.Popen(["true"])
    child.wait()
    try:
        os.kill(child.pid, 0)
    except ProcessLookupError:
        return child.pid
    except PermissionError:
        pass  # The pid was reused by a live process owned by another user.
    return _reaped_pid()


def test_verify_runner_owns_distinct_pid_areas(tmp_path: Path) -> None:
    """Criterion 1: every admitted run allocates its own process-id-named area, nested included.

    Fault this pins: two live runs sharing one area, a nested run losing the pid naming, or a
    nested run deleting its parent's area while the parent still runs. The nested run inherits a
    valid admission from a holder this test keeps alive, so it runs inline exactly as a nested
    verification would — and carries the managed parent through the inherited environment.
    """
    base = tmp_path / "areas"
    temproot = base / "temproot"
    outer_recorded = base / "outer-area.txt"
    nested_recorded = base / "nested-area.txt"
    parent_area_alive = base / "parent-area-alive"
    nested_gate = (
        f'test -d "$OUTER_AREA" && touch "{parent_area_alive}"; '
        f'printf %s "$PYTEST_DEBUG_TEMPROOT" > "{nested_recorded}"'
    )
    nested_tree, _ = _tmp_runner_tree(base / "nested", nested_gate)
    outer_gate = (
        f'printf %s "$PYTEST_DEBUG_TEMPROOT" > "{outer_recorded}"; '
        f'OUTER_AREA="$PYTEST_DEBUG_TEMPROOT" bash "{nested_tree / "scripts" / "verify_all.sh"}"'
    )
    tree, _ = _tmp_runner_tree(base / "outer", outer_gate)
    _write_gate_file(tree, [_report_gate(base, "probe", "verify", "block", command=outer_gate)])
    with _held_holder(tree.parent / "state", pid=os.getpid()):
        done = _tmp_run(
            tree,
            temproot,
            tmp_path,
            extra_env={verify_lock.LOCK_ENV: str(os.getpid()), verify_lock.TOKEN_ENV: HOLDER_TOKEN},
        )
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert parent_area_alive.exists(), "the nested run deleted its parent's area while the parent still ran"
    outer_area = Path(outer_recorded.read_text(encoding="utf-8"))
    nested_area = Path(nested_recorded.read_text(encoding="utf-8"))
    assert outer_area.name.isdigit(), f"the outer run's area is not pid-named: {outer_area}"
    assert nested_area.name.isdigit(), f"the nested run's area is not pid-named: {nested_area}"
    assert outer_area != nested_area, "two live runs shared one area"
    assert outer_area.parent == nested_area.parent == _managed_parent(temproot), "areas left the managed parent"
    assert not any(_managed_parent(temproot).iterdir()), "a green run left its area behind"


def test_verify_runner_contains_pytest_sessions_and_workers(tmp_path: Path) -> None:
    """Criterion 2: real pytest sessions and xdist workers keep their roots inside the run area.

    Fault this pins: a serial session, a parallel one, or a second session in the same run
    reporting a temporary path outside the area, or a second session erasing the first one's root.
    """
    base = tmp_path / "sessions"
    temproot = base / "temproot"
    area_recorded = base / "area.txt"
    serial_first = base / "serial-first.txt"
    serial_second = base / "serial-second.txt"
    worker_recorded = base / "worker.txt"
    tree, _ = _tmp_runner_tree(base / "outer", "true")
    serial_probe = f'''\
from pathlib import Path

def test_probe(tmp_path):
    sentinel = tmp_path / "sentinel"
    sentinel.write_text("keep me", encoding="utf-8")
    marker = Path("{serial_first}")
    if marker.exists():
        previous = Path(marker.read_text(encoding="utf-8"))
        assert previous.exists(), f"a second session erased an earlier session's sentinel {{previous}}"
        assert previous.read_text(encoding="utf-8") == "keep me"
    marker.write_text(str(sentinel), encoding="utf-8")
    with open({str(serial_second)!r}, "a", encoding="utf-8") as handle:
        handle.write(f"{{tmp_path}}\\n")
'''
    worker_probe = f"""\
def test_worker(tmp_path):
    with open({str(worker_recorded)!r}, "a", encoding="utf-8") as handle:
        handle.write(f"{{tmp_path}}\\n")
"""
    (tree / "test_serial_probe.py").write_text(serial_probe, encoding="utf-8")
    (tree / "test_worker_probe.py").write_text(worker_probe, encoding="utf-8")
    _write_gate_file(
        tree,
        [
            _report_gate(
                base,
                "serial-a",
                "verify",
                "block",
                command=(
                    f'printf %s "$PYTEST_DEBUG_TEMPROOT" > "{area_recorded}"; python3 -m pytest -q test_serial_probe.py'
                ),
            ),
            _report_gate(base, "serial-b", "verify", "block", command="python3 -m pytest -q test_serial_probe.py"),
            _report_gate(base, "xdist", "verify", "block", command="python3 -m pytest -q -n 2 test_worker_probe.py"),
        ],
    )
    done = _tmp_run(tree, temproot, tmp_path)
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    area = Path(area_recorded.read_text(encoding="utf-8"))
    assert area.name.isdigit() and area.parent == _managed_parent(temproot), f"no pid-named area: {area}"
    serial_lines = serial_second.read_text(encoding="utf-8").splitlines()
    assert len(serial_lines) == 2 and serial_lines[0] != serial_lines[1], serial_lines
    worker_lines = worker_recorded.read_text(encoding="utf-8").splitlines()
    assert worker_lines, "the xdist worker never ran its test"
    area_resolved = str(area.resolve())
    for recorded in [*serial_lines, *worker_lines]:
        assert Path(recorded).resolve().is_relative_to(area_resolved), (
            f"a pytest temporary path escaped the run area: {recorded}"
        )
        assert "pytest-of-" in recorded, recorded
    for recorded in worker_lines:
        assert "popen-gw" in recorded, f"the xdist worker did not report its own directory: {recorded}"
    assert not any(_managed_parent(temproot).iterdir()), "the run left its area behind"


def test_verify_runner_cleans_normal_exit(tmp_path: Path) -> None:
    """Criteria 3 and 6: green and red runs remove their area before returning the verdict, and a
    successful run removes it even when retention was requested."""
    for label, ending, keep, expected in (
        ("green", "true", {}, 0),
        ("red", "exit 1", {}, 1),
        ("green-keep", "true", {"HARNESS_VERIFY_KEEP_TMP": "1"}, 0),
    ):
        base = tmp_path / label
        temproot = base / "temproot"
        area_recorded = base / "area.txt"
        tree = _runner_tree(base / "tree", f'printf %s "$PYTEST_DEBUG_TEMPROOT" > "{area_recorded}"; {ending}')
        _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
        done = _tmp_run(tree, temproot, tmp_path, extra_env=keep)
        assert done.returncode == expected, f"{label}: exit {done.returncode}\n{done.stdout}\n{done.stderr}"
        if expected == 1:
            assert "VERIFY RED" in done.stdout, done.stdout
        area = Path(area_recorded.read_text(encoding="utf-8"))
        assert area.parent == _managed_parent(temproot), label
        assert not any(_managed_parent(temproot).iterdir()), f"{label}: the run left its area behind"


@pytest.mark.parametrize(("name", "number"), [("SIGINT", 2), ("SIGTERM", 15), ("SIGHUP", 1), ("SIGQUIT", 3)])
def test_verify_runner_cleans_on_interrupt(tmp_path: Path, name: str, number: int) -> None:
    """Criterion 4: a handled signal still removes the unretained area before the runner exits,
    with the supervisor's 128-plus-signal status — and the run does not continue afterwards."""
    base = tmp_path / "interrupt"
    temproot = base / "temproot"
    started = base / "first-gate-ran"
    second_started = base / "second-gate-started"
    second_done = base / "second-gate-ran"
    third_never = base / "third-gate-ran"
    tree = _runner_tree_files(base / "tree")
    _write_gate_file(
        tree,
        [
            _report_gate(base, "first", "verify", "block", command=f"touch {started}"),
            _report_gate(
                base,
                "second",
                "verify",
                "block",
                command=f"touch {second_started}; sleep 1; touch {second_done}",
            ),
            _report_gate(base, "third", "verify", "block", command=f"touch {third_never}"),
        ],
    )
    _interpreter_wrapper(tree / ".venv" / "bin" / "python3", "venv", base / "log")
    with _held_holder(base / "state", pid=os.getpid()):
        runner = _start_runner(tree, _marker_env(tree, temproot, tmp_path))
        try:
            _await_marker(started)
            parent = _managed_parent(temproot)
            live = list(parent.iterdir())
            assert len(live) == 1 and live[0].name.isdigit(), (
                f"the run allocated no pid area: {sorted(entry.name for entry in live)}"
            )
            # Signal only once the second gate is inside its sleep, so the arrival is
            # deterministic — during a gate, never in the gap between gates. The
            # wrapper forwards it to the scheduler, which kills the live gate group
            # (bead coding-harness-bxxt.6) before the trap removes the area.
            _await_marker(second_started)
            runner.send_signal(number)
            assert runner.wait(timeout=30) == 128 + number, f"{name}: exit {runner.returncode}"
        finally:
            if runner.poll() is None:
                runner.kill()
                runner.wait(timeout=10)
        assert not second_done.exists(), f"{name}: the interrupted gate group was not killed"
        assert not third_never.exists(), f"{name}: the run continued after a handled signal"
        assert not any(parent.iterdir()), f"{name}: the interrupted run left its area behind"


def test_verify_runner_retains_only_on_explicit_request(tmp_path: Path) -> None:
    """Criterion 5: exactly HARNESS_VERIFY_KEEP_TMP=1 keeps a failed or interrupted run's area,
    reports its absolute path, and no later start sweeps that evidence; another value removes."""
    base = tmp_path / "retain"
    temproot = base / "temproot"
    parent = _managed_parent(temproot)
    kept_tree, _ = _tmp_runner_tree(base / "kept", 'touch "$PYTEST_DEBUG_TEMPROOT/payload"; exit 1')
    done = _tmp_run(kept_tree, temproot, tmp_path, extra_env={"HARNESS_VERIFY_KEEP_TMP": "1"})
    assert done.returncode == 1, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    kept = list(parent.iterdir())
    assert len(kept) == 1, f"the requested evidence did not survive: {kept}"
    kept_area = kept[0]
    assert not kept_area.name.isdigit(), "a kept area must not carry a name a sweep would take"
    assert (kept_area / "payload").exists(), "the kept area lost its payload"
    assert str(kept_area.resolve()) in done.stderr, "the runner did not report the kept area's absolute path"

    # The next start under the same parent must leave the requested evidence alone.
    later_tree, _ = _tmp_runner_tree(base / "later", "true")
    done = _tmp_run(later_tree, temproot, tmp_path)
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert kept_area.is_dir() and (kept_area / "payload").exists(), "a later run swept the requested evidence"
    assert [entry.name for entry in parent.iterdir()] == [kept_area.name], "the later run left its own area behind"

    # Any value other than exactly 1 removes normally.
    other_tree, _ = _tmp_runner_tree(base / "other", 'touch "$PYTEST_DEBUG_TEMPROOT/payload"; exit 1')
    done = _tmp_run(other_tree, temproot, tmp_path, extra_env={"HARNESS_VERIFY_KEEP_TMP": "yes"})
    assert done.returncode == 1, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert [entry.name for entry in parent.iterdir()] == [kept_area.name], "a value other than 1 retained an area"

    # An interrupted run keeps its area on request too — the signal path, not the exit path.
    signal_started = base / "signal-started"
    signal_second = base / "signal-second-started"
    signal_tree = _runner_tree_files(base / "signal" / "tree")
    _write_gate_file(
        signal_tree,
        [
            _report_gate(base, "first", "verify", "block", command=f"touch {signal_started}"),
            _report_gate(base, "second", "verify", "block", command=f"touch {signal_second}; sleep 1; true"),
        ],
    )
    _interpreter_wrapper(signal_tree / ".venv" / "bin" / "python3", "venv", base / "log-signal")
    with _held_holder(base / "signal" / "state", pid=os.getpid()):
        runner = _start_runner(
            signal_tree,
            _marker_env(signal_tree, temproot, tmp_path, {"HARNESS_VERIFY_KEEP_TMP": "1"}),
        )
        try:
            _await_marker(signal_started)
            _await_marker(signal_second)
            runner.send_signal(15)
            assert runner.wait(timeout=30) == 143, f"exit {runner.returncode}"
        finally:
            if runner.poll() is None:
                runner.kill()
                runner.wait(timeout=10)
    remaining = list(parent.iterdir())
    assert len(remaining) == 2 and all(not entry.name.isdigit() for entry in remaining), remaining
    assert kept_area.name in {entry.name for entry in remaining}, "the earlier kept evidence disappeared"


def test_verify_runner_reclaims_dead_pid_areas(tmp_path: Path) -> None:
    """Criterion 7: a later start removes unretained areas whose process is gone — including one
    left by a hard-killed and reaped runner — and never touches a live process's area."""
    base = tmp_path / "reclaim"
    temproot = base / "temproot"
    parent = _managed_parent(temproot)
    parent.mkdir(parents=True)
    live_area = parent / str(os.getpid())
    live_area.mkdir()
    (live_area / "payload").write_text("a live sibling stays", encoding="utf-8")
    # Invalid numeric-looking names must refuse with a path and reason, never a traceback.
    validation_tree, _ = _tmp_runner_tree(base / "validation", "true")
    for name in ("²", "99999999999", "0"):
        invalid = parent / name
        invalid.mkdir()
        done = _tmp_run(validation_tree, temproot, tmp_path)
        assert done.returncode == 2, f"{name}: {done.stdout}\n{done.stderr}"
        assert str(invalid) in done.stderr and "pid" in done.stderr.lower(), done.stderr
        assert "Traceback" not in done.stderr, done.stderr
        invalid.rmdir()
    killed_started = base / "killed-started"
    killed_tree, _ = _tmp_runner_tree(base / "killed", f"touch {killed_started}; sleep 30")
    with _held_holder(killed_tree.parent / "state", pid=os.getpid()):
        runner = _start_runner(killed_tree, _marker_env(killed_tree, temproot, tmp_path))
        try:
            _await_marker(killed_started)
            os.killpg(runner.pid, 9)
            runner.wait(timeout=10)
        finally:
            if runner.poll() is None:
                runner.kill()
                runner.wait(timeout=10)
    assert runner.returncode == -9, "the hard kill did not reach the runner"
    dead = [entry for entry in parent.iterdir() if entry.name != str(os.getpid())]
    assert len(dead) == 1 and dead[0].name.isdigit(), f"the killed runner left no reclaimable area: {dead}"
    sweeper_tree, _ = _tmp_runner_tree(base / "sweeper", "true")
    dead_area = dead[0]
    # With inherited admission the Popen pid is the allocating shell's pid.
    # Retry an actual collision rather than predicting that a pid stays dead.
    with _held_holder(sweeper_tree.parent / "state", pid=os.getpid()):
        for _ in range(10):
            sweeper = subprocess.Popen(
                ["bash", str(sweeper_tree / "scripts" / "verify_all.sh")],
                cwd=sweeper_tree,
                env=_marker_env(sweeper_tree, temproot, tmp_path),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            try:
                stdout, stderr = sweeper.communicate(timeout=20)
            finally:
                if sweeper.poll() is None:
                    sweeper.kill()
                    sweeper.communicate(timeout=10)
            if str(sweeper.pid) != dead_area.name:
                assert sweeper.returncode == 0, f"exit {sweeper.returncode}\n{stdout}\n{stderr}"
                break
        else:
            pytest.fail("the sweeper repeatedly reused the dead runner's pid")
    assert not dead_area.exists(), "the next start did not reclaim the hard-killed runner's area"
    assert (live_area / "payload").read_text(encoding="utf-8") == "a live sibling stays", (
        "a live pid's area was touched"
    )
    assert [entry.name for entry in parent.iterdir()] == [str(os.getpid())], "the sweeping run left its own area behind"


def test_verify_runner_preserves_unrelated_paths(tmp_path: Path) -> None:
    """Criterion 8: while managing run areas, verification changes no unrelated path — the
    caller's own temporary root, non-managed entries, a live sibling — and refuses, before any
    gate and without touching anything, when a symlink substitutes a run area."""
    base = tmp_path / "unrelated"
    temproot = base / "temproot"
    parent = _managed_parent(temproot)
    parent.mkdir(parents=True)
    sentinel = temproot / "caller-sentinel"
    sentinel.write_text("the caller's own file", encoding="utf-8")
    historical = parent / "pytest-of-historical"
    historical.mkdir()
    (historical / "root").write_text("history", encoding="utf-8")
    kept = parent / "keep-4711"
    kept.mkdir()
    (kept / "evidence").write_text("requested evidence", encoding="utf-8")
    loose = parent / "notes.txt"
    loose.write_text("not an area", encoding="utf-8")
    live_area = parent / str(os.getpid())
    live_area.mkdir()
    (live_area / "payload").write_text("live sibling", encoding="utf-8")

    tree, _ = _tmp_runner_tree(base / "tree", "true")
    caller_parent = base / "caller-parent"
    caller_parent.mkdir()
    unrelated_numeric = caller_parent / str(_reaped_pid())
    unrelated_numeric.mkdir()
    done = _tmp_run(tree, temproot, tmp_path, extra_env={"HARNESS_VERIFY_TMP_PARENT": str(caller_parent)})
    assert unrelated_numeric.is_dir(), "a caller-named parent was swept"
    assert done.returncode == 2 and str(caller_parent) in done.stderr, done.stderr
    assert "managed parent" in done.stderr, done.stderr

    done = _tmp_run(tree, temproot, tmp_path)
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert parent.stat().st_mode & 0o777 == 0o700, "the existing managed parent must be private"
    assert sentinel.read_text(encoding="utf-8") == "the caller's own file", "the caller's root was changed"
    assert (historical / "root").read_text(encoding="utf-8") == "history", "a non-managed entry was changed"
    assert (kept / "evidence").read_text(encoding="utf-8") == "requested evidence", "a kept entry was changed"
    assert loose.read_text(encoding="utf-8") == "not an area", "an unrelated file was changed"
    assert (live_area / "payload").read_text(encoding="utf-8") == "live sibling", "a live sibling was changed"
    assert {entry.name for entry in parent.iterdir()} == {
        "pytest-of-historical",
        "keep-4711",
        "notes.txt",
        str(os.getpid()),
    }, "the sweep removed something it must skip"

    # A symlink named like an area is refused before any gate, target untouched.
    victim = temproot / "victim"
    victim.mkdir()
    (victim / "payload").write_text("do not delete", encoding="utf-8")
    substituted = parent / str(_reaped_pid())
    substituted.symlink_to(victim)
    refusing_tree, _ = _tmp_runner_tree(base / "refusing", f"touch {base / 'gate-ran'}")
    done = _tmp_run(refusing_tree, temproot, tmp_path)
    assert done.returncode == 2, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert not (base / "gate-ran").exists(), "gates started although an area entry was unsafe"
    assert str(substituted) in done.stderr and "symlink" in done.stderr, done.stderr
    assert (victim / "payload").exists(), "the sweep followed the substituted symlink"
    assert substituted.is_symlink(), "the sweep removed the substituted entry itself"


def test_verify_runner_makes_existing_parent_private(tmp_path: Path) -> None:
    """An existing 0755 managed parent must become private before gates run."""
    tree, temproot = _tmp_runner_tree(tmp_path / "privacy", "true")
    parent = _managed_parent(temproot)
    parent.mkdir(parents=True, mode=0o755)
    parent.chmod(0o755)
    done = _tmp_run(tree, temproot, tmp_path)
    assert done.returncode == 0, f"{done.stdout}\n{done.stderr}"
    assert parent.stat().st_mode & 0o777 == 0o700, "the managed parent remains accessible to other users"


def test_verify_runner_reports_temp_storage_failures(tmp_path: Path) -> None:
    """Criterion 9: an allocation or sweep failure reports the path and the reason and returns
    unsuccessful before any gate, and a failed end-of-run cleanup never reads as green."""
    if os.geteuid() == 0:
        pytest.skip("the failure injections of this change need an unprivileged user")
    base = tmp_path / "storage"

    # (A) Parent allocation fails beneath an unwritable directory, before any gate starts.
    readonly_base = base / "readonly-base"
    readonly_base.mkdir(parents=True)
    readonly_base.chmod(0o555)
    readonly_parent = _managed_parent(readonly_base)
    allocation_gate_ran = base / "allocation-gate-ran"
    tree_a, _ = _tmp_runner_tree(base / "allocation", f"touch {allocation_gate_ran}")
    done = _tmp_run(
        tree_a,
        base / "unused-temproot",
        tmp_path,
        extra_env={"HARNESS_VERIFY_TMP_PARENT": str(readonly_parent)},
    )
    readonly_base.chmod(0o755)
    assert done.returncode == 2, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert not allocation_gate_ran.exists(), "gates started after a failed allocation"
    assert str(readonly_parent) in done.stderr and "Permission denied" in done.stderr, done.stderr

    # (B) Sweep failure: a dead sibling that cannot be removed stops the run before any gate.
    temproot_b = base / "sweep-temproot"
    parent_b = _managed_parent(temproot_b)
    parent_b.mkdir(parents=True)
    stuck = parent_b / str(_reaped_pid())
    stuck.mkdir()
    (stuck / "locked").mkdir()
    (stuck / "locked" / "payload").write_text("undeletable", encoding="utf-8")
    (stuck / "locked").chmod(0o000)
    sweep_gate_ran = base / "sweep-gate-ran"
    tree_b, _ = _tmp_runner_tree(base / "sweep", f"touch {sweep_gate_ran}")
    done = _tmp_run(tree_b, temproot_b, tmp_path)
    assert stuck.is_dir() and (stuck / "locked").is_dir(), (
        f"the start-up sweep removed the unreadable dead area instead of refusing it — exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    )
    (stuck / "locked").chmod(0o755)
    assert done.returncode == 2, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert not sweep_gate_ran.exists(), "gates started although the sweep could not reclaim a dead area"
    assert str(stuck) in done.stderr, done.stderr

    # (C) A green run whose area cannot be removed reports the failure and returns 2, not green.
    temproot_c = base / "cleanup-temproot"
    lock_the_area = (
        'mkdir "$PYTEST_DEBUG_TEMPROOT/locked"; '
        'touch "$PYTEST_DEBUG_TEMPROOT/locked/payload"; '
        'chmod 000 "$PYTEST_DEBUG_TEMPROOT/locked"'
    )
    tree_c, _ = _tmp_runner_tree(base / "cleanup", f"{lock_the_area}; true")
    done = _tmp_run(tree_c, temproot_c, tmp_path)
    assert done.returncode == 2, f"a failed cleanup came out {done.returncode}: {done.stdout}\n{done.stderr}"
    assert "could not remove the run area" in done.stderr and "Permission denied" in done.stderr, done.stderr
    leftovers = list(_managed_parent(temproot_c).iterdir())
    assert len(leftovers) == 1, (
        f"expected exactly the unremovable run area, found {leftovers}: {done.stdout}\n{done.stderr}"
    )
    assert (leftovers[0] / "locked").is_dir(), (
        f"the leftover run area lost its locked subtree: {sorted(entry.name for entry in leftovers[0].iterdir())}"
    )
    leftovers[0].joinpath("locked").chmod(0o755)

    # (D) A red run keeps its red verdict when the cleanup also fails.
    temproot_d = base / "cleanup-red-temproot"
    tree_d, _ = _tmp_runner_tree(base / "cleanup-red", f"{lock_the_area}; exit 1")
    done = _tmp_run(tree_d, temproot_d, tmp_path)
    assert done.returncode == 1, f"a red run's verdict changed to {done.returncode}: {done.stdout}\n{done.stderr}"
    assert "VERIFY RED" in done.stdout and "could not remove the run area" in done.stderr, done.stderr
    leftovers = list(_managed_parent(temproot_d).iterdir())
    assert len(leftovers) == 1, (
        f"expected exactly the unremovable run area, found {leftovers}: {done.stdout}\n{done.stderr}"
    )
    assert (leftovers[0] / "locked").is_dir(), (
        f"the leftover run area lost its locked subtree: {sorted(entry.name for entry in leftovers[0].iterdir())}"
    )
    leftovers[0].joinpath("locked").chmod(0o755)


def test_verify_runner_preserves_entry_contracts(tmp_path: Path) -> None:
    """Criterion 10: with run-area management active, `--list` allocates nothing and enters no
    admission, job and CI selection stay exact, a nested run reuses its ancestor's admission
    instead of queueing behind it, and worker forwarding and duration ownership keep their
    contracts."""
    base = tmp_path / "contracts"
    temproot = base / "temproot"
    bash = shutil.which("bash") or "/bin/bash"

    # --list: no managed parent, no area.
    list_tree, _ = _tmp_runner_tree(base / "list", "true")
    done = _tmp_run(list_tree, temproot, tmp_path, "--list")
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert "probe" in done.stdout, done.stdout
    assert not temproot.exists(), "--list created the temporary infrastructure"

    # Job selection still decides what runs.
    selection_base = base / "selection"
    selection_tree = _runner_tree_files(selection_base / "tree")
    _write_gate_file(
        selection_tree,
        [
            _report_gate(selection_base, "docs-only", "verify", "block", subsets=["docs"]),
            _report_gate(selection_base, "verify-only", "verify", "block"),
        ],
    )
    _interpreter_wrapper(selection_tree / ".venv" / "bin" / "python3", "venv", selection_base / "log")
    done = _tmp_run(selection_tree, temproot, tmp_path, "--job", "docs")
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert (selection_base / "docs-only.ran").exists(), "the docs selection did not run its own gate"
    assert not (selection_base / "verify-only.ran").exists(), "an unselected gate executed"

    # `--ci` stays exhaustive: a blocking failure reports but stops nothing.
    ci_base = base / "ci"
    ci_tree = _runner_tree_files(ci_base / "tree")
    _write_gate_file(
        ci_tree,
        [
            _report_gate(ci_base, "alpha", "verify", "block"),
            _report_gate(ci_base, "beta", "verify", "block", command=f"touch {ci_base / 'beta.ran'}; exit 1"),
            _report_gate(ci_base, "gamma", "verify", "block"),
        ],
    )
    _interpreter_wrapper(ci_tree / ".venv" / "bin" / "python3", "venv", ci_base / "log")
    done = _tmp_run(ci_tree, temproot, tmp_path, "--ci")
    assert done.returncode == 1, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert all((ci_base / f"{gid}.ran").exists() for gid in ("alpha", "beta", "gamma")), "--ci stopped early"

    # A nested run reuses its ancestor's admission instead of queueing behind it.
    nested_base = base / "nested"
    nested_tree, _ = _tmp_runner_tree(nested_base, "true")
    with _held_holder(nested_tree.parent / "state", pid=os.getpid()):
        done = subprocess.run(
            [bash, str(nested_tree / "scripts" / "verify_all.sh")],
            cwd=nested_tree,
            env=_marker_env(nested_tree, temproot, tmp_path),
            capture_output=True,
            text=True,
            timeout=30,
        )
    assert done.returncode == 0, f"a nested run queued behind its own ancestor: {done.stdout}\n{done.stderr}"

    # The forwarded worker override reaches the gate verbatim, and the run keeps its duration history.
    worker_base = base / "worker"
    worker_seen = worker_base / "workers.txt"
    worker_tree, _ = _tmp_runner_tree(worker_base, f'printf %s "$PYTEST_XDIST_AUTO_NUM_WORKERS" > "{worker_seen}"')
    done = _tmp_run(worker_tree, temproot, tmp_path, extra_env={"PYTEST_XDIST_AUTO_NUM_WORKERS": "3"})
    assert done.returncode == 0, f"exit {done.returncode}\n{done.stdout}\n{done.stderr}"
    assert worker_seen.read_text(encoding="utf-8") == "3", "the worker override was rewritten"
    events = _tree_history(worker_tree)
    assert len([e for e in events if e["event"] == "run_start"]) == 1, events
    assert len([e for e in events if e["event"] == "gate"]) == 1, events
    assert len([e for e in events if e["event"] == "run_end"]) == 1, events


@pytest.mark.parametrize(
    ("addopts", "reason"),
    [
        ("--basetemp={outside}", "value form"),
        ("--basetemp {outside}", "separate value"),
        ("--basetem {outside}", "abbreviated option"),
        ("--base={outside}", "short prefix"),
        ("-o addopts=--basetemp={outside}", "ini override"),
        ("-oaddopts=--basetemp={outside}", "attached ini override"),
        ("-o=addopts=--basetemp={outside}", "equals ini override"),
        ("--override-ini='addopts=--basetemp {outside}'", "long ini override"),
        ("@{args_file}", "argument file"),
        ("'unbalanced", "malformed quoting"),
        ("-q -x", "ordinary run"),
    ],
)
def test_verify_runner_refuses_conflicting_pytest_options(tmp_path: Path, addopts: str, reason: str) -> None:
    """Ask real pytest to resolve all option sources, refusing an escape before tests run."""
    base = tmp_path / "addopts"
    temproot = base / "temproot"
    test_ran = base / "test-ran"
    outside = base / "outside"
    outside.mkdir(parents=True)
    sentinel = outside / "sentinel"
    sentinel.write_text("untouched", encoding="utf-8")
    args_file = base / "args.txt"
    args_file.write_text(f"--basetemp={outside}\n", encoding="utf-8")
    tree, _ = _tmp_runner_tree(base / "tree", "python3 -m pytest -q test_probe.py")
    (tree / "test_probe.py").write_text(
        f"from pathlib import Path\ndef test_probe(tmp_path):\n    Path({str(test_ran)!r}).touch()\n",
        encoding="utf-8",
    )
    # A test-free gate before the pytest gate measures the moment of refusal (decision Q-7):
    # the guard lives in pytest's own configuration, so a gate that starts no pytest runs,
    # and pytest is refused before any test runs or any temporary test folder is created.
    test_free_ran = base / "test-free.ran"
    _write_gate_file(
        tree,
        [
            _report_gate(base, "test-free", "verify", "block", subsets=["docs"]),
            _report_gate(base, "pytest", "verify", "block", command="python3 -m pytest -q test_probe.py"),
        ],
    )
    options = addopts.format(outside=outside, args_file=args_file)
    docs = _tmp_run(tree, temproot, tmp_path, "--job", "docs", extra_env={"PYTEST_ADDOPTS": options})
    assert docs.returncode == 0, f"a run that starts no pytest was refused: {docs.stdout}\n{docs.stderr}"
    assert test_free_ran.exists(), "the test-free gate did not run"
    assert not test_ran.exists(), "the docs selection started pytest"
    test_free_ran.unlink()
    done = _tmp_run(tree, temproot, tmp_path, extra_env={"PYTEST_ADDOPTS": options})
    assert test_free_ran.exists(), "the options were refused before the test-free gate ran"
    if reason == "ordinary run":
        assert done.returncode == 0, f"{done.stdout}\n{done.stderr}"
        assert test_ran.exists(), "an ordinary pytest run was blocked"
    else:
        assert done.returncode != 0, f"{reason}: exit {done.returncode}\n{done.stdout}\n{done.stderr}"
        assert not test_ran.exists(), f"{reason}: tests ran despite the conflicting option"
        assert any(text in done.stderr for text in ("basetemp", "quotation", "unrecognized arguments")), done.stderr
        assert sentinel.read_text(encoding="utf-8") == "untouched", "pytest touched the escaped root"
        assert list(outside.iterdir()) == [sentinel], f"{reason}: pytest created a temporary test folder"
    parent = _managed_parent(temproot)
    assert not parent.exists() or not list(parent.iterdir()), "the run left its area behind"


@pytest.mark.parametrize("ending", ["true", "kill -TERM $$"])
@pytest.mark.parametrize("replacement", ["symlink", "directory"])
def test_verify_runner_refuses_substituted_cleanup_parent(tmp_path: Path, ending: str, replacement: str) -> None:
    """Both cleanup handlers must leave a substituted parent's unrelated child intact."""
    base = tmp_path / "substitution"
    temproot = base / "temproot"
    parent = _managed_parent(temproot)
    moved = base / "original-parent"
    victim = base / "victim"
    victim.mkdir(parents=True)
    record = base / "area-name"
    gate = (
        f'area_name=$(basename "$PYTEST_DEBUG_TEMPROOT"); printf %s "$area_name" > "{record}"; '
        f'mv "{parent}" "{moved}"; '
        + (f'ln -s "{victim}" "{parent}"; ' if replacement == "symlink" else f'mkdir "{parent}"; ')
        + f'mkdir "{parent}/$area_name"; echo untouched > "{parent}/$area_name/sentinel"; '
        + ending
    )
    tree, _ = _tmp_runner_tree(base / "tree", gate)
    # $$ in a gate names the gate shell: signal the runner itself via the PID area name.
    if ending != "true":
        gate = gate.replace("kill -TERM $$", 'kill -TERM "$area_name"')
        _write_gate_file(tree, [_report_gate(base, "swap", "verify", "block", command=gate)])
    done = _tmp_run(tree, temproot, tmp_path)
    assert done.returncode != 0, f"unsafe cleanup reported success: {done.stdout}\n{done.stderr}"
    name = record.read_text(encoding="utf-8")
    assert (parent / name / "sentinel").is_file(), "cleanup followed the substituted parent"
    assert (moved / name).is_dir(), "cleanup changed the original area after substitution"
    assert str(parent) in done.stderr and "parent" in done.stderr, done.stderr
    assert "changed" in done.stderr or "symlink" in done.stderr, done.stderr


def test_no_second_verification_workflow() -> None:
    """There is exactly one verification list.

    A second workflow with check steps would be a competing list. A pure deploy
    path is not one — it checks nothing.
    """
    workflows = sorted((REPO_ROOT / ".github" / "workflows").glob("*.yml"))
    mit_pruefschritten = []
    for wf in workflows:
        if wf.name == "ci.yml":
            continue
        doc = yaml.safe_load(wf.read_text(encoding="utf-8")) or {}
        for job in (doc.get("jobs") or {}).values():
            for step in job.get("steps", []):
                cmd = step.get("run", "")
                if "scripts/" in cmd or "pytest" in cmd:
                    mit_pruefschritten.append(f"{wf.name}: {cmd.strip()[:60]}")
    assert not mit_pruefschritten, "Check steps found outside ci.yml — a second list:\n  " + "\n  ".join(
        mit_pruefschritten
    )


# --------------------------------------------------------------------------
# 3 · The exclusion of the vendoring surface also holds on a direct call
# --------------------------------------------------------------------------


@pytest.mark.skip(
    reason="2ee-triage 2026-09-19: instance test — it requires "
    "docs/patterns/contract_models.py (vendored file of the migration "
    "mechanism), which this checkout does not carry. Valve: decision in "
    "coding-harness-2ee, at the latest before M1."
)
def test_formatter_exclusion_survives_an_explicit_path() -> None:
    """`exclude` alone filters only the file search, not the argument.

    Whoever types `ruff format docs/patterns/contract_models.py` formats the
    vendored file despite the exclusion — that is how it was reformatted here
    once already. The exclusion was there, it just did not apply on the path a
    human takes.

    So what is checked is behaviour, not the configuration string: the
    formatter is given the excluded file explicitly and must still not touch it.
    """
    ziel = REPO_ROOT / "docs" / "patterns" / "contract_models.py"
    assert ziel.is_file(), "Precondition: the vendored file exists."

    ergebnis = subprocess.run(
        ["ruff", "format", "--check", str(ziel)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert ergebnis.returncode == 0 and "Would reformat" not in ergebnis.stdout, (
        "The formatter sees the excluded file because it was named explicitly. "
        "`force-exclude = true` is missing in ruff.toml."
    )


def test_a_local_equivalent_derives_its_arguments_from_the_action() -> None:
    """The substitute command must not repeat the action's arguments.

    Otherwise there would be two lists of globs — the same drift this whole
    module is built against, only one level deeper. So what is checked is that
    every glob from the action configuration is also in the derived command: if
    someone changes the globs in `ci.yml`, the local run moves with them.
    """
    doc = yaml.safe_load(CI_FILE.read_text(encoding="utf-8"))
    schritte = {s.get("id"): s for s in doc["jobs"][ci_gates.MATRIX_JOB]["steps"] if s.get("id")}
    ersatz = [g for g in gates() if g.get("via_local_equivalent")]
    assert ersatz, "No gate with a local equivalent — then this test checks nothing."

    for g in ersatz:
        konfig = schritte[g["id"]].get("with") or {}
        globs = [x.strip() for x in str(konfig.get("globs", "")).split("\n") if x.strip()]
        assert globs, f"Gate '{g['id']}' has no 'globs' in the action — the derivation would run into nothing."
        for glob in globs:
            assert glob in g["command"], (
                f"Glob '{glob}' is in the action, but not in the local command of '{g['id']}'. "
                "The substitute command must be derived from the action, not maintained beside it."
            )


def test_the_runner_still_admits_what_it_cannot_do_at_all() -> None:
    """A substitute tool is not the same as the real step.

    And a step that queries foreign servers has no local equivalent at all: a
    run here says something about the network connection, not about the pull
    request. The runner must keep declaring that — a list that conceals what it
    does not cover reads like completeness.
    """
    gar_nicht = [g for g in gates() if not g["local_runnable"]]
    assert gar_nicht, "Expected: at least one step without a local equivalent."
    ergebnis = subprocess.run(["bash", str(RUNNER), "--list"], cwd=REPO_ROOT, capture_output=True, text=True)
    assert ergebnis.returncode == 0, ergebnis.stderr
    for g in gar_nicht:
        assert g["id"] in ergebnis.stdout, f"The runner conceals '{g['id']}'."


def _list_entries(capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch) -> dict[str, str]:
    """`ci_gates.py --list`, in process: the line that follows each gate's `[id]` line."""
    import ci_gates

    monkeypatch.setattr(sys, "argv", ["ci_gates.py", "--list"])
    assert ci_gates.main() == 0
    zeilen = capsys.readouterr().out.splitlines()
    return {
        zeile.split("[", 1)[1].split("]", 1)[0]: zeilen[i + 1]
        for i, zeile in enumerate(zeilen)
        if "[" in zeile and "]" in zeile and not zeile.startswith("      ")
    }


def test_the_list_marks_a_writer_gate_as_local_only(
    capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """The list says where a gate does not run — as it does for a hosted-only one (RB-M6, F-1).

    `make verify` is annotated "the CI runs the same"; a `placement: writer` gate
    runs there only, and a list that shows it like any other gate reads like
    the CI running it too. Gates that run in both places carry no such mark.
    """
    import ci_gates

    alle = gates()
    writer = [g for g in alle if g["placement"] == "writer"]
    assert writer, "Precondition: the gate list has a writer gate (`ruleset`)."
    eintraege = _list_entries(capsys, monkeypatch)
    for g in alle:
        marked = "nicht in der CI" in eintraege[g["id"]]
        assert marked == (g["placement"] == "writer"), (
            f"`ci_gates.py --list` and the placement of '{g['id']}' ({g['placement']}) disagree about local-only."
        )

    # Not a one-gate accident: a gate that moves to `writer` gets the mark, one that leaves loses it.
    tauschen = {g["id"]: ("both" if g["placement"] == "writer" else g["placement"]) for g in alle}
    erstes_both = next(g["id"] for g in alle if g["placement"] == "both" and g["local_runnable"])
    tauschen[erstes_both] = "writer"
    monkeypatch.setattr(ci_gates, "gates", lambda: [{**g, "placement": tauschen[g["id"]]} for g in alle])
    danach = _list_entries(capsys, monkeypatch)
    assert "nicht in der CI" in danach[erstes_both]
    assert all("nicht in der CI" not in danach[g["id"]] for g in writer)


# A `placement: writer` gate runs in `make verify` on the maintainer's machine and
# nowhere else; hosted CI never sees it. So moving a gate there is a decision of
# its own, and each one is named with its reason. `test_every_gate_step_runs_even_
# after_a_failing_gate` counts only the hosted gates and cannot notice a gate that
# left: with the floor gate `pytest` moved to `writer`, every other test here stays
# green and the pull request is no longer measured by the suite (rb-m6-one-account,
# F-6). Like OHNE_MUTATIONSTEST, the list must shrink with the gates it names.
# The tests below are not named `*_goes_red_*` on purpose: this file mentions every
# script, and a mutation-test name here would count as evidence for each of them
# (`test_the_mutation_ratchet_only_turns_one_way`).
MAY_BE_WRITER_ONLY: dict[str, str] = {
    "ruleset": "reads the branch ruleset at GitHub; the bypass list is shown only to whoever may edit it (RB-M6)",
}


def _writer_findings(alle: list[dict]) -> list[str]:
    """Which gates are writer-only without being named, are floor gates, or are named without being writer-only."""
    findings: list[str] = []
    bekannt = {g["id"]: g for g in alle}
    for g in alle:
        if g.get("placement") != "writer":
            continue
        if g.get("floor"):
            findings.append(f"'{g['id']}' is a floor gate and may never be writer-only: the hosted run would drop it")
        elif g["id"] not in MAY_BE_WRITER_ONLY:
            findings.append(f"'{g['id']}' is writer-only and not in MAY_BE_WRITER_ONLY — name it there with its reason")
    for gid in MAY_BE_WRITER_ONLY:
        g = bekannt.get(gid)
        if g is None:
            findings.append(f"'{gid}' is named in MAY_BE_WRITER_ONLY but is no gate any more — delete the entry")
        elif g.get("placement") != "writer":
            findings.append(f"'{gid}' is named in MAY_BE_WRITER_ONLY but is not writer-only — delete the entry")
        elif g.get("floor"):
            findings.append(f"'{gid}' is named in MAY_BE_WRITER_ONLY but is a floor gate — it may never be")
    return findings


def test_only_the_named_gates_are_writer_only() -> None:
    """No floor gate and no unnamed gate leaves the hosted run (F-6)."""
    assert MAY_BE_WRITER_ONLY, "Precondition: the list names at least the gate `ruleset`."
    assert _writer_findings(gates()) == []


@pytest.mark.parametrize(
    ("gate", "change", "floor_before", "says"),
    [
        pytest.param("pytest", {"placement": "writer"}, True, "is a floor gate", id="floor-gate-moves-to-writer"),
        pytest.param(
            "ruff-format", {"placement": "writer"}, False, "not in MAY_BE_WRITER_ONLY", id="unnamed-gate-moves"
        ),
        pytest.param("ruleset", {"floor": True}, False, "is a floor gate", id="named-gate-becomes-a-floor-gate"),
        pytest.param("ruleset", {"placement": "both"}, False, "is not writer-only", id="named-gate-comes-back"),
    ],
)
def test_the_writer_only_list_flags_a_gate_that_moves(gate: str, change: dict, floor_before: bool, says: str) -> None:
    alle = gates()
    before = next((g for g in alle if g["id"] == gate), None)
    assert before is not None, f"Precondition: there is a gate '{gate}'."
    assert before["floor"] == floor_before, f"Precondition: '{gate}' is{'' if floor_before else ' not'} a floor gate."
    moved = [{**g, **change} if g["id"] == gate else g for g in alle]
    assert any(says in f for f in _writer_findings(moved)), _writer_findings(moved)


def test_the_writer_only_list_flags_a_named_gate_that_is_gone() -> None:
    assert _writer_findings([g for g in gates() if g["id"] != "ruleset"])


def test_no_workflow_copies_a_whole_directory_into_a_publish_target() -> None:
    """A `cp -r` into a publish directory is a publication without selection.

    The deleted Pages workflow did exactly that: `cp -r docs/presentations` into
    the directory that GitHub Pages serves. Of the three decks there, two carried
    the customer's real name. The workflow was on `workflow_dispatch` — so not
    dead, but one click away.

    The test does not forbid publishing. It forbids the *copy without
    selection*: what goes out is named, not collected.
    """
    workflows = sorted((REPO_ROOT / ".github" / "workflows").glob("*.yml"))
    assert workflows, "Precondition: there are workflows at all."

    treffer: list[str] = []
    for wf in workflows:
        for nr, zeile in enumerate(wf.read_text(encoding="utf-8").splitlines(), 1):
            entkommentiert = zeile.split("#", 1)[0]
            if re.search(r"\bcp\s+-[a-zA-Z]*r", entkommentiert) and re.search(
                r"_site|public|gh-pages|dist", entkommentiert
            ):
                treffer.append(f"{wf.name}:{nr}  {zeile.strip()}")
    assert not treffer, (
        "Recursive copy into a publish target:\n  "
        + "\n  ".join(treffer)
        + "\n\nUse an allowlist of named files instead — and a gate that runs the "
        "denylist over the publish directory before anything goes up."
    )


@pytest.mark.skip(
    reason="2ee-triage 2026-09-19: instance test — landing-page artefacts "
    "(docs/archive/pages-landing/) live in the origin repo, not in this "
    "checkout. Valve: decision in coding-harness-2ee, at the latest before M1."
)
def test_the_archived_landing_page_is_not_wired_to_anything() -> None:
    """Archived means: no workflow, no active document points at it any more."""
    assert not (REPO_ROOT / ".github" / "workflows" / "publish-html.yml").exists()
    assert (REPO_ROOT / "docs" / "archive" / "pages-landing" / "index.html").is_file(), (
        "The landing page is gone instead of archived — then the evidence of how it looked is missing."
    )
    assert not (REPO_ROOT / "docs" / "index.html").exists()

    aktiv = [REPO_ROOT / "README.md", REPO_ROOT / "AGENTS.md"]
    for datei in aktiv:
        text = datei.read_text(encoding="utf-8")
        assert "publish-html" not in text, f"{datei.name} names the deleted workflow"
        assert "publiziert automatisch" not in text, f"{datei.name} still claims an automatic publication"


# --------------------------------------------------------------------------
# The drift job: the other side moves without a commit in this repo
# --------------------------------------------------------------------------


def _scripts(root: Path = REPO_ROOT) -> list[Path]:
    """The script inventory: top-level `*.py` and `*.sh` under `<root>/scripts/`, without `test_*`, not recursive.

    `root` exists for the orphan control test, which aims the real glob at a
    temporary tree; every real check uses the default, the checkout itself.
    """
    ordner = root / "scripts"
    kandidaten = list(ordner.glob("*.py")) + list(ordner.glob("*.sh"))
    return sorted(p for p in kandidaten if not p.name.startswith("test_"))


def _heimatlose_namen(namen: list[str], ci: str, runner: str, ohne_aufrufer: dict[str, str]) -> list[str]:
    """The pure decision, separated from the file search — so that a control test

    can push real names through, instead of searching for a string in the source
    text of this test file (finding 11, round 2: the glob did not see eight shell
    scripts, and a test that only reads the source text would not have shown that).
    """
    return [
        name
        for name in namen
        if f"scripts/{name}" not in ci and f"scripts/{name}" not in runner and name not in ohne_aufrufer
    ]


def _imported_by_a_script(root: Path = REPO_ROOT) -> set[str]:
    """The script file names another script imports: an import is a caller (spec runner-modules, criterion 14)."""
    found: set[str] = set()
    for path in _scripts(root):
        if path.suffix != ".py":
            continue
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                names = [node.module]
            else:
                continue
            found |= {f"{name.split('.')[0]}.py" for name in names if name.split(".")[0] != path.stem}
    return found


def test_an_import_by_another_script_counts_as_a_caller(tmp_path: Path) -> None:
    """Planted fault: an imported module still counts as orphaned, or a self-import or an orphan counts as called."""
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "caller.py").write_text("import library\nfrom helper import thing\n", encoding="utf-8")
    (scripts / "library.py").write_text("", encoding="utf-8")
    (scripts / "helper.py").write_text("", encoding="utf-8")
    (scripts / "orphan.py").write_text("import orphan\n", encoding="utf-8")
    called = _imported_by_a_script(tmp_path)
    assert {"library.py", "helper.py"} <= called
    assert not {"orphan.py", "caller.py"} & called


def test_every_script_has_a_caller_or_a_declared_reason() -> None:
    """A tool without a caller cannot be told apart from a forgotten one.

    On 2026-08-14, nine of twenty-one scripts had none — and nowhere did it say
    which of them were intentional. Since then the rule is: every script —
    `*.py` as well as `*.sh` — stands either in a `run:` step (`ci.yml`, both
    jobs) or in `ci_gates.OHNE_AUFRUFER` with a reason (RB-G3).

    `ci_gates.py` itself is the caller of the local runner; it counts as wired
    as soon as `verify_all.sh` starts it.
    """
    from ci_gates import OHNE_AUFRUFER

    ci = CI_FILE.read_text(encoding="utf-8")
    runner = RUNNER.read_text(encoding="utf-8")

    inventar = _scripts()
    assert inventar, "the script inventory is empty — this check ran over the empty set"
    imported = _imported_by_a_script()
    heimatlos = [
        name
        for name in _heimatlose_namen([p.name for p in inventar], ci, runner, OHNE_AUFRUFER)
        if name not in imported
    ]
    assert not heimatlos, (
        "Without a caller and without a reason:\n  "
        + "\n  ".join(heimatlos)
        + "\n\nEither a step in ci.yml or a line in ci_gates.OHNE_AUFRUFER."
    )


def test_an_orphan_shell_script_gets_flagged() -> None:
    """The control test to finding 11 (round 2).

    If this test fails, the ratchet does not catch a `.sh` script without a
    caller — exactly the gap that triggered the finding. The name is invented
    (as in `test_a_mere_mention_does_not_count_as_a_test` below): a real script
    name would stand verbatim in `ci.yml` or `verify_all.sh` and would turn the
    check into one that proves nothing.

    Deliberately no second check against the real `scripts/` inventory beside
    it: `_scripts()` depends on the set of scripts in this repo, which does not
    travel with the kit probe (*Leerprobe*, `scripts/kit/probe.py`;
    `manifest.yaml`: only the explicitly named scripts are `mechanismus`, the
    rest is `bestand`) — a reality check would have gone red there through no
    fault of its own.
    """
    heimatlos = _heimatlose_namen(
        ["verwaistes_werkzeug.sh"],
        ci="",
        runner="",
        ohne_aufrufer={},
    )
    assert heimatlos == ["verwaistes_werkzeug.sh"], (
        "A .sh script without a caller and without a reason must fall through the "
        "same check as a .py script — if it does not, the extension to "
        "*.sh is merely claimed, not effective."
    )


def test_the_glob_itself_finds_a_real_orphan_shell_script(tmp_path: Path) -> None:
    """The second half of the control test: not only the derivation, also the glob.

    The previous test sends an invented name directly through
    `_heimatlose_namen()` — that proves the decision does not distinguish
    extensions, but not that `_scripts()` SEES a `.sh` at all. Before finding 11
    (round 2), `_scripts()` globbed only `*.py`; a `.sh` would never have
    reached the candidate list, however the decision would have turned out.

    Hence a real `.sh` without a caller — under `scripts/` of a temporary tree
    outside the checkout (bead coding-harness-bxxt.12). Until 2026-11-25 it was
    created in the checkout's own `scripts/`, and parallel tests enumerating
    that directory, among them the kit probe, could see it in the window before
    it was deleted. The glob and the classification are the real ones; only the
    tree the glob is aimed at is temporary. The caller inputs stay the
    checkout's `ci.yml`, `verify_all.sh` and `OHNE_AUFRUFER`, read only.
    """
    assert not _inside(tmp_path, REPO_ROOT), f"the temporary tree {tmp_path} lies inside the checkout"
    ziel, heimatlos = _run_orphan_control(tmp_path)
    assert not _inside(ziel, REPO_ROOT), f"the orphan {ziel} was created inside the checkout"
    assert ziel.name in heimatlos, (
        f"{ziel.name} lies under scripts/, has no caller and no "
        "declared reason — yet the check does not report it. The "
        "glob in _scripts() sees no *.sh files."
    )


_ORPHAN_NAME = "verwaistes_werkzeug__test_ci_nie_committen.sh"
_THIS_MODULE = sys.modules[__name__]


def _run_orphan_control(tree: Path) -> tuple[Path, list[str]]:
    """Plant the orphan under `<tree>/scripts/`, glob that tree, classify against the checkout's caller inputs.

    `_scripts` and `_heimatlose_namen` are looked up at call time, so a test can
    swap either for a faulty one and see the control test fail.
    """
    from ci_gates import OHNE_AUFRUFER

    ordner = tree / "scripts"
    ordner.mkdir(parents=True, exist_ok=True)
    ziel = ordner / _ORPHAN_NAME
    ziel.write_text("#!/bin/sh\necho nie aufgerufen\n", encoding="utf-8")
    ci = CI_FILE.read_text(encoding="utf-8")
    runner = RUNNER.read_text(encoding="utf-8")
    return ziel, _heimatlose_namen([p.name for p in _scripts(tree)], ci, runner, OHNE_AUFRUFER)


def _inside(path: Path, root: Path) -> bool:
    """Whether `path` is `root` or lies below it, after symlinks (macOS: /var is /private/var)."""
    echt = Path(os.path.realpath(path))
    wurzel = Path(os.path.realpath(root))
    return echt == wurzel or wurzel in echt.parents


_WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC


@contextlib.contextmanager
def _write_watcher() -> Iterator[list[tuple[str, Path]]]:
    """Record every attempted write or creation through Python's file operations, as (operation, real path).

    Watched: `Path.write_text`, `Path.write_bytes`, built-in and `io.open` in a
    write mode, `os.open` with a write or create flag, `os.replace`,
    `os.rename`, `Path.touch` and `Path.mkdir`. An attempt is recorded before it
    runs, so a file removed later is still seen. Native writes outside these
    Python file APIs are not seen — a limit of this watcher.
    """
    gesehen: list[tuple[str, Path]] = []

    def notiere(operation: str, ziel: object, dir_fd: object = None) -> None:
        if isinstance(ziel, int):
            return
        try:
            roh = os.fsdecode(os.fspath(ziel))  # type: ignore[arg-type]
        except TypeError:
            return
        if dir_fd is not None:
            operation += " (unresolved dir_fd)"
        gesehen.append((operation, Path(os.path.realpath(roh))))

    def schreibmodus(mode: object) -> bool:
        return isinstance(mode, str) and any(zeichen in mode for zeichen in "wax+")

    builtin_open = builtins.open
    io_open = io.open
    os_open = os.open
    os_replace = os.replace
    os_rename = os.rename
    write_text = Path.write_text
    write_bytes = Path.write_bytes
    touch = Path.touch
    mkdir = Path.mkdir

    def watched_builtin_open(file: object, mode: str = "r", *args: object, **kwargs: object) -> object:
        if schreibmodus(mode):
            notiere(f"open({mode!r})", file)
        return builtin_open(file, mode, *args, **kwargs)  # type: ignore[call-overload]

    def watched_io_open(file: object, mode: str = "r", *args: object, **kwargs: object) -> object:
        if schreibmodus(mode):
            notiere(f"io.open({mode!r})", file)
        return io_open(file, mode, *args, **kwargs)  # type: ignore[call-overload]

    def watched_os_open(path: object, flags: int, *args: object, **kwargs: object) -> int:
        if flags & _WRITE_FLAGS:
            notiere("os.open", path, kwargs.get("dir_fd"))
        return os_open(path, flags, *args, **kwargs)  # type: ignore[arg-type]

    def watched_os_replace(src: object, dst: object, *args: object, **kwargs: object) -> None:
        notiere("os.replace", src, kwargs.get("src_dir_fd"))
        notiere("os.replace", dst, kwargs.get("dst_dir_fd"))
        os_replace(src, dst, *args, **kwargs)  # type: ignore[arg-type]

    def watched_os_rename(src: object, dst: object, *args: object, **kwargs: object) -> None:
        notiere("os.rename", src, kwargs.get("src_dir_fd"))
        notiere("os.rename", dst, kwargs.get("dst_dir_fd"))
        os_rename(src, dst, *args, **kwargs)  # type: ignore[arg-type]

    def watched_write_text(self: Path, *args: object, **kwargs: object) -> int:
        notiere("Path.write_text", self)
        return write_text(self, *args, **kwargs)  # type: ignore[arg-type]

    def watched_write_bytes(self: Path, *args: object, **kwargs: object) -> int:
        notiere("Path.write_bytes", self)
        return write_bytes(self, *args, **kwargs)  # type: ignore[arg-type]

    def watched_touch(self: Path, *args: object, **kwargs: object) -> None:
        notiere("Path.touch", self)
        touch(self, *args, **kwargs)  # type: ignore[arg-type]

    def watched_mkdir(self: Path, *args: object, **kwargs: object) -> None:
        notiere("Path.mkdir", self)
        mkdir(self, *args, **kwargs)  # type: ignore[arg-type]

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(builtins, "open", watched_builtin_open)
        mp.setattr(io, "open", watched_io_open)
        mp.setattr(os, "open", watched_os_open)
        mp.setattr(os, "replace", watched_os_replace)
        mp.setattr(os, "rename", watched_os_rename)
        mp.setattr(Path, "write_text", watched_write_text)
        mp.setattr(Path, "write_bytes", watched_write_bytes)
        mp.setattr(Path, "touch", watched_touch)
        mp.setattr(Path, "mkdir", watched_mkdir)
        yield gesehen


def _writes_inside(gesehen: list[tuple[str, Path]], root: Path) -> list[str]:
    """The watcher's report: every recorded attempt whose target lies in `root`."""
    return [
        f"{operation} {ziel}"
        for operation, ziel in gesehen
        if " (unresolved dir_fd)" in operation or _inside(ziel, root)
    ]


def _standin_target_problems(ziel: Path, standin: Path) -> list[str]:
    """Why a planted target is unsafe: it must lie in the stand-in and outside the real checkout."""
    probleme: list[str] = []
    if not _inside(ziel, standin):
        probleme.append(f"{ziel} lies outside the stand-in {standin}")
    if _inside(ziel, REPO_ROOT):
        probleme.append(f"{ziel} lies inside the real checkout")
    return probleme


def test_orphan_control_does_not_write_to_checkout(tmp_path: Path) -> None:
    """Criteria 1 and 5 (bead coding-harness-bxxt.12): the control test writes nothing into the checkout.

    Not only `scripts/`: any watched write anywhere in the checkout counts,
    including a temporary directory and a file removed before the test ends.
    """
    with _write_watcher() as gesehen:
        test_the_glob_itself_finds_a_real_orphan_shell_script(tmp_path)
    assert any(ziel.name == _ORPHAN_NAME for _, ziel in gesehen), (
        "the watcher saw not even the orphan's own write — it was not active, and this test proves nothing"
    )
    im_checkout = _writes_inside(gesehen, REPO_ROOT)
    assert not im_checkout, "the control test writes into the checkout:\n  " + "\n  ".join(im_checkout)


@pytest.mark.parametrize("operation", ["open", "rename_src", "rename_dst", "replace_src", "replace_dst"])
def test_orphan_write_watcher_rejects_dir_fd_writes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, operation: str
) -> None:
    """A descriptor-relative write cannot be located reliably and must fail closed."""
    standin = tmp_path / "standin"
    standin.mkdir()
    (standin / "source").write_text("source", encoding="utf-8")
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "source").write_text("source", encoding="utf-8")
    monkeypatch.chdir(outside)
    fd = os.open(standin, os.O_RDONLY)
    try:
        with _write_watcher() as gesehen:
            if operation == "open":
                os.close(os.open("created", os.O_WRONLY | os.O_CREAT, 0o644, dir_fd=fd))
            elif operation.endswith("src"):
                getattr(os, operation.split("_")[0])("source", "destination", src_dir_fd=fd)
            else:
                getattr(os, operation.split("_")[0])("source", "destination", dst_dir_fd=fd)
        assert _writes_inside(gesehen, standin), f"descriptor-relative {operation} was not reported"
    finally:
        os.close(fd)


def test_orphan_write_watcher_detects_standin_write(tmp_path: Path) -> None:
    """Criteria 6 and 7: a control aimed at a stand-in repository's `scripts/` is reported by the watcher.

    The stand-in plays the checkout; the planted fault is the control writing
    its orphan into the stand-in's own `scripts/`. Before it runs, the target is
    checked to lie inside the stand-in and outside the real checkout.
    """
    standin = tmp_path / "standin"
    standin.mkdir()
    ziel = standin / "scripts" / _ORPHAN_NAME
    probleme = _standin_target_problems(ziel, standin)
    assert probleme == [], probleme
    # The safety check itself refuses a target in the real checkout and one outside the stand-in.
    assert _standin_target_problems(REPO_ROOT / "scripts" / _ORPHAN_NAME, standin)
    assert _standin_target_problems(tmp_path / "elsewhere" / _ORPHAN_NAME, standin)

    with _write_watcher() as gesehen:
        geplant, _ = _run_orphan_control(standin)
    assert geplant == ziel
    assert any(ziel.name in eintrag for eintrag in _writes_inside(gesehen, standin)), (
        f"the watcher missed the planted write to {ziel}: {gesehen}"
    )

    # Every watched operation is reported on its own, and a read is not.
    ablage = standin / "ops"
    with _write_watcher() as gesehen:
        ablage.mkdir()
        (ablage / "a.txt").write_text("a", encoding="utf-8")
        (ablage / "b.bin").write_bytes(b"b")
        with open(ablage / "c.txt", "w", encoding="utf-8") as handle:  # noqa: PTH123
            handle.write("c")
        with io.open(ablage / "d.txt", "a", encoding="utf-8") as handle:  # noqa: UP020, PTH123
            handle.write("d")
        os.close(os.open(ablage / "e.txt", os.O_WRONLY | os.O_CREAT, 0o644))
        (ablage / "f.txt").touch()
        os.replace(ablage / "a.txt", ablage / "g.txt")  # noqa: PTH105
        os.rename(ablage / "b.bin", ablage / "h.bin")  # noqa: PTH104
        nur_gelesen = len(gesehen)
        (ablage / "c.txt").read_text(encoding="utf-8")
        with open(ablage / "d.txt", encoding="utf-8") as handle:  # noqa: PTH123
            handle.read()
        os.close(os.open(ablage / "e.txt", os.O_RDONLY))
    operationen = {operation.split("(")[0] for operation, ziel in gesehen if _inside(ziel, ablage)}
    assert operationen >= {
        "Path.mkdir",
        "Path.write_text",
        "Path.write_bytes",
        "open",
        "io.open",
        "os.open",
        "Path.touch",
        "os.replace",
        "os.rename",
    }, operationen
    assert len(gesehen) == nur_gelesen, f"the watcher reports reads as writes: {gesehen[nur_gelesen:]}"


def _caller_input_problems(ci: str, runner: str, ohne_aufrufer: object) -> list[str]:
    """Where the classification's caller inputs differ from the checkout's real ones."""
    probleme: list[str] = []
    if ci != CI_FILE.read_text(encoding="utf-8"):
        probleme.append("the CI text is not the checkout's ci.yml")
    if runner != RUNNER.read_text(encoding="utf-8"):
        probleme.append("the runner text is not the checkout's verify_all.sh")
    if ohne_aufrufer is not ci_gates.OHNE_AUFRUFER:
        probleme.append("the reasons are not ci_gates.OHNE_AUFRUFER")
    return probleme


def test_orphan_control_uses_real_caller_inputs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Criteria 2 and 8: the control classifies against the checkout's CI, runner and `OHNE_AUFRUFER`.

    A spy records the classification's inputs; the spy check itself refuses
    blank and substituted inputs. A classification that treats the orphan as
    called makes the control test fail.
    """
    echte = _heimatlose_namen
    aufrufe: list[tuple[list[str], str, str, object]] = []

    def spion(namen: list[str], ci: str, runner: str, ohne_aufrufer: dict[str, str]) -> list[str]:
        aufrufe.append((list(namen), ci, runner, ohne_aufrufer))
        return echte(namen, ci, runner, ohne_aufrufer)

    monkeypatch.setattr(_THIS_MODULE, "_heimatlose_namen", spion)
    test_the_glob_itself_finds_a_real_orphan_shell_script(tmp_path / "spy")
    assert len(aufrufe) == 1, f"the control classified {len(aufrufe)} times"
    namen, ci, runner, ohne_aufrufer = aufrufe[0]
    assert namen == [_ORPHAN_NAME], namen
    probleme = _caller_input_problems(ci, runner, ohne_aufrufer)
    assert probleme == [], probleme

    assert _caller_input_problems("", "", {}), "blank caller inputs pass the spy check"
    assert _caller_input_problems(ci + "\n# scripts/" + _ORPHAN_NAME, runner, ohne_aufrufer)
    assert _caller_input_problems(ci, runner + "\n", ohne_aufrufer)
    assert _caller_input_problems(ci, runner, dict(ci_gates.OHNE_AUFRUFER))

    monkeypatch.setattr(_THIS_MODULE, "_heimatlose_namen", lambda *_args, **_kwargs: [])
    with pytest.raises(AssertionError):
        test_the_glob_itself_finds_a_real_orphan_shell_script(tmp_path / "bypassed")


def test_scripts_defaults_to_checkout_inventory(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Criterion 3: the default inventory is the checkout's top-level scripts, and the glob sees `.sh`."""
    wurzel = tmp_path / "root"
    ordner = wurzel / "scripts"
    (ordner / "nested").mkdir(parents=True)
    for name in ("a.py", "b.sh", "test_c.py", "test_d.sh", "e.txt", "nested/f.py", "nested/g.sh"):
        (ordner / name).write_text("", encoding="utf-8")
    assert _scripts(wurzel) == [ordner / "a.py", ordner / "b.sh"]

    qualifiziert = {".py", ".sh"}
    erwartet = sorted(
        p for p in (REPO_ROOT / "scripts").iterdir() if p.suffix in qualifiziert and not p.name.startswith("test_")
    )
    assert erwartet, "the checkout holds no top-level script — the comparison would run over the empty set"
    assert _scripts() == erwartet
    assert _scripts() == _scripts(REPO_ROOT)

    def nur_py(root: Path = REPO_ROOT) -> list[Path]:
        return sorted(p for p in (root / "scripts").glob("*.py") if not p.name.startswith("test_"))

    monkeypatch.setattr(_THIS_MODULE, "_scripts", nur_py)
    with pytest.raises(AssertionError):
        test_the_glob_itself_finds_a_real_orphan_shell_script(tmp_path / "py-only")


def test_inventory_checks_reject_empty_inventory(monkeypatch: pytest.MonkeyPatch) -> None:
    """Criterion 4: both real inventory checks fail on an empty inventory instead of passing over it."""
    monkeypatch.setattr(_THIS_MODULE, "_scripts", lambda *_args, **_kwargs: [])
    checks = (
        test_every_script_has_a_caller_or_a_declared_reason,
        test_every_script_has_a_test_or_a_declared_reason,
    )
    for check in checks:
        with pytest.raises(AssertionError, match="inventory is empty"):
            check()


def test_no_declared_reason_stands_for_a_script_that_has_a_caller() -> None:
    """The reasons age along. A reason beside a wired script lies."""
    from ci_gates import OHNE_AUFRUFER

    ci = CI_FILE.read_text(encoding="utf-8")
    ueberholt = [n for n in OHNE_AUFRUFER if f"scripts/{n}" in ci]
    assert not ueberholt, f"has long been running in CI, yet carries a reason: {ueberholt}"

    fehlend = [n for n in OHNE_AUFRUFER if not (REPO_ROOT / "scripts" / n).is_file()]
    assert not fehlend, f"Reason for a script that does not exist: {fehlend}"

    ohne_text = [n for n, grund in OHNE_AUFRUFER.items() if len(grund.strip()) < 10]
    assert not ohne_text, f"Reason without content: {ohne_text}"


# ---------------------------------------------------------------------------
# The third ratchet: a script without a test
#
# `OHNE_AUFRUFER` asks whether a script runs. `OHNE_MUTATIONSTEST` asks whether
# a gate can go red. Neither asks whether a script occurs in a test at all — and
# exactly that did not hold for six scripts on 2026-09-08, among them two
# running gates.
# ---------------------------------------------------------------------------

# An import of the module or a start as a subprocess. Both mean: the code is
# executed. An occurrence of the name in prose does not.
#
# Measured via the syntax tree, not via text search — and the reason is a control
# test that refuted the first draft: it checked "the path occurs AND somewhere in
# the file `subprocess` stands". As soon as
# `test_a_mere_mention_does_not_count_as_a_test` further below planted the path
# as example text, `build_sales_deck.py` counted as evidenced — by exactly the
# test that was meant to prove that a mention does not count.
_IMPORT = "^[ \t]*(?:import {mod}\\b|from {mod} import)"


def _zeichenketten(baum: ast.Module) -> set[str]:
    """Every string of the syntax tree — comments are not in there.

    That is exactly the trick: the false evidence was **comments** — on
    2026-09-08 `tests/test_dependencies.py` and `tests/test_human_gates.py` each
    named a script only in prose, and the naive yardstick counted that as
    evidence. A syntax tree does not know comments.

    Why not narrower, only strings *inside a call*: that was the second draft,
    and it lost `export_schemas.py`. Its test builds the path segment by segment
    — `REPO_ROOT / "scripts" / "export_schemas.py"` —, which is a `BinOp`, not a
    `Call`. The same spelling has already undermined a path detection once in
    this repo (see `_verzeichnisse_aus_quelltext`).
    """
    return {
        knoten.value for knoten in ast.walk(baum) if isinstance(knoten, ast.Constant) and isinstance(knoten.value, str)
    }


@functools.cache
def _zeichenketten_von(text: str) -> frozenset[str]:
    """The string literals of one source text, parsed once (the check below asks per script)."""
    return frozenset(_zeichenketten(ast.parse(text)))


def _belegt(script: Path) -> list[str]:
    """Which test files execute this script?

    The yardstick is execution, not mention. The naive yardstick
    (`script.name in text`) yielded two untested scripts instead of six on
    2026-09-08: `build_sales_deck.py` stands in a comment in
    `tests/test_dependencies.py`, `export_mermaid_assets.py` in one in
    `tests/test_human_gates.py`. No run touches them.
    """
    treffer: list[str] = []
    muster = re.compile(_IMPORT.format(mod=re.escape(script.stem)), re.M)
    erwartet = {script.name, f"scripts/{script.name}"}
    for datei in _testdateien():
        text = datei.read_text(encoding="utf-8")
        if muster.search(text):
            treffer.append(datei.name)
            continue
        if erwartet & _zeichenketten_von(text):
            treffer.append(datei.name)
    return treffer


def test_every_script_has_a_test_or_a_declared_reason() -> None:
    """A tool without a test is invisibly broken.

    Without a caller, a script is conspicuous: it does nothing. Without a test it
    is not conspicuous — it may be doing the wrong thing, and nobody runs it to
    notice. Hence the same rule as for the callers: either a test executes it, or
    it stands with a reason in `ci_gates.OHNE_TEST`.
    """
    from ci_gates import OHNE_TEST

    inventar = _scripts()
    assert inventar, "the script inventory is empty — this check ran over the empty set"
    ungehalten = [p.name for p in inventar if p.name not in OHNE_TEST and not _belegt(p)]
    assert not ungehalten, (
        "Without a test and without a reason:\n  "
        + "\n  ".join(ungehalten)
        + "\n\nEither a test file that imports the module or starts it as a "
        "subprocess, or a line in ci_gates.OHNE_TEST."
    )


def test_a_mere_mention_does_not_count_as_a_test() -> None:
    """The control test for the yardstick (AK-2).

    A file that names the script only in a comment evidences nothing. If this
    test fails, the yardstick has fallen back to substring occurrence — and then
    the ratchet above reports completeness over a set that does not contain the
    untested scripts at all.

    **The name is invented.** A real one would be wrong here: the expected
    strings would then stand verbatim in this file, `_belegt` would find them in
    the syntax tree of `test_ci.py` — and the script would count as evidenced by
    the test that is meant to prove that a mention does not count. That is
    exactly what happened with the second draft.
    """
    name = "erfundenes_werkzeug.py"
    nur_erwaehnt = f"# scripts/{name} wird hier nur erwaehnt\nimport subprocess\nX = 1\n"
    ausgefuehrt = f"import subprocess\nsubprocess.run(['python3', 'scripts/{name}'])\n"
    segmentweise = f'from pathlib import Path\nSCRIPT = Path("scripts") / "{name}"\n'

    erwartet = {name, f"scripts/{name}"}
    assert not (erwartet & _zeichenketten(ast.parse(nur_erwaehnt))), (
        "The name stands only in a comment, and `subprocess` stands in the file — "
        "still nothing touches the script. That must not count as evidence."
    )
    assert erwartet & _zeichenketten(ast.parse(ausgefuehrt)), (
        "A real subprocess call must count as evidence, otherwise the yardstick is worthless."
    )
    assert erwartet & _zeichenketten(ast.parse(segmentweise)), (
        "The segment-by-segment spelling must count as evidence — the second draft failed on it (`export_schemas.py`)."
    )


def test_the_test_exemption_list_only_shrinks() -> None:
    """Three is the state as of 2026-09-08. The number may fall and never rise.

    Whoever creates a script writes its test; whoever resolves one of the reasons
    here strikes the line. Without a cap the ratchet would be a filing tray:
    every new untested script would get an entry, and everything would stay
    green.
    """
    from ci_gates import OHNE_TEST

    assert len(OHNE_TEST) <= 3, (
        f"The exemption list has grown to {len(OHNE_TEST)}. A new script needs a test, not an entry here."
    )


def test_no_declared_reason_stands_for_a_script_that_has_a_test() -> None:
    """These reasons age too. A reason beside a tested script lies."""
    from ci_gates import OHNE_TEST

    ueberholt = {n: _belegt(REPO_ROOT / "scripts" / n) for n in OHNE_TEST}
    ueberholt = {n: t for n, t in ueberholt.items() if t}
    assert not ueberholt, f"has long had a test, yet carries a reason: {ueberholt}"

    fehlend = [n for n in OHNE_TEST if not (REPO_ROOT / "scripts" / n).is_file()]
    assert not fehlend, f"Reason for a script that does not exist: {fehlend}"

    ohne_text = [n for n, grund in OHNE_TEST.items() if len(grund.strip()) < 10]
    assert not ohne_text, f"Reason without content: {ohne_text}"


# ---------------------------------------------------------------------------
# Reasons that cite a tracker item
# ---------------------------------------------------------------------------

# `wp-p3.7.1` or `portfolio-agentic-engineering-wp-p3.7.1` — both forms occur in
# the reasons. The catalogue number `V-10` is NOT an item id; it is resolved via
# the title prefix.
_VORGANG = re.compile(r"`(?:portfolio-agentic-engineering-)?([a-z0-9]+[a-z0-9.\-]*)`")
_KATALOG = re.compile(r"\bV-(\d{2})\b")


def _bead_status() -> dict[str, str]:
    """`id -> status` from the tracker state, fetched via the ONE
    access point (bead 1jg.3): in CI the preset render, for the writer a fresh
    render, transitionally the committed copy. Parsing stays file reading — the
    access point decides WHICH file that is.
    """
    from bead_render import render_pfad  # noqa: E402 — the ONE access point

    zeilen = render_pfad().read_text(encoding="utf-8").splitlines()
    status: dict[str, str] = {}
    titel: dict[str, str] = {}
    for zeile in zeilen:
        zeile = zeile.strip()
        if not zeile:
            continue
        try:
            satz = json.loads(zeile)
        except json.JSONDecodeError:
            continue
        if isinstance(satz, dict) and isinstance(satz.get("id"), str):
            status[satz["id"]] = str(satz.get("status", ""))
            if isinstance(satz.get("title"), str):
                titel[satz["id"]] = satz["title"]
    # The catalogue numbers as a second key: "V-10: ..." -> the same state.
    for bid, t in titel.items():
        m = re.match(r"^V-(\d{2})\b", t)
        if m:
            status[f"V-{m.group(1)}"] = status[bid]
    return status


def test_no_declared_reason_cites_a_closed_or_unknown_bead() -> None:
    """A reason that points to a closed item keeps an exception open
    for someone who is no longer there.

    Measured on 2026-09-08: `build_sales_deck.py` carried *"V-31 deletes it with
    the deck path"*. V-31 had been closed since 2026-08-14 — and had never had
    this subject, but `publish-html.yml` and the landing page. So the exception
    stood on a promise nobody had made.
    """
    from ci_gates import OHNE_AUFRUFER, OHNE_TEST

    status = _bead_status()
    assert status, "The bead export is empty — the check measures nothing (RB-G7)."

    schlecht: list[str] = []
    for quelle, dct in (("OHNE_AUFRUFER", OHNE_AUFRUFER), ("OHNE_TEST", OHNE_TEST)):
        for name, grund in dct.items():
            zitiert = set(_VORGANG.findall(grund)) | {f"V-{n}" for n in _KATALOG.findall(grund)}
            for vid in zitiert:
                if vid not in status:
                    continue  # not an item but a file name or the like — not checked here
                if status[vid] == "closed":
                    schlecht.append(f"{quelle}[{name}] cites {vid}, closed")
    assert not schlecht, (
        "Reason points to a closed item:\n  "
        + "\n  ".join(schlecht)
        + "\n\nEither correct the reason or reopen the item."
    )


def test_drift_job_runs_on_schedule_and_dispatch_only() -> None:
    """The timer is the enforcement.

    A DRIFT check without `schedule:` is a report: the other side moves without
    a commit in this repo, so no pull request can trigger it (ADR-028 R2,
    RB-G3). And conversely the job must not hang on every PR — it reads an
    outside world that the PR did not change.
    """
    doc = yaml.safe_load(CI_FILE.read_text(encoding="utf-8"))
    trigger = doc.get("on") or doc.get(True)
    assert "schedule" in trigger, "no timer — the drift job can never run"
    assert trigger["schedule"], "empty schedule block"
    assert "workflow_dispatch" in trigger, "no manual start for the drift job"

    drift = doc["jobs"]["drift"]
    bedingung = drift["if"]
    assert "schedule" in bedingung and "workflow_dispatch" in bedingung, bedingung
    assert "push" not in bedingung and "pull_request" not in bedingung, (
        "The drift job hangs on the pull request — then every PR pays for a "
        "measurement of an outside world that it did not change."
    )

    verify = doc["jobs"][ci_gates.MATRIX_JOB]
    assert "push" in verify["if"] and "pull_request" in verify["if"], (
        "The verification job would otherwise have to run on the timer too, and there it would say nothing."
    )


def test_the_drift_job_runs_the_plans_registry_strictly() -> None:
    """The two lifecycle rules have their timer.

    `plans_registry.py` reports "built and not archived" and a one-sided
    supersession as DRIFT. Without a call with `--strict`, under ADR-028 R2 that
    stays a report instead of a gate — this test pins that exactly this call
    stands in the `drift` job.
    """
    treffer = [g for g in gates() if g["job"] == "drift" and "plans_registry.py" in (g["command"] or "")]
    assert treffer, "no step in the drift job calls plans_registry.py"
    assert any("--strict" in g["command"] for g in treffer), (
        "plans_registry.py runs in the drift job, but without --strict — so "
        "the two lifecycle rules stay out of reach for an exit other than 0."
    )


def test_the_drift_job_holds_only_steps_that_can_run() -> None:
    """A step that fails without an instance checkout makes the job chronically red.

    A job that is red every morning is not read — that is the same failure as no
    job at all, only with noise. So `drift` holds today only what runs here;
    everything else carries a reason in `OHNE_AUFRUFER`.
    """
    drift_gates = [g for g in gates() if g["job"] == "drift" and not g["id"].startswith("drift-setup")]
    assert drift_gates, "the drift job has not a single check step"
    for g in drift_gates:
        assert "../" not in g["command"] and "~/" not in g["command"], (
            f"{g['id']} reads a sibling checkout (a project instance), which is not checked out here"
        )
        assert "--project-path" not in g["command"], f"{g['id']} needs an instance path"


# --------------------------------------------------------------------------
# Mutation coverage (RB-G4)
# --------------------------------------------------------------------------

# A test that only asserts that it is green today checks the world and not the
# gate. Only the mutation test says something about the gate: **does it go red
# if you break what it is meant to protect against?**
#
# Gates without mutation evidence — with the reason and the intent.
#
# This list is a **ratchet**: it may shrink, never grow. Whoever adds a gate
# writes its mutation test; whoever resolves one of the reasons here strikes the
# line. The valve `gate-mutation-coverage` carries the deadline (RB-G4).
OHNE_MUTATIONSTEST: dict[str, str] = {
    "pytest": "runs the mutation tests itself; a mutant for it would be circular",
    "ruff-check": "third-party tool; the choice of rule groups is held instead by ramp_valves.py",
    "ruff-format": "third-party tool with its own test suite; we do not mutate its formatter",
    "markdownlint": "third-party tool via a marketplace action; we do not mutate its rule set",
    "lychee": "third-party tool, advisory — a red run says something about the network, not the candidate",
    "plans-registry": "the hygiene rules run green in test_gate_machinery.py; the seeded red run is still outstanding in the 2ee-triage",
    "plans-registry-strict": "same machine as plans-registry, only on the timer — the evidence falls with it",
}


def test_the_mutation_exemption_list_only_shrinks() -> None:
    """W-8: the ratchet that the comment promises and no test held.

    `OHNE_MUTATIONSTEST` lists gates for which there is no mutation counterpart.
    The associated test asserts three things — no exception for a vanished gate,
    none for one already covered, no duplicate — but **not that the list must not
    grow**. Whoever creates a new gate without a control test enters it, and
    everything stays green.

    Twelve is the state as of 2026-09-07. The number may fall and never rise.
    """
    assert len(OHNE_MUTATIONSTEST) <= 12, (
        f"The exemption list has grown to {len(OHNE_MUTATIONSTEST)}. A new gate "
        "needs a seeded control test, not an entry here."
    )


def _testdateien() -> list[Path]:
    return sorted((REPO_ROOT / "tests").glob("test_*.py"))


def test_every_gate_step_has_a_mutation_test() -> None:
    """Every gate has a run that turns it red — or a reason in the ratchet.

    Measured on 2026-08-14: nine of twenty-one steps had none. Four of them
    because their tool had no tests at all.
    """
    quellen = {p: p.read_text(encoding="utf-8") for p in _testdateien()}

    ohne: list[str] = []
    for g in gates():
        gid = g["id"]
        if gid.endswith("setup-deps"):
            continue
        ziel = pruefling(g)
        if not ziel:
            if gid not in OHNE_MUTATIONSTEST:
                ohne.append(f"{gid} (no script recognisable)")
            continue
        if not evidence(ziel, quellen) and gid not in OHNE_MUTATIONSTEST:
            ohne.append(f"{gid} → {ziel}")

    assert not ohne, (
        "Gate without mutation evidence and without an entry in the ratchet:\n  "
        + "\n  ".join(ohne)
        + "\n\nEither write a `*_goes_red_when_*` test or enter the reason "
        "in OHNE_MUTATIONSTEST — both are a decision, silence is not."
    )


def test_the_mutation_ratchet_only_turns_one_way() -> None:
    """An entry in the ratchet whose gate has long been covered lies.

    And an entry for a gate that no longer exists keeps an exception open for
    something nobody runs any more.
    """
    quellen = {p: p.read_text(encoding="utf-8") for p in _testdateien()}
    bekannt = {g["id"]: g for g in gates()}

    verwaist = sorted(set(OHNE_MUTATIONSTEST) - set(bekannt))
    assert not verwaist, f"Exception for a gate that does not exist: {verwaist}"

    ueberholt = []
    for gid in OHNE_MUTATIONSTEST:
        ziel = pruefling(bekannt[gid])
        if ziel and evidence(ziel, quellen):
            ueberholt.append(gid)
    assert not ueberholt, f"long since covered, but still in the ratchet: {ueberholt}"

    ohne_grund = [g for g, grund in OHNE_MUTATIONSTEST.items() if len(grund.strip()) < 10]
    assert not ohne_grund, f"Exception without a reason: {ohne_grund}"


GUARD_GATE_SCRIPT = "scripts/check_guard_test_environment.py"
GUARD_GATE_ID = "guard-test-environment"
# A value that must never reach the gate's output: the gate names the variable,
# never the environment or the value it found (spec, criterion 11's refusal rule).
_GUARD_GATE_MARKER = "guard-marker-7f3a-not-printed"


def _guard_gate_run(value: str | None) -> subprocess.CompletedProcess[str]:
    """Run the presence gate in a child environment that carries `value` or nothing."""
    base = {name: text for name, text in os.environ.items() if name != "STAGE2_PLANT_FAULT"}
    if value is not None:
        base["STAGE2_PLANT_FAULT"] = value
    return subprocess.run(
        [sys.executable, GUARD_GATE_SCRIPT],
        capture_output=True,
        text=True,
        env=base,
        timeout=120,
        check=False,
    )


def test_guard_environment_gate_goes_red_when_the_switch_is_present() -> None:
    """The presence gate rejects a set switch and has blocking CI wiring and local metadata.

    The switch `STAGE2_PLANT_FAULT` belongs to the repair runner's planted proof
    run alone; verification with it set would count planted faults as passing
    proof. Any present value fails the gate - empty and `0` included - and the
    gate must have blocking metadata for both verification paths. The generated
    and committed hosted workflows carry it; this test does not execute the
    local `make verify` path.
    """
    assert _guard_gate_run(None).returncode == 0, "the gate fails although the switch is absent"
    for value in ("1", "", "0", _GUARD_GATE_MARKER):
        done = _guard_gate_run(value)
        assert done.returncode != 0, f"a present value passed the gate: {value!r}"
        output = done.stdout + done.stderr
        assert "STAGE2_PLANT_FAULT" in output, f"the gate does not name the switch for value {value!r}"
        assert _GUARD_GATE_MARKER not in output, "the gate printed the value it found"

    listed = [g for g in gates() if g["id"] == GUARD_GATE_ID]
    assert listed, f"decisions/gates.yaml declares no {GUARD_GATE_ID} gate"
    gate = listed[0]
    assert gate["command"] == f"python3 {GUARD_GATE_SCRIPT}"
    assert gate["job"] == "verify"
    assert gate["enforcement"] == "block"
    assert gate["floor"] is False
    assert gate["placement"] == "both"
    assert misst_in(gate, "lokal"), "the gate does not measure in local verification"
    assert misst_in(gate, "ci"), "the gate does not measure in hosted verification"
    assert GUARD_GATE_SCRIPT in gate["command"] and gate["reason"].strip(), "the gate carries no reason"

    for where, doc in (("generated", _ci_doc(ci_gates.generate_ci())), ("committed", _ci_doc())):
        job = doc["jobs"][ci_gates.MATRIX_JOB]
        steps = [s for s in job["steps"] if s.get("id") == GUARD_GATE_ID]
        assert steps, f"the {where} verify job carries no {GUARD_GATE_ID} step"
        assert not any(s.get("continue-on-error") for s in steps), f"the {where} step is not blocking"


# Test files that name a gate's script without seeding a fault into it. Each
# holds a mutation-named test that has nothing to do with the script (bead
# coding-harness-a05). The second is the shape of the call-site test of
# 2026-10-20 (PR #188), which made the plans-registry exceptions look stale.
BARE_MENTIONS = {
    "a mention in another test": """
def test_the_drift_job_names_the_registry() -> None:
    assert "plans_registry.py" in COMMAND


def test_the_lock_goes_red_when_it_is_held() -> None:
    assert lock.held()
""",
    "a call site that only identifies the script": """
import plans_registry


def test_the_runner_refuses_a_planted_renderer(tmp_path) -> None:
    script = Path("scripts") / Path(plans_registry.__file__).name
    command = run_the_runner(tmp_path)
    name = "renderer" if "plans_registry.py" in command[-2] else command[0]
    assert name != "renderer"
""",
}


@pytest.mark.parametrize("case", sorted(BARE_MENTIONS))
def test_a_bare_mention_of_a_gate_script_is_no_mutation_evidence(case: str) -> None:
    """Naming a gate's script is not seeding a fault into it (bead coding-harness-a05).

    Until 2026-10-25 any test file that contained the script's file name and
    some mutation-named test counted as evidence for that gate, so a mention
    could empty the ratchet without a single seeded red run.
    """
    sources = {REPO_ROOT / "tests" / "test_foreign.py": BARE_MENTIONS[case]}
    assert evidence("plans_registry.py", sources) == [], f"{case} counted as mutation evidence"


def test_a_string_comparison_is_no_gate_evidence() -> None:
    source = """
def test_the_command_goes_red(command):
    assert command[0].endswith("plans_registry.py")
"""
    assert evidence("plans_registry.py", {Path("test_command.py"): source}) == []


def test_a_helper_reference_is_no_helper_call() -> None:
    source = """
import plans_registry

def _run():
    return plans_registry.main()

def test_the_gate_goes_red():
    assert callable(_run)
"""
    assert evidence("plans_registry.py", {Path("test_reference.py"): source}) == []


def test_an_import_in_another_test_binds_nothing_here() -> None:
    source = """
def test_unrelated():
    from plans_registry import main
    assert main() == 0

def test_the_gate_goes_red(main):
    assert main() == 1
"""
    assert evidence("plans_registry.py", {Path("test_scope.py"): source}) == []


def test_a_compared_path_constant_is_no_gate_evidence() -> None:
    source = """
SCRIPT = Path("scripts") / "plans_registry.py"

def test_x_goes_red(cmd):
    assert cmd[0] == SCRIPT
"""
    assert evidence("plans_registry.py", {Path("test_constant.py"): source}) == []


def test_a_path_string_outside_a_run_call_is_no_gate_evidence() -> None:
    shapes = [
        'assert "a" in set(["scripts/plans_registry.py"])',
        'assert ", ".join(["scripts/plans_registry.py"]) in cmd',
        'assert Path(cmd[0]) == Path("scripts/plans_registry.py")',
    ]
    for shape in shapes:
        source = f"def test_x_goes_red(cmd):\n    {shape}\n"
        assert evidence("plans_registry.py", {Path("test_shape.py"): source}) == [], shape


def test_a_parameter_shadowing_the_gate_entry_is_no_gate_evidence() -> None:
    entry = """
from plans_registry import main

def test_x_goes_red(main):
    assert main() == 1
"""
    helper = """
import plans_registry

def _run():
    return plans_registry.main()

def test_x_goes_red(_run):
    assert _run() == 1
"""
    assert evidence("plans_registry.py", {Path("test_entry.py"): entry}) == []
    assert evidence("plans_registry.py", {Path("test_helper.py"): helper}) == []


@pytest.mark.parametrize(
    "imports, call, params",
    [
        ("import asyncio", "asyncio.run", ""),
        ("", "parser.run", "parser"),
        ("", "runner.run", "runner"),
        ("def run(c): return c", "run", ""),
        ("from unrelated import run", "run", ""),
        ("", "subprocess.run", ""),
        ("import subprocess", "subprocess.run", "subprocess"),
    ],
)
def test_a_run_named_call_outside_subprocess_is_no_gate_evidence(imports, call, params) -> None:
    source = f'{imports}\ndef test_x_goes_red({params}):\n    {call}(["python", "scripts/plans_registry.py"])\n'
    assert evidence("plans_registry.py", {Path("t.py"): source}) == []


@pytest.mark.parametrize(
    "command",
    [
        "['echo', 'see scripts/plans_registry.py']",
        "['grep', 'x', 'scripts/plans_registry.py']",
        "['cat', S]",
        "['ls'], cwd=S",
        "['python', 'other.py', S]",
        "['scripts/plans_registry.py.backup']",
    ],
)
def test_a_script_path_that_is_not_the_program_run_is_no_gate_evidence(command) -> None:
    source = f"""import subprocess
S = 'scripts/plans_registry.py'
def test_x_goes_red():
    subprocess.run({command})
"""
    assert evidence("plans_registry.py", {Path("t.py"): source}) == []


@pytest.mark.parametrize(
    "body, counts",
    [
        ("cmd=['python', 'scripts/plans_registry.py']\ncmd=['ls']\nsubprocess.run(cmd)", False),
        ("subprocess.run(cmd)\ncmd=['python', 'scripts/plans_registry.py']", False),
        ("cmd=['python', 'scripts/plans_registry.py']\nsubprocess.run(cmd)\ncmd=['ls']", True),
        ("cmd=['ls']\ncmd=['python', 'scripts/plans_registry.py']\nsubprocess.run(cmd)", True),
    ],
)
def test_a_reassigned_command_counts_by_its_last_value(body, counts) -> None:
    source = "import subprocess\nS='scripts/plans_registry.py'\ndef test_x_goes_red():\n"
    source += "\n".join("    " + line for line in body.splitlines())
    assert bool(evidence("plans_registry.py", {Path("t.py"): source})) is counts


@pytest.mark.parametrize(
    "source",
    [
        """import subprocess
def _go(c):
    return subprocess.run(c)
def _forward(c):
    return _go(c)
def test_x_goes_red():
    assert _forward(['python', 'scripts/plans_registry.py'])
""",
        """import plans_registry
class T:
    def test_x_goes_red(self):
        plans_registry.main()
""",
        """from scripts import plans_registry
def test_x_goes_red():
    plans_registry.main()
""",
        """from subprocess import call as execute
def test_x_goes_red():
    execute(['python', 'scripts/plans_registry.py'])
""",
        """import subprocess as process
def test_x_goes_red():
    process.check_output(args=['scripts/plans_registry.py'])
""",
    ],
)
def test_a_helper_running_its_parameter_and_a_class_test_are_gate_evidence(source) -> None:
    assert evidence("plans_registry.py", {Path("t.py"): source})


def test_a_command_list_bound_to_a_local_then_run_is_gate_evidence() -> None:
    local = """
import subprocess
def test_x_goes_red():
    cmd = ["python3", "scripts/plans_registry.py"]
    assert subprocess.run(cmd).returncode == 1
"""
    fstring = """
import subprocess
def test_x_goes_red(root):
    assert subprocess.run([f"{root}/scripts/plans_registry.py"]).returncode == 1
"""
    assert evidence("plans_registry.py", {Path("test_local.py"): local})
    assert evidence("plans_registry.py", {Path("test_fstring.py"): fstring})


# Test files whose mutation-named test reaches the script it is evidence for:
# a call into the module, a name imported from it, or a path to the file that a
# call runs — in the test itself or through a helper of the same file.
GENUINE_EVIDENCE = {
    "a call into the imported module": """
def test_the_gate_goes_red_when_a_link_is_broken(tmp_path) -> None:
    import check_docs

    assert check_docs.main(["--root", str(tmp_path)]) == 1
""",
    "a call through an alias": """
import check_docs as gate


def test_a_broken_link_goes_red(tmp_path) -> None:
    assert gate.main(["--root", str(tmp_path)]) == 1
""",
    "a name imported from the module": """
from check_docs import main


def test_a_broken_link_goes_red(tmp_path) -> None:
    assert main(["--root", str(tmp_path)]) == 1
""",
    "a script path run through a helper": """
import subprocess
import sys
SCRIPT = REPO_ROOT / "scripts" / "check_docs.py"


def _run(root):
    return subprocess.run([sys.executable, str(SCRIPT), "--root", str(root)])


def _broken(root):
    return _run(root)


def test_a_broken_link_goes_red(tmp_path) -> None:
    assert _broken(tmp_path).returncode == 1
""",
    "a script path in the command itself": """
import subprocess
import sys
def test_a_broken_link_goes_red(tmp_path) -> None:
    erg = subprocess.run([sys.executable, "scripts/check_docs.py", "--root", str(tmp_path)])
    assert erg.returncode == 1
""",
}


@pytest.mark.parametrize("case", sorted(GENUINE_EVIDENCE))
def test_a_mutation_test_that_reaches_the_gate_script_is_evidence(case: str) -> None:
    """The stricter rule still sees the forms the existing evidence takes."""
    sources = {REPO_ROOT / "tests" / "test_own.py": GENUINE_EVIDENCE[case]}
    assert evidence("check_docs.py", sources), f"{case} no longer counts as mutation evidence"


def test_pi_provisioning_only_in_repositories_with_pi(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Kit recipients without tools/pi must not receive an unusable installer step."""
    monkeypatch.setattr(ci_gates, "REPO_ROOT", tmp_path)
    assert "setup-node" not in "\n".join(ci_gates._toolchain('"3.12"'))
    assert "setup-pi" not in "\n".join(ci_gates._toolchain('"3.12"'))
    (tmp_path / "tools" / "pi").mkdir(parents=True)
    steps = "\n".join(ci_gates._toolchain('"3.12"'))
    assert "actions/setup-node@v4" in steps
    assert "bash tools/pi/install.sh" in steps


def test_research_handoff_blocks_local_and_hosted_verification() -> None:
    """Criterion 32 of research-swarm: the handoff gate is one entry of the one list, blocking in both places.

    Planted fault: the gate is absent from the list, only advisory, placed on one runner, or the derived
    workflow does not run its command.
    """
    import ci_gates

    (entry,) = [g for g in ci_gates.gates() if g["id"] == "research-handoff"]
    assert entry["command"] == "python3 scripts/check_research_handoff.py"
    assert entry["enforcement"] == "block" and entry["placement"] == "both" and entry["job"] == "verify"
    assert entry["floor"] is False
    ci = ci_gates.generate_ci()
    assert "id: research-handoff" in ci and "python3 scripts/check_research_handoff.py" in ci
    assert (REPO_ROOT / "scripts" / "check_research_handoff.py").is_file()
