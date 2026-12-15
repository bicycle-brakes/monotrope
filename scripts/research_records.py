"""The one strict reader of research run envelopes and evidence sidecars.

A research publication now has two supported forms:

- the legacy inline envelope: every fenced `research-swarm/v2` record stands
  between the run markers in `research.md` itself;
- the referenced sidecar: the run envelope in `research.md` carries no records,
  only an evidence reference line - `evidence: research-evidence/<run>.md ·
  sha256 <hex>` - naming a sidecar file under the change's `research-evidence/`
  directory. The sidecar holds the complete original envelope (all fenced
  records, the audit and the status line) behind its own frontmatter; the
  digest covers exactly the envelope bytes, frontmatter excluded, so stamping
  the frontmatter or archiving the folder never invalidates a publication.

Every consumer - the handoff gate, the census, the runner - reads envelopes
through this module, so the two forms cannot drift apart. Anything ambiguous,
missing, altered, duplicated or outside the change folder is a refused
measurement (``EvidenceProblem``), never silently accepted evidence.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

KINDS = ("manifest", "map", "history", "report", "partial", "reconciliation", "inventory")
# The manifest marker a run records at its start when its items are rated blocking or recommended.
# A record without it is a historical one: every item keeps the answer requirement.
HANDOFF_RULE = "blocking-v1"
_OPEN = re.compile(r"^<!-- research-swarm/v2 run ([0-9a-f]+) -->$")
_CLOSE = "<!-- /research-swarm/v2 -->"
_FENCE_V2 = re.compile(r"^(`{3,})research-swarm/v2 (\S+)$")
_FENCE_ANY = re.compile(r"^ {0,3}(`{3,}|~{3,})")
# The evidence reference stands at column 0 inside its run envelope, so rendered
# model text (every line of it a list item or an indented continuation) cannot
# forge one.
REFERENCE = re.compile(
    r"(?:\A|(?<=[\r\n]))evidence: (research-evidence/([0-9a-f]{32})\.md) · sha256 ([0-9a-f]{64})[ \t]*(?=[\r\n]|\Z)"
)
EVIDENCE_ACTIVE = re.compile(r"\Aplans/changes/(?!archive/)[^/]+/research-evidence/([0-9a-f]{32})\.md\Z")
EVIDENCE_ARCHIVE = re.compile(
    r"\Aplans/changes/archive/[0-9]{4}-[0-9]{2}-[0-9]{2}-[^/]+/research-evidence/([0-9a-f]{32})\.md\Z"
)
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.S)
_FRONTMATTER_BYTES = re.compile(rb"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.S)
EVIDENCE_DIR = "research-evidence"


class EvidenceProblem(ValueError):
    """The evidence cannot be measured: ambiguous, altered, missing or misplaced."""


def no_duplicate_pairs(pairs: list[tuple[str, object]]) -> dict:
    keys = [key for key, _ in pairs]
    repeated = sorted({key for key in keys if keys.count(key) > 1})
    if repeated:
        raise ValueError(f"the key {repeated[0]!r} stands twice in one object")
    return dict(pairs)


def validate_manifest(blocks: dict[str, list[tuple[str, str]]], run_id: str, label: str) -> dict:
    """Apply the same manifest rules to referenced evidence and inline records."""
    where = f"{label} run {run_id}"
    manifests = blocks.get("manifest", [])
    if not manifests:
        raise EvidenceProblem(f"{where}: no manifest record")
    if len(manifests) > 1:
        raise EvidenceProblem(f"{where}: more than one manifest record")
    body, source = manifests[0]
    try:
        manifest = json.loads(body, object_pairs_hook=no_duplicate_pairs)
    except ValueError as error:
        raise EvidenceProblem(f"{source}: a record is not valid JSON ({error})") from error
    if (
        not isinstance(manifest, dict)
        or manifest.get("schema") != "research-swarm/v2"
        or manifest.get("run_id") != run_id
        or not isinstance(manifest.get("status"), str)
        or not isinstance(manifest.get("class"), str)
        or not isinstance(manifest.get("given_neighbours", []), list)
        or not all(isinstance(item, str) for item in manifest.get("given_neighbours", []))
        or ("handoff_rule" in manifest and manifest["handoff_rule"] != HANDOFF_RULE)
    ):
        raise EvidenceProblem(f"{where}: the manifest is malformed or names another run")
    return manifest


def is_evidence_path(path: str) -> bool:
    """Whether a repository-relative path is an evidence sidecar of an active or archived change."""
    return bool(EVIDENCE_ACTIVE.match(path) or EVIDENCE_ARCHIVE.match(path))


def reference_line(path: str, digest: str) -> str:
    """The exact evidence reference line for a change-relative sidecar path and its envelope digest."""
    if not re.fullmatch(r"research-evidence/[0-9a-f]{32}\.md", path):
        raise EvidenceProblem(f"invalid evidence path {path!r}")
    if not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise EvidenceProblem("invalid envelope digest")
    return f"evidence: {path} · sha256 {digest}"


def sidecar_frontmatter(title: str, bead: str, day: str, producer: str) -> str:
    """The plans-registry frontmatter of one new sidecar: draft, today, the run's bead, truthful provenance."""
    review = "review: {status: pending, approved_by: null, approved_at: null}"
    return (
        f'---\ntitle: "{title}"\nstatus: draft\nimplementation_status: none\ndate: {day}\n'
        f"last_reviewed: {day}\nupdated: {day}\nbead: {bead}\nprovenance: ai-drafted-reviewed\n"
        f'produced_by: {{kind: llm-session, name: {producer}, version: "{day}"}}\n{review}\n'
        "tags: [research, evidence]\n---\n"
    )


