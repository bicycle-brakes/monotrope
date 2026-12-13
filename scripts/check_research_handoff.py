#!/usr/bin/env python3
"""check_research_handoff.py - what a research run hands to the interview and the spec stays measured.

The research runner (`stage2_research_run.py`) appends fenced `research-swarm/v2` records to a
change's `research.md`. This gate reads them - no tracker, model or network - and holds the
handoff of every *complete* run to the maintainer's answers:

- obligations: it derives the inventory itself from the raw reports and the judge's structured
  disagreements (`research_handoff.derive_inventory`), never from the judge's inventory prose, and
  adds the cross-run neighbour items (a path confirmed in one complete run and rejected in
  another, a given path a later run omits). A persisted inventory that lost a derived item is a
  finding;
- answers: an item `<run>/H-<n>` (cross-run items `<run>/X-<n>`) is closed by a maintainer-answered
  Q-record in the change's `decisions.md` whose `research_items` links it, with an actual answer and
  its context. A neighbour item also needs its path in that record's `research_neighbours` keep
  or drop list; no agent waiver and no prose reading counts;
- ratings: a run marked `handoff_rule` at its start rates each decision item `blocking` or
  `recommended` (the judge's `decision_items`, checked here again); every other item is blocking.
  A recommended item needs no answer unless a maintainer-answered record names it in
  `research_raise`. A run without the marker asks for every item, as before;
- neighbours: once `spec.md` exists its `neighbours:` header must equal the paths given or confirmed
  in any complete run, plus the keep and add paths of maintainer-answered records, minus their drop
  paths. A split path is not required until a structured keep;
- bases: every acceptance criterion's `*Basis:*` names supported claims of complete runs and/or
  answered Q-records of the change (`decisions.md#Q-<id>`).

Before `spec.md` exists, valid pending items are listed and the gate exits 0. Evidence that cannot
be read or is ambiguous (malformed records, duplicate global ids, links to nothing, one field
twice, a path in two directive lists or incompatible answered records) is not measured: exit 3,
which takes precedence over findings. A change without any v2 run is a reported legacy exemption.

Usage:
    python3 scripts/check_research_handoff.py                  # this repository, live and archive
    python3 scripts/check_research_handoff.py --root DIR       # another tree (tests)
    python3 scripts/check_research_handoff.py --change NAME    # one change
Exit: 0 = nothing found, 1 = findings, 3 = could not measure.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

import venv_guard  # noqa: F401
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import research_handoff  # noqa: E402 - the one derivation the runner shares
import research_records  # noqa: E402 - the one reader of envelopes and evidence sidecars

REPO_ROOT = Path(__file__).resolve().parent.parent

CHANGES_DIR = "plans/changes"
ARCHIVE = "archive"

KINDS = research_records.KINDS
_OPEN = research_records._OPEN
_CLOSE = research_records._CLOSE
_FENCE_V2 = research_records._FENCE_V2
_FENCE_ANY = research_records._FENCE_ANY
_RECORD = re.compile(r"^(Q-[^\s·]+)[ \t]*·[ \t]*(.*)$")
_FIELD = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):(.*)$")
_QREF = re.compile(r"^decisions\.md#(Q-\S+)$")
_CLAIM = re.compile(r"^([0-9a-f]+)/([0-9]+)/([^/\s]+)/(C[1-7])$")
_ITEM = re.compile(r"^([0-9a-f]+)/([HX]-[1-9][0-9]*)$")
_ARCHIVED = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}-(.+)$")


class CannotMeasure(Exception):  # noqa: N818 - a verdict, not an error class
    """The question cannot be answered here. Exit 3, nothing measured."""


# ---------------------------------------------------------------------------
# reading the v2 records
# ---------------------------------------------------------------------------


@dataclass
class ParsedRun:
    run_id: str
    label: str
    manifest: dict
    map: dict | None = None
    reports: list[dict] = field(default_factory=list)
    reconciliation: dict | None = None
    inventory: dict | None = None
    blocks: dict[str, list] = field(default_factory=dict)
    derived: dict | None = None
    # The character span of the whole run envelope, from the first character of its opening marker
    # line through the last character of its closing marker line (change journal-citation-gate, S-10):
    # the one extent the journal-date check trusts, read from this one parser.
    span: tuple[int, int] | None = None

    @property
    def complete(self) -> bool:
        return str(self.manifest.get("status", "")).startswith("complete")

    @property
    def rated(self) -> bool:
        """Whether the run was started under the blocking rule; a record without the marker is historical."""
        return self.manifest.get("handoff_rule") == research_records.HANDOFF_RULE

    @property
    def given(self) -> list[str]:
        return list(self.manifest.get("given_neighbours", ()))

    def supported(self) -> set[str]:
        scores = (self.reconciliation or {}).get("scores", ())
        return {claim for entry in scores for claim in entry["supported"]["claims"]}


class _DuplicateKeyError(yaml.YAMLError):
    """Ambiguous YAML must never fall back to historical answer prose."""


class _UniqueKeyLoader(yaml.SafeLoader):
    """A safe YAML loader that refuses a mapping naming one key twice (the last would win silently)."""


def _construct_unique_mapping(loader: _UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    seen: set[object] = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=True)
        try:
            if key in seen:
                raise _DuplicateKeyError(f"the key {key!r} stands twice in one mapping")
            seen.add(key)
        except TypeError as error:
            raise yaml.YAMLError("a mapping key is not hashable") from error
    return loader.construct_mapping(node, deep=deep)


_UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_unique_mapping)


def _yaml_load(text: str) -> object:
    return yaml.load(text, Loader=_UniqueKeyLoader)  # noqa: S506 - SafeLoader subclass


def _json(body: str, where: str) -> object:
    try:
        return json.loads(body, object_pairs_hook=research_records.no_duplicate_pairs)
    except ValueError as error:
        raise CannotMeasure(f"{where}: a record is not valid JSON ({error})") from error


def _is_list_of(value: object, kind: type) -> bool:
    return isinstance(value, list) and all(isinstance(item, kind) for item in value)


def _check_report(report: object, run_id: str, where: str) -> dict:
    if not isinstance(report, dict):
        raise CannotMeasure(f"{where}: a report is not an object")
    topic, seat = report.get("topic"), report.get("seat")
    if type(topic) is not int or not isinstance(seat, str) or report.get("run_id") != run_id:
        raise CannotMeasure(f"{where}: a report lacks its run, topic or seat identity")
    prefix = f"{run_id}/{topic}/{seat}/"
    claims, questions = report.get("claims"), report.get("questions")
    if not _is_list_of(claims, dict) or not _is_list_of(questions, dict):
        raise CannotMeasure(f"{where}: report {topic}/{seat} has no claim and question lists")
    for claim in claims:
        if not isinstance(claim.get("id"), str) or not claim["id"].startswith(prefix):
            raise CannotMeasure(f"{where}: a claim id does not carry its run, topic and seat")
        if claim.get("evidence_status") not in ("valid", "unsupported"):
            raise CannotMeasure(f"{where}: claim {claim['id']} has no evidence status")
    for question in questions:
        ok = (
            isinstance(question.get("id"), str)
            and question["id"].startswith(prefix)
            and isinstance(question.get("question"), str)
            and question.get("classification") in ("[DECISION]", "[GAP]", "[DETAIL]")
            and _is_list_of(question.get("claims"), str)
        )
        if not ok:
            raise CannotMeasure(f"{where}: a question of report {topic}/{seat} is malformed")
    assessment = report.get("class_assessment")
    if assessment is not None and not (
        isinstance(assessment, dict)
        and isinstance(assessment.get("class"), str)
        and _is_list_of(assessment.get("claims"), str)
    ):
        raise CannotMeasure(f"{where}: a class assessment is malformed")
    relations = report.get("neighbour_relations", [])
    if not isinstance(relations, list) or any(
        not (
            isinstance(item, dict)
            and isinstance(item.get("path"), str)
            and item.get("relation") in ("related", "unrelated", "contradicts")
            and _is_list_of(item.get("claims"), str)
        )
        for item in relations
    ):
        raise CannotMeasure(f"{where}: neighbour relations are malformed")
    return report


def _lines(text: str) -> list[str]:
    """The text's lines, broken only at LF, CRLF and CR (deep review RS-1-2).

    ``str.splitlines`` also breaks at U+2028, U+2029, U+0085 and other characters that JSON keeps raw inside a
    string, so a record whose web excerpt or claim text carries one would no longer parse.
    """
    return research_records.lines(text)


def parse_text(text: str, label: str, folder: Path | None = None) -> list[ParsedRun]:
    """Every v2 run envelope of one research.md, validated; raises CannotMeasure on anything ambiguous.

    The structural walk (hard marker boundaries, fence tracking, character spans) is the shared reader's
    (`research_records.parse_envelopes`); this wrapper keeps this gate's own verdict class and messages.
    A run envelope of the referenced form - no inline records, one evidence reference line - loads its
    sidecar from `folder`, the change folder, and is measured from the sidecar's complete envelope; its
    own span stays the slim envelope's extent in `research.md`, so the journal-citation exemption keeps
    covering the whole publication. Without a folder such a run is unmeasured, and so is an orphaned
    sidecar or one digest-altered, duplicated or misplaced; nothing ambiguous is silently measured.
    """
    try:
        return _parsed(text, label, folder)
    except research_records.EvidenceProblem as error:
        raise CannotMeasure(str(error)) from error


def _parsed(text: str, label: str, folder: Path | None) -> list[ParsedRun]:
    runs: list[ParsedRun] = []
    seen: dict[str, str] = {}
    for envelope in research_records.parse_envelopes(text, label):
        refs = research_records.reference_lines(envelope.text)
        if refs:
            if folder is None:
                raise research_records.EvidenceProblem(
                    f"{label}: run {envelope.run_id} references evidence outside a change folder"
                )
            sidecar = research_records.read_sidecar(envelope, folder, label)
            assert sidecar.sidecar is not None
            earlier = seen.get(sidecar.sidecar)
            if earlier is not None:
                raise research_records.EvidenceProblem(
                    f"{label}: run {envelope.run_id} references {sidecar.sidecar}, "
                    f"which run {earlier} already references"
                )
            seen[sidecar.sidecar] = envelope.run_id
            run = _build(envelope.run_id, sidecar.blocks, label)
        else:
            run = _build(envelope.run_id, envelope.blocks, label)
        run.span = envelope.span
        runs.append(run)
    return runs


def _build(run_id: str, blocks: dict[str, list[tuple[str, str]]], label: str) -> ParsedRun:
    where = f"{label} run {run_id}"
    for kind in ("map", "reconciliation", "inventory"):
        if len(blocks.get(kind, ())) > 1:
            raise CannotMeasure(f"{where}: more than one {kind} record")
    try:
        manifest = research_records.validate_manifest(blocks, run_id, label)
    except research_records.EvidenceProblem as error:
        raise CannotMeasure(str(error)) from error
    decoded = {
        kind: [_json(body, source) for body, source in items] for kind, items in blocks.items() if kind != "manifest"
    }
    decoded["manifest"] = [manifest]
    parsed = ParsedRun(run_id, where, manifest, blocks=decoded)
    for kind, attribute in (("map", "map"), ("reconciliation", "reconciliation"), ("inventory", "inventory")):
        if kind in decoded:
            if not isinstance(decoded[kind][0], dict):
                raise CannotMeasure(f"{where}: the {kind} record is not an object")
            setattr(parsed, attribute, decoded[kind][0])
    for item in decoded.get("report", ()):
        parsed.reports.append(_check_report(item, run_id, where))
    seen = set()
    for report in parsed.reports:
        key = (report["topic"], report["seat"])
        if key in seen:
            raise CannotMeasure(f"{where}: two reports for topic {key[0]} and seat {key[1]}")
        seen.add(key)
    if parsed.complete:
        _complete_shape(parsed, where)
    return parsed


def _complete_shape(parsed: ParsedRun, where: str) -> None:
    packet = (parsed.map or {}).get("neighbours")
    if not parsed.reports or not (
        isinstance(packet, list)
        and all(
            isinstance(item, dict)
            and isinstance(item.get("path"), str)
            and item.get("status") in ("given", "suggested")
            for item in packet
        )
    ):
        raise CannotMeasure(f"{where}: a complete run lacks its reports or neighbour packet")
    # A path the maintainer gave is recorded twice: in the manifest and as a "given" map entry. Records that
    # disagree cannot say which dependency the human gave, so nothing is measured (F-36, criteria 30, 33).
    map_given = {item["path"] for item in packet if item["status"] == "given"}
    if set(parsed.given) != map_given:
        differing = sorted(set(parsed.given) ^ map_given)[0]
        raise CannotMeasure(f"{where}: the manifest and the map disagree on the given neighbour {differing}")
    reconciliation = parsed.reconciliation or {}
    judge, scores = reconciliation.get("reconciliation"), reconciliation.get("scores")
    if not (
        isinstance(judge, dict)
        and isinstance(judge.get("disagreements"), list)
        and all(
            isinstance(d, dict) and _is_list_of(d.get("claims"), str) and isinstance(d.get("summary"), str)
            for d in judge["disagreements"]
        )
        and isinstance(scores, list)
        and all(
            isinstance(s, dict)
            and isinstance(s.get("supported"), dict)
            and _is_list_of(s["supported"].get("claims"), str)
            for s in scores
        )
    ):
        raise CannotMeasure(f"{where}: a complete run lacks a well-formed reconciliation")
    # The judge's supported list must agree with each claim's own evidence status (F-23): a claim its report
    # marks unsupported, or one no report holds, cannot be supported - the records contradict each other.
    valid = {c["id"] for report in parsed.reports for c in report["claims"] if c["evidence_status"] == "valid"}
    contradicted = sorted(parsed.supported() - valid)
    if contradicted:
        raise CannotMeasure(
            f"{where}: the reconciliation lists {contradicted[0]} as supported, "
            "which its report does not hold with valid evidence"
        )
    _check_claim_scores(parsed, judge, scores, where)
    # A persisted inventory is compared with the derivation below; a malformed one is unmeasured, not a crash (F-55).
    stored = parsed.inventory
    if stored is not None:
        items = stored.get("items", [])
        if not (isinstance(items, list) and all(isinstance(i, dict) for i in items)):
            raise CannotMeasure(f"{where}: the inventory record has malformed items")
        if "neighbours" in stored and not isinstance(stored["neighbours"], list | dict):
            raise CannotMeasure(f"{where}: the inventory record has malformed neighbours")
    if parsed.rated:
        problem = research_handoff.decision_items_problem(judge.get("decision_items"), parsed.reports)
        if problem is not None:
            raise CannotMeasure(f"{where}: {problem}")
    parsed.derived = research_handoff.derive_inventory(
        run_id=parsed.run_id,
        declared_class=parsed.manifest["class"],
        packet=packet,
        reports=parsed.reports,
        disagreements=judge["disagreements"],
        blocking_rule=parsed.rated,
        decision_items=judge.get("decision_items") if parsed.rated else None,
    )


def _check_claim_scores(parsed: ParsedRun, judge: dict, scores: list, where: str) -> None:
    """Cross-check exclusive score buckets against report evidence and the judge's verdicts."""
    dispositions = ("supported", "refuted", "off-brief", "unresolved", "unsupported")
    claims = {c["id"]: ((r["topic"], r["seat"]), c["evidence_status"]) for r in parsed.reports for c in r["claims"]}

    def fail(detail: str) -> None:
        raise CannotMeasure(f"{where}: contradictory claim dispositions: {detail}")

    judgements = judge.get("claim_judgements")
    if not isinstance(judgements, list):
        fail("the judge lacks its claim judgements")
    expected = {}
    for item in judgements:
        if not isinstance(item, dict):
            fail("a judge disposition is malformed")
        ident, disposition, unique = item.get("claim"), item.get("disposition"), item.get("unique")
        if not isinstance(ident, str) or ident not in claims or ident in expected:
            fail("an unknown or repeated judge claim")
        if (
            claims[ident][1] != "valid"
            or not isinstance(disposition, str)
            or disposition not in dispositions[:-1]
            or type(unique) is not bool
            or (unique and disposition != "supported")
        ):
            fail(f"{ident} has an invalid judge disposition")
        expected[ident] = (disposition, unique)
    if set(expected) != {ident for ident, (_, status) in claims.items() if status == "valid"}:
        fail("the judge does not cover every valid claim exactly once")
    seen_seats, scored, unique_ids = set(), {}, set()
    for score in scores:
        topic, seat = score.get("topic"), score.get("seat")
        if type(topic) is not int or not isinstance(seat, str) or (topic, seat) in seen_seats:
            fail("a score has an ambiguous topic or seat")
        key = (topic, seat)
        seen_seats.add(key)
        for name in (*dispositions, "unique"):
            bucket = score.get(name)
            if not isinstance(bucket, dict) or not _is_list_of(bucket.get("claims"), str):
                fail(f"{key} lacks the {name} score")
            ids = bucket["claims"]
            if type(bucket.get("count")) is not int or bucket["count"] != len(ids) or len(set(ids)) != len(ids):
                fail(f"{key} has an ambiguous {name} count or claim list")
            for ident in ids:
                if ident not in claims or claims[ident][0] != key:
                    fail(f"{ident} is not a claim of score seat {key}")
                if name == "unique":
                    unique_ids.add(ident)
                elif ident in scored:
                    fail(f"{ident} has more than one disposition")
                else:
                    scored[ident] = name
    if set(scored) != set(claims):
        fail("the scores do not cover every report claim exactly once")
    for ident, (_, status) in claims.items():
        disposition, unique = expected.get(ident, ("unsupported", False))
        if (
            scored[ident] != disposition
            or (ident in unique_ids) != unique
            or (status == "unsupported" and scored[ident] != "unsupported")
        ):
            fail(f"{ident} disagrees with its evidence or judge disposition")


