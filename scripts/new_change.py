#!/usr/bin/env python3
"""The call that opens, parks and resumes a lane — the one entry that sets a bead in progress.

A lane is a worktree and its change. `docs/WORKFLOW.md` describes seven phases;
this is the command that sets up phase 1 and keeps the tracker status in step
with the work (bead coding-harness-3npe):

  - **open**: worktree `.claude/worktrees/<name>` and branch `feat/<name>` from
    `origin/main`, `plans/changes/<name>/` with a valid artefact in it, one
    commit with the folder and the index, push of the branch, then the claim
    with one note (`branch:` and `in_progress_since:`).
  - **park**: the bead goes back to `open` with the label `parked`, a note naming
    its branch, and no assignee.
  - **resume**: the recorded branch is reused, the claim retried, the label removed.
  - **limits**: at most N beads in progress and 2N in progress plus parked
    (`harness-limits.yaml`). `--over-limit` lifts a blocking limit once.

It reads the tracker state through `bead_render` (the one access point); without
`tools/bd` every tracker write is skipped and said so. It never creates a bead.
A failed push or claim leaves worktree, branch and folder in place for `--resume`.
A limit exception is carried out only after the lane's branch is pushed.

The scaffold itself stays as it was:

  - It **imports** `plans_registry` and reads its `REQUIRED`, `render_index` and
    `check` at run time — never copied at import time, so that a test that
    redirects `reg.REPO`, `reg.PLANS` and `reg.INDEX` with `monkeypatch`
    redirects this script too.
  - It **leaves nothing standing that the next gate rejects**: once before and
    once after writing, `plans_registry.check()` runs, and only a BLOCK that
    the call **added** makes the script roll back.

Usage:
    python3 scripts/new_change.py <name> --bead <id> [--owner <role>] [--over-limit <reason>] [--dry-run]
    python3 scripts/new_change.py --park <bead> [--reason <text>] [--dry-run]
    python3 scripts/new_change.py --resume <bead> [--branch <name>] [--over-limit <reason>] [--dry-run]
Exit codes (via `_verdict.Verdict`): 0 = done (INFO), 2 = BLOCK.
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plans_registry as reg  # noqa: E402
import stale_claims as claims  # noqa: E402
from _verdict import Level, Verdict  # noqa: E402

NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

# Shorter tokens report almost every name as "related" to almost every other.
MIN_TOKEN_LEN = 4

# The archive form is `YYYY-MM-DD-<name>` (plans/_README.md). Exact, not as a
# suffix glob `*-<name>`: that hit every archived folder whose basename happens
# to end in `-<name>` — `isolation` collided with
# `2026-09-05-workflow-einstieg-und-isolation`, and the call aborted on a
# collision that did not exist.
ARCHIV_PRAEFIX = "[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]-"

# This heading line marks what is generated as a skeleton, not as the result of
# phase 1 — the outline from `prompts/01-explore.md` is deliberately NOT copied
# here (AK-2 holds for this body too: no second place that describes what
# phase 1 does).
BODY_TEMPLATE = """# {titel} — Research

Phase 1 per [`prompts/01-explore.md`](../../../prompts/01-explore.md); this
file is empty until it has run.

> **Bring the provenance up to date.** The frontmatter says
> `provenance: human-written` — that holds for this skeleton. Whoever fills it
> with a language model sets `ai-drafted-reviewed` and adds `produced_by:` and
> `review:` (`provenance.yaml`, class `ai-drafted-reviewed`,
> `review_required: true`).
"""

# Characters `str.splitlines` breaks on besides LF and CR (bead coding-harness-5vts, spec-review S-4):
# each becomes a space, so every reader of `research.md` sees the same lines as the LF split below.
_FOREIGN_LINE_BREAKS = dict.fromkeys((0x0B, 0x0C, 0x1C, 0x1D, 0x1E, 0x85, 0x2028, 0x2029), " ")


def topic_section(bead: str, description: object) -> str:
    """The research skeleton's topic: the bead's tracker description, quoted (bead coding-harness-5vts).

    It stands below the generated notices and outside `BODY_TEMPLATE`, so the publication's notice
    removal (derived from the template) never sees the dynamic text, and the section's own `##`
    heading ends the opening region the publication edits. The description is a Markdown blockquote —
    every line prefixed with `> `, a blank or spaces-and-tabs line written as `>` — so no fence,
    heading or runner line in it changes the structure of the file. An absent, non-string, empty or
    whitespace-only description is named as missing, never invented.
    """
    heading = f"## Topic (bead {bead})\n\n"
    text = description if isinstance(description, str) else ""
    text = text.replace("\r\n", "\n").replace("\r", "\n").translate(_FOREIGN_LINE_BREAKS).strip()
    if not text:
        missing = f"The tracker export holds no description for {bead}: the description is missing or empty."
        return f"{heading}{missing}\n"
    quoted = [">" if not line.strip(" \t") else f"> {line}" for line in text.split("\n")]
    return heading + "\n".join(quoted) + "\n"


def research_body(titel: str, bead: str, description: object) -> str:
    """The skeleton's body: the template's title and notices, byte for byte, then the topic section."""
    return BODY_TEMPLATE.format(titel=titel) + "\n" + topic_section(bead, description)


def _frontmatter_template(name: str, bead: str, owner: str, heute: str) -> str:
    """Frontmatter with every field from `plans_registry.REQUIRED` filled in.

    Order and extra fields follow `plans/_README.md` — `supersedes` and
    `superseded_by` are the only two fields that may be `null`.

    `provenance: human-written` and **no** `produced_by` block: this file was
    written by a deterministic call that a human issued. It used to say
    `ai-drafted-reviewed` with
    `produced_by: {kind: llm-session, name: unknown}` — a provenance that
    nobody had at the time of writing, and that the provenance gate cannot
    refute, because `plans/` permits exactly the two classes `human-written`
    and `ai-drafted-reviewed`. Whoever fills the body with a language model
    brings both up to date; the generated text says so.
    """
    return f"""---
