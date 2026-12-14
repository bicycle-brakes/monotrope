"""The research metadata census: the contract an explore publication must leave in research.md.

A library, not an entry point: tests/test_explore_provenance.py runs it over active research.
It only reads; correcting existing research files is a separate change (bead coding-harness-2i7x).
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from collections.abc import Iterable, Mapping
from datetime import date
from pathlib import Path

import venv_guard  # noqa: F401
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adoption  # noqa: E402
import research_records  # noqa: E402
import stage2  # noqa: E402

FRONTMATTER = re.compile(r"\A\ufeff?---\r?\n(.*?)\r?\n---(?:\r?\n|$)", re.S)
PROGRAMS = {"claude-code", "codex", "pi", "stage2-research-swarm"}
# Q-5 and option C (maintainer, 2026-11-12): the adoption day is read from decisions/adoption.yaml;
# a file's last change is read from git, never from a date written in the file.
GATE = "research-census"
PENDING = {"status": "pending", "approved_by": None, "approved_at": None}
MERGE_TAG = "tag:yaml.org,2002:merge"
# A sequence with one of these tags is one record written as pairs, not a list of records.
PAIR_TAGS = {"tag:yaml.org,2002:omap", "tag:yaml.org,2002:pairs"}
SINGLE_PUBLICATION = re.compile(r"(?m)^## Runner exploration — (\d{4}-\d{2}-\d{2})[ \t]*\r?\n\s*\S")
SWARM_DAY = re.compile(r"(?m)^## Research swarm — (\d{4}-\d{2}-\d{2})[ \t]*\r?$")


def publication_evidence(body: str, folder: Path | None = None) -> tuple[str | None, str | None]:
    """Return the latest visible runner publication's program and date, not quoted examples.

    The swarm publications are found by the shared reader's structural walk over the visible text,
    so the positions it reads are the envelopes every other consumer reads, slim publications with
    an evidence sidecar included, each attributed to the producing program and the publication day
    its envelope heading names (criterion 18). Evidence the shared reader refuses is never
    attributed: a text the walk refuses raises ``ValueError``, and so, given the change ``folder``,
    does a referenced sidecar the reader refuses or an orphaned one - the census and the handoff
    gate never disagree about the same publication.
    """
    visible = stage2.research_visible_text(body)
    singles = list(SINGLE_PUBLICATION.finditer(visible))
    try:
        envelopes = research_records.parse_envelopes(visible, "census")
        # Visibility masks fenced examples, including records in real envelopes. Re-read only
        # the visible envelope spans from the original text so mixed publications remain visible.
        for index, envelope in enumerate(envelopes):
            original = research_records.parse_envelopes(body[envelope.start : envelope.end], "census")[0]
            original.start, original.end = envelope.start, envelope.end
            envelopes[index] = original
        evidence_texts = {}
        if folder is not None:
            seen = {}
            for envelope in envelopes:
                if research_records.reference_lines(envelope.text):
                    publication = research_records.read_sidecar(envelope, folder, "census")
                    if publication.sidecar in seen:
                        raise research_records.EvidenceProblem(
                            f"census: run {envelope.run_id} references {publication.sidecar}, "
                            f"which run {seen[publication.sidecar]} already references"
                        )
                    seen[publication.sidecar] = envelope.run_id
                    evidence_texts[envelope.start] = publication.evidence_envelope.text
            orphans = research_records.orphan_sidecars(visible, folder)
            if orphans:
                raise research_records.EvidenceProblem(f"evidence sidecar {orphans[0]} has no reference")
    except research_records.EvidenceProblem as error:
        raise ValueError(f"the research publication is refused by the evidence reader ({error})") from error
    swarms = [(envelope.start, evidence_texts.get(envelope.start, envelope.text)) for envelope in envelopes]
    if swarms and (not singles or swarms[-1][0] > singles[-1].start()):
        return "stage2-research-swarm", max(SWARM_DAY.findall(swarms[-1][1]), default=None)
    if not singles:
        return None, None
    answer = singles[-1]
    calls = list(
        re.finditer(r"(?m)^Stage-2 call, [^\r\n]*?explore ·[^\r\n]*?endpoint ([\w-]+)", visible[: answer.start()])
    )
    if not calls:
        raise ValueError("runner publication has no producing endpoint evidence")
    endpoint = calls[-1].group(1)
    return stage2.producer_for((endpoint, "", None)), answer.group(1)


def is_day(value: object) -> bool:
    if isinstance(value, date):
        return type(value) is date
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def metadata_problems(
    header: Mapping, raw_header: str, program: str | None = None, publication_day: str | None = None
) -> list[str]:
    """Check the whole publication metadata contract, including duplicate owned fields."""
    problems = []
    node = yaml.compose(raw_header)
    keys = [key.value for key, _ in node.value]
    for key in ("provenance", "produced_by", "review", "date", "last_reviewed", "updated"):
        if keys.count(key) != 1:
            problems.append(f"{key}: expected exactly one field")

    ancestors = set()

    def duplicates(value, field):
        identity = id(value)
        if identity in ancestors:
            raise ValueError(f"{field}: recursive metadata structure")
        ancestors.add(identity)
        try:
            duplicate_children(value, field)
        finally:
            ancestors.remove(identity)

    def duplicate_children(value, field):
        if isinstance(value, yaml.MappingNode):
            nested_keys = [child.value for child, _ in value.value]
            if len(nested_keys) != len(set(nested_keys)):
                problems.append(f"{field}: duplicate metadata keys")
            for _, child in value.value:
                duplicates(child, field)
        elif isinstance(value, yaml.SequenceNode):
            for child in value.value:
                duplicates(child, field)

    for key, value in node.value:
        if key.value in {"produced_by", "review"}:
            duplicates(value, key.value)
    if header.get("provenance") != "ai-drafted-reviewed":
        problems.append("provenance: expected ai-drafted-reviewed")
    producer = header.get("produced_by")
    records = producer if isinstance(producer, list) else [producer]
    if not records:
        problems.append("produced_by: expected nonempty producer list")
    for record in records:
        if not isinstance(record, Mapping):
            problems.append("produced_by: expected program and publication date")
            continue
        if record.get("kind") != "llm-session":
            problems.append("produced_by.kind: expected llm-session")
        if not isinstance(record.get("name"), str) or record.get("name") not in PROGRAMS:
            problems.append("produced_by.name: expected producing program")
        if not isinstance(record.get("version"), str) or not is_day(record.get("version")):
            problems.append("produced_by.version: expected one publication date")
        if "model" in record and (not isinstance(record["model"], str) or not record["model"].strip()):
            problems.append("produced_by.model: expected known model identity")
    if program and not any(
        isinstance(record, Mapping)
        and record.get("name") == program
        and isinstance(record.get("version"), str)
        and is_day(record.get("version"))
        and (not publication_day or record["version"] >= publication_day)
        for record in records
    ):
        problems.append("produced_by: missing publication program/date")
    if header.get("review") != PENDING:
        problems.append("review: expected pending without approval")
    for field in ("date", "last_reviewed", "updated"):
        if not is_day(header.get(field)):
            problems.append(f"{field}: expected calendar date")
    if all(is_day(header.get(field)) for field in ("date", "last_reviewed", "updated")):
        created, reviewed, updated = (str(header[field]) for field in ("date", "last_reviewed", "updated"))
        if not created <= reviewed <= updated:
            problems.append("dates: expected date <= last_reviewed <= updated")
        for record in records:
            version = record.get("version") if isinstance(record, Mapping) else None
            if is_day(version) and not created <= str(version) <= updated:
                problems.append("dates: publication outside date..updated")
    return problems


def model_attribution(producer) -> bool:
    """Whether a producer record names a model: a ``model`` key of any value, or ``kind: llm-session``."""
    records = producer if isinstance(producer, list) else [producer]
    return any(
        isinstance(record, Mapping) and ("model" in record or record.get("kind") == "llm-session") for record in records
    )


def _key_identity(key: yaml.Node) -> object:
    return (key.tag, key.value) if isinstance(key, yaml.ScalarNode) else key


def _written_pairs(node: yaml.MappingNode) -> list[tuple[yaml.Node, yaml.Node]]:
    """The pairs of a written mapping, its merge keys resolved as YAML resolves them.

    Every own pair counts, one a later duplicate hides included; a merged pair counts unless an own
    key or a higher-ranking merge source overrides it. Rewrites ``node`` in place: the merge keys
    leave before the recursion, so a merge cycle ends.
    """
    own, groups = [], []
    for key, value in node.value:
        if key.tag == MERGE_TAG:
            groups.append(value.value if isinstance(value, yaml.SequenceNode) else [value])
        else:
            own.append((key, value))
    if not groups:
        return own
    node.value = own
    taken = {_key_identity(key) for key, _ in own}
    merged = []
    # A later merge key outranks an earlier one; inside one merge list the first source wins.
    for source in (source for group in reversed(groups) for source in group):
        pairs = [pair for pair in _written_pairs(source) if _key_identity(pair[0]) not in taken]
        taken.update(_key_identity(key) for key, _ in pairs)
        merged.extend(pairs)
    node.value = merged + own
    return node.value


def written_attribution(raw_header: str) -> bool:
    """Whether any written ``produced_by`` field names a model, whatever the loaded header keeps.

    Reads the node tree, so a hidden duplicate field and every tag count. ``raw_header`` must
    already have loaded as a mapping.
    """
    for field, value in _written_pairs(yaml.compose(raw_header)):
        if field.value != "produced_by":
            continue
        is_list = isinstance(value, yaml.SequenceNode) and value.tag not in PAIR_TAGS
        for record in value.value if is_list else [value]:
            if isinstance(record, yaml.MappingNode):
                pairs = _written_pairs(record)
            elif isinstance(record, yaml.SequenceNode) and record.tag in PAIR_TAGS:
                pairs = [pair for item in record.value for pair in _written_pairs(item)]
            else:
                continue
            if any(
                key.value == "model" or (key.value == "kind" and kind.value == "llm-session") for key, kind in pairs
            ):
                return True
    return False


def last_change_day(root: Path, relative: str) -> date | None:
    """The day of the last commit touching the file, or None when it is uncommitted,
    modified, untracked or git cannot say. None means: no stock exemption (fail closed)."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}

    def git(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, timeout=60, check=False, env=env
        )

    try:
        status = git("status", "--porcelain", "--", relative)
        if status.returncode != 0 or status.stdout.strip():
            return None
        log = git("log", "-1", "--format=%cs", "--", relative)
        if log.returncode != 0:
            return None
        return date.fromisoformat(log.stdout.strip())
    except (OSError, subprocess.SubprocessError, ValueError):
        return None


