"""The findings types in Rust, checked without Rust (bead coding-harness-yv9i.5).

The crate `tools/harness/crates/harness-schema` states each rule twice: as code that refuses a document and as
the JSON Schema it exports. `cargo test` holds the code to the case files under `fixtures/`; this file holds the
committed schemas to the same cases, and the patterns to the Python readers of today. It reads files only, so the
local `make verify` needs no Rust.

It does not travel in the kit (catch-all `tests/` is `bestand`, and the crate stays out of the kit).
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tomllib
import unicodedata
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = REPO_ROOT / "tools" / "harness"
CRATE = WORKSPACE / "crates" / "harness-schema"
SUPERVISOR = REPO_ROOT / "tools" / "supervisor"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
import ci_gates  # noqa: E402
import stage2  # noqa: E402
import stage2_review_lenses  # noqa: E402

DOCUMENTS = ("reviewer-output", "triage-decision")
MAX_U32 = 4294967295
# Unicode's control characters (category Cc) and its White_Space property, which Python does not expose: the
# characters `str.isspace` takes, without the four separators U+001C to U+001F.
CONTROLS = {chr(code) for code in range(sys.maxunicode + 1) if unicodedata.category(chr(code)) == "Cc"}
WHITE_SPACE = {chr(code) for code in range(sys.maxunicode + 1) if chr(code).isspace()} - set("\x1c\x1d\x1e\x1f")


# --------------------------------------------------------------------------
# A small reader of JSON Schema (criterion 10)
# --------------------------------------------------------------------------


class Written(float):
    """A number that is not written as plain digits: `1.0`, `1e0`, `1.5` or `-0`; `raw` is what the file says."""

    raw: str

    def __new__(cls, raw: str) -> Written:
        number = super().__new__(cls, raw)
        number.raw = raw
        return number


def _load(text: str) -> object:
    """JSON with the spelling of its numbers kept: plain digits become int, everything else `Written`."""
    return json.loads(text, parse_float=Written, parse_int=lambda raw: Written(raw) if raw == "-0" else int(raw))


ANNOTATIONS = {"$schema", "$defs", "title", "description", "format"}
_CLASS = re.compile(r"\[\^?(?:\\.|[^\]\\])+\]", re.S)
_ESCAPE = re.compile(r"\\(x[0-9A-Fa-f]{2}|u[0-9A-Fa-f]{4}|[^\w\s])")


def _pattern(source: str) -> re.Pattern[str]:
    """The pattern as ECMA-262 means it, or an error where Python could read it differently."""
    if "\\" in _ESCAPE.sub("", source):
        raise ValueError(f"an escape whose meaning may differ: {source}")
    bare = _ESCAPE.sub("", _CLASS.sub("", source))
    if "." in bare:
        raise ValueError(f"a bare `.` outside a character class: {source}")
    groups = re.findall(r"\(\?..?", bare)
    if any(not group.startswith(("(?=", "(?!")) for group in groups):
        raise ValueError(f"a group form that may differ: {source}")
    # Python's `$` also matches before a last line feed; ECMA-262's does not. Inside a class `$` is a letter.
    pieces: list[str] = []
    at = 0
    for match in re.finditer(rf"{_CLASS.pattern}|{_ESCAPE.pattern}", source):
        pieces += [source[at : match.start()].replace("$", r"\Z"), match.group(0)]
        at = match.end()
    return re.compile("".join([*pieces, source[at:].replace("$", r"\Z")]))


def _is_type(value: object, name: str) -> bool:
    if name == "integer":
        return not isinstance(value, bool) and (
            isinstance(value, int) or (isinstance(value, float) and value.is_integer())
        )
    kinds = {"object": dict, "array": list, "string": str, "null": type(None)}
    return isinstance(value, kinds[name])


KEYWORDS = ANNOTATIONS | {"$ref", "oneOf", "anyOf", "type", "const", "enum", "properties", "required"}
KEYWORDS |= {"additionalProperties", "items", "minItems", "uniqueItems", "minLength", "maxLength", "pattern"}
KEYWORDS |= {"minimum", "maximum"}


def check_readable(schema: object, root: dict | None = None) -> None:
    """An error for a keyword or a pattern this reader cannot judge, whether or not a case reaches it."""
    if not isinstance(schema, dict):
        assert isinstance(schema, bool), schema
        return
    root = schema if root is None else root
    unknown = set(schema) - KEYWORDS
    if unknown:
        raise ValueError(f"unknown schema keywords {sorted(unknown)}")
    # Both keywords have further values in JSON Schema; `accepts` knows these alone.
    if schema.get("additionalProperties", False) is not False or schema.get("uniqueItems", True) is not True:
        raise ValueError("a value of additionalProperties or uniqueItems this reader does not know")
    if "$ref" in schema and schema["$ref"] not in {f"#/$defs/{name}" for name in root.get("$defs", {})}:
        raise ValueError(f"a reference to nothing: {schema['$ref']}")
    if "pattern" in schema:
        _pattern(schema["pattern"])
    parts = [*schema.get("oneOf", []), *schema.get("anyOf", []), *schema.get("$defs", {}).values()]
    parts += schema.get("properties", {}).values()
    parts += [schema["items"]] if "items" in schema else []
    for part in parts:
        check_readable(part, root)


def accepts(schema: object, value: object, root: dict) -> bool:
    """Whether the schema accepts the value; `check_readable` has passed the schema before."""
    if isinstance(schema, bool):
        return schema
    assert isinstance(schema, dict), schema
    ok = True
    for key, rule in schema.items():
        if key in ANNOTATIONS:
            continue
        if key == "$ref":
            assert rule.startswith("#/$defs/"), rule
            held = accepts(root["$defs"][rule.removeprefix("#/$defs/")], value, root)
        elif key == "oneOf":
            held = sum(accepts(option, value, root) for option in rule) == 1
        elif key == "anyOf":
            held = any(accepts(option, value, root) for option in rule)
        elif key == "type":
            held = any(_is_type(value, name) for name in ([rule] if isinstance(rule, str) else rule))
        elif key == "const":
            held = type(value) is type(rule) and value == rule
        elif key == "enum":
            held = any(type(value) is type(option) and value == option for option in rule)
        elif key == "properties":
            held = not isinstance(value, dict) or all(
                accepts(part, value[name], root) for name, part in rule.items() if name in value
            )
        elif key == "required":
            held = not isinstance(value, dict) or set(rule) <= set(value)
        elif key == "additionalProperties":
            assert rule is False, rule
            held = not isinstance(value, dict) or set(value) <= set(schema["properties"])
        elif key == "items":
            held = not isinstance(value, list) or all(accepts(rule, entry, root) for entry in value)
        elif key == "minItems":
            held = not isinstance(value, list) or len(value) >= rule
        elif key == "uniqueItems":
            assert rule is True, rule
            held = not isinstance(value, list) or len({json.dumps(entry) for entry in value}) == len(value)
        elif key == "minLength":
            held = not isinstance(value, str) or len(value) >= rule
        elif key == "maxLength":
            held = not isinstance(value, str) or len(value) <= rule
        elif key == "pattern":
            held = not isinstance(value, str) or _pattern(rule).search(value) is not None
        elif key in ("minimum", "maximum"):
            held = isinstance(value, bool) or not isinstance(value, int | float)
            held = held or (value >= rule if key == "minimum" else value <= rule)
        else:
            raise ValueError(f"unknown schema keyword {key!r}")
        ok = ok and held
    return ok


def _schema(document: str) -> dict:
    return json.loads((CRATE / "schema" / f"{document}.schema.json").read_text(encoding="utf-8"))


def _cases(document: str, verdict: str) -> list[dict]:
    cases = _load((CRATE / "fixtures" / document / f"{verdict}.json").read_text(encoding="utf-8"))
    assert isinstance(cases, list) and cases, f"{document}/{verdict}.json holds no case"
    return cases


def _locations(document: dict) -> list[dict]:
    return [place for finding in document.get("findings", []) for place in finding.get("locations", [])]


def _breaks(rule: str, document: dict) -> bool:
    """Whether the document itself breaks the rule that only the code holds; a mark is never taken on trust."""
    if rule == "end-line-relation":
        return any(
            place.get("end_line") is not None and (place["line"] == 0 or place["end_line"] < place["line"])
            for place in _locations(document)
        )
    if rule == "origin-maximum":
        match = re.fullmatch(r"fix-r([1-9][0-9]*)", document.get("origin") or "")
        return match is not None and int(match[1]) > MAX_U32
    if rule == "number-notation":
        return any(
            isinstance(place.get(key), Written) and place[key].is_integer()
            for place in _locations(document)
            for key in ("line", "end_line")
        )
    raise ValueError(f"no such rule: {rule}")


def _broken_rules(document: dict) -> set[str]:
    return {rule for rule in ("end-line-relation", "origin-maximum", "number-notation") if _breaks(rule, document)}


def disagreements(document: str, schema: dict, accept: list[dict], refuse: list[dict]) -> list[str]:
    """Every case the schema judges differently from the code."""
    check_readable(schema)
    found = [f"{document}: refuses {case['case']}" for case in accept if not accepts(schema, case["document"], schema)]
    for case in refuse:
        accepted = accepts(schema, case["document"], schema)
        rule = case.get("code_only")
        if rule is None and accepted:
            found.append(f"{document}: accepts {case['case']}")
        elif rule is not None and not (accepted and _broken_rules(case["document"]) == {rule}):
            found.append(f"{document}: {case['case']} is no case of {rule}")
    return found


@pytest.mark.parametrize("document", DOCUMENTS)
def test_every_case_agrees_with_the_committed_schema(document: str) -> None:
    """Criteria 1 and 10: one set of cases, two judges."""
    found = disagreements(document, _schema(document), _cases(document, "accept"), _cases(document, "refuse"))
    assert not found, found


def test_a_wrong_schema_is_seen_even_behind_a_mark() -> None:
    """The planted faults of criterion 10: a looser schema, and the same with the case marked `code_only`."""
    schema = _schema("triage-decision")
    schema["$defs"]["Origin"]["pattern"] = "^(base|fix-r[0-9]+)$"
    refuse = _cases("triage-decision", "refuse")
    assert "triage-decision: accepts origin fix-r0" in disagreements("triage-decision", schema, [], refuse)
    next(case for case in refuse if case["case"] == "origin fix-r0")["code_only"] = "origin-maximum"
    assert "triage-decision: origin fix-r0 is no case of origin-maximum" in disagreements(
        "triage-decision", schema, [], refuse
    )

    schema = _schema("reviewer-output")
    schema["$defs"]["MechanismName"]["maxLength"] = 65
    found = disagreements("reviewer-output", schema, [], _cases("reviewer-output", "refuse"))
    assert found == ["reviewer-output: accepts mechanism of 65 characters"], found

    # U+FEFF is blank for ECMA-262's `\s`, not for `White_Space`.
    schema = _schema("reviewer-output")
    summary = schema["$defs"]["Summary"]
    summary["pattern"] = summary["pattern"].replace(r"\u3000]", r"\u3000\uFEFF]")
    found = disagreements("reviewer-output", schema, _cases("reviewer-output", "accept"), [])
    assert found == ["reviewer-output: refuses summary that is U+FEFF alone"], found


@pytest.mark.parametrize("source", [r"^\S+$", r"^\d$", r"\bx", r"a\Z", "a.b", "(?i)x", "(?P<n>x)", r"[\w]"])
def test_a_pattern_that_could_be_read_two_ways_is_an_error(source: str) -> None:
    with pytest.raises(ValueError):
        _pattern(source)


def test_the_schema_reader_follows_json_schema() -> None:
    """Criterion 10: an unknown keyword stops the reader, and the points where Python differs are the schema's."""
    for hidden in (
        {"if": {}},
        {"$defs": {"Unused": {"if": {}}}},
        {"items": {"oneOf": [{"pattern": r"\s"}]}},
        {"$defs": {"Unused": {"additionalProperties": {"if": {}}}}},
        {"$defs": {"Unused": {"$ref": "#/$defs/Nowhere"}}},
        {"$defs": {"Unused": {"uniqueItems": False}}},
    ):
        with pytest.raises(ValueError):
            check_readable(hidden)
    assert accepts({"type": "integer"}, _load("1.0"), {}) and accepts({"type": "integer"}, _load("-0"), {})
    assert not accepts({"type": "integer"}, _load("1.5"), {}) and not accepts({"type": "integer"}, True, {})
    assert not accepts({"pattern": "^a$"}, "a\n", {}) and accepts({"pattern": "^[$]$"}, "$", {})


