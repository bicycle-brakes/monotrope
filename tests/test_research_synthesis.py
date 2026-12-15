"""The research publication's synthesis, evidence sidecars and resume binding (coding-harness-0yui).

Every criterion of plans/changes/research-synthesis/plan.md has its test here, in ledger order,
each with the fault that plants it: an omission, an alteration, a silent acceptance or a repeated
run. World tests drive the real swarm runner through `test_stage2_swarm`'s stand-ins; fixture tests
build slim publications and evidence sidecars in `tmp_path` the way the runner writes them. On the
implementation baseline this module cannot even import (`scripts/research_records.py` and the slim
publication form do not exist there), so every test is red there first.
"""

from __future__ import annotations

import ast
import contextlib
import hashlib
import inspect
import json
import re
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import check_research_handoff as gate  # noqa: E402
import leakcheck  # noqa: E402
import plans_registry  # noqa: E402
import research_census  # noqa: E402
import research_records  # noqa: E402
import stage2  # noqa: E402
import stage2_research_run  # noqa: E402
import stage2_research_snapshot  # noqa: E402
import stage2_research_store  # noqa: E402
import test_stage2_swarm  # noqa: E402
from test_provenance import _file_matches  # noqa: E402
from test_research_handoff import run_text  # noqa: E402
from test_stage2_swarm import (  # noqa: E402
    SEED,
    SwarmWorld,
    evidence_dir,
    manifest_of,
    sidecar_texts,
    store_dir,
)
from test_stage2_swarm import (  # noqa: E402
    status_line as published_status_line,
)

# The module-level name is what makes the shared fixture reachable in this file.
sworld = test_stage2_swarm.sworld

RUN = "cd" * 16
OTHER_RUN = "ef" * 16
DAY = "2026-12-05"
LEAKMARK = "LEAKMARK-123456"
CLEAN = 0
BLOCKED = 2


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------


def status_of(line: str) -> str:
    """The status text of one status line, without the public summary's trailing fields."""
    matched = re.search(r"status: (.*?)(?: · failed slots|\.\s*$)", line)
    assert matched is not None, line
    return matched.group(1)


def judge(facts: list[str], **overrides: object) -> dict:
    """A judge reconciliation like the stand-in's AUTO verdict; overrides win."""
    body: dict = {
        "supported_facts": facts,
        "assumptions": [],
        "applicability": [],
        "gaps": [],
        "human_questions": [],
        "disagreements": [],
        "practice_comparison": "public practice matches",
        "architecture_comparison": "the architecture fits",
        "neighbour_comparison": "no neighbour given or found",
    }
    body.update(overrides)
    return body


def claim_report(claim_id: str, resolved: list[dict]) -> dict:
    return {"claims": [{"id": claim_id, "resolved": resolved}]}


def sidecar_bytes(run: str, envelope_text: str, *, bead: str = "demo-1", day: str = DAY) -> tuple[bytes, str]:
    """The full sidecar file bytes (frontmatter plus envelope) and the envelope digest."""
    body = envelope_text.rstrip().encode("utf-8") + b"\n"
    digest = hashlib.sha256(body).hexdigest()
    front = research_records.sidecar_frontmatter(f"Research evidence {run}", bead, day, "stage2-research-swarm")
    return front.encode("utf-8") + body, digest


def slim_text(run: str, digest: str, *, status: str = "complete", synthesis: str = "", day: str = DAY) -> str:
    """The slim publication the runner appends to research.md: markers, heading, reference, summary."""
    parts = [
        f"<!-- research-swarm/v2 run {run} -->",
        f"## Research swarm — {day}",
        f"run {run} · class feature · baseline HEAD 0123456789abcdef · input digest 0123456789abcdef",
        research_records.reference_line(f"research-evidence/{run}.md", digest),
    ]
    if synthesis:
        parts.append(synthesis)
    parts.append(stage2_research_run.status_line(run, status))
    parts.append("<!-- /research-swarm/v2 -->")
    return "\n\n".join(parts)


def write_publication(
    root: Path, run: str, *, status: str = "complete", synthesis: str = "", envelope_text: str | None = None
) -> tuple[Path, str]:
    """A change folder whose research.md publishes one run as a referenced sidecar; returns (folder, slim)."""
    envelope = envelope_text if envelope_text is not None else run_text(run, status=status)
    data, digest = sidecar_bytes(run, envelope)
    folder = root / "plans" / "changes" / "demo"
    (folder / research_records.EVIDENCE_DIR).mkdir(parents=True, exist_ok=True)
    slim = slim_text(run, digest, status=status, synthesis=synthesis)
    (folder / "research.md").write_text(slim, encoding="utf-8")
    (folder / research_records.EVIDENCE_DIR / f"{run}.md").write_bytes(data)
    return folder, slim


# ---------------------------------------------------------------------------
# criteria 1-5: the synthesis and the incomplete summary
# ---------------------------------------------------------------------------


def test_complete_synthesis(sworld: SwarmWorld) -> None:
    # Criterion 1. Planted fault: a synthesis item is omitted or altered, or rendering calls a model.
    sworld.complete()
    assert sworld.run() == 0
    assert len(sworld.calls()) == 39, "the synthesis rendered from held records, without another model call"
    research = sworld.research.read_text(encoding="utf-8")
    assert "### Synthesis" in research
    sidecar = sidecar_texts(sworld)[-1]
    reports = [json.loads(body) for body in re.findall(r"```research-swarm/v2 report\n(.*?)\n```", sidecar, re.S)]
    claim = next(c["id"] for report in reports for c in report["claims"] if c["evidence_status"] == "valid")
    assert f"- {claim} holds" in research, "the judge's supported fact stands, word for word"
    assert f"  claim {claim}" in research
    assert "  evidence: src/app.py::value · local · supported" in research
    for line in (
        "- practice comparison: public practice matches",
        "- architecture comparison: the architecture fits",
        "- neighbour comparison: no neighbour given or found",
    ):
        assert line in research, line
    section = research.split("#### Open handoff items", 1)[1].split("\n\n####", 1)[0]
    assert "- " in section, "the derived open inventory renders as list items"
    assert "#### Assumptions" not in research and "#### Applicability" not in research
    disagreements = research.split("#### Disagreements", 1)[1].split("\n\n####", 1)[0]
    assert "- none" in disagreements, "an empty category reads as empty"


def test_claim_sources() -> None:
    # Criterion 2. Planted fault: a cited claim id or an evidence entry is missing or changed.
    claim = f"{RUN}/1/seat-a/C1"
    reports = [
        claim_report(
            claim,
            [
                {"citation": "src/app.py::value", "kind": "local", "supported": True, "excerpt": "the assignment"},
                {"citation": "https://example.com/pattern", "kind": "page", "supported": False},
            ],
        )
    ]
    text = stage2_research_run.render_synthesis(judge([f"the value holds ({claim})"]), reports, {"items": []}, RUN)
    assert f"- the value holds ({claim})" in text
    assert f"  claim {claim}" in text, "the full claim id stands below the fact"
    assert "  evidence: src/app.py::value · local · supported" in text
    assert "  evidence: https://example.com/pattern · page · unsupported" in text


def test_recommendations_appear_in_report() -> None:
    # Criterion 5. Planted fault: a recommended item or its recommendation is missing, or it stands among the
    # blocking items.
    def asked(number: int, text: str) -> dict:
        return {"id": f"{RUN}/1/s/Q{number}", "question": text, "classification": "[DECISION]", "claims": []}

    reports = [
        {"questions": [asked(1, "Which store?"), asked(2, "Which queue?"), asked(3, "Where is the queue kept?")]}
    ]
    inventory = stage2_research_run.research_handoff.derive_inventory(
        run_id=RUN,
        declared_class="feature",
        packet=[],
        reports=reports,
        disagreements=[],
        blocking_rule=True,
        decision_items=[
            {"questions": [f"{RUN}/1/s/Q1"], "rating": "blocking", "recommendation": "Decide with care."},
            {"questions": [f"{RUN}/1/s/Q2", f"{RUN}/1/s/Q3"], "rating": "recommended", "recommendation": "Use FIFO."},
        ],
    )
    text = stage2_research_run.render_synthesis(judge([]), [], inventory, RUN)
    blocking = text.split("#### Open handoff items", 1)[1].split("\n\n####", 1)[0]
    review = text.split("#### Recommended items for review", 1)[1].split("\n\n####", 1)[0]
    assert "Which store?" in blocking and "recommendation: Decide with care." in blocking
    assert "Which queue?" not in blocking
    assert "Which queue?" in review and "also: Where is the queue kept?" in review
    assert "recommendation: Use FIFO." in review
    old = stage2_research_run.render_synthesis(judge([]), [], {"items": []}, RUN)
    assert "Recommended items" not in old, "a run without ratings renders as it did"


def test_uncited_facts() -> None:
    # Criterion 3. Planted fault: a fact without a claim citation is omitted or lacks the marker.
    text = stage2_research_run.render_synthesis(judge(["the value holds"]), [], {"items": []}, RUN)
    assert "- the value holds" in text
    assert "  (no claim cited)" in text