def envelope_bytes(data: bytes) -> bytes:
    """The envelope bytes of one sidecar: everything after its frontmatter, which the digest excludes."""
    matched = _FRONTMATTER_BYTES.match(data)
    if matched is None:
        raise EvidenceProblem("the evidence sidecar has no frontmatter")
    body = data[matched.end() :]
    if not body.strip():
        raise EvidenceProblem("the evidence sidecar holds no envelope")
    return body


def envelope_digest(data: bytes) -> str:
    """The SHA-256 digest of the sidecar's envelope bytes, frontmatter excluded."""
    return hashlib.sha256(envelope_bytes(data)).hexdigest()


def lines(text: str) -> list[str]:
    """The text's lines, broken only at LF, CRLF and CR (deep review RS-1-2).

    ``str.splitlines`` also breaks at U+2028, U+2029 and U+0085, characters JSON keeps raw inside a
    string, so a record whose web excerpt carries one would no longer parse.
    """
    return re.split(r"\r\n|\r|\n", text)


def line_starts(text: str) -> list[int]:
    """The start offset of every line, split exactly like `lines`."""
    starts = [0]
    for separator in re.finditer(r"\r\n|\r|\n", text):
        starts.append(separator.end())
    return starts


@dataclass
class Envelope:
    """One run envelope found by the structural walk: extent, exact text and fenced record blocks."""

    run_id: str
    text: str
    start: int
    end: int
    blocks: dict[str, list[tuple[str, str]]] = field(default_factory=dict)

    @property
    def span(self) -> tuple[int, int]:
        return self.start, self.end