# ---------------------------------------------------------------------------
# the maintainer's records
# ---------------------------------------------------------------------------


@dataclass
class QRecord:
    ident: str
    answered: bool
    context: bool
    items: list[str] = field(default_factory=list)
    claims: list[str] = field(default_factory=list)
    keep: list[str] = field(default_factory=list)
    drop: list[str] = field(default_factory=list)
    add: list[str] = field(default_factory=list)
    raised: list[str] = field(default_factory=list)

    def directive_paths(self) -> set[str]:
        return {*self.keep, *self.drop, *self.add}


def _fenced_flags(lines: list[str]) -> list[bool]:
    inside, marker = [], None
    for line in lines:
        fence = _FENCE_ANY.match(line)
        if marker is None:
            inside.append(False)
            if fence:
                marker = (fence.group(1)[0], len(fence.group(1)))
                inside[-1] = True
        else:
            inside.append(True)
            if (
                fence
                and fence.group(1)[0] == marker[0]
                and len(fence.group(1)) >= marker[1]
                and line.strip() == fence.group(1)
            ):
                marker = None
    return inside


def _snippet(body: list[str], index: int) -> str:
    lines = [body[index]]
    for line in body[index + 1 :]:
        if line.startswith((" ", "\t", "- ")) or not line.strip():
            lines.append(line)
        else:
            break
    return "\n".join(lines)