def test_incomplete_summary(sworld: SwarmWorld) -> None:
    # Criterion 4. Planted fault: the summary spans lines or omits status, failed slots, count or evidence.
    sworld.complete(**{"repository:3:deepseek-v4.1-flash": [{"exit": 5, "stdout": "half"}]})
    assert sworld.run() == 1
    research = sworld.research.read_text(encoding="utf-8")
    line = published_status_line(research)
    assert "\n" not in line, "the incomplete summary stays on its one line"
    assert "status: incomplete" in line
    assert "failed slots: topics-3-1 failed" in line
    # The failed topic seat and the judge it kept from starting: never-started required slots count (criterion 24).
    assert "not completed: 2 required slots." in line
    envelope = research_records.parse_envelopes(research, "t")[0]
    refs = research_records.reference_lines(envelope.text)
    assert len(refs) == 1 and refs[0].run_id == envelope.run_id
    assert refs[0].path == f"research-evidence/{envelope.run_id}.md"
    assert refs[0].path in line and refs[0].digest in line
    assert re.fullmatch(r"[0-9a-f]{64}", refs[0].digest), "the digest sits inside the run envelope"


def test_failed_slots() -> None:
    # Criterion 5. Planted fault: a rescued or optional slot is named, or an eligible one is mislabelled.
    slots = [
        {"slot_id": "topics-2-1", "required": True, "outcome": "failed", "started": True},
        {"slot_id": "topics-3-2", "required": True, "outcome": "refused"},
        {"slot_id": "topics-4-3", "required": True, "outcome": "failed", "started": True},
        {"slot_id": "topics-4-3-x", "required": True, "outcome": "ok", "substitutes": "topics-4-3"},
        {"slot_id": "alpha-free", "required": False, "outcome": "failed", "started": True},
        {"slot_id": "topics-6-2-correction", "required": True, "outcome": "failed", "corrects": "topics-6-2"},
    ]
    names = stage2_research_run.failed_slot_names(slots)
    assert names == ["topics-2-1 failed", "topics-3-2 refused"], "rescued, optional and correction rows stay unnamed"


# ---------------------------------------------------------------------------
# criteria 6-8: the sidecar envelope, its reference and its digest
# ---------------------------------------------------------------------------


def test_sidecar_envelope(sworld: SwarmWorld) -> None:
    # Criterion 6. Planted fault: envelope content is lost, changed, compressed or stored elsewhere.
    sworld.complete()
    assert sworld.run() == 0
    research = sworld.research.read_text(encoding="utf-8")
    assert "```research-swarm/v2" not in research, "the slim publication itself carries no records"
    sidecar = sidecar_texts(sworld)[-1]
    envelopes = research_records.parse_envelopes(sidecar, "t")
    assert len(envelopes) == 1
    envelope = envelopes[0].text
    for kind in ("manifest", "map", "report", "reconciliation", "inventory"):
        assert f"```research-swarm/v2 {kind}" in envelope, kind
    assert "### Audit" in envelope
    assert published_status_line(envelope)
    assert envelope.rstrip().endswith("<!-- /research-swarm/v2 -->")
    manifest = json.loads(re.findall(r"```research-swarm/v2 manifest\n(.*?)\n```", envelope, re.S)[-1])
    assert manifest["run_id"] == envelopes[0].run_id
    data = (evidence_dir(sworld) / f"{envelopes[0].run_id}.md").read_bytes()
    assert b"\x1f\x8b" not in data, "the envelope is plain text, not compressed"
    refs = research_records.reference_lines(research)
    assert len(refs) == 1
    assert refs[0].digest == hashlib.sha256(research_records.envelope_bytes(data)).hexdigest()


def test_relative_reference_digest(tmp_path: Path) -> None:
    # Criterion 7. Planted fault: the reference is missing, moves with an absolute path, or digests wrong.
    folder, slim = write_publication(tmp_path, RUN)
    envelope_text = run_text(RUN)
    digest = hashlib.sha256(envelope_text.rstrip().encode("utf-8") + b"\n").hexdigest()
    ref = research_records.reference_lines(slim)[0]
    assert ref.path == f"research-evidence/{RUN}.md", "the path is relative to the change folder"
    assert ref.digest == digest
    assert str(tmp_path) not in slim, "no absolute path travelled into the publication"
    publication = research_records.read_sidecar(research_records.parse_envelopes(slim, "t")[0], folder, "t")
    assert publication.digest == digest and publication.records is not None
    moved = tmp_path / "moved" / "demo"
    shutil.move(folder, moved)
    again = research_records.read_sidecar(research_records.parse_envelopes(slim, "t")[0], moved, "t")
    assert again.digest == digest and again.sidecar == publication.sidecar


def test_archive_and_stamp(tmp_path: Path) -> None:
    # Criterion 8. Planted fault: a header restamp or a folder move makes an unchanged envelope fail.
    folder, slim = write_publication(tmp_path, RUN)
    sidecar = folder / research_records.EVIDENCE_DIR / f"{RUN}.md"
    runs = gate.parse_text(slim, "t", folder=folder)
    assert runs[0].run_id == RUN and runs[0].inventory is not None
    data = sidecar.read_text(encoding="utf-8")
    patched = re.sub(r"(?m)^updated: .*$", "updated: 2030-01-01", data, count=1)
    assert patched != data
    sidecar.write_text(patched, encoding="utf-8")
    stamped = gate.parse_text(slim, "t", folder=folder)
    assert stamped[0].manifest == runs[0].manifest, "the restamped header alone measures the same run"
    digest = research_records.reference_lines(slim)[0].digest
    assert research_records.envelope_digest(sidecar.read_bytes()) == digest
    archived = tmp_path / "plans" / "changes" / "archive" / f"{DAY}-demo"
    shutil.move(folder, archived)
    moved = gate.parse_text(slim, "t", folder=archived)
    assert moved[0].manifest == runs[0].manifest, "the archived folder measures the same run"


# ---------------------------------------------------------------------------
# criteria 9-13: the shared reader and its refusals
# ---------------------------------------------------------------------------


def test_shared_reader(tmp_path: Path) -> None:
    # Criterion 9. Planted fault: a consumer bypasses the shared reader or rejects either supported form.
    for module in (gate, research_census, stage2, stage2_research_run):
        assert module.research_records is research_records, "every consumer shares the one reader"
    folder, slim = write_publication(tmp_path, RUN)
    envelope = run_text(RUN)
    inline = gate.parse_text(envelope, "inline")
    referred = gate.parse_text(slim, "referred", folder=folder)
    assert [run.manifest for run in referred] == [run.manifest for run in inline]
    assert [run.reports for run in referred] == [run.reports for run in inline]
    assert [run.reconciliation for run in referred] == [run.reconciliation for run in inline]
    assert [run.inventory for run in referred] == [run.inventory for run in inline]
    assert research_census.publication_evidence(envelope)[0] == "stage2-research-swarm"
    program, day = research_census.publication_evidence(slim)
    assert program == "stage2-research-swarm" and day == DAY


@pytest.mark.parametrize("prefix,suffix", [("extra before\n", ""), ("", "extra after\n")])
def test_sidecar_rejects_text_outside_envelope(tmp_path: Path, prefix: str, suffix: str) -> None:
    body = prefix + run_text(RUN).rstrip() + "\n" + suffix
    folder, slim = write_publication(tmp_path, RUN, envelope_text=body)
    envelope = research_records.parse_envelopes(slim, "test")[0]
    try:
        research_records.read_sidecar(envelope, folder, "test")
    except research_records.EvidenceProblem as error:
        assert "outside" in str(error)
    else:
        pytest.fail("sidecar text outside its envelope must be refused even with a matching digest")


def test_invalid_sidecars(tmp_path: Path) -> None:
    # Criterion 10. Planted fault: a missing, altered, malformed, duplicated or misplaced sidecar measures.
    good, digest = sidecar_bytes(RUN, run_text(RUN))

    def refuse(slim: str, folder: Path, part: str) -> None:
        with pytest.raises(gate.CannotMeasure) as exc:
            gate.parse_text(slim, "t", folder=folder)
        assert part in str(exc.value), str(exc.value)

    def evidence_folder(name: str) -> Path:
        folder = tmp_path / name
        (folder / research_records.EVIDENCE_DIR).mkdir(parents=True)
        return folder

    missing = evidence_folder("missing")
    (missing / "research.md").write_text(slim_text(RUN, digest), encoding="utf-8")
    refuse(slim_text(RUN, digest), missing, "cannot be read")

    altered = evidence_folder("altered")
    (altered / "research.md").write_text(slim_text(RUN, digest), encoding="utf-8")
    (altered / research_records.EVIDENCE_DIR / f"{RUN}.md").write_bytes(good + b"x")
    refuse(slim_text(RUN, digest), altered, "does not match the digest")

    malformed = evidence_folder("malformed")
    (malformed / "research.md").write_text(slim_text(RUN, digest), encoding="utf-8")
    (malformed / research_records.EVIDENCE_DIR / f"{RUN}.md").write_text(run_text(RUN), encoding="utf-8")
    refuse(slim_text(RUN, digest), malformed, "no frontmatter")

    line = research_records.reference_line(f"research-evidence/{RUN}.md", digest)
    doubled = slim_text(RUN, digest).replace(line + "\n\n", line + "\n\n" + line + "\n\n", 1)
    assert doubled.count(line) == 2
    refuse(doubled, tmp_path / "duplicated", "2 evidence reference lines")

    alien = "\n\n".join(
        [
            f"<!-- research-swarm/v2 run {RUN} -->",
            f"## Research swarm — {DAY}",
            research_records.reference_line(f"research-evidence/{OTHER_RUN}.md", digest),
            stage2_research_run.status_line(RUN, "complete"),
            "<!-- /research-swarm/v2 -->",
        ]
    )
    refuse(alien, tmp_path / "alien", "not this run's own sidecar")

    # A sidecar whose own envelope carries a reference: its digest matches, so only the nesting is refused.
    nested = evidence_folder("nested")
    nested_data, nested_digest = sidecar_bytes(RUN, slim_text(RUN, digest))
    (nested / "research.md").write_text(slim_text(RUN, nested_digest), encoding="utf-8")
    (nested / research_records.EVIDENCE_DIR / f"{RUN}.md").write_bytes(nested_data)
    refuse(slim_text(RUN, nested_digest), nested, "carries no reference of its own")