title: "Research — {name}"
status: draft
implementation_status: none
date: {heute}
last_reviewed: {heute}
updated: {heute}
supersedes: null
superseded_by: null
bead: {bead}
owner: {owner}
provenance: human-written
tags: [research]
---

"""


def _known_field_values(bead: str, heute: str) -> dict[str, str]:
    """What this script can put in for each required field from `REQUIRED`.

    If `plans_registry.REQUIRED` grows by a field for which there is no value
    here, step 4 blocks — instead of writing an artefact that `--check`
    rejects right afterwards.
    """
    return {
        "status": "draft",
        "implementation_status": "none",
        "date": heute,
        "last_reviewed": heute,
        "bead": bead,
    }


def _related_candidates(name: str, plans_root: Path) -> list[str]:
    """Rough preview of the rule from AGENTS.md: search first, then create.

    No abort — whether it is the same topic is for the human to decide. A
    token under four characters is ignored, otherwise almost every name
    reports "related" to almost every other. The threshold is a constant so
    that text and code do not carry it separately.
    """
    tokens = [t for t in name.split("-") if len(t) >= MIN_TOKEN_LEN]
    if not tokens:
        return []
    muster = [re.compile(rf"\b{re.escape(t)}\b", re.IGNORECASE) for t in tokens]
    treffer: set[str] = set()
    for teilbaum in ("specs", "changes"):
        wurzel = plans_root / teilbaum
        if not wurzel.exists():
            continue
        for pfad in sorted(wurzel.rglob("*.md")):
            text = pfad.name.lower() + "\n" + pfad.read_text(encoding="utf-8", errors="ignore")
            if any(m.search(text) for m in muster):
                treffer.add(str(pfad.relative_to(plans_root)))
    return sorted(treffer)


WAECHTER = Path(__file__).resolve().parent / "check_worktree_state.sh"


def _worktree_is_sane() -> str | None:
    """Is the tree the call starts from on a branch?

    **Why here.** A change opened from a detached HEAD or a half-finished rebase
    starts from a state nobody meant. At times five worktrees of this repo's
    main checkout were in exactly this state.

    Checked with `-`: the branch may be any, but it must be one. A running
    rebase halts it as well. The check is **one** — the shell script is the
    implementation, no second rule set stands here.

    Returns: the error message, or None if the tree is usable.
    """
    if not WAECHTER.is_file():
        return f"{WAECHTER.name} missing — the precondition cannot be checked"
    lauf = subprocess.run(
        ["bash", str(WAECHTER), str(reg.REPO), "-"],
        capture_output=True,
        text=True,
    )
    if lauf.returncode != 0:
        return (lauf.stderr or lauf.stdout).strip() or "Guard reports an unusable worktree"
    return None


def _abort(verdict: Verdict, message: str, detail: str = "") -> int:
    verdict.block(message, detail)
    print(verdict.render())
    return verdict.exit_code()


def _done(verdict: Verdict) -> int:
    print(verdict.render())
    return verdict.exit_code()


class Stop(Exception):
    """A step failed or was refused; the call ends with this BLOCK."""

    def __init__(self, message: str, detail: str = "") -> None:
        super().__init__(message)
        self.message = message
        self.detail = detail


# ---------------------------------------------------------------------------
# The session: first writer or not, and the actor the claim is written under
# ---------------------------------------------------------------------------


def _ancestors() -> set[int]:
    found: set[int] = set()
    pid = os.getpid()
    while pid > 1 and pid not in found:
        found.add(pid)
        try:
            done = subprocess.run(["ps", "-o", "ppid=", "-p", str(pid)], capture_output=True, text=True, timeout=10)
            pid = int(done.stdout.strip())
        except (OSError, ValueError, subprocess.TimeoutExpired):
            break
    return found


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _session_started(entry: dict) -> float | None:
    value = entry.get("startedAt")
    if isinstance(value, int | float):
        return value / 1000 if value > 1e11 else float(value)
    text = " ".join(str(entry.get("procStart") or "").split())
    try:
        return dt.datetime.strptime(text, "%a %b %d %H:%M:%S %Y").replace(tzinfo=dt.UTC).timestamp()
    except ValueError:
        return None


def _common_dir(path: str) -> str:
    done = claims.git(Path(path), "rev-parse", "--path-format=absolute", "--git-common-dir")
    return str(Path(done.stdout.strip()).resolve()) if done.returncode == 0 else ""


def _sessions_dir() -> Path:
    return Path.home() / ".claude" / "sessions"


def earlier_session(root: Path) -> str | None:
    """Why this session may not count as the first writer, or None.

    Read from the session registry (`~/.claude/sessions/`), which the start hook's
    scan reads too: a live interactive session of this repository that started
    before this one makes this one non-first. Only a clear yes is "first": a
    missing registry, an unresolvable repository or a record that cannot be read
    refuses, and says how to clear it. A record whose process is gone is ignored.
    """
    folder = _sessions_dir()
    if not folder.is_dir():
        return (
            f"the session registry {folder} is missing, so this session cannot be shown to be first; "
            f"when no other writing session runs here, create it (mkdir -p {folder}) and retry"
        )
    ours = _common_dir(str(root))
    if not ours:
        return f"the git directory of {root} cannot be resolved; run the command inside the repository"
    entries = []
    for path in sorted(folder.glob("*.json")):
        try:
            entry = json.loads(path.read_text(encoding="utf-8"))
            pid, kind = int(entry["pid"]), entry["kind"]
            if pid <= 0 or not isinstance(kind, str) or not kind:
                raise ValueError(path.name)
        except (OSError, ValueError, KeyError, TypeError):
            # The file is named after its process: a crashed session's leftover blocks nothing.
            if path.stem.isdigit() and int(path.stem) > 0 and not _alive(int(path.stem)):
                continue
            return f"unreadable session record {path}; remove the file when no session belongs to it"
        if kind == "interactive" and _alive(pid):
            entries.append((pid, entry))
    ancestors = _ancestors()
    own_id = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    own = [e for pid, e in entries if pid in ancestors or (own_id and e.get("sessionId") == own_id)]
    own_start = _session_started(own[0]) if own else None
    for _pid, entry in entries:
        if entry in own:
            continue
        cwd = str(entry.get("cwd") or "")
        # A directory that is not there says nothing about the repository: it counts.
        if cwd and Path(cwd).is_dir() and _common_dir(cwd) != ours:
            continue
        started = _session_started(entry)
        if own_start is None or started is None or started <= own_start:
            name = entry.get("name") or entry.get("sessionId") or "another session"
            return f"{name}; end that session, or run the command from it"
    return None


def _own_session_id() -> str:
    own = os.environ.get("CLAUDE_CODE_SESSION_ID", "").strip()
    if own:
        return own
    ancestors = _ancestors()
    for path in sorted(_sessions_dir().glob("*.json")):
        try:
            entry = json.loads(path.read_text(encoding="utf-8"))
            if int(entry["pid"]) in ancestors and entry.get("sessionId"):
                return str(entry["sessionId"])
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
    return ""


def session_actor(root: Path) -> str:
    """The configured actor, else this session's own; outside any session the git user, then the login name."""
    for key in ("BEADS_ACTOR", "BD_ACTOR"):
        if os.environ.get(key, "").strip():
            return os.environ[key].strip()
    session = _own_session_id()
    if session:
        return f"claude-{session}"
    done = claims.git(root, "config", "user.name")
    return done.stdout.strip() or os.environ.get("USER", "unknown")