# --------------------------------------------------------------------------
# The cases themselves (criteria 2, 3 and 8)
# --------------------------------------------------------------------------


@pytest.mark.parametrize("document", DOCUMENTS)
def test_every_case_is_named_once_and_names_its_error(document: str) -> None:
    names = [case["case"] for verdict in ("accept", "refuse") for case in _cases(document, verdict)]
    assert len(names) == len(set(names)), sorted({name for name in names if names.count(name) > 1})
    for case in _cases(document, "accept"):
        assert set(case) == {"case", "document"}, case["case"]
    for case in _cases(document, "refuse"):
        assert set(case) - {"code_only"} == {"case", "error", "document"} and case["error"], case["case"]


def test_the_cases_cover_every_named_value() -> None:
    """Criteria 2, 3 and 8: the combinations the spec names, read from the documents and not from the case names."""
    refuse = [case["document"] for case in _cases("reviewer-output", "refuse")]
    findings = [finding for document in refuse for finding in document.get("findings", [])]
    for field in ("id", "origin", "reviewer", "status", "decision", "broke_test"):
        assert any(field in document for document in refuse), f"{field} in the document"
        assert any(field in finding for finding in findings), f"{field} in a finding"
        assert any(field in place for document in refuse for place in _locations(document)), f"{field} in a location"
    for field in ("severity", "dimension", "locations", "summary", "mechanism"):
        assert any(f.get("kind") == "defect" and field not in f for f in findings), f"a defect without {field}"
    for field in ("dimension", "locations", "summary"):
        assert any(f.get("kind") == "ambiguity" and field not in f for f in findings), f"an ambiguity without {field}"
    for field in ("mechanism", "choke_point"):
        assert any(f.get("kind") == "ambiguity" and field in f for f in findings), f"an ambiguity with {field}"
    assert any(f.get("locations") == [] for f in findings), "an empty list of locations"
    paths = {place["path"] for document in refuse for place in _locations(document) if "path" in place}
    for character in {*"`:,;()[]|\\", *CONTROLS, *WHITE_SPACE}:
        assert f"a{character}b.py" in paths, f"a path with {character!r}"
    assert {"../x", "/x", "a//b", "a b.py", "a.py:3", "a/./b", "a/"} <= paths
    for field in ("summary", "choke_point"):
        texts = [f[field] for f in findings if isinstance(f.get(field), str)]
        for character in {*CONTROLS, "\u2028", "\u2029"}:
            assert f"a{character}b" in texts, f"{field} with {character!r}"
    reasons = [case["document"].get("reason") or "" for case in _cases("triage-decision", "refuse")]
    for character in {*CONTROLS, "\u2028", "\u2029"}:
        assert f"a{character}b" in reasons, f"reason with {character!r}"

    accept = [case["document"] for case in _cases("reviewer-output", "accept")]
    good = [finding for document in accept for finding in document.get("findings", [])]
    places = [place for document in accept for place in _locations(document)]
    assert {finding["kind"] for finding in good} == {"defect", "ambiguity"}
    decisions = [case["document"] for case in _cases("triage-decision", "accept")]
    assert {d["decision"] for d in decisions} == {"taken", "taken_not_a_test", "taken_guard_test", "rejected"}
    for field, holders in [
        ("choke_point", [f for f in good if f["kind"] == "defect"]),
        ("severity", [f for f in good if f["kind"] == "ambiguity"]),
        ("end_line", places),
        ("duplicate_of", [d for d in decisions if d["decision"] == "rejected"]),
    ]:
        assert any(field not in holder for holder in holders), f"{field} absent"
        assert any(field in holder and holder[field] is None for holder in holders), f"{field} null"
        assert any(holder.get(field) is not None for holder in holders), f"{field} given"