def test_orphan_sidecars(tmp_path: Path) -> None:
    # Criterion 11. Planted fault: a sidecar no reference names is silently ignored or measured.
    folder, slim = write_publication(tmp_path, RUN)
    (folder / "research.md").write_text(SEED, encoding="utf-8")
    with pytest.raises(gate.CannotMeasure) as exc:
        gate.check_change(folder, "orphan")
    assert f"research-evidence/{RUN}.md" in str(exc.value), str(exc.value)
    (folder / "research.md").write_text(slim, encoding="utf-8")
    extra, _ = sidecar_bytes(OTHER_RUN, run_text(OTHER_RUN))
    (folder / research_records.EVIDENCE_DIR / f"{OTHER_RUN}.md").write_bytes(extra)
    with pytest.raises(gate.CannotMeasure) as exc:
        gate.check_change(folder, "orphan")
    assert f"research-evidence/{OTHER_RUN}.md" in str(exc.value), str(exc.value)


def test_publication_order(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    # Criterion 12. Planted fault: the reference becomes visible before its sidecar exists on disk.
    seen: list[str] = []
    real = stage2.publish_research

    def spy(path: Path, prepared: bytes, text: str) -> None:
        for ref in research_records.reference_lines(text):
            data = (path.parent / ref.path).read_bytes()  # raises if the sidecar is not there yet
            assert research_records.envelope_digest(data) == ref.digest
        seen.append(text)
        real(path, prepared, text)

    monkeypatch.setattr(stage2, "publish_research", spy)
    sworld.complete()
    assert sworld.run() == 0
    assert seen, "the publication happened"
    assert "```research-swarm/v2" not in seen[0], "the visible publication stays slim"


def test_legacy_inline(tmp_path: Path) -> None:
    # Criterion 13. Planted fault: a valid legacy publication loses its result or invalid records pass.
    envelope = run_text(RUN)
    runs = gate.parse_text(envelope, "legacy")
    assert runs[0].run_id == RUN and runs[0].inventory is not None and runs[0].reconciliation is not None
    folder = tmp_path / "plans" / "changes" / "demo"
    folder.mkdir(parents=True)
    (folder / "research.md").write_text("# Research\n\n" + envelope, encoding="utf-8")
    assert isinstance(gate.check_change(folder, "legacy"), gate.Outcome)
    again = gate.parse_text(envelope, "legacy")
    assert [run.manifest for run in again] == [run.manifest for run in runs]
    with pytest.raises(gate.CannotMeasure):
        gate.parse_text(run_text(RUN, inventory="corrupt"), "legacy")


# ---------------------------------------------------------------------------
# criteria 14-16: resume binding and the publication envelope
# ---------------------------------------------------------------------------


def test_resume_unchanged(sworld: SwarmWorld) -> None:
    # Criterion 14. Planted fault: a run repeats valid work because its own published sidecar exists.
    sworld.complete(**{"repository:2:mimo-v2.6-pro": [{"stdout": "not json at all"}]})
    assert sworld.run() == 1
    first = manifest_of(sworld)
    sidecar = evidence_dir(sworld) / f"{first['run_id']}.md"
    assert sidecar.is_file(), "the incomplete run published its own sidecar"
    before = sidecar.read_bytes()
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 0
    relaunched = sorted((c["topic"], c["model"]) for c in sworld.calls("repository"))
    assert relaunched == [(2, "mimo-v2.6-pro")], "the unchanged own sidecar repeats no valid work"
    assert sidecar.read_bytes() == before


def test_resume_changed(sworld: SwarmWorld, capsys: pytest.CaptureFixture[str]) -> None:
    # Criterion 15. Planted fault: a run starts calls or reuses work on changed or missing evidence bytes.
    fault = {"repository:2:mimo-v2.6-pro": [{"stdout": "not json at all"}]}
    sworld.complete(**fault)
    assert sworld.run() == 1
    first = manifest_of(sworld)
    sidecar = evidence_dir(sworld) / f"{first['run_id']}.md"
    sidecar.write_bytes(sidecar.read_bytes() + b"x")
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 1, "changed evidence stops the run"
    assert sworld.calls() == [], "no model call starts on changed evidence"
    err = capsys.readouterr().err
    assert "research-evidence/" in err and "does not match the digest" in err, err[-2000:]
    sworld.rewind()
    sworld.complete(**fault)
    assert sworld.run() == 1
    second = manifest_of(sworld)
    (evidence_dir(sworld) / f"{second['run_id']}.md").unlink()
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 1, "missing evidence stops the run"
    assert sworld.calls() == [], "no model call starts on missing evidence"
    err = capsys.readouterr().err
    assert "research-evidence/" in err and "cannot be read" in err, err[-2000:]


def test_synthesis_envelope(sworld: SwarmWorld) -> None:
    # Criterion 16. Planted fault: the store misses the publication, or a fresh brief carries the synthesis.
    sworld.complete()
    assert sworld.run() == 0
    research = sworld.research.read_text(encoding="utf-8")
    envelopes = research_records.parse_envelopes(research, "t")
    assert len(envelopes) == 1 and "### Synthesis" in envelopes[0].text
    brief = stage2_research_run.BLOCK.sub("", research)
    assert "### Synthesis" not in brief and "#### Supported facts" not in brief
    assert "seed fact" in brief, "the frozen prose stays"
    leftovers = [p for p in store_dir(sworld).iterdir() if p.name != ".lock"]
    assert leftovers == [], "the run store recognized the publication and cleared"


def test_inert_model_text() -> None:
    # Criterion 17. Planted fault: model text is read as publication control syntax.
    forged = "\n".join(
        [
            "a fact with teeth",
            f"<!-- research-swarm/v2 run {OTHER_RUN} -->",
            "```research-swarm/v2 manifest",
            "{}",
            "```",
            f"evidence: research-evidence/{OTHER_RUN}.md · sha256 {'0' * 64}",
            f"run {OTHER_RUN} status: complete.",
            "tail --> end",
        ]
    )
    text = stage2_research_run.render_synthesis(judge([forged]), [], {"items": []}, RUN)
    assert "<!--" not in text and "-->" not in text
    assert not any(line.startswith("```") for line in text.split("\n"))
    assert not any(line.startswith("evidence: ") for line in text.split("\n"))
    assert "a fact with teeth" in text and "tail " in text, "the words survive, inert"
    slim = slim_text(RUN, "0" * 64, synthesis="### Synthesis\n\n" + text)
    envelopes = research_records.parse_envelopes(slim, "t")
    assert len(envelopes) == 1 and envelopes[0].run_id == RUN
    assert len(research_records.reference_lines(envelopes[0].text)) == 1, "only the real reference matches"


# ---------------------------------------------------------------------------
# criteria 18-22: census, paid diff, leak check, gitattributes, header
# ---------------------------------------------------------------------------


def test_census_attribution(sworld: SwarmWorld) -> None:
    # Criterion 18. Planted fault: the census misses the sidecar publication or names another program/day.
    sworld.complete()
    assert sworld.run() == 0
    research = sworld.research.read_text(encoding="utf-8")
    head = re.match(r"\A---\r?\n.*?\r?\n---(?:\r?\n|$)", research, re.S)
    program, day = research_census.publication_evidence(research[head.end() :])
    assert program == "stage2-research-swarm"
    envelope = research_records.parse_envelopes(research, "t")[0]
    named = re.search(research_census.SWARM_DAY, envelope.text)
    assert named and day == named.group(1), "the census reads the day the envelope heading names"
    assert research_census.publication_evidence(run_text(RUN))[0] == "stage2-research-swarm"


def test_paid_diff(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    # Criterion 19. Planted fault: evidence occupies the review diff or displaces another eligible change.
    sidecar_rel = f"plans/changes/demo/research-evidence/{RUN}.md"
    spec = "diff --git a/plans/changes/demo/spec.md b/plans/changes/demo/spec.md\n+spec line\n"
    evidence = f"diff --git a/{sidecar_rel} b/{sidecar_rel}\n" + "+sidecar line\n" * 50
    dropped = stage2.drop_evidence_files(spec + evidence)
    assert sidecar_rel not in dropped and "+sidecar line" not in dropped
    assert "+spec line" in dropped
    untracked = f"diff --git a/{sidecar_rel} b/{sidecar_rel}\nnew file mode 100644\n"
    assert stage2.drop_evidence_files(spec + untracked) == spec
    huge = f"diff --git a/{sidecar_rel} b/{sidecar_rel}\n" + "+x\n" * (stage2.REVIEW_DIFF_MAX_LINES + 50)
    monkeypatch.setattr(stage2, "change_diff", lambda _root: spec + huge)
    paid, note = stage2.paid_review_diff(tmp_path)
    assert note is None, "evidence left the diff before the bound, so nothing was cut"
    assert "+spec line" in paid and sidecar_rel not in paid


def test_leakcheck(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Criterion 20. Planted fault: a known leak placed inside an evidence sidecar is missed.
    (tmp_path / "home").mkdir()
    for name, value in {
        "HOME": str(tmp_path / "home"),
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CEILING_DIRECTORIES": str(tmp_path),
    }.items():
        monkeypatch.setenv(name, value)
    root = tmp_path / "repo"
    root.mkdir()

    def git(*args: str) -> None:
        subprocess.run(
            ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *args],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        )

    git("init", "--quiet", "--initial-branch=main")
    folder = root / "plans" / "changes" / "demo"
    folder.mkdir(parents=True)
    (folder / "research.md").write_text("# Research\n\nharmless\n", encoding="utf-8")
    git("add", "-A")
    git("commit", "--quiet", "-m", "seed")
    sidecar = folder / "research-evidence" / f"{RUN}.md"
    sidecar.parent.mkdir()
    sidecar.write_text("# evidence\n\nharmless too\n", encoding="utf-8")
    denylist = tmp_path / "denylist.txt"
    denylist.write_text("planted = LEAKMARK-[0-9]{6}\n", encoding="utf-8")
    assert leakcheck.check("demo", denylist, root, ()).verdict.exit_code() == CLEAN
    sidecar.write_text(f"audit note {LEAKMARK}\n", encoding="utf-8")
    found = leakcheck.check("demo", denylist, root, ())
    assert found.verdict.exit_code() == BLOCKED
    assert f"research-evidence/{RUN}.md" in found.verdict.render(), "the sidecar is scanned and named"


def test_generated_attribute() -> None:
    # Criterion 21. Planted fault: an evidence path form lacks the generated attribute on GitHub.
    rules = (REPO_ROOT / ".gitattributes").read_text(encoding="utf-8")
    assert "plans/changes/*/research-evidence/*.md linguist-generated" in rules
    assert "plans/changes/archive/*/research-evidence/*.md linguist-generated" in rules


def test_sidecar_header() -> None:
    # Criterion 22. Planted fault: the registry rejects the sidecar header or the provenance differs.
    front = research_records.sidecar_frontmatter(f"Research evidence {RUN}", "demo-1", DAY, "stage2-research-swarm")
    matched = research_records.FRONTMATTER.match(front)
    assert matched
    header = yaml.safe_load(matched.group(1))
    for field in plans_registry.REQUIRED:
        assert field in header, field
    assert header["provenance"] == "ai-drafted-reviewed"
    assert header["status"] == "draft" and header["implementation_status"] == "none"
    assert header["produced_by"] == {"kind": "llm-session", "name": "stage2-research-swarm", "version": DAY}
    assert header["review"] == {"status": "pending", "approved_by": None, "approved_at": None}
    # YAML reads an unquoted day as a date; the registry's other artefacts write theirs the same way.
    assert [str(header[name]) for name in ("date", "last_reviewed", "updated")] == [DAY] * 3
    assert research_census.metadata_problems(header, matched.group(1)) == []


# ---------------------------------------------------------------------------
# criteria 23-24: mixed citations and the not-completed count
# ---------------------------------------------------------------------------


def test_mixed_claim_citations() -> None:
    # Criterion 23. Planted fault: an unknown id is not named, known evidence is lost, or the marker lies.
    known = f"{RUN}/1/seat-a/C1"
    unknown = f"{RUN}/2/seat-b/C1"
    reports = [claim_report(known, [{"citation": "src/app.py::value", "kind": "local", "supported": True}])]
    fact = f"one seat holds it ({known}); another names {unknown}"
    text = stage2_research_run.render_synthesis(judge([fact]), reports, {"items": []}, RUN)
    assert f"  unknown claim {unknown}" in text
    assert f"  claim {known}" in text
    assert "  evidence: src/app.py::value · local · supported" in text
    assert "(no claim cited)" not in text


def test_not_completed_slots() -> None:
    # Criterion 24. Planted fault: cancelled or never-started slots drop out, or optional seats count.
    slots = [
        {"slot_id": "topics-2-1", "required": True, "outcome": "failed", "started": True},
        {"slot_id": "topics-3-1", "required": True, "outcome": "cancelled"},
        {"slot_id": "topics-4-1", "required": True, "outcome": "refused"},
        {"slot_id": "topics-1-1", "required": True, "outcome": "ok"},
        {"slot_id": "alpha-free", "required": False, "outcome": "cancelled"},
        {"slot_id": "topics-5-1", "required": True, "outcome": "failed", "started": True},
        {"slot_id": "topics-5-1-x", "required": True, "outcome": "ok", "substitutes": "topics-5-1"},
        {"slot_id": "topics-6-1", "required": True, "outcome": "failed"},
        {"slot_id": "topics-6-1-correction", "required": True, "outcome": "ok", "corrects": "topics-6-1"},
    ]
    assert stage2_research_run.not_completed_count(slots) == 3
    line = stage2_research_run.status_line("a" * 32, "incomplete - required topic slots did not finish", slots)
    assert "\n" not in line
    assert "failed slots: topics-2-1 failed, topics-4-1 refused" in line, "cancelled counts but is not a failure"
    assert "not completed: 3 required slots." in line


# ---------------------------------------------------------------------------
# criteria 25-28: index regeneration, resume tolerances, orphan recovery, citations
# ---------------------------------------------------------------------------


def test_publication_regenerates_index(sworld: SwarmWorld) -> None:
    # Criterion 25. Planted fault: publication leaves the generated plans index stale.
    (sworld.root / "plans" / "INDEX.md").write_text("stale\n", encoding="utf-8")
    sworld.complete()
    assert sworld.run() == 0
    index = sworld.root / "plans" / "INDEX.md"
    assert index.read_bytes() == plans_registry.render_index(sworld.root).encode("utf-8")
    assert index.read_text(encoding="utf-8") != "stale\n"


def test_resume_after_index_and_header_updates(sworld: SwarmWorld) -> None:
    # Criterion 26. Planted fault: regenerating the index or restamping a header repeats valid work.
    sworld.complete(**{"repository:2:mimo-v2.6-pro": [{"stdout": "not json at all"}]})
    assert sworld.run() == 1
    first = manifest_of(sworld)
    sidecar = evidence_dir(sworld) / f"{first['run_id']}.md"
    data = sidecar.read_text(encoding="utf-8")
    updated = re.search(r"(?m)^updated: (.*)$", data)
    assert updated is not None
    replacement = "2026-12-06" if updated.group(1) != "2026-12-06" else "2026-12-07"
    patched = re.sub(r"(?m)^updated: .*$", f"updated: {replacement}", data, count=1)
    assert patched != data
    sidecar.write_text(patched, encoding="utf-8")
    (sworld.root / "plans" / "INDEX.md").write_text("stale\n", encoding="utf-8")
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 0
    relaunched = sorted((c["topic"], c["model"]) for c in sworld.calls("repository"))
    assert relaunched == [(2, "mimo-v2.6-pro")], "index or header updates alone repeat no valid work"


def test_orphan_reference_is_restored(sworld: SwarmWorld, capsys: pytest.CaptureFixture[str]) -> None:
    # Criterion 27. Planted fault: an interrupted publication blocks recovery, deletes, or restores silently.
    sworld.complete(**{"repository:2:mimo-v2.6-pro": [{"stdout": "not json at all"}]})
    assert sworld.run() == 1
    first = manifest_of(sworld)
    first_run = first["run_id"]
    sidecar = evidence_dir(sworld) / f"{first_run}.md"
    assert sidecar.is_file()
    published = sworld.research.read_text(encoding="utf-8")
    # The prepared file an interrupted publication left: BLOCK takes the separator line with the envelope.
    prepared = stage2_research_run.BLOCK.sub("", published)
    assert "<!-- research-swarm/v2" not in prepared, "the interrupted file carries no publication yet"
    sworld.research.write_text(prepared, encoding="utf-8")
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 0
    out = capsys.readouterr().out
    assert f"restored the missing reference to research-evidence/{first_run}.md" in out, out[-2000:]
    assert "nothing was deleted" in out
    assert sidecar.is_file(), "recovery deletes nothing"
    research = sworld.research.read_text(encoding="utf-8")
    assert f"evidence: research-evidence/{first_run}.md" in research, "the reference came back"
    relaunched = sorted((c["topic"], c["model"]) for c in sworld.calls("repository"))
    assert relaunched == [(2, "mimo-v2.6-pro")], "the restored publication keeps its reuse"


def test_journal_citation_exemption(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Criterion 28. Planted fault: an exempt citation in a sidecar or a synthesis envelope fails provenance.
    monkeypatch.chdir(tmp_path)
    citation = "docs/journal/handover/morning-notes"
    folder = Path("plans") / "changes" / "demo"
    (folder / research_records.EVIDENCE_DIR).mkdir(parents=True)
    data, digest = sidecar_bytes(RUN, run_text(RUN))
    (folder / research_records.EVIDENCE_DIR / f"{RUN}.md").write_bytes(data)
    synthesis = "### Synthesis\n\n#### Supported facts\n- the record " + citation + " says so\n  (no claim cited)"
    slim = slim_text(RUN, digest, synthesis=synthesis)
    research = folder / "research.md"
    text = f"# Research\n\nbefore {citation} inside prose\n\n{slim}\n"
    research.write_text(text, encoding="utf-8")
    hits = _file_matches(research, text)
    assert len(hits) == 1 and citation in hits[0].group(0), "the prose hit stays; the synthesis citation is exempt"
    envelope = run_text(RUN, extra_blocks=(f"the record {citation} inside the envelope",))
    nested, _ = sidecar_bytes(RUN, envelope)
    second = Path("plans") / "changes" / "second" / research_records.EVIDENCE_DIR
    second.mkdir(parents=True)
    (second / f"{RUN}.md").write_bytes(nested)
    sidecar_text = nested.decode("utf-8")
    assert _file_matches(second / f"{RUN}.md", sidecar_text) == [], "the sidecar envelope's citation is exempt"
    plain = tmp_path / "notes.md"
    plain.write_text(envelope, encoding="utf-8")
    assert len(_file_matches(plain, envelope)) == 1, "the same envelope outside a change's research is not exempt"


def test_repair_failed_outcomes() -> None:
    slots = [
        {"slot_id": name, "required": True, "outcome": outcome, "started": True}
        for name, outcome in (("timeout", "timed-out"), ("invalid", "invalid-report"))
    ]
    assert stage2_research_run.failed_slot_names(slots) == ["invalid failed", "timeout failed"]


def test_repair_reference_line_endings() -> None:
    line = research_records.reference_line(f"research-evidence/{RUN}.md", "a" * 64)
    for ending in ("\n", "\r\n", "\r"):
        assert len(research_records.reference_lines(line + ending)) == 1


def test_repair_sidecar_invalid_utf8(tmp_path: Path) -> None:
    folder, _ = write_publication(tmp_path, RUN)
    body = run_text(RUN).encode() + b"\xff"
    front = research_records.sidecar_frontmatter("Evidence", "demo-1", DAY, "stage2-research-swarm")
    (folder / research_records.EVIDENCE_DIR / f"{RUN}.md").write_bytes(front.encode() + body)
    import hashlib

    slim = slim_text(RUN, hashlib.sha256(body).hexdigest())
    envelope = research_records.parse_envelopes(slim, "test")[0]
    with pytest.raises(research_records.EvidenceProblem, match="UTF-8"):
        research_records.read_sidecar(envelope, folder, "test")


def test_repair_sidecars_preserve_bytes() -> None:
    rules = (REPO_ROOT / ".gitattributes").read_text().splitlines()
    for path in ("plans/changes/*/research-evidence/*.md", "plans/changes/archive/*/research-evidence/*.md"):
        assert any(line.startswith(path + " ") and "-text" in line.split() for line in rules)


def test_repair_orphan_without_research(tmp_path: Path) -> None:
    folder, _ = write_publication(tmp_path, RUN)
    (folder / "research.md").unlink(missing_ok=True)
    with pytest.raises(gate.CannotMeasure, match=RUN):
        gate.check_change(folder, "test")


def demo_folder(world: SwarmWorld) -> Path:
    return world.root / "plans" / "changes" / "demo"


def test_repair_interrupted_complete_publication_is_recovered(
    sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # L1-1. Planted fault: recovery looks for the stored run before the store settles the staging an
    # interrupted complete publication left, so the sidecar stays an orphan for good.
    class Killed(BaseException):
        pass

    def killed(*_args: object, **_kwargs: object) -> None:
        raise Killed

    with monkeypatch.context() as patch:
        patch.setattr(stage2, "publish_research", killed)
        # A killed process never restores the staging it made; only the in-process failure path does.
        patch.setattr(stage2_research_store.Store, "restore_clear", lambda _self, _staging: None)
        sworld.complete()
        with contextlib.suppress(Killed):
            sworld.run()
    sidecars = sorted(evidence_dir(sworld).glob("*.md"))
    assert len(sidecars) == 1, "the sidecar was written before the kill"
    first_run = sidecars[0].stem
    staged = [p for p in store_dir(sworld).iterdir() if p.name.startswith(stage2_research_store.DISCARD_PREFIX)]
    assert staged, "the clearing moved the complete run aside before the kill"
    capsys.readouterr()
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 0
    out = capsys.readouterr().out
    assert f"restored the missing reference to research-evidence/{first_run}.md" in out, out[-2000:]
    research = sworld.research.read_text(encoding="utf-8")
    own = [e for e in research_records.parse_envelopes(research, "t") if e.run_id == first_run]
    assert own and "### Synthesis" in own[0].text, "the stored complete publication returned, not a stub"
    assert research_records.orphan_sidecars(research, demo_folder(sworld)) == []


def test_repair_reference_rebuilt_from_sidecar(sworld: SwarmWorld, capsys: pytest.CaptureFixture[str]) -> None:
    # L1-2, L1-7, L1-13. Planted fault: a sidecar no stored run explains is only reported and left
    # unreferenced, or a lost reference line comes back as a second envelope of the same run.
    sworld.complete()
    assert sworld.run() == 0
    assert [p for p in store_dir(sworld).iterdir() if p.name != ".lock"] == [], "the store was cleared"
    research = sworld.research.read_text(encoding="utf-8")
    first = research_records.parse_envelopes(research, "t")[0]
    ref = research_records.reference_lines(first.text)[0]
    line = research_records.reference_line(ref.path, ref.digest)
    # (b) only the reference line is lost; the run's envelope stays.
    sworld.research.write_text(research.replace(line + "\n\n", "", 1), encoding="utf-8")
    assert research_records.reference_lines(sworld.research.read_text(encoding="utf-8")) == []
    capsys.readouterr()
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 0
    out = capsys.readouterr().out
    assert f"restored the missing reference to {ref.path}" in out, out[-2000:]
    text = sworld.research.read_text(encoding="utf-8")
    folder = demo_folder(sworld)
    ids = [run.run_id for run in gate.parse_text(text, "t", folder=folder)]
    assert len(ids) == len(set(ids)) == 2 and first.run_id in ids, "the run id stands once"
    assert research_records.orphan_sidecars(text, folder) == []
    # (a) every envelope is lost and the store holds no run: the references are rebuilt from the sidecars.
    sworld.research.write_text(stage2_research_run.BLOCK.sub("", text), encoding="utf-8")
    capsys.readouterr()
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 0
    out = capsys.readouterr().out
    for run_id in ids:
        assert f"restored the missing reference to research-evidence/{run_id}.md" in out, out[-2000:]
    again = sworld.research.read_text(encoding="utf-8")
    assert research_records.orphan_sidecars(again, folder) == []
    measured = [run.run_id for run in gate.parse_text(again, "t", folder=folder)]
    assert set(ids) <= set(measured) and len(measured) == len(set(measured))
    assert all(path.is_file() for path in evidence_dir(sworld).glob("*.md")), "recovery deletes nothing"


def test_repair_reference_reader_has_no_dead_guard() -> None:
    # L1-10. Malformed references are now refused, while callers avoid redundant guards.
    with pytest.raises(research_records.EvidenceProblem, match="malformed evidence"):
        research_records.reference_lines("evidence: nonsense\r\n\x00 · sha256 zz")
    for method in (stage2_research_run.Run.recover_orphans, stage2_research_run.Run.verify_evidence):
        tree = ast.parse(textwrap.dedent(inspect.getsource(method)))
        for node in ast.walk(tree):
            if not isinstance(node, ast.Try):
                continue
            called = {
                call.func.attr
                for statement in node.body
                for call in ast.walk(statement)
                if isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute)
            }
            assert "reference_lines" not in called, f"{method.__name__} has a redundant reference_lines guard"


def test_repair_index_failure_is_reported(
    sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # L1-11, L1-14. Planted fault: an index failure after publication escapes, so a published complete
    # run is treated as failed and the stale index goes unreported.
    def broken(_root: object = None) -> str:
        raise RuntimeError("registry unreadable")

    monkeypatch.setattr(plans_registry, "render_index", broken)
    sworld.complete()
    try:
        code = sworld.run()
    except RuntimeError as error:
        pytest.fail(f"an index failure after the publication escaped the run: {error}")
    assert code == 0, "the published complete run keeps its outcome"
    err = capsys.readouterr().err
    assert "plans/INDEX.md could not be regenerated" in err and "registry unreadable" in err, err[-2000:]
    assert "### Synthesis" in sworld.research.read_text(encoding="utf-8")
    assert [p for p in store_dir(sworld).iterdir() if p.name != ".lock"] == [], "the store was settled"


def _archived_or_active_plan(change: str) -> Path:
    """A change's plan: in its active folder, or in its one archived copy (closed changes are archived)."""
    active = REPO_ROOT / "plans" / "changes" / change / "plan.md"
    if active.is_file():
        return active
    (archived,) = sorted((REPO_ROOT / "plans" / "changes" / "archive").glob(f"*-{change}/plan.md"))
    return archived


def test_repair_plan_names_the_changed_tests() -> None:
    # L1-12. Planted fault: the plan's verification command names test files the change never touched and
    # omits the ones that exercise the evidence sidecar.
    plan = _archived_or_active_plan("research-synthesis").read_text(encoding="utf-8")
    command = next(line for line in plan.splitlines() if "-m pytest" in line)
    named = set(re.findall(r"tests/test_[a-z0-9_]+\.py", command))
    marker = re.compile(r"research_records|research-evidence|evidence sidecar")
    touching = {
        f"tests/{path.name}"
        for path in (REPO_ROOT / "tests").glob("test_*.py")
        if marker.search(path.read_text(encoding="utf-8"))
    }
    assert touching <= named, f"not in the verification command: {sorted(touching - named)}"
    assert named <= touching, f"named but not exercising the change: {sorted(named - touching)}"
    step = next(line for line in plan.splitlines() if line.startswith("4. "))
    assert set(re.findall(r"tests/test_[a-z0-9_]+\.py", step)) == named


def test_repair_failed_rebinding_keeps_store_and_disk_in_step(
    sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch
) -> None:
    # L1-17, L2-2. Planted fault: after the clearing fails and the rebinding fails too, the reference names
    # bytes the sidecar does not hold, or the sidecar keeps the status of before the store failure while
    # research.md publishes the incomplete one.
    real = stage2_research_store.Store.set_append
    bound: list[dict] = []

    def second_fails(self: object, run_id: str, binding: dict) -> None:
        if binding.get("evidence"):
            if bound:
                raise stage2_research_store.StoreWriteError("disk full")
            bound.append(binding)
        real(self, run_id, binding)

    def broken_clear(_self: object) -> None:
        raise stage2_research_store.StoreWriteError("cannot clear the state store: EIO")

    monkeypatch.setattr(stage2_research_store.Store, "set_append", second_fails)
    monkeypatch.setattr(stage2_research_store.Store, "stage_clear", broken_clear)
    sworld.complete()
    assert sworld.run() == 1
    assert len(bound) == 1, "the first binding held"
    path, _digest, _append = stage2_research_snapshot.stored_evidence(bound[0])
    data = (sworld.root / path).read_bytes()
    research = sworld.research.read_text(encoding="utf-8")
    assert research_records.reference_lines(research)[0].digest == research_records.envelope_digest(data)
    published = published_status_line(research)
    assert "state-store-unwritable" in published
    sidecar_status = status_of(published_status_line(research_records.envelope_bytes(data).decode("utf-8")))
    assert sidecar_status == status_of(published), "the evidence and the publication name one status"
    assert "status: complete" not in research_records.envelope_bytes(data).decode("utf-8").split("### Audit")[-1]


def test_repair_unlistable_evidence_directory(tmp_path: Path) -> None:
    # L1-19. Planted fault: an evidence directory that cannot be listed reads as "no orphan".
    folder = tmp_path / "demo"
    folder.mkdir()
    (folder / "research.md").write_text(SEED, encoding="utf-8")
    (folder / research_records.EVIDENCE_DIR).write_text("not a directory", encoding="utf-8")
    try:
        found = research_records.orphan_sidecars(SEED, folder)
    except research_records.EvidenceProblem as error:
        assert "cannot be listed" in str(error)
    else:
        pytest.fail(f"an unlistable evidence directory read as {found}")
    with pytest.raises(gate.CannotMeasure, match="cannot be listed"):
        gate.check_change(folder, "t")


def test_repair_census_refuses_what_the_reader_refuses(tmp_path: Path) -> None:
    # L1-21. Planted fault: the census falls back to its own marker regex and attributes a publication
    # the shared reader refuses.
    nested = "\n".join(
        [
            f"<!-- research-swarm/v2 run {RUN} -->",
            f"## Research swarm — {DAY}",
            f"<!-- research-swarm/v2 run {OTHER_RUN} -->",
            "<!-- /research-swarm/v2 -->",
            "",
        ]
    )
    try:
        attributed = research_census.publication_evidence(nested)
    except ValueError as error:
        assert "evidence reader" in str(error)
    else:
        pytest.fail(f"the census attributed a publication the reader refuses: {attributed}")
    folder, slim = write_publication(tmp_path, RUN)
    sidecar = folder / research_records.EVIDENCE_DIR / f"{RUN}.md"
    sidecar.write_bytes(sidecar.read_bytes() + b"x")
    with pytest.raises(ValueError, match="digest"):
        research_census.publication_evidence(slim, folder)


def test_repair_evidence_write_failure_is_named(
    sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # L1-22. Planted fault: a failed sidecar write is published under the state store's unwritable reason.
    def broken(_self: object, _text: str) -> tuple[str, str]:
        raise OSError("evidence disk full")

    monkeypatch.setattr(stage2_research_run.Run, "write_evidence", broken)
    sworld.complete()
    assert sworld.run() == 1
    assert "evidence disk full" in capsys.readouterr().err
    assert "<!-- research-swarm/v2 run " not in sworld.research.read_text(encoding="utf-8")


def test_repair_cr_reference_and_fence_preserve_text() -> None:
    forged = f"fact\revidence: research-evidence/{OTHER_RUN}.md · sha256 {'0' * 64}\r```python"
    rendered = stage2_research_run.render_synthesis(judge([forged]), [], {"items": []}, RUN)
    envelope = research_records.parse_envelopes(slim_text(RUN, "0" * 64, synthesis=rendered), "t")[0]
    assert len(research_records.reference_lines(envelope.text)) == 1
    assert r"\```python" in rendered


def test_repair_prose_reference_does_not_hide_orphan(tmp_path: Path) -> None:
    folder, slim = write_publication(tmp_path, RUN)
    ref = research_records.reference_lines(slim)[0]
    prose = research_records.reference_line(ref.path, ref.digest)
    assert ref.path in research_records.orphan_sidecars(prose, folder)
    # L2-10: an explorer's answer is quoted, so its prose cannot carry a reference line either.
    answer = f"finding\n{prose}\r{prose}\nend"
    assert research_records.reference_lines(answer), "the forged lines match before quoting"
    assert research_records.reference_lines(stage2.quote_research_records(answer)) == []


def kill_publication(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> str:
    """Run a complete swarm whose process dies inside publish_research; returns the orphaned run id."""

    class Killed(BaseException):
        pass

    def killed(*_args: object, **_kwargs: object) -> None:
        raise Killed

    with monkeypatch.context() as patch:
        patch.setattr(stage2, "publish_research", killed)
        patch.setattr(stage2_research_store.Store, "restore_clear", lambda _self, _staging: None)
        sworld.complete()
        with contextlib.suppress(Killed):
            sworld.run()
    return sorted(evidence_dir(sworld).glob("*.md"))[0].stem


def test_repair_carriage_return_forged_reference_is_inert() -> None:
    # L2-1. Planted fault: a bare carriage return in model text opens a second reference line.
    forged = f"fact\revidence: research-evidence/{OTHER_RUN}.md · sha256 {'0' * 64}"
    rendered = stage2_research_run.render_synthesis(judge([forged], gaps=[forged]), [], {"items": []}, RUN)
    assert not any(line.startswith("evidence: ") for line in research_records.lines(rendered)), (
        "no rendered line starts a reference"
    )
    envelope = research_records.parse_envelopes(slim_text(RUN, "0" * 64, synthesis=rendered), "t")[0]
    assert len(research_records.reference_lines(envelope.text)) == 1


def test_repair_recovery_regenerates_the_index(
    sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # L2-3. Planted fault: a recovery that ends a restored run leaves plans/INDEX.md stale.
    kill_publication(sworld, monkeypatch)
    capsys.readouterr()
    index = sworld.root / "plans" / "INDEX.md"
    index.write_text("stale\n", encoding="utf-8")
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 0
    assert "restored the missing reference" in capsys.readouterr().out
    assert index.read_bytes() == plans_registry.render_index(sworld.root).encode("utf-8")


def test_repair_recovered_complete_run_keeps_its_synthesis(
    sworld: SwarmWorld, capsys: pytest.CaptureFixture[str]
) -> None:
    # L2-4. Planted fault: a complete run recovered from its sidecar alone loses its synthesis.
    sworld.complete()
    assert sworld.run() == 0
    research = sworld.research.read_text(encoding="utf-8")
    first = research_records.parse_envelopes(research, "t")[0]
    sworld.research.write_text(stage2_research_run.BLOCK.sub("", research), encoding="utf-8")
    capsys.readouterr()
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 0
    assert f"restored the missing reference to research-evidence/{first.run_id}.md" in capsys.readouterr().out
    again = sworld.research.read_text(encoding="utf-8")
    restored = next(e for e in research_records.parse_envelopes(again, "t") if e.run_id == first.run_id)
    assert "### Synthesis" in restored.text and "#### Supported facts" in restored.text
    assert "#### Comparisons" in restored.text


def test_repair_runner_reads_sidecars_through_the_shared_reader(
    sworld: SwarmWorld, capsys: pytest.CaptureFixture[str]
) -> None:
    # L2-5. Planted fault: the runner checks only the digest, so a structurally invalid sidecar starts paid calls.
    sworld.complete()
    assert sworld.run() == 0
    research = sworld.research.read_text(encoding="utf-8")
    ref = research_records.reference_lines(research)[0]
    sidecar = sworld.research.parent / ref.path
    data = sidecar.read_bytes()
    body = research_records.envelope_bytes(data)
    doubled = body + b"\n" + body
    sidecar.write_bytes(data[: len(data) - len(body)] + doubled)
    new_digest = hashlib.sha256(doubled).hexdigest()
    sworld.research.write_text(research.replace(ref.digest, new_digest), encoding="utf-8")
    capsys.readouterr()
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    assert sworld.run() == 1, "the gate would refuse this publication, so the runner stops"
    assert sworld.calls() == [], "no model call starts on a sidecar the shared reader refuses"
    assert "exactly one expected" in capsys.readouterr().err


def test_repair_store_decides_publication_through_the_reader(tmp_path: Path) -> None:
    # L2-6. Planted fault: the store counts any run marker as a publication, even one the reader refuses.
    folder, slim = write_publication(tmp_path, RUN)
    sidecar = folder / research_records.EVIDENCE_DIR / f"{RUN}.md"
    saved = sidecar.read_bytes()
    sidecar.unlink()
    store = stage2_research_store.Store(tmp_path / "store")

    def stage() -> None:
        shutil.rmtree(store.directory / RUN, ignore_errors=True)
        (store.directory / f"{stage2_research_store.DISCARD_PREFIX}x" / RUN).mkdir(parents=True, exist_ok=True)

    stage()
    store.recover_staged(slim, folder)
    assert (store.directory / RUN).is_dir(), "an envelope whose sidecar is missing is no publication"
    sidecar.write_bytes(saved)
    stage()
    store.recover_staged(slim, folder)
    assert not (store.directory / RUN).exists(), "a publication the reader accepts clears the staged run"


def test_repair_synthesis_renders_only_the_named_sections() -> None:
    # L2-7. Planted fault: sections criterion 1 never names (assumptions, applicability) reach research.md.
    text = stage2_research_run.render_synthesis(
        judge(["fact"], assumptions=["assumed"], applicability=["applies"]), [], {"items": []}, RUN
    )
    assert "#### Assumptions" not in text and "#### Applicability" not in text
    assert "assumed" not in text and "applies" not in text
    for title in ("Supported facts", "Gaps", "Disagreements", "Open handoff items", "Comparisons"):
        assert f"#### {title}" in text, title


def test_repair_empty_categories_read_as_empty() -> None:
    # L2-9. Planted fault: an empty category vanishes, so it reads like a render that lost it.
    text = stage2_research_run.render_synthesis(judge([]), [], {"items": []}, RUN)
    for title in ("Supported facts", "Gaps", "Human questions", "Disagreements", "Open handoff items"):
        section = text.split(f"#### {title}", 1)[1].split("\n\n####", 1)[0]
        assert "- none" in section, title


def test_repair_fence_escape_keeps_the_fence_text() -> None:
    # L2-8. Planted fault: the escape drops the fence characters it was asked to neutralise.
    assert stage2_research_run.inert("```python\ncode\n```") == "\\```python\ncode\n\\```"


def test_repair_summary_does_not_rebuild_the_manifest(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    # L2-12. Planted fault: the slot rows are reached through manifest_record under a status that is no run status.
    real = stage2_research_run.Run.manifest_record
    seen: list[str] = []

    def recording(self: object, status: str) -> dict:
        seen.append(status)
        return real(self, status)

    monkeypatch.setattr(stage2_research_run.Run, "manifest_record", recording)
    sworld.complete(**{"repository:3:deepseek-v4.1-flash": [{"exit": 5, "stdout": "half"}]})
    assert sworld.run() == 1
    assert seen, "the manifest record was built"
    assert all(status.startswith(("complete", "incomplete")) for status in seen), seen
    assert "failed slots: topics-3-1 failed" in published_status_line(sworld.research.read_text(encoding="utf-8"))


def test_repair_runner_stamps_its_sidecar(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    # L2-11. Planted fault: the sidecar keeps the publication day's header, so a run across midnight fails
    # the frontmatter-current gate.
    real = research_records.sidecar_frontmatter

    def old_header(title: str, bead: str, _day: str, producer: str) -> str:
        return real(title, bead, "2020-01-01", producer)

    monkeypatch.setattr(research_records, "sidecar_frontmatter", old_header)
    sworld.complete()
    assert sworld.run() == 0
    sidecar = sorted(evidence_dir(sworld).glob("*.md"))[0].read_text(encoding="utf-8")
    research = sworld.research.read_text(encoding="utf-8")
    on_research = re.search(r"(?m)^updated: (.*)$", research)
    on_sidecar = re.search(r"(?m)^updated: (.*)$", sidecar)
    assert on_research is not None and on_sidecar is not None
    assert on_sidecar.group(1) == on_research.group(1), "the sidecar is stamped like research.md"


def test_evidence_entries_retain_all_fields() -> None:
    claim = f"{RUN}/1/seat-a/C1"
    entries = [
        {
            "citation": "https://example.com",
            "kind": "page",
            "supported": True,
            "excerpt": "a page excerpt",
            "truncated": False,
        },
        {"citation": "missing", "supported": False, "reason": "not found"},
    ]
    text = stage2_research_run.render_synthesis(
        judge([f"fact ({claim})"]), [claim_report(claim, entries)], {"items": []}, RUN
    )
    assert '"excerpt": "a page excerpt"' in text
    assert '"truncated": false' in text
    assert '"reason": "not found"' in text


def test_sidecar_symlink_outside_evidence_refused(tmp_path: Path) -> None:
    folder, slim = write_publication(tmp_path, RUN)
    sidecar = folder / research_records.EVIDENCE_DIR / f"{RUN}.md"
    outside = tmp_path / "outside.md"
    outside.write_bytes(sidecar.read_bytes())
    sidecar.unlink()
    sidecar.symlink_to(outside)
    envelope = research_records.parse_envelopes(slim, "test")[0]
    try:
        research_records.read_sidecar(envelope, folder, "test")
    except research_records.EvidenceProblem as error:
        assert "outside" in str(error)
    else:
        pytest.fail("a symlink outside the evidence directory must be refused")


def test_census_uses_evidence_envelope_day(tmp_path: Path) -> None:
    evidence_day = "2026-12-01"
    original = run_text(RUN).replace("\n", f"\n## Research swarm — {evidence_day}\n", 1)
    folder, slim = write_publication(tmp_path, RUN, envelope_text=original)
    slim = re.sub(research_census.SWARM_DAY, "## Research swarm — 2030-01-02", slim)
    assert research_census.publication_evidence(slim, folder) == ("stage2-research-swarm", evidence_day)


def test_repair_unknown_claim_beyond_seven() -> None:
    known = f"{RUN}/1/seat-a/C1"
    unknown = f"{RUN}/1/seat-a/C8"
    reports = [claim_report(known, [{"citation": "source", "supported": True}])]
    text = stage2_research_run.render_synthesis(judge([f"fact {known} and {unknown}"]), reports, {"items": []}, RUN)
    assert f"unknown claim {unknown}" in text
    assert "evidence: source" in text
    assert "no claim cited" not in text


def test_repair_malformed_reference_refused_by_census(tmp_path: Path) -> None:
    folder, slim = write_publication(tmp_path, RUN)
    ref = research_records.reference_lines(slim)[0]
    malformed = slim.replace(ref.digest, "g" + ref.digest[1:])
    (folder / ref.path).unlink()
    with pytest.raises(ValueError, match="evidence"):
        research_census.publication_evidence(malformed, folder)
    with pytest.raises(research_records.EvidenceProblem, match="evidence"):
        research_records.reference_lines(malformed)


def test_runner_refuses_duplicate_evidence(sworld: SwarmWorld, capsys: pytest.CaptureFixture[str]) -> None:
    # P6-8: two publications of the same sidecar must stop before any model call.
    sworld.complete()
    assert sworld.run() == 0
    research = sworld.research.read_text(encoding="utf-8")
    envelope = research_records.parse_envelopes(research, "research.md")[0]
    sworld.research.write_text(research + "\n" + envelope.text + "\n", encoding="utf-8")
    with pytest.raises(gate.CannotMeasure, match="already references"):
        gate.parse_text(sworld.research.read_text(encoding="utf-8"), "research.md", folder=demo_folder(sworld))
    sworld.complete()
    (sworld.bin / "calls.jsonl").unlink()
    capsys.readouterr()
    assert sworld.run() == 1, "duplicate evidence must stop the runner"
    assert sworld.calls() == [], "no model call starts on duplicated evidence"
    assert "already references" in capsys.readouterr().err


def test_recovery_rebuilds_incomplete_summary(sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch) -> None:
    sworld.complete(**{"repository:3:deepseek-v4.1-flash": [{"exit": 5, "stdout": "half"}]})
    assert sworld.run() == 1
    published = sworld.research.read_text(encoding="utf-8")
    envelope = research_records.parse_envelopes(published, "research.md")[0]
    ref = research_records.reference_lines(envelope.text)[0]
    prepared = stage2_research_run.BLOCK.sub("", published)
    run = object.__new__(stage2_research_run.Run)
    run.research_rel = "research.md"
    monkeypatch.setattr(run, "stored_reference", lambda _path: None)
    restored = run.restored_research(prepared, demo_folder(sworld), ref.path)
    assert restored is not None
    summary = published_status_line(restored.decode())
    assert "failed slots: topics-3-1 failed" in summary
    assert "not completed: 2 required slots" in summary
    assert ref.path in summary and ref.digest in summary


def test_census_refuses_duplicate_sidecar_reference(tmp_path: Path) -> None:
    folder, slim = write_publication(tmp_path, RUN)
    with pytest.raises(ValueError, match="already references"):
        research_census.publication_evidence(slim + "\n" + slim, folder)


def test_cr_malformed_reference_reader() -> None:
    line = research_records.reference_line(f"research-evidence/{RUN}.md", "a" * 64)
    text = "before\r" + line.replace("a" * 64, "g" + "a" * 63) + "\rafter"
    with pytest.raises(research_records.EvidenceProblem, match="malformed evidence"):
        research_records.reference_lines(text)


def test_cr_malformed_reference_census(tmp_path: Path) -> None:
    folder, slim = write_publication(tmp_path, RUN)
    ref = research_records.reference_lines(slim)[0]
    malformed = slim.replace(ref.digest, "g" + ref.digest[1:]).replace("\n", "\r")
    with pytest.raises(ValueError, match="malformed evidence"):
        research_census.publication_evidence(malformed, folder)


def test_cr_malformed_reference_runner(tmp_path: Path) -> None:
    folder, slim = write_publication(tmp_path, RUN)
    ref = research_records.reference_lines(slim)[0]
    malformed = slim.replace(ref.digest, "g" + ref.digest[1:]).replace("\n", "\r")
    run = object.__new__(stage2_research_run.Run)
    run.research_bytes = malformed.encode()
    run.research_rel = "research.md"
    run.root = tmp_path
    run.folder_rel = str(folder.relative_to(tmp_path))
    with pytest.raises(research_records.EvidenceProblem, match="malformed evidence"):
        run.verify_evidence()


@pytest.mark.parametrize("consumer", ["reader", "handoff", "census", "runner"])
def test_repair_fenced_legacy_evidence_is_inert(tmp_path: Path, consumer: str) -> None:
    envelope = run_text(RUN).replace(
        "<!-- /research-swarm/v2 -->", "```text\nevidence: explanation\n```\n<!-- /research-swarm/v2 -->"
    )
    folder = tmp_path / "plans" / "changes" / "demo"
    folder.mkdir(parents=True)
    try:
        if consumer == "reader":
            assert research_records.reference_lines(envelope) == []
        elif consumer == "handoff":
            assert gate._parsed(envelope, "legacy", folder)
        elif consumer == "census":
            data, digest = sidecar_bytes(RUN, envelope)
            evidence = folder / research_records.EVIDENCE_DIR
            evidence.mkdir()
            (evidence / f"{RUN}.md").write_bytes(data)
            assert research_census.publication_evidence(slim_text(RUN, digest), folder)[0] == "stage2-research-swarm"
        else:
            run = stage2_research_run.Run(tmp_path, "demo", stage2, "bounded", {})
            run.research_bytes = envelope.encode()
            run.verify_evidence()
    except (research_records.EvidenceProblem, ValueError, stage2.CallFailed) as error:
        pytest.fail(f"fenced legacy content must not be a reference: {error}")


@pytest.mark.parametrize("damage", ["missing", "altered"])
def test_repair_recovery_checks_other_evidence(
    sworld: SwarmWorld, monkeypatch: pytest.MonkeyPatch, damage: str
) -> None:
    kill_publication(sworld, monkeypatch)
    missing = f"research-evidence/{OTHER_RUN}.md"
    if damage == "altered":
        data, _ = sidecar_bytes(OTHER_RUN, run_text(OTHER_RUN))
        (demo_folder(sworld) / missing).write_bytes(data)
    with sworld.research.open("a", encoding="utf-8") as out:
        out.write("\n" + slim_text(OTHER_RUN, "0" * 64) + "\n")
    sworld.complete()
    assert sworld.run() != 0, f"recovery must refuse {damage} {missing}"


def test_repair_orphan_preserves_stored_digest(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = tmp_path / "plans" / "changes" / "demo"
    evidence = folder / research_records.EVIDENCE_DIR
    evidence.mkdir(parents=True)
    data, original_digest = sidecar_bytes(RUN, run_text(RUN))
    path = f"research-evidence/{RUN}.md"
    (folder / path).write_bytes(data + b"altered\n")
    run = stage2_research_run.Run(tmp_path, "demo", stage2, "bounded", {})
    monkeypatch.setattr(run, "stored_reference", lambda _path: (original_digest, b"publication", {}))
    text = slim_text(RUN, original_digest).replace(research_records.reference_line(path, original_digest), "")
    try:
        run.restored_research(text, folder, path)
    except stage2.CallFailed as error:
        assert path in str(error)
    else:
        pytest.fail("recovery must refuse altered evidence with a stored digest")


@pytest.mark.parametrize("consumer", ["reader", "runner", "census", "handoff"])
def test_missing_sidecar_manifest_refused_by_every_consumer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, consumer: str
) -> None:
    envelope = re.sub(r"```research-swarm/v2 manifest\n.*?\n```", "", run_text(RUN), count=1, flags=re.S)
    folder, slim = write_publication(tmp_path, RUN, envelope_text=envelope)
    if consumer == "reader":
        publication = research_records.parse_envelopes(slim, "research.md")[0]
        with pytest.raises(research_records.EvidenceProblem, match="no manifest record"):
            research_records.read_sidecar(publication, folder, "research.md")
    elif consumer == "runner":
        run = object.__new__(stage2_research_run.Run)
        run.research_bytes = slim.encode()
        run.research_rel = "research.md"
        run.root = tmp_path
        run.folder_rel = str(folder.relative_to(tmp_path))
        run.runner = stage2
        with pytest.raises(stage2.CallFailed, match="no manifest record"):
            run.verify_evidence()
    elif consumer == "census":
        with pytest.raises(ValueError, match="no manifest record"):
            research_census.publication_evidence(slim, folder)
    else:
        built = []
        real_build = gate._build

        def observe_build(*args: object, **kwargs: object) -> object:
            built.append(True)
            return real_build(*args, **kwargs)

        monkeypatch.setattr(gate, "_build", observe_build)
        with pytest.raises(gate.CannotMeasure, match="no manifest record"):
            gate.parse_text(slim, "research.md", folder=folder)
        assert not built, "the shared reader must refuse malformed sidecars before the handoff builder"


@pytest.mark.parametrize("consumer", ["reader", "runner", "census", "handoff"])
@pytest.mark.parametrize("manifest", ["{invalid", '{"schema":"research-swarm/v2","schema":"research-swarm/v2"}', "{}"])
def test_invalid_sidecar_manifest_refused_by_every_consumer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, consumer: str, manifest: str
) -> None:
    envelope = re.sub(
        r"(?<=```research-swarm/v2 manifest\n).*?(?=\n```)", lambda _: manifest, run_text(RUN), count=1, flags=re.S
    )
    folder, slim = write_publication(tmp_path, RUN, envelope_text=envelope)
    if consumer == "reader":
        publication = research_records.parse_envelopes(slim, "research.md")[0]
        with pytest.raises(research_records.EvidenceProblem, match="manifest|JSON"):
            research_records.read_sidecar(publication, folder, "research.md")
    elif consumer == "runner":
        run = object.__new__(stage2_research_run.Run)
        run.research_bytes = slim.encode()
        run.research_rel = "research.md"
        run.root = tmp_path
        run.folder_rel = str(folder.relative_to(tmp_path))
        run.runner = stage2
        with pytest.raises(stage2.CallFailed, match="manifest|JSON"):
            run.verify_evidence()
    elif consumer == "census":
        with pytest.raises(ValueError, match="manifest|JSON"):
            research_census.publication_evidence(slim, folder)
    else:

        def unexpected_build(*_args: object, **_kwargs: object) -> object:
            pytest.fail("the shared reader must reject the manifest before the handoff builder")

        monkeypatch.setattr(gate, "_build", unexpected_build)
        with pytest.raises(gate.CannotMeasure, match="manifest|JSON"):
            gate.parse_text(slim, "research.md", folder=folder)


@pytest.mark.parametrize("consumer", ["reader", "handoff", "census", "runner"])
def test_mixed_publication_refused_by_shared_reader(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, consumer: str
) -> None:
    folder, slim = write_publication(tmp_path, RUN)
    record = re.search(r"```research-swarm/v2 manifest\n.*?\n```", run_text(RUN), re.S)
    assert record is not None
    mixed = slim.replace("<!-- /research-swarm/v2 -->", record.group() + "\n<!-- /research-swarm/v2 -->")
    seen = []
    real_reader = research_records.read_sidecar

    def observe(*args: object, **kwargs: object) -> object:
        seen.append(True)
        return real_reader(*args, **kwargs)

    monkeypatch.setattr(research_records, "read_sidecar", observe)
    try:
        if consumer == "reader":
            real_reader(research_records.parse_envelopes(mixed, "research.md")[0], folder, "research.md")
        elif consumer == "handoff":
            gate.parse_text(mixed, "research.md", folder=folder)
        elif consumer == "census":
            research_census.publication_evidence(mixed, folder)
        else:
            run = object.__new__(stage2_research_run.Run)
            run.research_bytes = mixed.encode()
            run.research_rel = "research.md"
            run.root = tmp_path
            run.folder_rel = str(folder.relative_to(tmp_path))
            run.runner = stage2
            run.verify_evidence()
    except (research_records.EvidenceProblem, gate.CannotMeasure, ValueError, stage2.CallFailed) as error:
        assert "inline records and an evidence reference" in str(error)
    else:
        pytest.fail(f"{consumer} must refuse mixed inline and referenced records")
    if consumer == "handoff":
        assert seen, "the handoff must delegate the mixed-publication verdict to the shared reader"
