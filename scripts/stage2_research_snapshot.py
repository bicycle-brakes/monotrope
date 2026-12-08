"""Transient frozen research inputs; model dispatch belongs to the runner."""

from __future__ import annotations

import base64
import binascii
import hashlib
import json
import math
import os
import re
import stat
import tempfile
import time
from pathlib import Path, PurePosixPath

import research_records
from stage2_research_history import ResearchHistoryError, _git


class ResearchSnapshotError(ValueError):
    """Preparation or drift-check failure, never successful empty evidence."""

    exit_code = 1


# Paths whose changes alone never break a resume binding (criteria 14 and 26): the generated plans
# index a publication regenerates, and every evidence sidecar, whose bytes research.md's own digest
# pins at the next start.
IGNORED_BINDING_PATHS = frozenset({"plans/INDEX.md"})


def _binding_relevant(path: str) -> bool:
    return path not in IGNORED_BINDING_PATHS and not research_records.is_evidence_path(path)


def _relative(path):
    if not isinstance(path, str) or not path or "\0" in path or "\\" in path:
        raise ResearchSnapshotError("invalid frozen input path")
    parsed = PurePosixPath(path)
    if not parsed.parts or parsed.is_absolute() or ".." in parsed.parts or str(parsed) != path:
        raise ResearchSnapshotError("invalid frozen input path")
    return parsed


def _remaining(deadline):
    if time.monotonic() >= deadline:
        raise ResearchSnapshotError("frozen input deadline expired")


def _index_entry(root, path, deadline, mode):
    """The object id the index records for ``path`` with ``mode``; anything else is not an input of that kind."""
    entry = _git(root, deadline, "ls-files", "--stage", "-z", "--", path).split("\0")[0]
    meta, _tab, name = entry.partition("\t")
    fields = meta.split()
    if name != path or len(fields) != 3 or fields[0] != mode:
        raise ResearchSnapshotError("frozen input is not a regular file: " + path)
    return fields[1]


def _read(root, path, deadline):
    """Never follow a file or directory symlink to an ambient input.

    A symbolic link git tracks as one (mode 120000) is frozen as its target text, read without following it,
    as git stores it; a tracked submodule (mode 160000) as the commit its gitlink records (deep review RS-2-2).
    Neither reads anything outside the repository; any other link or directory is refused as before.
    """
    parts = _relative(path).parts
    _remaining(deadline)
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        for part in parts[:-1]:
            _remaining(deadline)
            child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd)
            fd = child
        mode = os.stat(parts[-1], dir_fd=fd, follow_symlinks=False).st_mode  # noqa: PTH116 - relative to dir_fd
        if stat.S_ISLNK(mode):
            _index_entry(root, path, deadline, "120000")
            return b"symlink " + os.fsencode(os.readlink(parts[-1], dir_fd=fd))  # noqa: PTH115 - relative to dir_fd
        if stat.S_ISDIR(mode):
            return b"gitlink " + _index_entry(root, path, deadline, "160000").encode("ascii")
        child = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        os.close(fd)
        fd = child
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ResearchSnapshotError("frozen input is not a regular file: " + path)
        chunks = []
        while True:
            _remaining(deadline)
            chunk = os.read(fd, 1024 * 1024)
            if not chunk:
                return b"".join(chunks)
            chunks.append(chunk)
    except OSError as error:
        raise ResearchSnapshotError("cannot freeze input: " + path) from error
    finally:
        os.close(fd)


def _inventory(root, change, deadline):
    tracked = _git(root, deadline, "ls-files", "--cached", "-z").split("\0")
    untracked = _git(root, deadline, "ls-files", "--others", "--exclude-standard", "-z", "--", change).split("\0")
    result = []
    for values in (tracked, untracked):
        paths = [value for value in values if value]
        if len(set(paths)) != len(paths):
            raise ResearchSnapshotError("ambiguous frozen input inventory")
        for path in paths:
            _relative(path)
        result.append(set(paths))
    return result