ABSENT = "<absent>"
_LONG = "a" * 65


def _written(value: object) -> str:
    """The value as the case file spells it, so `1`, `1.0`, `true` and `"1"` stay four things."""
    return f"number {value.raw}" if isinstance(value, Written) else json.dumps(value)


# Criterion 8: every value the refutations of criteria 1 to 7 and criterion 8 itself name. A row is the case file,
# the objects it speaks of, their field, and the values of which each needs a case. This table is the one place.
# Characters, the six fields a reviewer does not own, and absent fields are held by the test above.
NAMED: list[tuple[str, str, str, list[object]]] = [
    ("reviewer-output/refuse", "document", "verdict", [ABSENT, "maybe"]),
    ("reviewer-output/refuse", "document", "findings", [ABSENT, []]),
    ("reviewer-output/refuse", "finding", "kind", [ABSENT, "remark"]),
    ("reviewer-output/refuse", "defect", "severity", [ABSENT, None, "high"]),
    ("reviewer-output/refuse", "ambiguity", "severity", ["high"]),
    ("reviewer-output/refuse", "defect", "dimension", [ABSENT, "test"]),
    ("reviewer-output/refuse", "ambiguity", "dimension", [ABSENT]),
    ("reviewer-output/refuse", "defect", "locations", [ABSENT, []]),
    ("reviewer-output/refuse", "ambiguity", "locations", [ABSENT, []]),
    ("reviewer-output/refuse", "defect", "summary", [ABSENT, None, ""]),
    ("reviewer-output/refuse", "defect", "mechanism", [ABSENT, None, "", "a", _LONG, "State_Loss"]),
    ("reviewer-output/refuse", "defect", "mechanism", ["-state", "state-", "state--loss"]),
    ("reviewer-output/refuse", "defect", "choke_point", ["", "a;b", "a|b", "x" * 121]),
    ("reviewer-output/refuse", "location", "path", [ABSENT, "", "..", ".", "a/..", "./a", "a/.", "a/", "/x"]),
    ("reviewer-output/refuse", "location", "path", ["../x", "a/../b", "a//b", "a/./b", "a b.py", "a.py:3"]),
    ("reviewer-output/refuse", "location", "line", [ABSENT, None, -1, MAX_U32 + 1, "1", True]),
    ("reviewer-output/refuse", "location", "line", [Written("1.5"), Written("13.0"), Written("13e0"), Written("-0")]),
    ("reviewer-output/refuse", "location", "end_line", [-1, 0, MAX_U32 + 1, "1", True]),
    ("reviewer-output/refuse", "location", "end_line", [Written("1.5"), Written("13.0"), Written("13e0")]),
    ("reviewer-output/accept", "document", "verdict", ["no_finding", "findings"]),
    ("reviewer-output/accept", "defect", "severity", ["blocker", "major", "minor"]),
    ("reviewer-output/accept", "ambiguity", "severity", [ABSENT, None, "blocker", "major", "minor"]),
    ("reviewer-output/accept", "defect", "dimension", ["spec", "maint"]),
    ("reviewer-output/accept", "defect", "summary", ["\ufeff"]),
    ("reviewer-output/accept", "location", "line", [0, MAX_U32]),
    ("reviewer-output/accept", "location", "end_line", [ABSENT, None, MAX_U32]),
    ("reviewer-output/accept", "location", "path", ["docs/{a}.md"]),
    ("triage-decision/refuse", "document", "decision", [ABSENT, "fixed"]),
    ("triage-decision/refuse", "document", "origin", ["fix-r0", "fix-r01", "fix-r", "BASE", "diff", ""]),
    ("triage-decision/refuse", "document", "origin", [f"fix-r{MAX_U32 + 1}"]),
    ("triage-decision/refuse", "document", "duplicate_of", [[], [""], ["no id"], ["L1-1", "L1-1"], ["abc"], ["-1"]]),
    ("triage-decision/refuse", "document", "reason", [ABSENT, ""]),
    ("triage-decision/refuse", "rejected", "reason", [ABSENT]),
    ("triage-decision/refuse", "rejected", "origin", [None, "base"]),
    ("triage-decision/refuse", "rejected", "status", ["open"]),
    ("triage-decision/accept", "document", "origin", ["base", "fix-r1", f"fix-r{MAX_U32}"]),
    ("triage-decision/accept", "rejected", "duplicate_of", [ABSENT, None, ["L1-2"], ["L1-2", "L1-1"]]),
]
NAMED += [
    ("triage-decision/refuse", decision, field, values)
    for decision in ("taken", "taken_not_a_test", "taken_guard_test")
    for field, values in (("origin", [ABSENT, None]), ("reason", [ABSENT]), ("status", ["open"]))
]