def parse_envelopes(text: str, label: str) -> list[Envelope]:
    """Every v2 run envelope of one text, as extents plus fenced record blocks.

    A run envelope's opening and closing lines are hard boundaries (deep review RS-1-9): they end a
    foreign Markdown fence that earlier prose left open, so such a fence never hides a run. An
    envelope that never closes, a record outside an envelope and an unknown record kind are refused.
    The verdicts and messages are the handoff gate's own, moved here so every consumer shares them.
    """
    envelopes: list[Envelope] = []
    walked = lines(text)
    starts = line_starts(text)
    envelope: str | None = None
    envelope_line = 0
    blocks: dict[str, list[tuple[str, str]]] = {}
    index = 0
    other: tuple[str, int] | None = None
    while index < len(walked):
        line = walked[index]
        index += 1
        if other is not None and (_OPEN.match(line) or line == _CLOSE):
            other = None
        if other is not None:
            closed = _FENCE_ANY.match(line)
            if (
                closed
                and closed.group(1)[0] == other[0]
                and len(closed.group(1)) >= other[1]
                and line.strip() == closed.group(1)
            ):
                other = None
            continue
        v2 = _FENCE_V2.match(line)
        if v2:
            if envelope is None:
                raise EvidenceProblem(f"{label}: a research-swarm/v2 record stands outside a run envelope")
            ticks, kind = v2.group(1), v2.group(2)
            if kind not in KINDS:
                raise EvidenceProblem(f"{label}: unknown record kind {kind!r}")
            body = []
            while index < len(walked) and walked[index] != ticks:
                body.append(walked[index])
                index += 1
            if index >= len(walked):
                raise EvidenceProblem(f"{label}: a {kind} record is never closed")
            index += 1
            blocks.setdefault(kind, []).append(("\n".join(body), f"{label} run {envelope} {kind}"))
            continue
        fence = _FENCE_ANY.match(line)
        if fence:
            other = (fence.group(1)[0], len(fence.group(1)))
            continue
        opened = _OPEN.match(line)
        if opened:
            if envelope is not None:
                raise EvidenceProblem(f"{label}: run {opened.group(1)} opens inside run {envelope}")
            envelope, blocks = opened.group(1), {}
            envelope_line = index - 1
        elif line == _CLOSE:
            if envelope is None:
                raise EvidenceProblem(f"{label}: a run envelope closes that never opened")
            end = starts[index - 1] + len(line)
            envelopes.append(Envelope(envelope, text[starts[envelope_line] : end], starts[envelope_line], end, blocks))
            envelope = None
    if envelope is not None:
        raise EvidenceProblem(f"{label}: run {envelope} is never closed")
    return envelopes


@dataclass
class Reference:
    """One evidence reference line: the change-relative path, its run and the envelope digest."""

    path: str
    run_id: str
    digest: str
    start: int


def reference_lines(text: str) -> list[Reference]:
    """Every evidence reference line of one text, in document order."""
    refs = []
    fence = None
    for line, start in zip(lines(text), line_starts(text), strict=True):
        if _OPEN.match(line) or line == _CLOSE:
            fence = None
        marker = _FENCE_ANY.match(line)
        if fence is not None:
            if (
                marker
                and marker.group(1)[0] == fence[0]
                and len(marker.group(1)) >= fence[1]
                and line.strip() == marker.group(1)
            ):
                fence = None
            continue
        if marker:
            fence = (marker.group(1)[0], len(marker.group(1)))
            continue
        if line.startswith("evidence:"):
            match = REFERENCE.fullmatch(line)
            if match is None:
                raise EvidenceProblem(f"malformed evidence reference: {line}")
            refs.append(Reference(match.group(1), match.group(2), match.group(3), start))
    return refs


@dataclass
class Publication:
    """One run publication: the envelope in `research.md`, and the sidecar that holds its records.

    ``records`` carries the fenced blocks of the sidecar's own envelope when one was read; for an
    inline publication the envelope's own blocks are the records.
    """

    envelope: Envelope
    sidecar: str | None = None
    digest: str | None = None
    records: dict[str, list[tuple[str, str]]] | None = None
    evidence_envelope: Envelope | None = None

    @property
    def run_id(self) -> str:
        return self.envelope.run_id

    @property
    def span(self) -> tuple[int, int]:
        return self.envelope.span

    @property
    def blocks(self) -> dict[str, list[tuple[str, str]]]:
        return self.envelope.blocks if self.records is None else self.records


