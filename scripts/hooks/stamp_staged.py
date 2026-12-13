#!/usr/bin/env python3
"""stamp_staged.py — stamp `updated:` on the held documents a commit changes.

The tracked pre-commit hook calls this script before the Beads tracker step.
It reads the staged `provenance.yaml` (the root map, never the working copy),
selects the staged paths this commit changes, and stamps every held document
whose `updated:` is missing, older than the host's local date, or later than
tomorrow UTC. Classification and the stamp itself are the currency gate's
own, imported from `scripts/check_frontmatter_current.py` — one definition.

Selection reads the diff the commit carries: additions, modifications and
type changes against HEAD without rename detection (a move or copy is an
addition), never deletions; during a merge (MERGE_HEAD present) only blobs
that differ from both HEAD and every merge parent.

Everything is prepared and validated before anything is published, so a
refusal leaves the commit's index and the working tree exactly as the user
staged them. A commit aborted for another reason after stamping succeeds
keeps the stamped index.

Which interpreter runs this script is the tracked hook's decision. In a
framework worktree (a rule line `venv:` in its root Makefile) it is that
worktree's `.venv/bin/python`; when that is missing or not executable the hook
refuses the commit and names `make venv`. Elsewhere it is the `python3` on
PATH. A missing stamping script or repository root, and outside a framework
worktree a missing `python3`, skip with a notice.

Exit codes:
    0  the commit may proceed. A measurement refusal warns on standard error
       and passes unchanged: a shallow clone, an empty held set, unreadable
       or malformed staged provenance, no HEAD yet, or an `ImportError` while
       importing the currency gate (a missing PyYAML, an interpreter too old
       to load it). That `ImportError` does not block the commit.
    1  the commit is refused: a staged held document without frontmatter,
       with duplicate `updated:` lines, with an unreadable date or content
       that is not valid UTF-8; a stamp that fails validation; a failed
       object or index write; an index lock. Both indexes and all working
       files are restored.

Outside this script's reach, and reported by the currency gate instead: a
commit made with hooks disabled, and an amend whose only change is a date
that went stale after midnight.

Test seam: STAMP_STAGED_TODAY and STAMP_STAGED_UTC_TODAY replace the
host clocks only with STAMP_STAGED_TEST_CLOCK=1. Otherwise overrides are
ignored with a warning. An unreadable value falls back to the host clock.
"""

from __future__ import annotations

import os
import posixpath
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import venv_guard  # noqa: E402,F401 — re-execs into the checkout venv when PyYAML is missing

SCRIPTS = Path(__file__).resolve().parent.parent

try:
    import check_frontmatter_current as currency  # noqa: E402
except ImportError as exc:  # a missing PyYAML or gate module is a measurement refusal, not a fault
    currency = None
    IMPORT_PROBLEM = str(exc)
else:
    IMPORT_PROBLEM = ""

FIX_HAND = "edit the header by hand (no stamp can repair this)"

# These are set by the git that is running the hook. The child git calls below
# must see this repository through `-C root` and an explicit index instead, or
# a relative GIT_DIR or a leftover index variable points them somewhere else.
_STRIPPED = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_LITERAL_PATHSPECS", "GIT_PREFIX")


class NotMeasured(Exception):  # noqa: N818 — a verdict, not an error class
    """The question cannot be answered here: warn and let the commit pass."""


class StampingFailed(Exception):  # noqa: N818 — a verdict, not an error class
    """A failure after measuring: refuse the commit and roll everything back."""


def _warn(message: str) -> None:
    print(f"stamp_staged: {message}", file=sys.stderr)


def _tail(raw: bytes) -> str:
    return raw.decode("utf-8", errors="replace").strip()[-400:]


def _base_env() -> dict[str, str]:
    env = {k: v for k, v in os.environ.items() if k not in _STRIPPED}
    env["GIT_LITERAL_PATHSPECS"] = "1"
    return env


def _index_env(path: Path) -> dict[str, str]:
    env = _base_env()
    env["GIT_INDEX_FILE"] = str(path)
    return env


def _git(
    root: Path,
    env: dict[str, str],
    *args: str,
    stdin: bytes | None = None,
) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(["git", "-C", str(root), *args], input=stdin, capture_output=True, env=env, check=False)