def _unnamed(files: dict[str, list[dict]]) -> list[str]:
    """The named values and relations that no case holds."""
    missing = []
    for source, holder, field, values in NAMED:
        documents = [case["document"] for case in files[source]]
        findings = [finding for document in documents for finding in document.get("findings", [])]
        objects = {
            "document": documents,
            "finding": findings,
            "location": [place for document in documents for place in _locations(document)],
        }.get(holder) or [
            entry for entry in [*documents, *findings] if holder in (entry.get("kind"), entry.get("decision"))
        ]
        held = {_written(entry.get(field, ABSENT)) for entry in objects}
        missing += [f"{source}: {holder}.{field} = {_written(v)[:40]}" for v in values if _written(v) not in held]
    refused = [place for case in files["reviewer-output/refuse"] for place in _locations(case["document"])]
    taken = [place for case in files["reviewer-output/accept"] for place in _locations(case["document"])]
    chokes = [
        finding.get("choke_point") or ""
        for case in files["reviewer-output/accept"]
        for finding in case["document"].get("findings", [])
    ]
    texts = {
        "summary": [
            f.get("summary") for c in files["reviewer-output/refuse"] for f in c["document"].get("findings", [])
        ],
        "choke_point": [
            f.get("choke_point") for c in files["reviewer-output/refuse"] for f in c["document"].get("findings", [])
        ],
        "reason": [c["document"].get("reason") for c in files["triage-decision/refuse"]],
    }
    missing += [
        f"a {field} of blanks"
        for field, held in texts.items()
        if not any(isinstance(text, str) and text and set(text) <= WHITE_SPACE for text in held)
    ]
    whole = [p for p in refused if type(p.get("line")) is int and type(p.get("end_line")) is int]
    relations = {
        "no_finding beside findings": any(
            case["document"].get("verdict") == "no_finding" and case["document"].get("findings")
            for case in files["reviewer-output/refuse"]
        ),
        "a verdict of findings without a list": any(
            case["document"].get("verdict") == "findings" and "findings" not in case["document"]
            for case in files["reviewer-output/refuse"]
        ),
        "an end line smaller than its line": any(0 < p["end_line"] < p["line"] for p in whole),
        "an end line beside line 0": any(p["line"] == 0 < p["end_line"] for p in whole),
        "an end line equal to its line": any(p.get("end_line") == p["line"] for p in taken),
        "a choke point of 120 characters outside ASCII": any(len(c) == 120 and not c.isascii() for c in chokes),
        "a choke point of one character": any(len(c) == 1 for c in chokes),
        "mechanisms of 2 and 64 characters": {2, 64}
        <= {
            len(finding.get("mechanism", ""))
            for case in files["reviewer-output/accept"]
            for finding in case["document"].get("findings", [])
        },
        "taken forms with duplicate_of": {"taken", "taken_not_a_test", "taken_guard_test"}
        <= {
            case["document"].get("decision")
            for case in files["triage-decision/refuse"]
            if "duplicate_of" in case["document"]
        },
    }
    return missing + [name for name, held in relations.items() if not held]