def adoption_day(root: Path) -> date | None:
    """The recorded adoption day of the census, or None when it is not recorded."""
    try:
        return adoption.adopted_on(root, GATE)
    except adoption.NotRecorded:
        return None


def _file_findings(path: Path, relative: str, text_findings: list[str]) -> None:
    """Read one file and append every defect it has, before any exemption."""
    try:
        text = path.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        text_findings.append(f"{relative}: unreadable file (not UTF-8)")
        return
    except OSError as error:
        text_findings.append(f"{relative}: unreadable file ({error})")
        return
    frontmatter = FRONTMATTER.match(text)
    if frontmatter is None:
        text_findings.append(f"{relative}: unreadable header (no frontmatter)")
        return
    try:
        header = yaml.safe_load(frontmatter.group(1))
    except (yaml.YAMLError, ValueError):
        text_findings.append(f"{relative}: unreadable header (malformed YAML)")
        return
    if not isinstance(header, Mapping):
        text_findings.append(f"{relative}: unreadable header (not a mapping)")
        return
    body = text[frontmatter.end() :]
    try:
        program, publication_day = publication_evidence(body, path.parent if path.name == "research.md" else None)
    except ValueError as error:
        text_findings.append(f"{relative}: {error}")
        program, publication_day = None, None
    if (
        program
        or model_attribution(header.get("produced_by"))
        or written_attribution(frontmatter.group(1))
        or header.get("provenance") == "ai-drafted-reviewed"
    ):
        text_findings.extend(
            f"{relative}: {problem}"
            for problem in metadata_problems(header, frontmatter.group(1), program, publication_day)
        )
        if stage2.research_opening_notices(text, frontmatter.end()):
            text_findings.append(f"{relative}: opening skeleton notice over published research")


def census_findings(paths: Iterable[Path], root: Path, *, apply_adoption: bool = False) -> list[str]:
    """Report every defect of every file; one file's failure never ends the scan.

    With apply_adoption, a file with metadata findings is stock, and not reported, only when
    git shows it committed unchanged and its last commit lies before the recorded adoption
    day. Uncommitted, modified, untracked or unreadable history fails closed (EP6-13)."""
    day = adoption_day(root) if apply_adoption else None
    affected: list[str] = []
    for path in paths:
        relative = path.relative_to(root).as_posix()
        found: list[str] = []
        try:
            _file_findings(path, relative, found)
        except Exception as error:  # any YAML or read failure is this file's finding (EP6-14)
            found = [f"{relative}: unreadable metadata ({type(error).__name__}: {error})"]
        metadata_defect = bool(found) and not any(": unreadable " in line for line in found)
        if metadata_defect and day is not None:
            changed = last_change_day(root, relative)
            if changed is not None and changed < day:
                found = []
        affected.extend(found)
    return affected
