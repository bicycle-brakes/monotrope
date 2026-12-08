"""The handover injection and its trust threshold (bead hit, part 2).

Until 2026-09-22 the content of the newest handover flowed into every session
as additionalContext merely because `journal/` or `docs/journal/handover/`
existed — in a cloned repository, whoever controls the cloning thereby decides
the session context. Now content flows only for trusted repositories
(`~/.claude/handover-trust`, one regex per line, matched against the origin
URL); otherwise metadata plus a hint to read the file oneself.

The subject (`tools/claude-code/`) is part of this repo and does not travel —
in the dry run this file therefore skips (skipif); it measures here.

The expected strings asserted below ("Übergabe:", "nicht automatisch
eingelesen", "Vertrauensliste", "Nächster Schritt", "keinen Übergabe-Ordner",
"[… gekürzt") are the maintainer's German display texts of
`tools/claude-code/hooks/handover.sh` and stay German by rule; so does the
German fixture handover.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
HANDOVER = REPO_ROOT / "tools" / "claude-code" / "hooks" / "handover.sh"
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "tests"))

from test_new_change_claims import OLD, PARK, PARK2, YOUNG, World, make_world, stamp  # noqa: E402

pytestmark = pytest.mark.skipif(
    not HANDOVER.is_file(),
    reason="tools/claude-code is part of this repo and does not travel (kit probe)",
)

ÜBERGABE = """# Test-Übergabe

Kurzer Kontext des fake Repos.

## Nächster Schritt

Prüfe die Injection-Fläche.
"""


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def _start(repo: Path, home: Path, sid: str = "s1") -> tuple[str, str]:
    """Runs handover.sh start and returns (systemMessage, additionalContext)."""
    erg = subprocess.run(
        ["bash", str(HANDOVER), "start"],
        cwd=str(repo),
        input=json.dumps({"session_id": sid, "cwd": str(repo), "source": "startup"}),
        capture_output=True,
        text=True,
        env={**os.environ, "HOME": str(home)},
    )
    assert erg.returncode == 0, erg.stderr
    antwort = json.loads(erg.stdout)
    return antwort["systemMessage"], antwort["hookSpecificOutput"]["additionalContext"]


@pytest.fixture
def werkstatt(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Fake HOME — no handover-trust until a test creates it."""
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    return home


@pytest.fixture
def uebergabe_repo(tmp_path: Path) -> Path:
    """A fake repository with the journal/ convention, a commit and an origin."""
    r = tmp_path / "klon"
    (r / "journal").mkdir(parents=True)
    (r / "journal" / "2026-09-22-test.md").write_text(ÜBERGABE, encoding="utf-8")
    _git(r, "init", "--initial-branch=main", "--quiet")
    _git(r, "config", "user.email", "test@example.invalid")
    _git(r, "config", "user.name", "Test")
    _git(r, "remote", "add", "origin", "https://github.com/fremd/klon.git")
    _git(r, "add", "-A")
    _git(r, "commit", "-m", "fixture", "--quiet")
    return r


def _vertraue(home: Path, muster: str) -> None:
    datei = home / ".claude" / "handover-trust"
    datei.parent.mkdir(parents=True, exist_ok=True)
    datei.write_text(muster + "\n", encoding="utf-8")


def test_without_a_trust_file_the_content_stays_out_of_the_context(werkstatt: Path, uebergabe_repo: Path) -> None:
    sichtbar, kontext = _start(uebergabe_repo, werkstatt)
    assert "Übergabe:" in sichtbar, "the person still sees title and age"
    assert "Prüfe die Injection-Fläche" not in kontext, "without trust the body must not enter the context"
    assert "nicht automatisch eingelesen" in kontext, "the context names the reason and the way to the file"
    assert "Vertrauensliste" in kontext


def test_a_trusted_repository_gets_the_content(werkstatt: Path, uebergabe_repo: Path) -> None:
    _vertraue(werkstatt, r"github\.com/fremd/")
    sichtbar, kontext = _start(uebergabe_repo, werkstatt)
    assert "nicht automatisch eingelesen" not in kontext, "the untrusted branch ran although the repository is trusted"
    assert "Prüfe die Injection-Fläche" in kontext, "trust: the content travels"
    assert "Nächster Schritt" in sichtbar, "the next step is shown to the person"


def test_a_trust_file_without_a_match_keeps_the_content_out(werkstatt: Path, uebergabe_repo: Path) -> None:
    _vertraue(werkstatt, r"github\.com/andere-org/")
    _, kontext = _start(uebergabe_repo, werkstatt)
    assert "Prüfe die Injection-Fläche" not in kontext
    assert "nicht automatisch eingelesen" in kontext


def test_a_broken_regex_fails_closed(werkstatt: Path, uebergabe_repo: Path) -> None:
    _vertraue(werkstatt, "([ungueltig")
    _, kontext = _start(uebergabe_repo, werkstatt)
    assert "Prüfe die Injection-Fläche" not in kontext, "a broken expression must not release everything"
    assert "nicht automatisch eingelesen" in kontext