def _without_updated(data):
    match = re.match(rb"---\r?\n(.*?)\r?\n---", data, re.S)
    if not match:
        return data
    header = re.sub(rb"(?m)^updated:[^\r\n]*", b"updated:", match.group(1), count=1)
    return data[: match.start(1)] + header + data[match.end(1) :]


class FrozenResearchState:
    """Own the disposable copies until publication or abort, then delete them."""

    def __init__(self, root, change, deadline, scratch):
        self.root = root
        self.change = change
        self.deadline = deadline
        self._scratch = scratch
        self.directory = Path(scratch.name)
        self._files = {}

    def __enter__(self):
        return self

    def __exit__(self, *_exception):
        self.close()

    def close(self):
        self._scratch.cleanup()

    def sources(self):
        return {path: copy.read_bytes() for path, copy in self._files.items()}

    def manifest(self):
        return json.loads(json.dumps(self._manifest))

    def changed_paths(self, *, owned_research_bytes=None, deadline=None):
        """Only the exact caller-owned research append/restamp may be exempt.

        A check made long after the freeze passes its own `deadline`: the freezing deadline has expired by then.
        """
        deadline = self.deadline if deadline is None else deadline
        try:
            tracked, untracked = _inventory(self.root, self.change, deadline)
            changed = self._tracked ^ tracked | self._untracked ^ untracked
            if _git(self.root, deadline, "rev-parse", "--verify", "HEAD").strip() != self._manifest["head"]:
                changed.add("HEAD")
            research = self.change + "/research.md"
            if owned_research_bytes is not None:
                if not isinstance(owned_research_bytes, bytes) or research not in self._files:
                    raise ResearchSnapshotError("invalid runner-owned research bytes")
                if not _without_updated(owned_research_bytes).startswith(
                    _without_updated(self._files[research].read_bytes())
                ):
                    raise ResearchSnapshotError("runner-owned research must preserve its frozen prefix")
            for path, copy in self._files.items():
                try:
                    now = _read(self.root, path, deadline)
                except ResearchSnapshotError:
                    changed.add(path)
                    continue
                expected = (
                    owned_research_bytes if path == research and owned_research_bytes is not None else copy.read_bytes()
                )
                if now != expected:
                    changed.add(path)
            return sorted(changed)
        except (OSError, ResearchHistoryError) as error:
            raise ResearchSnapshotError("cannot check frozen input state") from error


def freeze_research_state(root, change, *, deadline, scratch_parent=None):
    """Freeze working bytes, including untracked non-ignored change inputs."""
    _relative(change)
    if type(deadline) not in (int, float) or not math.isfinite(deadline):
        raise ResearchSnapshotError("frozen input deadline must be a finite timestamp")
    root = Path(root).resolve(strict=True)
    scratch = tempfile.TemporaryDirectory(prefix="research-inputs-", dir=scratch_parent)
    state = FrozenResearchState(root, change, deadline, scratch)
    try:
        if state.directory.resolve().is_relative_to(root):
            raise ResearchSnapshotError("frozen copies must stay outside the repository")
        head = _git(root, deadline, "rev-parse", "--verify", "HEAD").strip()
        if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", head):
            raise ResearchSnapshotError("invalid frozen HEAD")
        tracked, untracked = _inventory(root, change, deadline)
        if tracked & untracked:
            raise ResearchSnapshotError("ambiguous tracked/untracked inventory")
        state._tracked, state._untracked = tracked, untracked
        digests = {}
        for index, path in enumerate(sorted(tracked | untracked)):
            data = _read(root, path, deadline)
            copy = state.directory / str(index)
            copy.write_bytes(data)
            state._files[path] = copy
            digests[path] = hashlib.sha256(data).hexdigest()
        digest = hashlib.sha256(
            json.dumps({"head": head, "paths": digests}, sort_keys=True, separators=(",", ":")).encode()
        ).hexdigest()
        state._manifest = {
            "head": head,
            "digest": digest,
            "paths": digests,
            "untracked": {path: digests[path] for path in sorted(untracked)},
        }
        if state.changed_paths():
            raise ResearchSnapshotError("inputs changed while being frozen")
        return state
    except BaseException as error:
        state.close()
        if isinstance(error, ResearchSnapshotError):
            raise
        if isinstance(error, OSError | ValueError):
            raise ResearchSnapshotError("cannot freeze research inputs") from error
        raise