def _files() -> dict[str, list[dict]]:
    return {
        f"{document}/{verdict}": _cases(document, verdict) for document in DOCUMENTS for verdict in ("accept", "refuse")
    }


def test_every_named_value_has_a_case() -> None:
    """Criterion 8: a named value or combination without a case."""
    assert _unnamed(_files()) == []


def test_a_case_that_goes_missing_is_named() -> None:
    files = _files()
    for source, gone in [
        ("reviewer-output/refuse", "line written 13e0"),
        ("reviewer-output/refuse", "mechanism with a doubled hyphen"),
        ("reviewer-output/refuse", "an unknown verdict"),
        ("triage-decision/refuse", "an id twice"),
    ]:
        kept = [case for case in files[source] if case["case"] != gone]
        assert len(kept) == len(files[source]) - 1, gone
        assert len(_unnamed({**files, source: kept})) == 1, gone


# --------------------------------------------------------------------------
# The same rules as the Python readers of today (criteria 4 to 7)
# --------------------------------------------------------------------------


def _allowed(document: str, name: str, text: str) -> bool:
    schema = _schema(document)
    return accepts(schema["$defs"][name], text, schema)


def test_path_rule_equals_the_python_reader() -> None:
    """Criterion 4: the path takes a character exactly when `LOCATION` does, the backslash and controls apart."""
    for code in [*range(0x250), *range(0x1680, 0x1681), *range(0x2000, 0x2070), 0x3000, 0xFEFF]:
        character = chr(code)
        match = stage2_review_lenses.LOCATION.fullmatch(f"a{character}b.py:3")
        today = match is not None and match[1] == f"a{character}b.py"
        stricter = character == "\\" or code < 0x20 or 0x7F <= code <= 0x9F
        assert _allowed("reviewer-output", "RepoPath", f"a{character}b.py") == (today and not stricter), hex(code)


