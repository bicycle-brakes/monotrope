"""The reader of the adoption record (ADR 0014), its place in the kit, and the
record's place in provenance.yaml.

The reader is the one module that reads `decisions/adoption.yaml`; the gates
that exempt the changes begun before them ask it for their day by gate id.
"""

from __future__ import annotations

import os
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "kit"))
import adoption  # noqa: E402
import probe  # noqa: E402

RECORD = "decisions/adoption.yaml"


def _record(root: Path, text: str) -> None:
    (root / "decisions").mkdir(exist_ok=True)
    (root / RECORD).write_text(text, encoding="utf-8")


@pytest.mark.parametrize(
    "text",
    [
        None,  # the file does not exist
        "adopted: [",  # not valid YAML
        "- a\n- b\n",  # not a mapping
        "adopted:\n  interview-minimums: 2026-10-08\n",  # no schema_version
        "schema_version: 2\nadopted:\n  interview-minimums: 2026-10-08\n",
        "schema_version: '1'\nadopted:\n  interview-minimums: 2026-10-08\n",
        "schema_version: 1\nadopted:\n  interview-minimums: '2026-10-08'\n",  # a quoted day
        "schema_version: 1\nadopted:\n  other-gate: 2026-10-08\n",  # no day for the gate
        "schema_version: 1\n",  # no adopted mapping
        "schema_version: 1\nadopted:\n  interview-minimums: 2026-10-08\n  interview-minimums: 2026-10-09\n",
    ],
)
def test_the_reader_refuses_a_record_it_cannot_read(tmp_path: Path, text: str | None) -> None:
    if text is not None:
        _record(tmp_path, text)
    with pytest.raises(adoption.NotRecorded) as refused:
        adoption.adopted_on(tmp_path, "interview-minimums")
    assert RECORD in str(refused.value)
    assert "interview-minimums: YYYY-MM-DD" in str(refused.value)


def test_an_impossible_date_is_refused_with_the_remedy(tmp_path: Path) -> None:
    _record(tmp_path, "schema_version: 1\nadopted:\n  interview-minimums: 2026-02-30\n")
    with pytest.raises(adoption.NotRecorded) as refused:
        adoption.adopted_on(tmp_path, "interview-minimums")
    assert RECORD in str(refused.value)
    assert "interview-minimums: YYYY-MM-DD" in str(refused.value)


def test_an_absent_entry_is_none_and_a_present_invalid_one_refuses(tmp_path: Path) -> None:
    # The absent/invalid distinction the architectural minimum reads: absence
    # keeps the caller's older rule, a recorded day that cannot be read stops it.
    _record(tmp_path, "schema_version: 1\nadopted:\n  interview-minimums: 2026-10-08\n")
    assert adoption.adopted_or_absent(tmp_path, "interview-minimums-architectural") is None
    _record(
        tmp_path,
        "schema_version: 1\nadopted:\n"
        "  interview-minimums: 2026-10-08\n"
        "  interview-minimums-architectural: '2026-11-01'\n",
    )
    with pytest.raises(adoption.NotRecorded) as refused:
        adoption.adopted_or_absent(tmp_path, "interview-minimums-architectural")
    assert RECORD in str(refused.value)
    assert "interview-minimums-architectural: YYYY-MM-DD" in str(refused.value)
    _record(
        tmp_path,
        "schema_version: 1\nadopted:\n"
        "  interview-minimums: 2026-10-08\n"
        "  interview-minimums-architectural: 2026-11-01\n",
    )
    assert adoption.adopted_or_absent(tmp_path, "interview-minimums-architectural") == date(2026, 11, 1)


def test_an_unreadable_record_raises_for_the_absent_aware_reader_too(tmp_path: Path) -> None:
    # Absence of an entry is decided only on a record that reads: a missing
    # file and a broken one are refusals, never a silent None.
    with pytest.raises(adoption.NotRecorded):
        adoption.adopted_or_absent(tmp_path, "interview-minimums-architectural")
    _record(tmp_path, "adopted: [")
    with pytest.raises(adoption.NotRecorded):
        adoption.adopted_or_absent(tmp_path, "interview-minimums-architectural")
    _record(tmp_path, "schema_version: 1\nadopted:\n  interview-minimums-architectural: 2026-02-30\n")
    with pytest.raises(adoption.NotRecorded):
        adoption.adopted_or_absent(tmp_path, "interview-minimums-architectural")