def _sha256(data):
    return hashlib.sha256(data).hexdigest()


def stored_binding(
    manifest,
    research_path,
    research_bytes,
    *,
    append=None,
    publication=None,
    publication_day=None,
    brief=None,
    evidence=None,
):
    """The resume binding of one frozen state, in the shape the state store keeps (Q-13).

    ``research_bytes`` are the frozen bytes of ``research_path``; ``append`` are the exact bytes
    the runner will add to them, recorded before the write so a crash between the two is covered.
    ``publication`` are the runner-prepared bytes the append lands on — the corrected provenance
    header, the skeleton notices removed — recorded so a resume accepts exactly what was published
    and nothing else. ``publication_day`` is required whenever ``publication`` is supplied; the
    exact bytes and day are retained together, so a later resume never recomputes that header
    from live bytes or a new date. ``evidence`` records the published sidecar - its change-relative
    path, the envelope digest and the exact append bytes carrying the reference - so a publication
    whose reference was lost can be restored verbatim at the next start (criteria 11 and 27).
    """
    paths = dict(manifest["paths"])
    if research_path not in paths or paths[research_path] != _sha256(research_bytes):
        raise ResearchSnapshotError("research bytes do not belong to the frozen state")
    binding = {
        "paths": paths,
        "research": research_path,
        "research_normalised_sha256": _sha256(_without_updated(research_bytes)),
    }
    if append is not None:
        if not isinstance(append, bytes):
            raise ResearchSnapshotError("invalid runner-owned research bytes")
        binding["append"] = {"sha256": _sha256(append), "length": len(append)}
    if evidence is not None:
        path, digest, reference = _evidence_fields(evidence)
        binding["evidence"] = {
            "path": path,
            "sha256": digest,
            "reference": {"base64": base64.b64encode(reference).decode("ascii"), "sha256": _sha256(reference)},
        }
    if publication is not None:
        if not isinstance(publication, bytes):
            raise ResearchSnapshotError("invalid runner-prepared research bytes")
        if not isinstance(publication_day, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", publication_day):
            raise ResearchSnapshotError("runner-prepared research requires a publication day")
        binding["research_publication_normalised_sha256"] = _sha256(_without_updated(publication))
        binding["research_publication"] = {
            "base64": base64.b64encode(publication).decode("ascii"),
            "day": publication_day,
        }
    if brief is not None:
        if not isinstance(brief, bytes):
            raise ResearchSnapshotError("invalid prepared research brief")
        binding["research_brief"] = {"base64": base64.b64encode(brief).decode("ascii"), "sha256": _sha256(brief)}
    return binding


def _evidence_fields(evidence):
    """The validated (path, digest, reference bytes) of one evidence record, or a snapshot error."""
    if not isinstance(evidence, tuple) or len(evidence) != 3:
        raise ResearchSnapshotError("invalid evidence record")
    path, digest, reference = evidence
    if not isinstance(path, str) or not research_records.is_evidence_path(path):
        raise ResearchSnapshotError("invalid evidence path")
    if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise ResearchSnapshotError("invalid evidence digest")
    if not isinstance(reference, bytes) or not reference:
        raise ResearchSnapshotError("invalid evidence reference bytes")
    return path, digest, reference


def stored_brief(binding):
    """Read the frozen research portion of a private brief, after source verification."""
    record = binding.get("research_brief")
    if record is None:
        return None
    try:
        data = base64.b64decode(record["base64"], validate=True)
        if _sha256(data) != record["sha256"]:
            raise ValueError("brief digest mismatch")
    except (KeyError, TypeError, ValueError, binascii.Error) as error:
        raise ResearchSnapshotError("malformed stored research brief") from error
    return data


def stored_publication(binding):
    """Read the exact planned publication and its day, if a new-format binding records them."""
    record = binding.get("research_publication")
    if record is None:
        if "research_publication_normalised_sha256" in binding:
            raise ResearchSnapshotError("stored publication has no exact bytes and publication day")
        return None
    try:
        data = base64.b64decode(record["base64"], validate=True)
        day = record["day"]
        if not isinstance(day, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
            raise ValueError("invalid publication day")
        if _sha256(_without_updated(data)) != binding["research_publication_normalised_sha256"]:
            raise ValueError("publication bytes do not match their digest")
    except (KeyError, TypeError, ValueError, binascii.Error) as error:
        raise ResearchSnapshotError("malformed stored publication") from error
    return data, day


def stored_evidence(binding):
    """Read the stored evidence record - path, envelope digest and exact reference bytes - if one exists.

    ``None`` when the binding predates the evidence record; a malformed record is a snapshot error,
    never a silent fallback, because the reference bytes are what restore a lost publication.
    """
    record = binding.get("evidence")
    if record is None:
        return None
    try:
        path, digest = record["path"], record["sha256"]
        if not isinstance(path, str) or not research_records.is_evidence_path(path):
            raise ValueError("invalid evidence path")
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError("invalid evidence digest")
        carried = record["reference"]
        data = base64.b64decode(carried["base64"], validate=True)
        if _sha256(data) != carried["sha256"] or not isinstance(data, bytes) or not data:
            raise ValueError("invalid reference bytes")
    except (KeyError, TypeError, ValueError, binascii.Error) as error:
        raise ResearchSnapshotError("malformed stored evidence record") from error
    return path, digest, data


def changed_against_stored(manifest, research_path, research_bytes, stored):
    """Paths whose bytes differ from a stored binding; empty means the binding holds.

    HEAD is not compared. ``research.md`` is compared without the stored run's own appended tail
    (its length and digest must both match) and without the ``updated:`` restamp. When the binding
    records a publication, the prefix under that tail must additionally be exactly the prepared
    corrected bytes: the original bytes alone count before the publication was written, and any
    foreign header or body edit between the two stays a change. Evidence sidecars and the generated
    plans index are never compared (criteria 14 and 26): regenerating the index or restamping a
    sidecar header alone repeats no valid work - a sidecar's content is pinned by the digest its
    reference in research.md carries, which the runner verifies against the live bytes at start.
    """
    try:
        research = stored["research"]
        stored_paths = stored["paths"]
        normalised = stored["research_normalised_sha256"]
        append = stored.get("append")
        publication = stored.get("research_publication_normalised_sha256")
    except (KeyError, TypeError) as error:
        raise ResearchSnapshotError("malformed stored binding") from error
    if research != research_path:
        raise ResearchSnapshotError("stored binding names another research path")
    current = manifest["paths"]
    changed = {
        path
        for path in set(current) | set(stored_paths)
        if path != research and _binding_relevant(path) and current.get(path) != stored_paths.get(path)
    }
    try:
        stored_publication(stored)
        stored_brief(stored)
    except ResearchSnapshotError:
        # A corrupt publication cannot authorize reuse, even before its append was written.
        changed.add(research)
    # The append was recorded but never written, or there was none: the frozen bytes themselves.
    holds = _sha256(_without_updated(research_bytes)) == normalised
    if not holds and append is not None and 0 < append["length"] <= len(research_bytes):
        cut = len(research_bytes) - append["length"]
        if _sha256(research_bytes[cut:]) == append["sha256"]:
            expected = normalised if publication is None else publication
            holds = _sha256(_without_updated(research_bytes[:cut])) == expected
    present = research in current and research in stored_paths
    if not present or not holds:
        changed.add(research)
    return sorted(changed)
