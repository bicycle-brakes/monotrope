"""The reader of the adoption record (ADR 0014), its place in the kit, and the
record's place in provenance.yaml.

The reader is the one module that reads `decisions/adoption.yaml`; the gates
that exempt the changes begun before them ask it for their day by gate id.
"""

from __future__ import annotations

import os
import subprocess
import sys
from datetime import UTC, date, datetime
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "kit"))
sys.path.insert(0, str(REPO_ROOT / "tests"))
import adoption  # noqa: E402
import probe  # noqa: E402
import test_repo_settings  # noqa: E402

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


@pytest.mark.parametrize(
    "text",
    [
        "schema_version: 1\nadopted: 2026-02-30\n",
        "schema_version: 2026-02-30\nadopted: {}\n",
        "schema_version: 1\nadopted:\n  nested:\n    day: 2026-02-30\n",
    ],
)
def test_invalid_values_outside_recognized_dates_include_gate_remedy(tmp_path: Path, text: str) -> None:
    _record(tmp_path, text)
    with pytest.raises(adoption.NotRecorded) as refused:
        adoption.adopted_on(tmp_path, "interview-minimums")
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


def _anchor_text(value: str | None) -> str:
    """A record's text; `value` is the anchor key's YAML value, None leaves the key out."""
    text = "schema_version: 1\nadopted:\n  interview-minimums: 2026-10-08\n"
    return text if value is None else f"{text}{adoption.ANCHOR_KEY}: {value}\n"


@pytest.mark.parametrize(
    "value",
    [
        pytest.param("{commit}", id="plain-string"),
        pytest.param("{{commit: {commit}}}", id="missing"),
        pytest.param("{{commit: {commit}, date: '2026-03-11'}}", id="quoted"),
        pytest.param("{{commit: {commit}, date: soon}}", id="malformed"),
        pytest.param("{{commit: {commit}, date: 2026-03-11 01:30:00}}", id="timestamp"),
        pytest.param("{{commit: {commit}, date: 2026-02-30}}", id="impossible"),
        pytest.param("{{commit: {commit}, date: 2026-03-10}}", id="another-day"),
    ],
)
def test_configured_anchor_requires_valid_date(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    """The date's shape is checked before every history skip, its day wherever the anchor can be checked.

    The anchor is committed at 2026-03-10T23:30 two hours west of UTC: its UTC day is 03-11.
    """
    another_day = "date: 2026-03-10}}" in value
    test_repo_settings._dated(monkeypatch, "2026-03-10T23:30:00-0200")
    root, anchor = test_repo_settings._history_repo(
        tmp_path, pre=[("src/before.py", "grow: before", "A <a@example.invalid>", "A <a@example.invalid>")]
    )
    shallow = tmp_path / "shallow"
    _git(tmp_path, "clone", "--quiet", "--depth", "1", "--no-local", f"file://{root}", "shallow")
    good = _anchor_text(f"{{commit: {anchor}, date: 2026-03-11}}")
    assert adoption.commit_identity_anchor(root, checkout_only=True).day == date(2026, 3, 11)
    _record(root, good)
    assert test_repo_settings.ci_anchor_findings(root) == []
    assert test_repo_settings.history_findings(root) == (None, [])

    def check_histories() -> None:
        for where, commit, skip in (
            (root, anchor, None),
            (shallow, anchor, "shallow"),
            (root, "f" * 40, "names no commit"),
            (root, anchor, "not an ancestor"),
        ):
            if skip == "not an ancestor":
                _git(root, "checkout", "--quiet", "--force", "-b", "off", f"{anchor}~1")
            _record(where, _anchor_text(value.format(commit=commit)))
            resolves = where == root and commit == anchor
            if not another_day:
                with pytest.raises(adoption.NotRecorded, match="date"):
                    test_repo_settings.history_findings(where)
                findings = test_repo_settings.ci_anchor_findings(where)
                assert len(findings) == 1 and "date" in findings[0]
                continue
            if skip is None:
                with pytest.raises(adoption.NotRecorded, match="records the anchor date 2026-03-10"):
                    test_repo_settings.history_findings(where)
            else:
                reason, findings = test_repo_settings.history_findings(where)
                assert findings == [] and reason is not None and skip in reason, (reason, findings)
            found = test_repo_settings.ci_anchor_findings(where)
            expected = "records the anchor date" if resolves else "cannot be resolved"
            assert len(found) == 1 and expected in found[0], found

    check_histories()
    if value in ("{commit}", "{{commit: {commit}}}"):
        with pytest.raises(adoption.NotRecorded, match="add `date:"):
            adoption.commit_identity_anchor(root, checkout_only=True)


@pytest.mark.parametrize(
    ("record", "remedy"),
    [
        ("commit_identity_anchor: {commit: abc, date: '2026-03-11'}", "correct `date:"),
        ("commit_identity_anchor: {commit: abc, date: 2026-02-30}", "correct `date:"),
        ("adopted: {example: 2026-02-30}", "correct `example:"),
    ],
)
def test_date_faults_name_existing_value_for_both_readers(tmp_path: Path, record: str, remedy: str) -> None:
    """Both readers identify an existing invalid date without suggesting a duplicate key."""
    text = f"schema_version: 1\n{record}\n"
    _record(tmp_path, text)
    messages = []
    for reader in (lambda: adoption._anchor_record(text), lambda: adoption.adopted_on(tmp_path, "example")):
        with pytest.raises(adoption.NotRecorded) as fault:
            reader()
        messages.append(str(fault.value))
    if "'2026-03-11'" in record:
        assert remedy in messages[0] and "add `date:" not in messages[0]
    else:
        assert messages[0] in messages[1]
        assert "impossible date" in messages[0] and "not valid YAML" not in messages[0]
        assert remedy in messages[0] and "add `" not in messages[0]


def test_anchor_fallback_keeps_commit_and_date_together(tmp_path: Path) -> None:
    """No anchor still skips; otherwise commit and day come from one record, never mixed."""
    root = tmp_path / "fallback"
    root.mkdir()
    _git(root, "init", "--quiet", "--initial-branch=main")
    absent = adoption.commit_identity_anchor(root)
    assert absent.commit is None and absent.day is None and "does not exist" in absent.reason, absent
    _record(root, _anchor_text("{commit: aaa, date: 2026-03-10}"))
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "record: main's anchor")
    _git(root, "checkout", "--quiet", "-b", "feature")
    for keyless in (_anchor_text(None), _anchor_text("{date: 2026-01-01}")):
        _record(root, keyless)
        record = adoption.commit_identity_anchor(root)
        assert (record.commit, record.day) == ("aaa", date(2026, 3, 10)), record
        assert adoption.commit_identity_anchor(root, checkout_only=True).commit is None
    _record(root, _anchor_text("{commit: bbb, date: 2026-04-01}"))
    record = adoption.commit_identity_anchor(root)
    assert (record.commit, record.day) == ("bbb", date(2026, 4, 1)), record
    _record(root, _anchor_text("{commit: bbb}"))
    with pytest.raises(adoption.NotRecorded, match="without a date"):
        adoption.commit_identity_anchor(root)
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "record: an anchor without its date")
    _git(root, "branch", "--force", "main", "HEAD")
    _record(root, _anchor_text(None))
    with pytest.raises(adoption.NotRecorded, match="without a date"):
        adoption.commit_identity_anchor(root)