def _string_list(value: object, where: str) -> list[str]:
    if value is None:
        return []
    if not _is_list_of(value, str):
        raise CannotMeasure(f"{where} is not a list of text values")
    if len(set(value)) != len(value):
        raise CannotMeasure(f"{where} repeats a value")
    return list(value)


def parse_decisions(text: str, label: str) -> dict[str, QRecord]:
    """Read unique Q identities and their structured research links; repeats are ambiguous."""
    lines = _lines(text)
    fenced = _fenced_flags(lines)
    heads = [
        (number, _RECORD.match(line[3:].rstrip()))
        for number, line in enumerate(lines)
        if not fenced[number] and line.startswith("## ")
    ]
    ends = [number for number, line in enumerate(lines) if not fenced[number] and line.startswith("## ")]
    records: dict[str, QRecord] = {}
    for start, matched in heads:
        if matched is None:
            continue
        ident = matched.group(1)
        stop = next((n for n in ends if n > start), len(lines))
        body = lines[start + 1 : stop]
        if ident in records:
            raise CannotMeasure(f"{label} {ident}: the record stands twice")
        found: dict[str, int] = {}
        flags = _fenced_flags(body)
        for number, line in enumerate(body):
            field_match = _FIELD.match(line)
            if field_match and not flags[number]:
                name = field_match.group(1)
                if name in found and name.startswith(("research_", "answer", "status", "answered_by", "context")):
                    raise CannotMeasure(f"{label} {ident}: the field {name} stands twice")
                found.setdefault(name, number)

        def value(name: str, body: list[str] = body, found: dict[str, int] = found, ident: str = ident) -> str:
            if name not in found:
                return ""
            if name == "answer":
                snippet = _snippet(body, found[name])
                # Historical prose has a complete quoted answer followed by an
                # em-dash explanation or parenthesised attribution. Recognise
                # that one-line spelling before parsing; YAML errors never
                # authorise a fallback to prose (including merge-key errors).
                prose = re.fullmatch(
                    r"answer:\s*(\"(?:[^\"\\]|\\.)*\"|'(?:[^']|'')*')\s+(?:—\s+\S.*|\([^\n]+\).*)",
                    snippet.strip(),
                )
                if prose:
                    snippet = "answer: " + prose.group(1)
                try:
                    loaded = _yaml_load(snippet)
                except yaml.YAMLError as error:
                    raise CannotMeasure(f"{label} {ident}: answer is not readable ({error})") from error
                content = loaded.get(name) if isinstance(loaded, dict) else None
                if isinstance(content, list | dict) and not content:
                    return ""
                return "" if content is None else str(content).strip()
            first = _FIELD.match(body[found[name]])
            assert first is not None
            rest = first.group(2).strip().strip("\"'").strip()
            if rest and rest not in ("|", ">", "|-", ">-"):
                return rest
            tail = []
            for line in body[found[name] + 1 :]:
                if line.startswith((" ", "\t")):
                    tail.append(line.strip())
                else:
                    break
            return " ".join(tail).strip()

        answered = value("status") == "answered" and value("answered_by") == "maintainer" and bool(value("answer"))
        record = QRecord(ident, answered, bool(value("context")))
        for name in ("research_items", "research_claims", "research_neighbours", "research_raise"):
            if name not in found:
                continue
            try:
                loaded = _yaml_load(_snippet(body, found[name]))
            except yaml.YAMLError as error:
                raise CannotMeasure(f"{label} {ident}: {name} is not readable ({error})") from error
            content = loaded.get(name) if isinstance(loaded, dict) else None
            where = f"{label} {ident}: {name}"
            if name == "research_items":
                record.items = _string_list(content, where)
            elif name == "research_claims":
                record.claims = _string_list(content, where)
            elif name == "research_raise":
                record.raised = _string_list(content, where)
            else:
                if not isinstance(content, dict) or not set(content) <= {"keep", "drop", "add"}:
                    raise CannotMeasure(f"{where} must be a mapping of keep, drop and add lists")
                record.keep = _string_list(content.get("keep"), where + ".keep")
                record.drop = _string_list(content.get("drop"), where + ".drop")
                record.add = _string_list(content.get("add"), where + ".add")
        records[ident] = record
    return records