def test_text_rules_hold_for_every_character() -> None:
    """Terms, Text: beside the cases, the committed patterns are held to the whole of Unicode's first plane."""
    assert (len(CONTROLS), len(WHITE_SPACE)) == (65, 25)
    schema = _schema("reviewer-output")
    reason = _schema("triage-decision")["$defs"]["Reason"]
    assert reason["pattern"] == schema["$defs"]["Summary"]["pattern"], "a reason and a summary follow one rule"
    summary, choke = (_pattern(schema["$defs"][name]["pattern"]) for name in ("Summary", "ChokePoint"))
    path = _pattern(schema["$defs"]["RepoPath"]["pattern"])
    for code in [*range(0xD800), *range(0xE000, 0x10000), 0x1F600]:
        character = chr(code)
        one_line = character not in CONTROLS and character not in "\u2028\u2029"
        blank = character in WHITE_SPACE
        assert (summary.search(f"a{character}b") is not None) == one_line, hex(code)
        assert (summary.search(character) is not None) == (one_line and not blank), hex(code)
        assert (choke.search(character) is not None) == (one_line and not blank and character not in ";|"), hex(code)
        plain = one_line and not blank and character not in "`:,;()[]|\\"
        assert (path.search(f"a{character}b") is not None) == plain, hex(code)


def test_every_tracked_path_fits_the_rule() -> None:
    done = subprocess.run(["git", "ls-files", "-z"], cwd=REPO_ROOT, capture_output=True, check=True)
    tracked = [path for path in done.stdout.decode("utf-8").split("\0") if path]
    assert tracked
    refused = [path for path in tracked if not _allowed("reviewer-output", "RepoPath", path)]
    assert not refused, refused


def test_mechanism_rule_equals_the_python_reader() -> None:
    rule = _schema("reviewer-output")["$defs"]["MechanismName"]
    assert rule["pattern"] == f"^{stage2.MECHANISM_NAME.pattern.replace('(?:', '(')}$"
    for length in (1, 2, 64, 65):
        name = "a" * length
        today = stage2._mechanism_name_problem(name) is None
        assert _allowed("reviewer-output", "MechanismName", name) == today, length


def test_origin_rule_equals_the_python_reader() -> None:
    for value in ("base", "fix-r1", "fix-r10", "fix-r0", "fix-r01", "fix-r", "BASE", "diff", "", "base ", "base\n"):
        today = stage2.ORIGIN_VALUE.fullmatch(value) is not None
        assert _allowed("triage-decision", "Origin", value) == today, value


def test_decisions_cover_the_triage_statuses() -> None:
    """Criterion 7: one decision for each status `triage` takes today, and none beside them."""
    options = _schema("triage-decision")["oneOf"]
    names = {option["properties"]["decision"]["const"] for option in options}
    assert names == {re.sub(r"[^a-z]+", "_", status) for status in stage2.TRIAGE_STATUSES}