def _clocks() -> tuple[date, date]:
    today = date.today()
    # the gate module's own UTC: this file must still load under an older interpreter
    utc_today = datetime.now(currency.UTC).date()
    if os.environ.get("STAMP_STAGED_TEST_CLOCK") != "1":
        if os.environ.get("STAMP_STAGED_TODAY") or os.environ.get("STAMP_STAGED_UTC_TODAY"):
            _warn("test clock overrides ignored without STAMP_STAGED_TEST_CLOCK=1")
        return today, utc_today
    seam = os.environ.get("STAMP_STAGED_TODAY", "")
    if seam:
        try:
            today = date.fromisoformat(seam)
        except ValueError:
            _warn(f"STAMP_STAGED_TODAY={seam!r} is not an ISO date; using the host clock")
    seam = os.environ.get("STAMP_STAGED_UTC_TODAY", "")
    if seam:
        try:
            utc_today = date.fromisoformat(seam)
        except ValueError:
            _warn(f"STAMP_STAGED_UTC_TODAY={seam!r} is not an ISO date; using the host clock")
    return today, utc_today


def _toplevel() -> Path | None:
    erg = _git(Path.cwd(), _base_env(), "rev-parse", "--show-toplevel")
    if erg.returncode != 0:
        return None
    return Path(os.fsdecode(erg.stdout).strip())


def _git_dir(root: Path) -> Path:
    erg = _git(root, _base_env(), "rev-parse", "--absolute-git-dir")
    if erg.returncode != 0:
        raise NotMeasured(f"git cannot name its directory ({_tail(erg.stderr)})")
    return Path(os.fsdecode(erg.stdout).strip())


def _indexes(root: Path) -> tuple[Path, list[Path]]:
    """The index this commit is made from, and the other indexes that must carry the same stamps.

    For `commit -a` and `-i` git commits from its own `index.lock`; the real `index` is what stays after an
    abort. For `commit --only` git commits from a `next-index-<pid>.lock`, renames `index.lock` over the real
    index on success and keeps the real index on an abort: both need the stamp.
    """
    git_dir = _git_dir(root)
    real = git_dir / "index"
    set_by_git = os.environ.get("GIT_INDEX_FILE")
    commit_index = Path(set_by_git) if set_by_git else real
    if not commit_index.is_absolute():  # git means it relative to the hook's working directory
        commit_index = Path.cwd() / commit_index
    others: list[Path] = []
    if commit_index.parent.resolve() == git_dir.resolve():
        name = commit_index.name
        if name == "index.lock":
            others = [real]
        elif name.startswith("next-index-") and name.endswith(".lock"):
            pending = git_dir / "index.lock"
            if pending.is_file():
                others = [real, pending]
    return commit_index, [path for path in others if path.is_file()]


def _stage_entries(root: Path, env: dict[str, str], rels: list[str] | None = None) -> dict[str, tuple[str, str]]:
    """path -> (index mode, blob oid), stage 0 only; unmerged paths are skipped."""
    args = ["ls-files", "--stage", "-z"]
    if rels is not None:
        args += ["--", *rels]
    erg = _git(root, env, *args)
    if erg.returncode != 0:
        raise NotMeasured(f"git cannot read the index ({_tail(erg.stderr)})")
    entries: dict[str, tuple[str, str]] = {}
    for token in os.fsdecode(erg.stdout).split("\0"):
        if not token:
            continue
        head, _, path = token.partition("\t")
        mode, oid, stage = head.split(" ")
        if stage == "0":
            entries[path] = (mode, oid)
    return entries


def _tree_oid(root: Path, rev: str, path: str) -> str | None:
    erg = _git(root, _base_env(), "ls-tree", "-z", rev, "--", path)
    if erg.returncode != 0:
        raise NotMeasured(f"git cannot read the tree of {rev} ({_tail(erg.stderr)})")
    for token in os.fsdecode(erg.stdout).split("\0"):
        if token:
            return token.partition("\t")[0].split(" ")[2]
    return None