def neighbour_form(path: str) -> bool:
    """The three permitted spec forms: an active change, an archived change or a living spec. No I/O."""
    if not path or "\\" in path:
        return False
    parsed = PurePosixPath(path)
    parts = parsed.parts
    if parsed.is_absolute() or ".." in parts or str(parsed) != path or len(parts) < 4 or parts[0] != "plans":
        return False
    if parts[-1] != "spec.md":
        return False
    if parts[1] == "specs":
        return len(parts) == 4
    if parts[1] != "changes":
        return False
    if parts[2] != ARCHIVE:
        return len(parts) == 4
    return len(parts) == 5 and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}-.+", parts[3]) is not None


# ---------------------------------------------------------------------------
# one change
# ---------------------------------------------------------------------------


@dataclass
class Item:
    ident: str
    reason: str
    summary: str
    path: str | None = None
    kind: str | None = None
    claims: list[str] = field(default_factory=list)
    rating: str | None = None
    recommendation: str | None = None
    others: list[str] = field(default_factory=list)

    @property
    def needs_path(self) -> bool:
        return self.path is not None


def _items_of(runs: list[ParsedRun]) -> dict[str, Item]:
    items: dict[str, Item] = {}
    for run in runs:
        assert run.derived is not None
        for entry in run.derived["items"]:
            items[f"{run.run_id}/{entry['id']}"] = Item(
                f"{run.run_id}/{entry['id']}",
                entry["reason"],
                entry["summary"],
                entry.get("path"),
                entry.get("kind"),
                list(entry.get("claims", ())),
                entry.get("rating"),
                entry.get("recommendation"),
                research_handoff.other_summaries(entry),
            )
    statuses = [{n["path"]: n["status"] for n in (run.derived or {})["neighbours"]} for run in runs]
    claims = [
        {
            n["path"]: sorted({c for row in n["relations"] for c in row["claims"]})
            for n in (run.derived or {})["neighbours"]
        }
        for run in runs
    ]
    for later, run in enumerate(runs):
        pending: list[Item] = []
        for path in sorted({p for status in statuses[:later] for p in status} | set(statuses[later])):
            now = statuses[later].get(path)
            for earlier in range(later):
                before = statuses[earlier].get(path)
                if {before, now} == {"confirmed", "rejected"}:
                    pending.append(
                        Item(
                            "",
                            "neighbour",
                            f"run {runs[earlier].run_id} {before} and run {run.run_id} {now} {path}",
                            path,
                            "conflict",
                            claims[earlier].get(path, []) + claims[later].get(path, []),
                        )
                    )
        for path in sorted({p for previous in runs[:later] for p in previous.given} - set(run.given)):
            source = next(previous for previous in runs[:later] if path in previous.given)
            pending.append(
                Item(
                    "",
                    "neighbour",
                    f"run {run.run_id} omits {path}, given by run {source.run_id} (source manifest)",
                    path,
                    "given-omitted",
                )
            )
        for number, item in enumerate(pending, 1):
            item.ident = f"{run.run_id}/X-{number}"
            items[item.ident] = item
    return items