def test_every_object_of_the_schemas_is_closed() -> None:
    def objects(node: object) -> list[dict]:
        if isinstance(node, list):
            return [found for entry in node for found in objects(entry)]
        if not isinstance(node, dict):
            return []
        return [node] * ("properties" in node) + [found for entry in node.values() for found in objects(entry)]

    for document in DOCUMENTS:
        schema = _schema(document)
        assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
        found = objects(schema)
        assert found and all(node.get("additionalProperties") is False for node in found), document


# --------------------------------------------------------------------------
# The workspace, its lints and its gate (criteria 9 and 11 to 15)
# --------------------------------------------------------------------------


def _toml(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def test_workspace_pins_and_dependencies() -> None:
    """Criterion 11."""
    assert _toml(WORKSPACE / "rust-toolchain.toml") == _toml(SUPERVISOR / "rust-toolchain.toml")
    manifests = sorted(WORKSPACE.glob("crates/*/Cargo.toml"))
    assert manifests == [CRATE / "Cargo.toml"]
    crate = _toml(CRATE / "Cargo.toml")
    assert set(crate) == {"package", "dependencies", "lints"}, sorted(crate)
    # `autotests = false` or a build script would be a key here.
    assert set(crate["package"]) == {"name", "version", "edition", "publish", "description"}
    assert set(crate["dependencies"]) == {"serde", "serde_json", "schemars"}
    assert set(_toml(WORKSPACE / "Cargo.toml")["workspace"]) == {"resolver", "members", "lints"}
    tracked = subprocess.run(
        ["git", "ls-files", "--error-unmatch", "tools/harness/Cargo.lock"], cwd=REPO_ROOT, capture_output=True
    )
    assert tracked.returncode == 0, "the lock is not committed"
    # A list, not a dictionary by name: a lock may hold two versions of one package.
    packages = _toml(WORKSPACE / "Cargo.lock")["package"]
    (own,) = [package for package in packages if package["name"] == "harness-schema"]
    assert "source" not in own and set(own["dependencies"]) == {"schemars", "serde", "serde_json"}
    assert _foreign_packages([package for package in packages if package is not own]) == []


def _foreign_packages(packages: list[dict]) -> list[str]:
    """The locked packages that do not come from crates.io or carry no checksum."""
    return [
        f"{package['name']} {package['version']}"
        for package in packages
        if package.get("source") != "registry+https://github.com/rust-lang/crates.io-index"
        or not re.fullmatch(r"[0-9a-f]{64}", package.get("checksum", ""))
    ]


def test_every_version_of_a_locked_package_is_checked() -> None:
    """Criterion 11: the first of two entries with one name is judged like the second."""
    good = {
        "name": "a",
        "version": "2.0.0",
        "source": "registry+https://github.com/rust-lang/crates.io-index",
        "checksum": "0" * 64,
    }
    assert _foreign_packages([good]) == []
    for fault in ({"source": "git+https://example.org/a"}, {"checksum": ""}):
        assert _foreign_packages([{**good, "version": "1.0.0", **fault}, good]) == ["a 1.0.0"], fault


def test_no_cargo_configuration_is_committed() -> None:
    """Criterion 11: a committed cargo configuration could take a package from another place than the lock names."""
    done = subprocess.run(
        ["git", "ls-files", ":(glob)**/.cargo/**"], cwd=REPO_ROOT, capture_output=True, text=True, check=True
    )
    assert done.stdout == "", "cargo reads this file, and nothing checks what it redirects"


def test_the_lints_cannot_be_lifted() -> None:
    """Criterion 12: `forbid` for every ban, in force for the crate."""
    lints = _toml(WORKSPACE / "Cargo.toml")["workspace"]["lints"]
    assert lints["rust"] == {"unsafe_code": "forbid"}
    banned = ("unwrap_used", "expect_used", "panic", "todo", "unimplemented")
    assert lints["clippy"] == dict.fromkeys(banned, "forbid")
    assert _toml(CRATE / "Cargo.toml")["lints"] == {"workspace": True}
    exempt = {"allow-unwrap-in-tests": True, "allow-expect-in-tests": True, "allow-panic-in-tests": True}
    assert _toml(WORKSPACE / "clippy.toml") == exempt


def _ways_out(contract: str) -> list[str]:
    """What would keep a Rust test in the text and out of the run.

    An emptied test body is not found here: that is a change of the test itself, for the review to see.
    """
    found = [line.strip() for line in contract.splitlines() if "ignore" in line and "#" in line]
    found += [line.strip() for line in contract.splitlines() if "cfg" in line and line != "#[cfg(test)]"]
    return found + ["/*"] * contract.count("/*")


@pytest.mark.parametrize(
    "line", ["#[ignore]", "#[cfg(any())]", '#[cfg_attr(all(), ignore = "later")]', "#![cfg(any())]", "/*"]
)
def test_a_switched_off_rust_test_is_found(line: str) -> None:
    contract = (CRATE / "tests" / "contract.rs").read_text(encoding="utf-8")
    assert _ways_out(contract) == []
    assert _ways_out(contract.replace("    #[test]\n", f"    {line}\n    #[test]\n", 1))


def test_contract_tests_exist_and_run() -> None:
    """Criteria 8, 9, 14 and 15: the Rust tests the platform legs run are there and none is ignored."""
    contract = (CRATE / "tests" / "contract.rs").read_text(encoding="utf-8")
    for name in (
        "every_accept_case_is_read_and_written_back",
        "every_refuse_case_is_refused_for_its_own_reason",
        "the_committed_schemas_are_current",
        "a_repeated_key_or_a_lone_surrogate_is_refused",
    ):
        assert re.search(rf"#\[test\]\n\s*fn {name}\(\)", contract), f"the Rust test {name} is missing"
    for document in DOCUMENTS:
        for verdict in ("accept", "refuse"):
            assert f'"fixtures/{document}/{verdict}.json"' in contract, f"{document}/{verdict}.json is read by no test"
    assert _ways_out(contract) == []
    library = (CRATE / "src" / "lib.rs").read_text(encoding="utf-8")
    documentation = "\n".join(line for line in library.splitlines() if line.startswith("//!"))
    for rule in (
        "- `end-line-relation`:",
        "- `origin-maximum`:",
        "- `number-notation`:",
        "surrogate",
        "a key repeated",
    ):
        assert rule in documentation, f"the documentation does not name {rule}"
    workflow = (REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "HARNESS_SCHEMA_UPDATE" not in workflow, "CI must compare the schemas, never write them"


def test_no_construction_gets_around_the_checks() -> None:
    """Criterion 14: the three named constructions are the ones shown not to compile, and no field is public.

    A `compile_fail` example passes on any error, so its whole text is held here; the search for public fields
    holds the reason why it fails.
    """
    library = (CRATE / "src" / "lib.rs").read_text(encoding="utf-8")
    shown = re.findall(r"^//! ```compile_fail\n(.*?)^//! ```$", library, re.M | re.S)
    assert [block.replace("//! ", "").strip() for block in shown] == [
        'let blank = harness_schema::Summary(String::from("   "));',
        '# let path = harness_schema::RepoPath::try_from("a.py".to_string()).unwrap();\n'
        "let backwards = harness_schema::Location { path, line: 9, end_line: Some(3) };",
        "let empty: harness_schema::NonEmpty<harness_schema::Finding> = harness_schema::NonEmpty(Vec::new());",
    ]
    sources = {path.name: path.read_text(encoding="utf-8") for path in sorted((CRATE / "src").glob("**/*.rs"))}
    assert len(sources) >= 5
    for name, text in sources.items():
        assert not re.findall(r"^\s*pub \w+\s*:|\bstruct [^;{]*\(\s*pub\s", text, re.M), f"a public field in {name}"


def test_cargo_output_is_ignored() -> None:
    done = subprocess.run(["git", "check-ignore", "-q", "tools/harness/target/x"], cwd=REPO_ROOT, capture_output=True)
    assert done.returncode == 0, "tools/harness/target/ is not ignored"


@pytest.mark.parametrize("fault", ["dropped-platform", "no-op-command", "not-needed"])
def test_committed_gate_builds_on_three_platforms(fault: str) -> None:
    """Criterion 13 on the committed gate list and workflow. A planted fault under STAGE2_PLANT_FAULT turns it red."""
    gates = yaml.safe_load(ci_gates.GATE_FILE.read_text(encoding="utf-8"))["gates"]
    jobs = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8"))["jobs"]
    gate = next(g for g in gates if g["id"] == "harness-platforms")
    job = jobs["harness-platforms"]
    leg = next(step for step in job["steps"] if step.get("id") == "harness-platforms")
    needs = list(jobs[ci_gates.SUMMARY_JOB]["needs"])
    if os.getenv("STAGE2_PLANT_FAULT") == "1":
        if fault == "dropped-platform":
            job["strategy"]["matrix"]["os"] = ["ubuntu-latest", "macos-latest"]
        elif fault == "no-op-command":
            leg["run"] = "true tools/harness"
        else:
            needs.remove("harness-platforms")

    platforms = ["macos-latest", "ubuntu-latest", "windows-latest"]
    assert sorted(gate["runners"]) == platforms and sorted(job["strategy"]["matrix"]["os"]) == platforms
    assert gate["command"] == "python3 scripts/supervisor_leg.py" and gate["workdir"] == "tools/harness"
    assert (gate["enforcement"], gate["cost"], gate["floor"], gate["placement"]) == (
        "block",
        "minutes",
        False,
        "hosted",
    )
    assert leg["run"] == "python3 scripts/supervisor_leg.py tools/harness"
    assert "hashFiles('tools/harness/Cargo.toml') != ''" in leg["if"], "a kit without the folder keeps a green job"
    assert "continue-on-error" not in leg
    assert job["if"] == jobs["supervisor-platforms"]["if"]
    assert "harness-platforms" in needs