def read_sidecar(envelope: Envelope, folder: Path, label: str) -> Publication:
    """Resolve one run envelope's single evidence reference against the change folder, strictly.

    The reference must be the only one of its envelope, must name this run's own sidecar, and the
    sidecar must exist under the change folder, carry frontmatter, hold exactly one envelope of the
    same run id, and match the reference's digest over its envelope bytes. Every deviation is an
    ``EvidenceProblem`` naming the sidecar.
    """
    refs = reference_lines(envelope.text)
    if len(refs) != 1:
        raise EvidenceProblem(f"{label}: run {envelope.run_id} carries {len(refs)} evidence reference lines")
    if envelope.blocks:
        raise EvidenceProblem(f"{label}: run {envelope.run_id} carries inline records and an evidence reference")
    ref = refs[0]
    if ref.path != f"{EVIDENCE_DIR}/{envelope.run_id}.md":
        raise EvidenceProblem(
            f"{label}: run {envelope.run_id} references {ref.path}, which is not this run's own sidecar"
        )
    target = folder / ref.path
    try:
        evidence_dir = folder.resolve() / EVIDENCE_DIR
        if evidence_dir.resolve() != evidence_dir or target.resolve().parent != evidence_dir:
            raise EvidenceProblem(f"{label}: {ref.path} resolves outside the change evidence directory")
        data = target.read_bytes()
    except OSError as error:
        raise EvidenceProblem(
            f"{label}: the referenced evidence sidecar cannot be read: {ref.path} ({error})"
        ) from error
    try:
        body = envelope_bytes(data)
    except EvidenceProblem as error:
        raise EvidenceProblem(f"{label}: {ref.path}: {error}") from error
    if hashlib.sha256(body).hexdigest() != ref.digest:
        raise EvidenceProblem(f"{label}: {ref.path} does not match the digest its reference records")
    sub_label = f"{label} evidence {ref.path}"
    try:
        decoded = body.decode("utf-8")
    except UnicodeDecodeError as error:
        raise EvidenceProblem(f"{sub_label}: evidence is not UTF-8") from error
    subs = parse_envelopes(decoded, sub_label)
    if len(subs) != 1:
        raise EvidenceProblem(f"{sub_label}: holds {len(subs)} run envelopes, exactly one expected")
    sub = subs[0]
    if sub.start != 0 or decoded[sub.end :] not in ("", "\n", "\r\n", "\r"):
        raise EvidenceProblem(f"{sub_label}: text outside the run envelope")
    if sub.run_id != envelope.run_id:
        raise EvidenceProblem(f"{sub_label}: holds run {sub.run_id}, not run {envelope.run_id}")
    if reference_lines(sub.text):
        raise EvidenceProblem(f"{sub_label}: an evidence sidecar carries no reference of its own")
    validate_manifest(sub.blocks, sub.run_id, sub_label)
    return Publication(
        envelope=envelope, sidecar=ref.path, digest=ref.digest, records=sub.blocks, evidence_envelope=sub
    )


def is_published(text: str, run_id: str, folder: Path | None) -> bool:
    """Whether research text holds a publication of this run the shared reader accepts.

    An inline envelope counts once it parses; a referenced one only when its sidecar resolves
    through ``read_sidecar``. An envelope the reader refuses - unparsable text, a missing or
    altered sidecar, a doubled reference - is no publication, so the state store never decides
    "was published" with a weaker test than the gate (L2-6).
    """
    try:
        envelopes = parse_envelopes(text, "research.md")
    except EvidenceProblem:
        return False
    for envelope in envelopes:
        if envelope.run_id != run_id:
            continue
        try:
            if not reference_lines(envelope.text):
                return True
            if folder is None:
                return False
            read_sidecar(envelope, folder, "research.md")
        except EvidenceProblem:
            return False
        return True
    return False


def referenced_paths(text: str) -> set[str]:
    """Sidecar paths referenced within publication envelopes."""
    return {ref.path for envelope in parse_envelopes(text, "research.md") for ref in reference_lines(envelope.text)}


def orphan_sidecars(text: str, folder: Path) -> list[str]:
    """Sidecar files under the change's evidence directory that no reference line names, sorted.

    A sidecar without a reference - left by an interrupted publication, or whose reference was
    deleted - is refused evidence, never silently ignored. A missing evidence directory holds no
    sidecar; one that exists but cannot be listed is a refused measurement, never "no orphan".
    """
    named = referenced_paths(text)
    directory = folder / EVIDENCE_DIR
    try:
        files = sorted(path.name for path in directory.iterdir() if path.is_file() and path.name.endswith(".md"))
    except FileNotFoundError:
        return []
    except OSError as error:
        raise EvidenceProblem(f"the evidence directory {EVIDENCE_DIR} cannot be listed ({error})") from error
    return [f"{EVIDENCE_DIR}/{name}" for name in files if f"{EVIDENCE_DIR}/{name}" not in named]


def sidecar_rel(change: str, run_id: str) -> str:
    """The repository-relative evidence path of one run's sidecar in an active change folder."""
    return f"plans/changes/{change}/{EVIDENCE_DIR}/{run_id}.md"