def _header(spec_text: str) -> dict:
    matched = re.match(r"\A﻿?---\r?\n(.*?)^---[ \t]*\r?$", spec_text, re.S | re.M)
    if not matched:
        return {}
    try:
        loaded = _yaml_load(matched.group(1))
    except yaml.YAMLError as error:
        raise CannotMeasure(f"spec.md: the header is not readable ({error})") from error
    return loaded if isinstance(loaded, dict) else {}


_CRITERION_SECTION = re.compile(r"^(acceptance criteria|amendment)", re.I)
_CRITERION_SHAPE = re.compile(r"^(\*\*)?(When|While|If|Where)\b")


def _basis_lines(spec_text: str) -> dict[int, list[str]]:
    """Per criterion number the text of its `*Basis:*` lines; a criterion without one maps to [].

    Under an "Acceptance criteria" or "Amendment" heading and its subsections every numbered item is a
    criterion. Amendments may add criteria under later main headings, so once acceptance criteria begin a
    heading ends an item, not the scan; but under any other later section only an item that reads as a
    criterion (When, While, If or Where, perhaps in bold) counts, so a rollout list or numbered open decisions
    are never mistaken for criteria (deep review RS-1-3).
    """
    lines = _lines(spec_text)
    fenced = _fenced_flags(lines)
    result: dict[int, list[str]] = {}
    inside = False
    section: int | None = None  # the level of the criterion section the scan is in, if any
    current: int | None = None
    collecting = False
    for number, line in enumerate(lines):
        if fenced[number]:
            continue
        heading = re.match(r"^(#{1,6})\s+(.*)$", line)
        if heading:
            level = len(heading.group(1))
            if _CRITERION_SECTION.match(heading.group(2).strip()):
                inside, section = True, level
            elif section is not None and level <= section:
                section = None
            current, collecting = None, False
            continue
        if not inside:
            continue
        numbered = re.match(r"^([1-9][0-9]*)\. (.*)$", line)
        if numbered and (section is not None or _CRITERION_SHAPE.match(numbered.group(2))):
            current = int(numbered.group(1))
            if current in result:
                raise CannotMeasure(f"spec.md: criterion {current} appears twice; its Basis is ambiguous")
            result[current] = []
            collecting = False
            continue
        if numbered:
            current, collecting = None, False
            continue
        basis = re.match(r"^\s+\*Basis:\*(.*)$", line)
        if current is not None and basis:
            result[current].append(basis.group(1))
            collecting = True
        elif current is not None and collecting and line.startswith(("  ", "\t")) and not line.strip().startswith("*"):
            result[current][-1] += " " + line.strip()
        else:
            collecting = False
    return result