def test_the_reader_returns_each_gates_own_day(tmp_path: Path) -> None:
    _record(
        tmp_path,
        "schema_version: 1\nadopted:\n  interview-minimums: 2026-10-08\n  criterion-ledger: 2026-10-11\n",
    )
    assert adoption.adopted_on(tmp_path, "interview-minimums") == date(2026, 10, 8)
    assert adoption.adopted_on(tmp_path, "criterion-ledger") == date(2026, 10, 11)
    with pytest.raises(adoption.NotRecorded):
        adoption.adopted_on(tmp_path, "a-third-gate")


def test_the_gate_and_its_reader_travel_and_the_record_stays() -> None:
    for path in (
        "scripts/check_interview_minimums.py",
        "scripts/adoption.py",
        "tests/test_check_interview_minimums.py",
        "tests/test_adoption.py",
    ):
        rule = probe.rolle(path)
        assert rule is not None and rule[0] == "mechanismus", path
        assert rule[1] == path, f"{path} is left to the catch-all {rule[1]}"
    rule = probe.rolle(RECORD)
    assert rule is not None and rule[0] == "bestand"
    assert rule[1] == RECORD, f"{RECORD} is left to the rule {rule[1]}"


def _git(root: Path, *args: str) -> str:
    """One git call in a temporary repository, its identity and configuration carried explicitly."""
    done = subprocess.run(
        [
            "git",
            "-c",
            "user.name=Maintainer Example",
            "-c",
            "user.email=maintainer.example@invalid",
            "-c",
            "commit.gpgsign=false",
            "-C",
            str(root),
            *args,
        ],
        capture_output=True,
        text=True,
        check=True,
        env={**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"},
    )
    return done.stdout.strip()


def _pull_request_checkout(tmp_path: Path) -> tuple[Path, str, str]:
    """A hosted pull-request checkout: the record with its anchor only on `origin/main`.

    `main` records the anchor; the ref is copied to `refs/remotes/origin/main`, the work
    continues on an orphan branch whose tree holds no record, and the local `main` is
    deleted — as on a CI checkout that fetched `origin/main` and nothing else. Returns
    the root, the anchor and the record's blob on `origin/main`.
    """
    root = tmp_path / "checkout"
    root.mkdir()
    _git(root, "init", "--quiet", "--initial-branch=main")
    (root / "note.md").write_text("seed\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "seed")
    anchor = _git(root, "rev-parse", "HEAD")
    _record(
        root,
        f"schema_version: 1\nadopted:\n  interview-minimums: 2026-10-08\n{adoption.ANCHOR_KEY}:\n  commit: {anchor}\n",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "record: the anchor stands")
    _git(root, "update-ref", "refs/remotes/origin/main", "HEAD")
    blob = _git(root, "rev-parse", f"origin/main:{RECORD}")
    _git(root, "checkout", "--quiet", "--orphan", "feature")
    _git(root, "rm", "--quiet", "-rf", ".")
    (root / "work.md").write_text("branch work\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "work: a branch without the record")
    _git(root, "branch", "-D", "main")
    return root, anchor, blob


def test_the_anchor_is_read_from_origin_main_without_a_local_main(tmp_path: Path) -> None:
    """Review row L1-4, refuted by: a checkout with only `origin/main` reads no anchor.

    A branch whose tree lacks the record must skip over the anchor its history lacks,
    named from `origin/main`, never with "no anchor is configured".
    """
    root, anchor, _ = _pull_request_checkout(tmp_path)
    record = adoption.commit_identity_anchor(root)
    assert record.commit == anchor, record


def test_an_unreadable_record_on_main_is_a_fault_not_an_absence(tmp_path: Path) -> None:
    """Review row L1-4, refuted by: a damaged repository is read as "main keeps no record".

    The record's blob on `origin/main` is removed, so the ref and its tree resolve while
    the record itself cannot be read: that is a fault with git's diagnostic (criterion 9).
    """
    root, _, blob = _pull_request_checkout(tmp_path)
    (root / ".git" / "objects" / blob[:2] / blob[2:]).unlink()
    try:
        record = adoption.commit_identity_anchor(root)
    except adoption.NotRecorded as refused:
        assert RECORD in str(refused), str(refused)
        return
    pytest.fail(f"an unreadable record on main was read as an absence: {record}")


def test_the_adoption_record_is_human_decided() -> None:
    provenance = yaml.safe_load((REPO_ROOT / "provenance.yaml").read_text(encoding="utf-8"))
    entries = [p for p in provenance["paths"] if p.get("prefix") == RECORD]
    assert len(entries) == 1
    assert entries[0]["allowed"] == ["human-decided"]