def _selected(root: Path, env: dict[str, str], entries: dict[str, tuple[str, str]]) -> list[str]:
    """The staged paths this commit changes: A, M and T; never D; no renames."""
    erg = _git(root, env, "diff-index", "--cached", "--no-renames", "--name-status", "-z", "HEAD")
    if erg.returncode != 0:
        raise NotMeasured(f"git cannot diff against HEAD ({_tail(erg.stderr)})")
    tokens = os.fsdecode(erg.stdout).split("\0")
    picked: list[str] = []
    for status, path in zip(tokens[0::2], tokens[1::2], strict=False):
        if status[:1] in ("A", "M", "T") and path in entries:
            picked.append(path)
    merge_head = _git_dir(root) / "MERGE_HEAD"
    if not merge_head.is_file():
        return picked
    try:
        parents = merge_head.read_text(encoding="utf-8").split()
    except (OSError, UnicodeError) as exc:
        raise StampingFailed(
            f"{merge_head}: cannot read merge parents ({exc}) — fix: restore a readable MERGE_HEAD"
        ) from exc
    kept: list[str] = []
    for path in picked:
        staged = entries[path][1]
        if any(staged == _tree_oid(root, parent, path) for parent in ["HEAD", *parents]):
            continue
        kept.append(path)
    return kept


def _staged_map(root: Path, env: dict[str, str]) -> tuple[list[dict], list[str]]:
    """The held-path map from the staged provenance.yaml, never the working copy."""
    entries = _stage_entries(root, env, ["provenance.yaml"])
    if "provenance.yaml" not in entries:
        raise NotMeasured("the staged provenance.yaml is missing")
    erg = _git(root, env, "cat-file", "blob", entries["provenance.yaml"][1])
    if erg.returncode != 0:
        raise NotMeasured("the staged provenance.yaml cannot be read")
    try:
        text = erg.stdout.decode("utf-8")
    except UnicodeDecodeError:
        raise NotMeasured("the staged provenance.yaml is not valid UTF-8") from None
    paths, excluded = currency.load_map(root, text=text)
    if any(not isinstance(rule, dict) or not isinstance(rule.get("prefix"), str) for rule in paths):
        raise NotMeasured("the staged provenance.yaml has a malformed path rule")
    if not any(rule.get("frontmatter") == "required" for rule in paths):
        raise NotMeasured("the staged provenance.yaml holds no `frontmatter: required` prefix")
    return paths, excluded


def validate_stamped(text: str, today: date) -> str | None:
    """A refusal reason when the prepared stamp would not hold, else None."""
    gelesen = currency.read_updated(text)
    if gelesen == currency.NO_FRONTMATTER:
        return "the stamped content has no frontmatter"
    if gelesen == currency.DUPLICATE:
        return "the stamped content has duplicate `updated:` lines"
    if gelesen == currency.UNREADABLE:
        return "the stamped content has an unreadable `updated:` date"
    if isinstance(gelesen, str):  # MISSING: a stamp must have written the line
        return f"the stamped content reports {gelesen} `updated:`"
    if gelesen != today:
        return f"the stamped content says {gelesen.isoformat()}, expected {today.isoformat()}"
    return None


def _snapshot(path: Path) -> tuple[bytes, os.stat_result]:
    return path.read_bytes(), path.stat()


def _replace_with(target: Path, data: bytes, before: os.stat_result, *, keep_times: bool) -> None:
    """Replace `target` in one step, keeping its mode (and, for a restored index, its times)."""
    tmp = target.with_name(f"{target.name}.stamp-new-{os.getpid()}")
    try:
        tmp.write_bytes(data)
        tmp.chmod(before.st_mode & 0o7777)
        if keep_times:
            os.utime(tmp, ns=(before.st_atime_ns, before.st_mtime_ns))
        tmp.replace(target)
    finally:
        tmp.unlink(missing_ok=True)


class _State:
    """What has been replaced so far, for an exact rollback."""

    def __init__(self) -> None:
        self.temporaries: list[Path] = []
        self.indexes: list[tuple[Path, bytes, os.stat_result]] = []
        self.written: list[tuple[Path, bytes, os.stat_result]] = []

    def discard_temporaries(self) -> None:
        for tmp in self.temporaries:
            tmp.unlink(missing_ok=True)

    def rollback(self) -> None:
        self.discard_temporaries()
        for path, data, before in [*self.indexes, *self.written]:
            try:
                _replace_with(path, data, before, keep_times=True)
            except OSError as exc:  # name it and go on: the other files must still be restored
                _warn(f"{path}: could not be restored ({exc})")


def _index_holds(root: Path, env: dict[str, str], path: str, text: str) -> bool:
    """Whether the index named by `env` stages exactly `text` at `path`."""
    listed = _git(root, env, "ls-files", "-s", "--", path)
    wanted = _git(root, env, "hash-object", "--stdin", stdin=text.encode("utf-8"))
    if listed.returncode or wanted.returncode or not listed.stdout.strip():
        return False
    return listed.stdout.split()[1] == wanted.stdout.strip()