@dataclass
class Outcome:
    findings: list[str] = field(default_factory=list)
    pending: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)


def _orphans(text: str, folder: Path, label: str) -> list[str]:
    """The unreferenced sidecars of one change; an unlistable evidence directory is unmeasured."""
    try:
        return research_records.orphan_sidecars(text, folder)
    except research_records.EvidenceProblem as error:
        raise CannotMeasure(f"{label}: {error}") from error


def check_change(folder: Path, label: str) -> Outcome:
    out = Outcome()
    research = folder / "research.md"
    if not research.is_file():
        orphans = _orphans("", folder, label)
        if orphans:
            raise CannotMeasure(f"{label}: evidence sidecar {orphans[0]} has no reference in research.md")
        out.notes.append(f"{label}: exempt - no research.md, so no v2 evidence")
        return out
    try:
        research_text = research.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise CannotMeasure(f"{label}: research.md cannot be read ({error})") from error
    # A sidecar no reference names is refused evidence (criterion 11): an interrupted publication or a
    # deleted reference never silently drops out of the measurement, not even on a legacy page.
    orphans = _orphans(research_text, folder, label)
    if orphans:
        raise CannotMeasure(f"{label}: evidence sidecar {orphans[0]} has no reference in research.md")
    try:
        runs = parse_text(research_text, label, folder=folder)
    except research_records.EvidenceProblem as error:
        raise CannotMeasure(str(error)) from error
    if not runs:
        out.notes.append(f"{label}: exempt - legacy, no research-swarm/v2 evidence")
        return out
    ids = [run.run_id for run in runs]
    if len(set(ids)) != len(ids):
        raise CannotMeasure(f"{label}: a run id appears twice")
    seen_claims: set[str] = set()
    seen_questions: set[str] = set()
    for run in runs:
        for report in run.reports:
            for identifier in (c["id"] for c in report["claims"]):
                if identifier in seen_claims:
                    raise CannotMeasure(f"{label}: the global claim id {identifier} appears twice")
                seen_claims.add(identifier)
            for identifier in (q["id"] for q in report["questions"]):
                if identifier in seen_questions:
                    raise CannotMeasure(f"{label}: the global question id {identifier} appears twice")
                seen_questions.add(identifier)
    for run in runs:
        for report in run.reports:
            report_claims = {claim["id"] for claim in report["claims"]}
            links = [link for q in report["questions"] for link in q["claims"]]
            links += (report.get("class_assessment") or {}).get("claims", [])
            links += [link for rel in report.get("neighbour_relations", []) for link in rel["claims"]]
            for link in links:
                if link not in report_claims:
                    raise CannotMeasure(
                        f"{label}: a claim link of run {run.run_id} names {link}, which its own report does not hold"
                    )
        run_claims = {claim["id"] for report in run.reports for claim in report["claims"]}
        judge = (run.reconciliation or {}).get("reconciliation", {})
        disagreements = judge.get("disagreements", []) if isinstance(judge, dict) else None
        if not isinstance(disagreements, list) or any(
            not isinstance(item, dict)
            or not _is_list_of(item.get("claims"), str)
            or not isinstance(item.get("summary"), str)
            for item in disagreements
        ):
            raise CannotMeasure(f"{label}: run {run.run_id} has malformed reconciliation disagreements")
        for disagreement in disagreements:
            for link in disagreement["claims"]:
                if link not in run_claims:
                    raise CannotMeasure(
                        f"{label}: a disagreement of run {run.run_id} names {link}, which no report of that run holds"
                    )
    complete = [run for run in runs if run.complete]
    out.notes.append(f"{label}: {len(runs)} v2 run(s), {len(complete)} complete")

    decisions = folder / "decisions.md"
    try:
        records = parse_decisions(decisions.read_text(encoding="utf-8"), label) if decisions.is_file() else {}
    except (OSError, UnicodeDecodeError) as error:
        raise CannotMeasure(f"{label}: decisions.md cannot be read ({error})") from error
    items = _items_of(complete)
    all_claims = {c["id"] for run in runs for report in run.reports for c in report["claims"]}
    for record in records.values():
        for link in record.items:
            if link not in items:
                raise CannotMeasure(f"{label} {record.ident}: research_items names {link}, which no complete run holds")
        for link in record.claims:
            if link not in all_claims:
                raise CannotMeasure(f"{label} {record.ident}: research_claims names {link}, which no run holds")
    # a raise adds an obligation; only a maintainer's answered record can raise
    rated = {run.run_id for run in complete if run.rated}
    raised: set[str] = set()
    for record in records.values():
        if not record.answered:
            continue
        for link in record.raised:
            if link not in items:
                raise CannotMeasure(f"{label} {record.ident}: research_raise names {link}, which no complete run holds")
            if link.split("/", 1)[0] not in rated:
                raise CannotMeasure(
                    f"{label} {record.ident}: research_raise names {link}, whose run has no rated items"
                )
            raised.add(link)
    # directives of maintainer-answered records
    directive_records = [r for r in records.values() if r.answered and r.context]
    for record in directive_records:
        lists = {"keep": record.keep, "drop": record.drop, "add": record.add}
        for first in lists:
            for second in lists:
                if first < second and set(lists[first]) & set(lists[second]):
                    raise CannotMeasure(f"{label} {record.ident}: a path stands in both {first} and {second}")
    for index, record in enumerate(directive_records):
        for other in directive_records[index + 1 :]:
            clash = {*record.keep, *record.add} & set(other.drop) | {*other.keep, *other.add} & set(record.drop)
            if clash:
                raise CannotMeasure(
                    f"{label}: {record.ident} and {other.ident} give incompatible directives for {sorted(clash)[0]}"
                )
    for record in directive_records:
        for path in sorted(record.directive_paths()):
            if not neighbour_form(path):
                out.findings.append(f"{label} {record.ident}: {path!r} has none of the three permitted spec forms")

    spec = folder / "spec.md"
    spec_exists = spec.is_file()
    # coverage: the persisted inventory against the independent derivation
    for run in complete:
        assert run.derived is not None
        if run.inventory is None:
            out.findings.append(f"{label}: run {run.run_id} has no inventory record")
        elif {"neighbours": run.inventory.get("neighbours"), "items": run.inventory.get("items")} != {
            "neighbours": run.derived["neighbours"],
            "items": run.derived["items"],
        }:
            lost = [
                f"{run.run_id}/{entry['id']}"
                for entry in run.derived["items"]
                if entry not in (run.inventory.get("items") or [])
            ]
            out.findings.append(
                f"{label}: the persisted inventory of run {run.run_id} differs from the independent derivation"
                + (f" (missing or changed: {', '.join(lost)})" if lost else "")
            )
    # obligations
    open_items = []
    for ident, item in items.items():
        if item.rating == research_handoff.RECOMMENDED and ident not in raised:
            continue  # presented for review only; a missing answer alone never blocks
        closing = [
            r
            for r in directive_records
            if ident in r.items and (not item.needs_path or item.path in (*r.keep, *r.drop))
        ]
        if not closing:
            open_items.append(item)
    for item in open_items:
        text = f"{item.ident} ({item.reason}{' ' + item.kind if item.kind else ''}): {' '.join(_lines(item.summary))}"
        if item.claims:
            text += f" [claims: {', '.join(item.claims)}]"
        extras = [f"also: {other}" for other in item.others]
        if item.recommendation:
            extras.append(f"recommendation: {item.recommendation}")
        # Indented, so no line of model text can read as a finding of its own.
        below = "".join(f"\n    {line}" for extra in extras for line in _lines(extra))
        if spec_exists:
            hint = " - link it in a maintainer-answered Q-record's research_items" + (
                " and name its path in research_neighbours keep or drop" if item.needs_path else ""
            )
            out.findings.append(f"{label}: open research item {text}{hint}{below}")
        else:
            out.pending.append(f"{label}: pending: {text}{below}")
    if not spec_exists:
        return out
    if not complete:
        out.findings.append(f"{label}: the spec exists but no complete v2 run exists")
        return out
    try:
        spec_text = spec.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise CannotMeasure(f"{label}: spec.md cannot be read ({error})") from error
    _parity(out, label, spec_text, complete, directive_records)
    _bases(out, label, spec_text, complete, records)
    return out