def test_blank_trust_patterns_do_not_authorize(werkstatt: Path, uebergabe_repo: Path) -> None:
    """Criterion 6 (bead coding-harness-5ane.2): a blank line is an empty regex
    and would match every origin — blank (and whitespace-only) lines authorize
    nothing, while nonblank patterns keep their matching behaviour."""
    # A file of only blank lines must not expose the content. Before the fix
    # the empty pattern matched every origin and the body flowed in.
    _vertraue(werkstatt, "\n \n\t\n")
    _, kontext = _start(uebergabe_repo, werkstatt)
    assert "Prüfe die Injection-Fläche" not in kontext, "blank lines exposed an untrusted handover"
    assert "nicht automatisch eingelesen" in kontext

    # Blank lines around a non-matching pattern change nothing.
    _vertraue(werkstatt, "\ngithub\\.com/andere-org/\n \n")
    _, kontext = _start(uebergabe_repo, werkstatt)
    assert "Prüfe die Injection-Fläche" not in kontext
    assert "nicht automatisch eingelesen" in kontext

    # A matching nonblank pattern still works between blank lines.
    _vertraue(werkstatt, "\n \ngithub\\.com/fremd/\n")
    sichtbar, kontext = _start(uebergabe_repo, werkstatt)
    assert "Prüfe die Injection-Fläche" in kontext, "a matching pattern stopped working between blank lines"
    assert "Nächster Schritt" in sichtbar


def test_a_repo_without_a_handover_convention_says_so(werkstatt: Path, tmp_path: Path) -> None:
    r = tmp_path / "ohne"
    r.mkdir()
    _git(r, "init", "--initial-branch=main", "--quiet")
    _, kontext = _start(r, werkstatt)
    assert "keinen Übergabe-Ordner" in kontext


def test_a_trusted_long_handover_is_cut_at_the_known_mark(werkstatt: Path, uebergabe_repo: Path) -> None:
    """The 6000-character cap stays: over-long content carries the marker instead of itself."""
    _vertraue(werkstatt, r"github\.com/fremd/")
    datei = next((uebergabe_repo / "journal").glob("*.md"))
    fueller = ("Fülltext für die Kappung. " * 40 + "\n") * 7  # > 6000 characters
    datei.write_text(fueller + ÜBERGABE, encoding="utf-8")
    _git(uebergabe_repo, "add", "-A")
    _git(uebergabe_repo, "commit", "-m", "laenger", "--quiet")
    _, kontext = _start(uebergabe_repo, werkstatt)
    assert "[… gekürzt" in kontext
    assert "Prüfe die Injection-Fläche" not in kontext, "the addendum lies behind the cap and does not get through"


# The lists a session handover carries come from the shared check, through the handover
# hook (bead coding-harness-3npe).

CLAIM_SCRIPTS = (
    "stale_claims.py",
    "plans_registry.py",
    "_verdict.py",
    "venv_guard.py",
    "bead_render.py",
    "render_beads_export.py",
)


def _claims(world: World, tmp_path: Path, *, trusted: bool = True, script: bool = True) -> str:
    """`handover.sh claims` in the fixture repository, which carries its own copy of the check."""
    scripts = world.repo / "scripts"
    scripts.mkdir(exist_ok=True)
    for name in CLAIM_SCRIPTS:
        if script or name != "stale_claims.py":
            shutil.copy(REPO_ROOT / "scripts" / name, scripts / name)
    trust = tmp_path / "xdg" / "coding-harness" / "trusted-repositories"
    trust.parent.mkdir(parents=True, exist_ok=True)
    trust.write_text(f"{world.origin}\n" if trusted else "# nobody\n", encoding="utf-8")
    env = {
        **os.environ,
        "XDG_CONFIG_HOME": str(tmp_path / "xdg"),
        "PATH": f"{Path(sys.executable).parent}{os.pathsep}{os.environ['PATH']}",
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    done = subprocess.run(
        ["bash", str(HANDOVER), "claims", str(world.repo)],
        cwd=world.repo,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    return done.stdout


def test_handover_lists_all_in_progress_beads(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    world = make_world(tmp_path, monkeypatch)
    old = world.lane(OLD, 200)
    young = world.lane(YOUNG, 2, assignee="somebody-else")
    world.bead(PARK, "in_progress", updated_at=stamp(datetime.now(UTC)))
    shown = _claims(world, tmp_path)
    assert "Beads in progress: 3" in shown, shown
    lines = {line.split(" · ")[0].removeprefix("- "): line for line in shown.split("\n") if line.startswith("- ")}
    assert f"title of {OLD} · branch {old} · age 8d 8h (last commit) · STALE" in lines[OLD]
    assert f"title of {YOUNG} · branch {young} · age 0d 2h" in lines[YOUNG] and "STALE" not in lines[YOUNG]
    assert "branch no branch recorded" in lines[PARK] and "updated_at fallback" in lines[PARK]
    assert "STALE" in lines[PARK]


def test_handover_lists_parked_and_recent_exceptions(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    world = make_world(tmp_path, monkeypatch)
    now = datetime.now(UTC)
    parking = f"parked: {stamp(now)} branch: feat/prk1 reason: waiting"
    world.bead(PARK, labels=["parked"], notes=parking)
    recent = f"over-limit: {stamp(now - timedelta(days=6))} reason: recent order"
    world.bead(OLD, "closed", notes=recent)
    world.bead(PARK2, "closed", notes=f"over-limit: {stamp(now - timedelta(days=8))} reason: expired order")
    shown = _claims(world, tmp_path)
    assert "Parked beads: 1" in shown and f"- {PARK} · title of {PARK} · {parking}" in shown, shown
    assert f"- {OLD} · {recent}" in shown and "expired order" not in shown


@pytest.mark.parametrize("case", ["untrusted", "no-script"])
def test_handover_claims_that_cannot_be_read_say_so(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, case: str) -> None:
    world = make_world(tmp_path, monkeypatch)
    world.lane(OLD, 200)
    shown = _claims(world, tmp_path, trusted=case != "untrusted", script=case != "no-script")
    assert "Claims nicht gelesen" in shown, shown
    assert "Beads in progress" not in shown