def test_anchor_window_size_uses_author_date_and_excludes_merges(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The count holds the non-merge commits authored from 00:00 UTC on the day, nothing else."""
    root = tmp_path / "window"
    root.mkdir()

    def commit(name: str, author: str, committer: str | None = None) -> str:
        test_repo_settings._dated(monkeypatch, author, committer)
        _git(root, "commit", "--quiet", "--allow-empty", "-m", name)
        return _git(root, "rev-parse", "HEAD")

    _git(root, "init", "--quiet", "--initial-branch=main")
    anchor = commit("anchor", "2026-03-10T12:00:00+0000")
    commit("old", "2026-03-09T23:59:59+0000", "2026-03-11T12:00:00+0000")
    assert adoption.anchor_window_size(root, anchor, date(2026, 3, 10)) == 0
    commit("boundary", "2026-03-10T00:00:00+0000")
    _git(root, "checkout", "--quiet", "-b", "side")
    commit("side", "2026-03-11T12:00:00+0000")
    _git(root, "checkout", "--quiet", "main")
    commit("later", "2026-03-11T13:00:00+0000")
    _git(root, "merge", "--quiet", "--no-ff", "-m", "merge: the side", "side")
    assert adoption.anchor_window_size(root, anchor, date(2026, 3, 10)) == 3


def test_impossible_adopted_date_names_its_own_line() -> None:
    text = "schema_version: 1\nadopted:\n  example-gate: 2026-02-30\ncommit_identity_anchor: {commit: abc, date: 2026-01-01}\n"
    with pytest.raises(adoption.NotRecorded) as fault:
        adoption._anchor_record(text)
    assert "example-gate" in str(fault.value)
    assert "under `adopted:`" in str(fault.value)
    assert "under `commit_identity_anchor`" not in str(fault.value)


def test_pull_request_fixture_records_anchor_committer_day(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    if os.environ.get("STAGE2_PLANT_FAULT") == "1":
        original = _anchor_text

        def wrong_day(value: str) -> str:
            prefix, day_and_suffix = value.rsplit("date: ", 1)
            return original(prefix + "date: 1900-01-01" + day_and_suffix[10:])

        monkeypatch.setitem(globals(), "_anchor_text", wrong_day)
    root, anchor, _ = _pull_request_checkout(tmp_path)
    record = adoption.commit_identity_anchor(root)
    assert adoption.anchor_day_fault(root, anchor, record.day) is None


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
        _anchor_text(
            f"{{commit: {anchor}, date: {datetime.fromtimestamp(int(_git(root, 'show', '-s', '--format=%ct', anchor)), UTC).date()}}}"
        ),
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


def test_impossible_date_remedy_includes_requested_gate(tmp_path: Path) -> None:
    _record(tmp_path, "schema_version: 1\nadopted: {interview-minimums: 2026-02-30}\n")
    with pytest.raises(adoption.NotRecorded) as fault:
        adoption.adopted_on(tmp_path, "criterion-ledger")
    assert "criterion-ledger: YYYY-MM-DD" in str(fault.value)


def test_reader_header_describes_anchor_date_and_readers() -> None:
    header = adoption.__doc__ or ""
    for term in ("anchor", "date", "anchor_boundary", "anchor_day_fault", "anchor_window_size"):
        assert term in header
    assert "missing date" in header


def test_manifest_describes_anchor_date_refusal() -> None:
    rule = next(r for r in probe.regeln() if r["prefix"] == "scripts/adoption.py")
    assert "anchor" in rule["reason"] and "date" in rule["reason"] and "refus" in rule["reason"]