def _parity(out: Outcome, label: str, spec_text: str, complete: list[ParsedRun], records: list[QRecord]) -> None:
    header = _header(spec_text).get("neighbours")
    if not _is_list_of(header, str):
        out.findings.append(f"{label}: spec.md needs a neighbours: list of spec paths")
        return
    problems = False
    if len(set(header)) != len(header):
        out.findings.append(f"{label}: the neighbours header repeats a path")
        problems = True
    for path in header:
        if not neighbour_form(path):
            out.findings.append(
                f"{label}: the neighbours header path {path!r} has none of the three permitted spec forms"
            )
            problems = True
    required = {
        n["path"]
        for run in complete
        for n in (run.derived or {})["neighbours"]
        if n["status"] in ("given", "confirmed")
    }
    required |= {p for r in records for p in (*r.keep, *r.add)}
    required -= {p for r in records for p in r.drop}
    if problems:
        return
    for path in sorted(required - set(header)):
        out.findings.append(f"{label}: the neighbours header lacks the required path {path}")
    for path in sorted(set(header) - required):
        out.findings.append(
            f"{label}: the neighbours header holds {path}, which no complete run confirmed or gave and no maintainer record keeps or adds"
        )


def _bases(out: Outcome, label: str, spec_text: str, complete: list[ParsedRun], records: dict[str, QRecord]) -> None:
    by_run = {run.run_id: run for run in complete}
    supported = {claim for run in complete for claim in run.supported()}
    known = {c["id"] for run in complete for report in run.reports for c in report["claims"]}
    for number, bases in sorted(_basis_lines(spec_text).items()):
        origins = 0
        for token in re.findall(r"`([^`]+)`", " ".join(bases)):
            qref, claim = _QREF.match(token), _CLAIM.match(token)
            if qref:
                origins += 1
                record = records.get(qref.group(1))
                if record is None or not record.answered:
                    out.findings.append(
                        f"{label}: criterion {number} names {token}, which is not a maintainer-answered record"
                    )
            elif claim:
                origins += 1
                if token not in known:
                    reason = "an incomplete run" if claim.group(1) not in by_run else "no report"
                    out.findings.append(f"{label}: criterion {number} names the claim {token} of {reason}")
                elif token not in supported:
                    out.findings.append(
                        f"{label}: criterion {number} names the claim {token}, which the judge did not mark supported"
                    )
            else:
                out.findings.append(f"{label}: criterion {number} names an invalid basis reference {token}")
        if not origins:
            out.findings.append(
                f"{label}: criterion {number} names no supported claim and no answered Q-record as its basis"
            )