def _index_staged_other(root: Path, env: dict[str, str], path: str) -> bool:
    """Whether the index named by `env` stages an edit of `path` that HEAD does not hold.

    A real index that still holds HEAD's blob (commit -a, -i, or --only without a separate staged
    edit) takes the stamp so git status stays clean (Q-7); one holding another staged edit keeps it.
    """
    listed = _git(root, env, "ls-files", "-s", "--", path)
    head = _git(root, _base_env(), "rev-parse", "--verify", "--quiet", f"HEAD:{path}")
    if listed.returncode or not listed.stdout.strip():
        return False
    return head.returncode != 0 or listed.stdout.split()[1] != head.stdout.strip()


def _publish_and_write(
    state: _State,
    root: Path,
    targets: list[Path],
    stamps: list[tuple[str, str, str, str]],
    new_oids: dict[str, str],
) -> list[str]:
    """Publish the stamped indexes and update matching working files.

    `targets` are the indexes to stamp, the commit's own first; `stamps` carries
    (path, mode, old_text, new_text). Every temporary index is complete before
    the first one is published.
    """
    commit_index = targets[0]
    # A commit index that is not one of git's own lock files must not be locked by anyone else.
    if not commit_index.name.endswith(".lock"):
        lock = commit_index.with_name(commit_index.name + ".lock")
        if lock.exists():
            raise StampingFailed(f"an index lock exists ({lock})")

    prepared: list[tuple[Path, Path, bytes, os.stat_result]] = []
    early_notices: list[str] = []
    for number, target in enumerate(targets):
        data, before = _snapshot(target)
        tmp = target.with_name(f".stamp-staged-{os.getpid()}-{number}")
        state.temporaries.append(tmp)
        tmp.write_bytes(data)
        # git tells a racily clean entry by the index file's time: the copy keeps it
        os.utime(tmp, ns=(before.st_atime_ns, before.st_mtime_ns))
        env = _index_env(tmp)
        for path, mode, old_text, _new in stamps:
            if number > 0 and not _index_holds(root, env, path, old_text) and _index_staged_other(root, env, path):
                # The real index carries a different staged blob for this path (commit --only with
                # partly staged edits): leave it as the user staged it (phase-6 P6-2).
                early_notices.append(f"stamp_staged: {path}: the real index holds other staged edits — left unchanged")
                continue
            erg = _git(root, env, "update-index", "--add", "--cacheinfo", f"{mode},{new_oids[path]},{path}")
            if erg.returncode != 0:
                raise StampingFailed(f"{path}: staging the stamp failed ({_tail(erg.stderr)})")
        prepared.append((target, tmp, data, before))

    for target, tmp, data, before in prepared:
        tmp.replace(target)
        state.indexes.append((target, data, before))

    notices: list[str] = list(early_notices)
    for path, _mode, old_text, new_text in stamps:
        work = root / path
        try:
            if work.is_symlink():
                notices.append(f"stamp_staged: {path}: the working copy is a link — left unchanged")
                continue
            pre, before = _snapshot(work)
        except OSError:
            notices.append(f"stamp_staged: {path}: the working copy is unreadable or missing — left unchanged")
            continue
        if pre != old_text.encode("utf-8"):
            notices.append(f"stamp_staged: {path}: the working copy differs from the staged content — left unchanged")
            continue
        try:
            _replace_with(work, new_text.encode("utf-8"), before, keep_times=False)
        except OSError as exc:
            raise StampingFailed(f"{path}: the working copy could not be written ({exc})") from None
        state.written.append((work, pre, before))
    return notices