# ---------------------------------------------------------------------------
# Tracker writes
# ---------------------------------------------------------------------------


def _now() -> str:
    return dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _one_line(text: str) -> str:
    return " ".join(text.split())


def _bd(root: Path, *args: str) -> None:
    try:
        done = subprocess.run(
            [str(root / "tools" / "bd"), *args], cwd=root, capture_output=True, text=True, timeout=180, check=False
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Stop(f"tracker write failed: tools/bd {args[0]}", type(exc).__name__) from None
    if done.returncode != 0:
        raise Stop(
            f"tracker write refused: tools/bd {' '.join(args[:2])} (exit {done.returncode})",
            (done.stderr or done.stdout).strip()[:500],
        )


def _push_tracker(root: Path) -> None:
    try:
        _bd(root, "dolt", "push")
    except Stop as exc:
        raise Stop("tracker push failed: the writes stand locally; run `tools/bd dolt push`", exc.detail) from None


def _park_write(root: Path, bead: str, branch: str | None, reason: str, actor: str, exception: str = "") -> None:
    stamp = _now()
    note = f"{claims.PARKED}: {stamp} branch: {branch or claims.NO_BRANCH} reason: {reason}"
    if exception:
        note += f"\nover-limit: {stamp} reason: {exception}"
    _bd(
        root,
        "update",
        bead,
        "--status",
        "open",
        "--add-label",
        claims.PARKED,
        "--assignee",
        "",
        "--append-notes",
        note,
        "--actor",
        actor,
    )


# ---------------------------------------------------------------------------
# Branches and worktrees
# ---------------------------------------------------------------------------


def _git_or_stop(tree: Path, message: str, *args: str) -> str:
    done = claims.git(tree, *args)
    if done.returncode != 0:
        raise Stop(message, (done.stderr or done.stdout).strip()[:500])
    return done.stdout


def _has_ref(root: Path, ref: str) -> bool:
    return claims.git(root, "rev-parse", "--verify", "--quiet", ref).returncode == 0


def _worktrees(root: Path) -> dict[str, Path]:
    """branch -> worktree path, for every worktree whose directory exists."""
    found: dict[str, Path] = {}
    path = None
    for line in claims.git(root, "worktree", "list", "--porcelain").stdout.split("\n"):
        if line.startswith("worktree "):
            path = Path(line[len("worktree ") :])
        elif line.startswith("branch refs/heads/") and path is not None and path.is_dir():
            found[line[len("branch refs/heads/") :]] = path
    return found


def _lane_path(root: Path, name: str) -> Path:
    return claims.main_checkout(root) / ".claude" / "worktrees" / name


def _fetch(root: Path, verdict: Verdict) -> None:
    if claims.git(root, "fetch", "--quiet", "--prune", claims.remote_name(root), timeout=60).returncode != 0:
        verdict.info("git fetch failed: working from the cached refs")


def _remote_ref(root: Path, branch: str) -> str:
    return f"refs/remotes/{claims.remote_name(root)}/{branch}"


def _running_job_in(tree: Path, verdict: Verdict) -> bool:
    import jobs  # here, not at the top: importing it switches bytecode writing off for the whole process

    lane = tree.resolve()
    for job_id, record in jobs.read_all():
        if record is None:
            verdict.info(f"job record {job_id} is unreadable and was not considered")
            continue
        if jobs.effective_state(record) not in ("starting", "running"):
            continue
        cwd = Path(record["cwd"]).resolve()
        if cwd == lane or lane in cwd.parents:
            return True
    return False


# ---------------------------------------------------------------------------
# The limits and the one exception
# ---------------------------------------------------------------------------


def _lane_lists(tracker: claims.Tracker) -> str:
    def lines(records: list[dict]) -> str:
        return "\n".join(
            f"  {r['id']} · {r.get('title') or '(no title)'} · branch {claims.recorded_branch(r) or claims.NO_BRANCH}"
            for r in records
        )

    running = sorted((r for r in tracker.records.values() if r["status"] == "in_progress"), key=lambda r: r["id"])
    parked = sorted((r for r in tracker.records.values() if claims.is_parked(r)), key=lambda r: r["id"])
    return f"In progress ({len(running)}):\n{lines(running)}\nParked ({len(parked)}):\n{lines(parked)}"


def _limit_blocks(tracker: claims.Tracker, bead: str, lanes: int) -> tuple[bool, bool]:
    """(N cap blocks, 2N cap blocks) for putting `bead` in progress."""
    others = [r for key, r in tracker.records.items() if key != bead]
    running = sum(r["status"] == "in_progress" for r in others)
    parked = sum(claims.is_parked(r) for r in others)
    if tracker.records[bead]["status"] == "in_progress":
        # The bead holds its slot already; nothing is added.
        return False, False
    return running + 1 > lanes, running + parked + 1 > 2 * lanes


def _oldest_eligible(
    root: Path, tracker: claims.Tracker, bead: str, actor: str, verdict: Verdict, fetch: bool
) -> claims.Claim:
    report = claims.assess(root, tracker=tracker, fetch=fetch)
    for notice in report.notices:
        verdict.info(notice)
    trees = _worktrees(root)
    eligible = []
    for claim in report.claims:
        if claim.bead == bead or claim.missing_branch or claim.age is None or claim.assignee not in ("", actor):
            continue
        tree = trees.get(claim.branch) if claim.branch else None
        if claim.branch and tree is None:
            tree = _lane_path(root, claim.branch.removeprefix("feat/"))
        if tree is not None and _running_job_in(tree, verdict):
            continue
        eligible.append(claim)
    if not eligible:
        raise Stop(
            "no lane is eligible for parking: the exception does not start the lane",
            "Excluded are lanes with a running job, a branch missing on origin, another actor's claim or "
            "an unreadable age. The first writer can park an idle lane by hand with --park <bead>.\n"
            + "\n".join(report.errors)
            + "\n"
            + _lane_lists(tracker),
        )
    return max(eligible, key=lambda c: c.age)


def _admit(root: Path, tracker: claims.Tracker, bead: str, over_limit: str | None, verdict: Verdict, fetch: bool):
    """Check both limits. Returns the exception to carry out, or None when none is needed.

    Writes nothing: (reason, lane to park or None, actor) is applied by `_apply_exception`.
    """
    try:
        lanes = claims.read_lanes(reg.REPO)
    except claims.ReadError as exc:
        raise Stop("the lane limit cannot be read", str(exc)) from None
    lane_block, total_block = _limit_blocks(tracker, bead, lanes)
    if over_limit is None:
        if lane_block or total_block:
            which = f"{lanes} in progress" if lane_block else f"{2 * lanes} in progress plus parked"
            raise Stop(f"lane limit reached (at most {which})", _lane_lists(tracker))
        return None
    reason = _one_line(over_limit)
    if not reason:
        raise Stop("--over-limit needs a reason quoting the maintainer's order")
    if not (lane_block or total_block):
        raise Stop("--over-limit refused: no limit blocks, there is nothing to lift")
    other = earlier_session(root)
    if other:
        raise Stop("--over-limit refused: this is not the first writing session; the first writer decides", other)
    if not tracker.writable:
        raise Stop("--over-limit refused: tools/bd is unavailable, so nothing could be recorded or parked")
    actor = session_actor(root)
    victim = _oldest_eligible(root, tracker, bead, actor, verdict, fetch) if lane_block else None
    return reason, victim, actor


def _apply_exception(root: Path, bead: str, exception, verdict: Verdict) -> str:
    """Park and record. Returns what was carried out, for a later failure to name."""
    if exception is None:
        return ""
    reason, victim, actor = exception
    written: list[str] = []
    try:
        if victim is not None:
            _park_write(root, victim.bead, victim.branch, "parked to make room", actor, exception=reason)
            written.append(f"{victim.bead} is parked")
            verdict.info(f"parked the oldest eligible lane: {victim.bead} (branch {victim.branch or claims.NO_BRANCH})")
        _bd(root, "update", bead, "--append-notes", f"over-limit: {_now()} reason: {reason}", "--actor", actor)
        written.append(f"the exception is noted on {bead}")
        _push_tracker(root)
    except Stop as exc:
        left = (
            f"Written locally and NOT pushed: {', '.join(written)}. Run `tools/bd dolt push`."
            if written
            else "Nothing was written to the tracker."
        )
        raise Stop(
            f"{exc.message}: the lane of {bead} did not open",
            f"{exc.detail}\n{left}\nWorktree, branch and folder stay; retry with --resume {bead}.",
        ) from None
    verdict.info(f"limit exception recorded on {bead}")
    return "The limit exception was already carried out: " + ", ".join(written) + "."


def _claim(
    root: Path, tracker: claims.Tracker, bead: str, branch: str, verdict: Verdict, carried_out: str = ""
) -> None:
    if not tracker.writable:
        verdict.info(f"tracker write skipped: tools/bd is unavailable — {bead} was NOT claimed")
        return
    note = f"branch: {branch}\nin_progress_since: {_now()}"
    args = ["update", bead, "--claim", "--actor", session_actor(root), "--append-notes", note]
    if claims.PARKED in (tracker.records[bead].get("labels") or []):
        args += ["--remove-label", claims.PARKED]
    try:
        _bd(root, *args)
    except Stop as exc:
        held = tracker.records[bead].get("assignee")
        holder = f"\nHeld by {held}: the first writer parks it (--park {bead}) before another session resumes it."
        raise Stop(
            f"the claim of {bead} failed; worktree, branch and folder stay",
            f"{exc.message}\n{exc.detail}\n{carried_out}{holder if held else ''}\n"
            f"Retry: python3 scripts/new_change.py --resume {bead}",
        ) from None
    _push_tracker(root)
    verdict.info(f"claimed: {bead} (branch {branch})")


def _push_branch(tree: Path, branch: str, bead: str) -> None:
    refspec = f"refs/heads/{branch}:refs/heads/{branch}"
    done = claims.git(tree, "push", "--quiet", "-u", claims.remote_name(tree), refspec, timeout=900)
    if done.returncode != 0:
        raise Stop(
            f"push of {branch} failed: {bead} was not claimed; worktree, branch and folder stay",
            f"{done.stderr.strip()[:500]}\nRetry: python3 scripts/new_change.py --resume {bead}",
        )


def _commit_change(tree: Path, name: str, bead: str) -> None:
    folder = f"plans/changes/{name}"
    if not (tree / folder).is_dir():
        return
    # Only the folder's first commit: later uncommitted work in a lane is not this call's to commit.
    if _git_or_stop(tree, "git ls-tree failed", "ls-tree", "--name-only", "HEAD", "--", folder).strip():
        return
    paths = [folder, "plans/INDEX.md"]
    retry = f"worktree, branch and folder stay; retry: python3 scripts/new_change.py --resume {bead}"
    _git_or_stop(tree, f"git add failed — {retry}", "add", "--", *paths)
    # Pathspec: whatever else is staged in the lane stays staged and out of this commit.
    message = f"docs({name}): open the change"
    _git_or_stop(tree, f"commit failed — {retry}", "commit", "--quiet", "-m", message, "--", *paths)


# ---------------------------------------------------------------------------
# Open
# ---------------------------------------------------------------------------


@contextlib.contextmanager
def _registry_in(tree: Path, render: Path):
    """Point the registry at the new worktree, reading the same render this call read."""
    saved = reg.REPO, reg.PLANS, reg.INDEX, reg._bead_export_path
    reg.REPO, reg.PLANS, reg.INDEX = tree, tree / "plans", tree / "plans" / "INDEX.md"
    reg._bead_export_path = lambda: render
    try:
        yield
    finally:
        reg.REPO, reg.PLANS, reg.INDEX, reg._bead_export_path = saved


def _scaffold(name: str, inhalt: str, verdict: Verdict) -> list[str]:
    """Write the folder and the index in the redirected registry; returns the BLOCKs this call added."""
    ziel = reg.PLANS / "changes" / name
    # The baseline is the difference between "this call broke something" and
    # "something was already broken here".
    vorher = {f.message for f in reg.check().at(Level.BLOCK)}
    ziel.mkdir(parents=True)
    (ziel / "research.md").write_text(inhalt, encoding="utf-8")
    reg.INDEX.write_text(reg.render_index(), encoding="utf-8")
    nachher = reg.check().at(Level.BLOCK)
    neu = [f.message for f in nachher if f.message not in vorher]
    if not neu:
        for message in sorted(vorher & {f.message for f in nachher}):
            verdict.info(
                f"pre-existing BLOCK, not from this call: {message}",
                "It stood in the tree before and blocks `make verify` until someone fixes it.",
            )
    return neu


def _open(args: argparse.Namespace, verdict: Verdict) -> int:
    # Step 1 · Name
    if not NAME_PATTERN.match(args.name):
        return _abort(
            verdict,
            f"Name '{args.name}' does not match {NAME_PATTERN.pattern}",
            "Allowed: lowercase letters, digits, hyphen as separator — no leading/trailing hyphen.",
        )

    # Step 2 · Bead
    root = reg.REPO
    try:
        tracker = claims.read_tracker(root)
    except claims.ReadError as exc:
        return _abort(
            verdict,
            str(exc),
            "Without the tracker state it cannot be checked whether the bead exists. "
            "`python3 scripts/bead_render.py` shows where the state comes from.",
        )
    where = "the tracker" if tracker.live else "the export"
    record = tracker.records.get(args.bead)
    if record is None:
        return _abort(
            verdict,
            f"Bead '{args.bead}' is not in {where}",
            "The bead must be created first — this script creates none.",
        )
    status = record["status"]
    if status == "closed":
        return _abort(
            verdict,
            f"Bead '{args.bead}' is 'closed' in {where}",
            "A new folder on a closed bead would be DRIFT at once (bead closed, artefact not 'done' and archived).",
        )
    if claims.is_parked(record):
        return _abort(verdict, f"Bead '{args.bead}' is parked", f"Resume its lane: --resume {args.bead}")
    if status == "in_progress":
        return _abort(
            verdict,
            f"Bead '{args.bead}' is already in progress",
            f"A bead has one lane. Continue it with --resume {args.bead} (--branch <name> if it records none).",
        )

    # Step 2a · Worktree
    fehler = _worktree_is_sane()
    if fehler is not None:
        return _abort(verdict, "Worktree is not in a state in which writing is allowed", fehler)

    # Step 3 · Repeated creation
    ziel = reg.PLANS / "changes" / args.name
    if ziel.exists():
        return _abort(verdict, f"{ziel.relative_to(reg.REPO)} exists already")
    archiv = reg.PLANS / "changes" / "archive"
    if archiv.exists() and any(archiv.glob(f"{ARCHIV_PRAEFIX}{args.name}")):
        return _abort(verdict, f"plans/changes/archive/ already holds a folder for '{args.name}'")

    for pfad in _related_candidates(args.name, reg.PLANS):
        verdict.info(
            f"possibly related: plans/{pfad}",
            "Before creating, check whether it is the same topic (AGENTS.md).",
        )

    # Step 4 · REQUIRED complete?
    heute = dt.date.today().isoformat()
    bekannt = _known_field_values(args.bead, heute)
    unbekannt = [f for f in reg.REQUIRED if f not in bekannt]
    if unbekannt:
        return _abort(
            verdict,
            f"Required field(s) {unbekannt} — the script knows no value for them",
            "plans_registry.REQUIRED has grown without this script following.",
        )
    frontmatter = _frontmatter_template(args.name, args.bead, args.owner, heute)
    titel = args.name.replace("-", " ")
    inhalt = frontmatter + research_body(titel, args.bead, record.get("description"))
    branch = f"feat/{args.name}"
    tree = _lane_path(root, args.name)
    relative = f"plans/changes/{args.name}/research.md"
    for notice in tracker.notices:
        verdict.info(notice)

    # Step 5 · The limits, before anything is written
    exception = _admit(root, tracker, args.bead, args.over_limit, verdict, fetch=not args.dry_run)

    if args.dry_run:
        verdict.info(f"[--dry-run] would create: {relative}")
        verdict.info(f"[--dry-run] in the worktree {tree} on {branch} from origin/main")
        verdict.info(f"[--dry-run] Bead: {args.bead} (status in {where}: {status})")
        verdict.info("[--dry-run] Reference: prompts/01-explore.md")
        print(verdict.render())
        print("\n--- Preview research.md ---\n")
        print(inhalt)
        return verdict.exit_code()

    # Step 6 · Git preconditions
    _fetch(root, verdict)
    base = claims.base_ref(root)
    if base is None:
        return _abort(verdict, "the remote's default branch is not readable: the branch of a new lane starts there")
    if tree.exists() or _has_ref(root, f"refs/heads/{branch}") or _has_ref(root, _remote_ref(root, branch)):
        return _abort(
            verdict,
            f"{branch} or {tree} exists already",
            f"An existing lane is continued with --resume {args.bead}.",
        )

    # Step 7 · Worktree, folder, commit, push; only then the exception and the claim
    _git_or_stop(root, "git worktree add failed", "worktree", "add", "--no-track", "-b", branch, str(tree), base)
    with _registry_in(tree, tracker.source):
        if (reg.PLANS / "changes" / args.name).exists():
            neu = [f"plans/changes/{args.name} exists already on origin/main"]
        else:
            neu = _scaffold(args.name, inhalt, verdict)
    if neu:
        shutil.rmtree(tree / "plans" / "changes" / args.name, ignore_errors=True)
        claims.git(root, "worktree", "remove", "--force", str(tree))
        claims.git(root, "branch", "-D", branch)
        return _abort(
            verdict,
            "The generated artefact was rejected by the registry check — nothing stays.",
            "\n".join(neu),
        )
    _commit_change(tree, args.name, args.bead)
    _push_branch(tree, branch, args.bead)
    verdict.info(f"created: plans/changes/{args.name}")
    verdict.info(f"worktree: {tree} (branch {branch}, pushed)")
    carried_out = _apply_exception(root, args.bead, exception, verdict)
    _claim(root, tracker, args.bead, branch, verdict, carried_out)
    verdict.info("next step: prompts/01-explore.md, from the new worktree")
    return _done(verdict)


# ---------------------------------------------------------------------------
# Park and resume
# ---------------------------------------------------------------------------


def _read_for(bead: str, verdict: Verdict) -> tuple[claims.Tracker, dict]:
    try:
        tracker = claims.read_tracker(reg.REPO)
    except claims.ReadError as exc:
        raise Stop("the tracker cannot be read", str(exc)) from None
    for notice in tracker.notices:
        verdict.info(notice)
    record = tracker.records.get(bead)
    if record is None:
        raise Stop(f"Bead '{bead}' is not in the tracker state")
    return tracker, record


def _park(args: argparse.Namespace, verdict: Verdict) -> int:
    root = reg.REPO
    bead = args.park
    other = earlier_session(root)
    if other:
        raise Stop(
            "--park refused: this is not the first writing session",
            f"Earlier session: {other}. Leave a comment on the bead starting `{claims.IDLE_PREFIX}` instead.",
        )
    tracker, record = _read_for(bead, verdict)
    if record["status"] != "in_progress":
        raise Stop(f"Bead '{bead}' is '{record['status']}', not in progress: nothing to park")
    branch = claims.recorded_branch(record)
    if branch:
        if not args.dry_run:
            _fetch(root, verdict)
        if claims.base_ref(root) is None:
            raise Stop("--park refused: branch data are not readable (no default branch on the remote)")
        if not _has_ref(root, _remote_ref(root, branch)):
            raise Stop(
                f"--park refused: branch missing on origin ({branch})",
                "The lane keeps its slot so that local-only work is not lost; push the branch first.",
            )
    if args.dry_run:
        verdict.info(f"[--dry-run] would park {bead} (branch {branch or claims.NO_BRANCH})")
    elif not tracker.writable:
        verdict.info(f"tracker write skipped: tools/bd is unavailable — {bead} was NOT parked")
    else:
        reason = _one_line(args.reason or "") or "lane stopped"
        _park_write(root, bead, branch, reason, session_actor(root))
        _push_tracker(root)
        verdict.info(f"parked: {bead} (branch {branch or claims.NO_BRANCH})")
    return _done(verdict)


def _folders_naming(root: Path, bead: str) -> set[str]:
    """Names of change folders, in any worktree, with an artefact whose header names the bead."""
    names: set[str] = set()
    trees = {root, *_worktrees(root).values()}
    # A change archived anywhere is finished; an older worktree may still hold its unarchived copy.
    archived = {
        path.name[len("YYYY-MM-DD-") :]
        for tree in trees
        for path in (tree / "plans" / "changes" / "archive").glob(f"{ARCHIV_PRAEFIX}*")
    }
    for tree in trees:
        for path in (tree / "plans" / "changes").glob("*/*.md"):
            if path.parent.name == "archive" or path.parent.name in archived:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            if not text.startswith("---\n"):
                continue
            header = text[4:].split("\n---", 1)[0]
            if re.search(rf"(?m)^bead:\s*['\"]?{re.escape(bead)}['\"]?\s*$", header):
                names.add(path.parent.name)
    return names


def _branch_exists(root: Path, branch: str) -> bool:
    return _has_ref(root, f"refs/heads/{branch}") or _has_ref(root, _remote_ref(root, branch))


def _resume_branch(root: Path, record: dict, given: str | None) -> str:
    bead = record["id"]
    recorded = claims.recorded_branch(record)
    if recorded:
        if given and given != recorded:
            raise Stop(f"{bead} records the branch {recorded}; --branch {given} would start a different one")
        branch = recorded
    elif given:
        branch = given
    else:
        found = sorted(f"feat/{n}" for n in _folders_naming(root, bead) if _branch_exists(root, f"feat/{n}"))
        if len(found) != 1:
            raise Stop(
                f"the branch of {bead} is missing: no `branch:` note and "
                f"{'no' if not found else 'more than one'} change folder names it with a branch",
                "Name it with --branch <name>.",
            )
        branch = found[0]
    if not _branch_exists(root, branch):
        raise Stop(f"branch {branch} exists neither here nor on origin: nothing to resume")
    return branch


def _unpushed(root: Path, branch: str) -> bool:
    """Is the local branch ahead of, or missing from, origin?"""
    remote = _remote_ref(root, branch)
    if not _has_ref(root, remote):
        return True
    return claims.git(root, "rev-list", "--count", f"{remote}..refs/heads/{branch}").stdout.strip() not in ("", "0")


def _resume(args: argparse.Namespace, verdict: Verdict) -> int:
    root = reg.REPO
    bead = args.resume
    tracker, record = _read_for(bead, verdict)
    if record["status"] == "closed":
        raise Stop(f"Bead '{bead}' is closed")
    fehler = _worktree_is_sane()
    if fehler is not None:
        raise Stop("Worktree is not in a state in which writing is allowed", fehler)
    if not args.dry_run:
        _fetch(root, verdict)
    branch = _resume_branch(root, record, args.branch)
    exception = _admit(root, tracker, bead, args.over_limit, verdict, fetch=not args.dry_run)
    name = branch.removeprefix("feat/").replace("/", "-")
    tree = _worktrees(root).get(branch)
    if args.dry_run:
        verdict.info(f"[--dry-run] would resume {bead} on {branch} in {tree or _lane_path(root, name)}")
        return _done(verdict)
    if tree is None:
        tree = _lane_path(root, name)
        if _has_ref(root, f"refs/heads/{branch}"):
            source = [str(tree), branch]
        else:
            source = ["--track", "-b", branch, str(tree), f"{claims.remote_name(root)}/{branch}"]
        _git_or_stop(root, "git worktree add failed", "worktree", "add", *source)
    _commit_change(tree, name, bead)
    if _has_ref(root, f"refs/heads/{branch}") and _unpushed(root, branch):
        _push_branch(tree, branch, bead)
    verdict.info(f"worktree: {tree} (branch {branch})")
    carried_out = _apply_exception(root, bead, exception, verdict)
    _claim(root, tracker, bead, branch, verdict, carried_out)
    return _done(verdict)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name", nargs="?", help="folder name under plans/changes/, e.g. my-topic")
    parser.add_argument("--bead", help="existing bead id from the tracker (tools/bd ready)")
    parser.add_argument("--owner", default="Data Architect", help="role from provenance.yaml (default: Data Architect)")
    parser.add_argument("--park", metavar="BEAD", help="park this bead's lane")
    parser.add_argument("--resume", metavar="BEAD", help="resume this bead's lane on its recorded branch")
    parser.add_argument("--branch", help="with --resume: the branch of a bead that records none")
    parser.add_argument("--reason", help="with --park: why the lane stops")
    parser.add_argument("--over-limit", metavar="REASON", help="lift a blocking limit once, quoting the maintainer")
    parser.add_argument("--dry-run", action="store_true", help="only show, write nothing")
    args = parser.parse_args(argv)

    opening = args.park is None and args.resume is None
    if opening and (not args.name or not args.bead):
        parser.error("opening a change needs <name> and --bead <id>")
    if not opening and (args.name or args.bead or (args.park is not None and args.resume is not None)):
        parser.error("--park and --resume take a bead alone, one of them at a time")
    if args.branch and args.resume is None:
        parser.error("--branch belongs to --resume")
    if args.reason and args.park is None:
        parser.error("--reason belongs to --park")
    if args.over_limit is not None and args.park is not None:
        parser.error("--over-limit does not belong to --park")

    verdict = Verdict()
    try:
        if args.park is not None:
            return _park(args, verdict)
        if args.resume is not None:
            return _resume(args, verdict)
        return _open(args, verdict)
    except Stop as exc:
        return _abort(verdict, exc.message, exc.detail)


if __name__ == "__main__":
    sys.exit(main())