# ---------------------------------------------------------------------------
# the tree
# ---------------------------------------------------------------------------


def changes(root: Path, only: str | None) -> list[tuple[str, Path]]:
    base = root / CHANGES_DIR
    if not base.is_dir():
        raise CannotMeasure(f"{CHANGES_DIR} does not exist under {root}")
    folders = [(p.name, p) for p in sorted(base.iterdir()) if p.is_dir() and p.name != ARCHIVE]
    archive = base / ARCHIVE
    if archive.is_dir():
        folders += [(f"{ARCHIVE}/{p.name}", p) for p in sorted(archive.iterdir()) if p.is_dir()]
    if only is None:
        return folders
    chosen = [
        (label, path)
        for label, path in folders
        if label == only
        or (label.startswith(ARCHIVE + "/") and (m := _ARCHIVED.match(path.name)) and m.group(1) == only)
    ]
    if not chosen:
        raise CannotMeasure(f"no change named {only} under {CHANGES_DIR}")
    return chosen


def run(root: Path, only: str | None, out=print) -> int:
    findings: list[str] = []
    pending: list[str] = []
    unmeasured: list[str] = []
    try:
        folders = changes(root, only)
    except CannotMeasure as error:
        out(f"research-handoff: not measured - {error}")
        return 3
    for label, folder in folders:
        try:
            outcome = check_change(folder, label)
        except CannotMeasure as error:
            unmeasured.append(str(error))
            continue
        findings += outcome.findings
        pending += outcome.pending
        for note in outcome.notes:
            out(note)
    for line in pending:
        out(line)
    if unmeasured:
        for line in unmeasured:
            out(f"research-handoff: not measured - {line}")
        return 3
    for line in findings:
        out(f"research-handoff: {line}")
    if findings:
        out(f"research-handoff: {len(findings)} finding(s)")
        return 1
    out(f"research-handoff: measured {len(folders)} change(s), nothing found")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=REPO_ROOT)
    parser.add_argument("--change", default=None)
    args = parser.parse_args(argv)
    return run(args.root, args.change)


if __name__ == "__main__":
    raise SystemExit(main())