def main() -> int:
    root = _toplevel()
    if root is None:
        _warn("not measured — not inside a git work tree; continuing without stamping")
        return 0
    if currency is None:
        _warn(f"not measured — the currency gate is not importable ({IMPORT_PROBLEM}); continuing without stamping")
        return 0
    try:
        currency.preflight(root)
        commit_index, others = _indexes(root)
        if not commit_index.is_file():
            raise NotMeasured("the index this commit would write does not exist")
        paths, excluded = _staged_map(root, _index_env(commit_index))
        entries = _stage_entries(root, _index_env(commit_index))
        if not any(currency.is_held(path, paths, excluded) for path in entries):
            raise NotMeasured("the staged held document set is empty")
        selected = _selected(root, _index_env(commit_index), entries)
    except StampingFailed as exc:
        _warn(f"{exc} — commit refused; nothing was written")
        return 1
    except (currency.CannotMeasure, NotMeasured) as exc:
        _warn(f"not measured — {exc}; continuing without stamping")
        return 0

    held = sorted(p for p in selected if currency.is_held(p, paths, excluded))
    stamps: list[tuple[str, str, str, str]] = []
    refusals: list[str] = []
    today, utc_today = _clocks()
    future_limit = utc_today + timedelta(days=1)
    for path in held:
        mode, oid = entries[path]
        if mode == "120000":
            # Resolve through the staged index, never through an unstaged target.
            target = path
            seen: set[str] = set()
            while target in entries and entries[target][0] == "120000" and target not in seen:
                seen.add(target)
                link = _git(root, _base_env(), "cat-file", "blob", entries[target][1])
                if link.returncode:
                    break
                target = posixpath.normpath(posixpath.join(posixpath.dirname(target), os.fsdecode(link.stdout)))
            if target not in entries or entries[target][0] == "120000":
                # One rule for held links (phase-6 P6-3, third symlink finding): a held link whose
                # target is not a staged regular file cannot be judged from the commit, so it refuses.
                refusals.append(
                    f"{path}: the link target {target} is not a staged regular file — commit refused; "
                    "fix: replace the link by the file, or stage its target"
                )
                continue
            # The gate follows a held link and judges the content, whoever holds the target
            # (phase-6 R-1); only a held, staged target is stamped by this hook itself.
            target_held = currency.is_held(target, paths, excluded)
            blob = _git(root, _base_env(), "cat-file", "blob", entries[target][1])
            try:
                result = currency.read_updated(blob.stdout.decode("utf-8")) if blob.returncode == 0 else None
            except UnicodeError:
                result = None
            if isinstance(result, date) and today <= result <= future_limit:
                continue
            if target in held and entries[target][0] != "120000":
                continue  # the selected target is checked and stamped separately
            if target_held:
                refusals.append(f"{path}: link target needs a stamp — commit refused; fix: stage the target")
            else:
                refusals.append(
                    f"{path}: link target {target} carries no current `updated:` — commit refused; fix: {FIX_HAND}"
                )
            continue
        erg = _git(root, _base_env(), "cat-file", "blob", oid)
        if erg.returncode != 0:
            refusals.append(f"{path}: the staged blob cannot be read — commit refused; fix: stage the file again")
            continue
        try:
            text = erg.stdout.decode("utf-8")
        except UnicodeDecodeError:
            refusals.append(f"{path}: not valid UTF-8 — commit refused; fix: save the file as UTF-8")
            continue
        gelesen = currency.read_updated(text)
        if gelesen in (currency.NO_FRONTMATTER, currency.DUPLICATE):
            refusals.append(f"{path}: {gelesen} — commit refused; fix: {FIX_HAND}")
            continue
        if gelesen == currency.UNREADABLE:
            refusals.append(f"{path}: unreadable `updated:` date — commit refused; fix: {FIX_HAND}")
            continue
        if isinstance(gelesen, date) and today <= gelesen <= future_limit:
            continue  # current: the document is left unchanged
        new_text = currency.stamped(text, today)
        reason = validate_stamped(new_text, today)
        if reason is not None:
            refusals.append(f"{path}: {reason} — commit refused; fix: {FIX_HAND}")
            continue
        if new_text != text:
            stamps.append((path, mode, text, new_text))
    if refusals:
        for line in refusals:
            print(line, file=sys.stderr)
        _warn("the commit is refused; nothing was written")
        return 1
    if not stamps:
        return 0

    new_oids: dict[str, str] = {}
    for path, _mode, _old, new_text in stamps:
        erg = _git(root, _base_env(), "hash-object", "-w", "--stdin", stdin=new_text.encode("utf-8"))
        if erg.returncode != 0:
            _warn(f"{path}: git hash-object failed ({_tail(erg.stderr)}) — commit refused; nothing was written")
            return 1
        new_oids[path] = erg.stdout.decode("ascii", errors="replace").strip()

    state = _State()
    try:
        notices = _publish_and_write(state, root, [commit_index, *others], stamps, new_oids)
    except Exception as exc:  # noqa: BLE001 — any late fault must still restore the exact state
        state.rollback()
        _warn(f"{exc} — commit refused; stamping rolled back")
        return 1
    finally:
        state.discard_temporaries()
    for line in notices:
        print(line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
