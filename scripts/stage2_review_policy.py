"""stage2_review_policy.py — the one validated `review_loop` declaration of the central endpoint file.

The review loop's focused lenses, seats, rounds, finding cap, early end and
phase-6 limit are configured, not coded: the interim central section
`model-endpoints.yaml:review_loop` (spec Q-16 — the central configuration
skeleton is a later change) is the single authoritative source, and this module
is its one reader and validator. A fresh run loads and validates the section
before any model call; an interrupted run never reloads it — its frozen copy
travels in the run state (`stage2_review_lenses`), so an edited configuration
cannot change an ongoing run.

Every key below is independently validated against the declaration's own
contract (the accepted spec's policy contract table): unknown keys, duplicate
keys, invalid references or ranges, an unapproved live threshold and a
contradictory mode refuse with the offending field named. Changing a valid
value changes scheduling at the boundary `seat_plan` returns — never code.

Usage:
    python3 scripts/stage2_review_policy.py --check [--root DIR]

Exit:
    0 = the section is absent (legacy runs keep their route) or valid
    2 = refused (an invalid declaration naming its field, an unreadable or
        missing central endpoint file) or nothing to do without --check
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

import venv_guard  # noqa: F401 — before this module's PyYAML import

sys.path.insert(0, str(Path(__file__).resolve().parent))

import yaml  # noqa: E402

SECTION = "review_loop"
ENDPOINTS_FILE = "model-endpoints.yaml"
GO = "opencode-go"
CODEX_ENDPOINT = "openai-codex"
OPENAI_FAMILY = "openai"

POLICY_KEYS = (
    "lenses",
    "model_families",
    "lens_seats",
    "rounds",
    "free_seats",
    "seat1_model",
    "seat1_since",
    "seat1_citation",
    "challenger_pool",
    "free_pool",
    "free_substitutes",
    "finding_cap",
    "minor_early_end",
    "mode",
    "live_decision",
    "calibration_report",
    "trigger",
    "comparison",
    "threshold",
    "phase6_rechecks",
)

INTEGER_RANGES = {
    "lens_seats": (1, 3),
    "rounds": (1, 2),
    "free_seats": (1, 3),
    "finding_cap": (1, 20),
    "phase6_rechecks": (0, 1),
}
BOOLEAN_KEYS = ("minor_early_end",)
ENUM_KEYS = {"mode": ("shadow", "live"), "trigger": ("singleton_share",), "comparison": ("gt", "ge")}
MODEL_LIST_KEYS = ("challenger_pool", "free_pool", "free_substitutes")
NULLABLE_KEYS = ("live_decision", "calibration_report")

# The maintainer's approved English lens list, unchanged since 2026-10/11
# (spec "Approved lens questions", decisions.md#Q-13 of this change): the ids
# are the declaration's slugs for the approved titles, the texts are approved
# verbatim. A changed or added question is an addition and needs a phase-6
# finding source (Q-9, Q-10), never a silent rewrite.
APPROVED_LENSES: tuple[tuple[str, tuple[str, ...]], ...] = (
    (
        "spec-fidelity-and-scope",
        (
            "Does every criterion hold for its trigger, state and refuting case?",
            "Does the implementation preserve the recorded decisions and non-goals?",
            "Do current user instructions promise behavior the implementation actually provides?",
        ),
    ),
    (
        "hostile-input-and-failure-paths",
        (
            "Can malformed, adversarial or missing input bypass a boundary?",
            "Do timeout, denial and dependency failure stop safely with truthful evidence?",
            "Can credentials or outside data enter output or foreign calls?",
        ),
    ),
    (
        "state-retry-and-abort",
        (
            "Does retry/resume preserve revision, ownership and completed work?",
            "Can abort/crash leave ambiguous or replayable state?",
            "Do concurrent operations, stale receipts or release/reset bypass a limit?",
        ),
    ),
    (
        "tests-as-evidence",
        (
            "Does each criterion have evidence that reaches the production boundary?",
            "Would its stated fault turn that evidence red?",
            "Do fixtures hide failure, partial results or a missing prerequisite?",
        ),
    ),
    (
        "maintainability",
        (
            "Does one place own each rule without diverging copies?",
            "Does the repair close the faulty mechanism across its callers?",
            "Can a later maintainer understand and change the behavior without hidden coupling or unrelated scope?",
        ),
    ),
)
APPROVED_IDS = tuple(lens_id for lens_id, _ in APPROVED_LENSES)
APPROVED_TEXTS = {text: lens_id for lens_id, texts in APPROVED_LENSES for text in texts}

# An addition's source names the phase-6 finding that uncovered the defect the
# new question covers: `plans/changes/<change>/findings.md#<ROW-ID>` (Q-9).
FINDING_SOURCE = re.compile(r"^(?P<path>plans/changes/[A-Za-z0-9][A-Za-z0-9._-]*/findings\.md)#(?P<row>\S+)$")
_ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class PolicyRefused(Exception):
    """The central declaration is missing, malformed or contradictory; the message names the field."""


class _UniqueKeyLoader(yaml.SafeLoader):
    """A SafeLoader that refuses a mapping where one key appears twice."""


def _construct_mapping(loader: yaml.Loader, node: yaml.Node, deep: bool = False) -> dict:
    mapping: dict = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise yaml.MarkedYAMLError(f"duplicate key {key!r} in the {SECTION} declaration", key_node.start_mark)
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


_UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


def _load_yaml(text: str, where: str) -> object:
    try:
        return yaml.load(text, Loader=_UniqueKeyLoader)
    except yaml.YAMLError as error:
        raise PolicyRefused(f"{where} does not read as YAML: {error}") from None


def read_declaration(root: Path) -> dict | None:
    """The raw `review_loop` section of the central endpoint file, or None when absent.

    A file that cannot be read and a section that is not a mapping refuse here:
    a fresh run must never fall back to a constant.
    """
    path = root / ENDPOINTS_FILE
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise PolicyRefused(f"{ENDPOINTS_FILE} is missing; the central review declaration cannot be read.") from None
    except (OSError, UnicodeDecodeError) as error:
        raise PolicyRefused(f"{ENDPOINTS_FILE} cannot be read ({error}).") from None
    document = _load_yaml(text, ENDPOINTS_FILE)
    if not isinstance(document, dict):
        raise PolicyRefused(f"{ENDPOINTS_FILE} is not a mapping.")
    if SECTION not in document:
        return None
    section = document[SECTION]
    if not isinstance(section, dict):
        raise PolicyRefused(f"{SECTION}: the section is not a mapping.")
    return section


def _iso_date(value: object, field: str, problems: list[str]) -> str | None:
    if not isinstance(value, str) or not _ISO_DATE.match(value):
        problems.append(f"{field}: expected a quoted ISO date YYYY-MM-DD, got {value!r}")
        return None
    try:
        dt.date.fromisoformat(value)
    except ValueError:
        problems.append(f"{field}: {value!r} is not a real calendar date")
        return None
    return value


def _string_list(value: object, field: str, problems: list[str]) -> list[str]:
    if not isinstance(value, list) or not value:
        problems.append(f"{field}: must be a non-empty list of model ids")
        return []
    items = []
    for item in value:
        if not isinstance(item, str) or not item.strip():
            problems.append(f"{field}: every entry is a model id string, got {item!r}")
            continue
        items.append(item)
    if len(set(items)) != len(items):
        problems.append(f"{field}: a model id appears twice in {value!r}")
    return items


def _endpoint_models(root: Path) -> dict[str, list[str]]:
    """Every endpoint's declared model ids, for the endpoint-exclusion checks."""
    path = root / ENDPOINTS_FILE
    try:
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return {}
    endpoints = (document or {}).get("endpunkte") if isinstance(document, dict) else None
    import model_admission  # the Go entry declares its members as the keys of `modelle_terms`

    declared: dict[str, list[str]] = {}
    for entry in endpoints or []:
        if isinstance(entry, dict) and isinstance(entry.get("name"), str):
            declared[entry["name"]] = model_admission.declared_ids(entry)
    return declared


def _anfragen_values(root: Path) -> dict[str, int]:
    """The `anfragen_5h` values of the opencode-go declaration, for the cost order check."""
    path = root / ENDPOINTS_FILE
    try:
        document = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return {}
    endpoints = (document or {}).get("endpunkte") if isinstance(document, dict) else None
    entry = next((item for item in endpoints or [] if item.get("name") == GO), None)
    terms = (entry or {}).get("modelle_terms") or {}
    values: dict[str, int] = {}
    for model, record in terms.items():
        if isinstance(record, dict) and isinstance(record.get("anfragen_5h"), int):
            values[str(model)] = record["anfragen_5h"]
    return values


def _question_problems(lens_id: str, questions: object, root: Path, problems: list[str]) -> None:
    if not isinstance(questions, list) or not questions:
        problems.append(f"lenses.{lens_id}.questions: must be a non-empty list")
        return
    for question in questions:
        if not isinstance(question, dict):
            problems.append(f"lenses.{lens_id}.questions: every question is a record with `text` and `source`")
            continue
        unknown = set(question) - {"text", "source"}
        if unknown:
            problems.append(
                f"lenses.{lens_id}.questions: unknown keys {sorted(unknown)}; a question holds text and source"
            )
        text = question.get("text")
        source = question.get("source")
        if not isinstance(text, str) or not text.strip():
            problems.append(f"lenses.{lens_id}.questions: every question carries a non-empty `text`")
        if not isinstance(source, str) or not source.strip():
            problems.append(f"lenses.{lens_id}.questions: every question carries a non-empty `source`")
            continue
        if isinstance(text, str) and text in APPROVED_TEXTS:
            continue  # an approved Q-13 text; its source cites the approval
        matched = FINDING_SOURCE.match(source)
        if matched is None:
            problems.append(
                f"lenses.{lens_id}.questions: the text is not on the approved list and its source "
                f"{source!r} does not name a phase-6 finding (`plans/changes/<change>/findings.md#<row>`)"
            )
            continue
        path = root / matched.group("path")
        try:
            findings = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            problems.append(f"lenses.{lens_id}.questions: the source {source!r} does not resolve (file unread)")
            continue
        row = matched.group("row")
        if not re.search(rf"(?m)^\|\s*{re.escape(row)}\s*\|", findings):
            problems.append(f"lenses.{lens_id}.questions: the source {source!r} resolves to no row")


def _lens_problems(policy: dict, root: Path, problems: list[str]) -> None:
    lenses = policy["lenses"]
    if not isinstance(lenses, list) or not lenses:
        problems.append("lenses: must be a non-empty ordered list of lens records")
        return
    seen: list[str] = []
    for index, lens in enumerate(lenses):
        where = f"lenses[{index}]"
        if not isinstance(lens, dict):
            problems.append(f"{where}: every lens is a record with `id`, `questions` and `substitutes`")
            continue
        unknown = set(lens) - {"id", "questions", "substitutes"}
        if unknown:
            problems.append(f"{where}: unknown keys {sorted(unknown)}; a lens holds id, questions and substitutes")
        lens_id = lens.get("id")
        if not isinstance(lens_id, str) or not lens_id.strip():
            problems.append(f"{where}.id: every lens carries a non-empty id")
            lens_id = f"<index {index}>"
        seen.append(lens_id)
        _question_problems(str(lens_id), lens.get("questions"), root, problems)
        substitutes = _string_list(lens.get("substitutes"), f"{where}.substitutes", problems)
        pool = policy.get("challenger_pool")
        pool = pool if isinstance(pool, list) else []
        for model in substitutes:
            if pool and model not in pool:
                problems.append(f"{where}.substitutes: {model} is not in the challenger pool")
        if pool and substitutes and [model for model in pool if model in substitutes] != substitutes:
            problems.append(f"{where}.substitutes: the members must keep the challenger pool's recorded order")
    if len(set(seen)) != len(seen):
        problems.append("lenses: a lens id appears twice")
    prefix = tuple(seen[: len(APPROVED_IDS)])
    if prefix != APPROVED_IDS:
        problems.append(
            "lenses: the list must open with the five approved lenses in order "
            f"({', '.join(APPROVED_IDS)}); got {', '.join(seen[: len(APPROVED_IDS)]) or 'nothing'}"
        )


def _repository_file(root: Path, reference: str) -> Path | None:
    """Resolve a reference without allowing absolute paths or symlink escapes."""
    relative = Path(reference.split("#", 1)[0])
    if relative.is_absolute():
        return None
    base = root.resolve()
    path = (base / relative).resolve()
    return path if path.is_relative_to(base) and path.is_file() else None


def _live_problems(policy: dict, root: Path, problems: list[str]) -> None:
    if policy["mode"] != "live":
        return
    decision = policy.get("live_decision")
    report = policy.get("calibration_report")
    if not isinstance(decision, str) or not decision.strip():
        problems.append("live_decision: live mode requires a repository reference to a dated maintainer decision")
    if not isinstance(report, str) or not report.strip():
        problems.append("calibration_report: live mode requires a repository reference to a calibration report")
    if isinstance(report, str) and report.strip() and _repository_file(root, report) is None:
        problems.append(f"calibration_report: {report} does not resolve to a repository file")
    if isinstance(decision, str) and decision.strip():
        path = _repository_file(root, decision)
        try:
            if path is None:
                raise OSError("outside repository or missing")
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            problems.append(f"live_decision: {decision} does not resolve to a repository file")
            return
        approval = _approval_mapping(text)
        if approval is None:
            problems.append(
                f"live_decision: {decision} holds no `review_loop_approval` mapping with "
                "trigger, comparison and threshold"
            )
            return
        if set(approval) != {"trigger", "comparison", "threshold"}:
            problems.append(
                f"live_decision: review_loop_approval holds {sorted(approval)}; exactly "
                "trigger, comparison and threshold belong there"
            )
            return
        for key in ("trigger", "comparison"):
            if approval[key] != policy[key]:
                problems.append(
                    f"live_decision: review_loop_approval.{key} is {approval[key]!r}, "
                    f"but the configuration says {policy[key]!r}"
                )
        threshold = approval.get("threshold")
        if not isinstance(threshold, int | float) or isinstance(threshold, bool):
            problems.append(f"live_decision: review_loop_approval.threshold is {threshold!r}, not a number")
        elif policy.get("threshold") != threshold:
            problems.append(
                f"live_decision: review_loop_approval.threshold is {threshold!r}, "
                f"but the configuration says {policy.get('threshold')!r}"
            )


def _approval_mapping(text: str) -> dict | None:
    """The `review_loop_approval` mapping of a decision file, or None.

    The decision may carry it as a fenced ```yaml block or as plain YAML; a
    mapping named differently, or one with other fields, is not an approval.
    """
    blocks = [text]
    for match in re.finditer(r"```yaml\n(.*?)```", text, re.S):
        blocks.append(match.group(1))
    for block in blocks:
        try:
            document = yaml.safe_load(block)
        except yaml.YAMLError:
            continue
        if isinstance(document, dict) and isinstance(document.get("review_loop_approval"), dict):
            return document["review_loop_approval"]
    return None


def validate_policy(policy: dict, root: Path) -> list[str]:
    """Every finding of the declaration against its contract, each naming its field; empty = valid."""
    problems: list[str] = []
    unknown = set(policy) - set(POLICY_KEYS)
    if unknown:
        problems.append(f"{SECTION}: unknown keys {sorted(unknown)}")
    missing = [key for key in POLICY_KEYS if key not in policy]
    if missing:
        problems.append(f"{SECTION}: missing keys {missing}")
    if unknown or missing:
        return problems

    for key, (low, high) in INTEGER_RANGES.items():
        value = policy[key]
        if type(value) is not int or not low <= value <= high:
            problems.append(f"{key}: must be a whole number in [{low}, {high}], got {value!r}")
    for key in BOOLEAN_KEYS:
        if type(policy[key]) is not bool:
            problems.append(f"{key}: must be true or false, got {policy[key]!r}")
    for key, allowed in ENUM_KEYS.items():
        if policy[key] not in allowed:
            problems.append(f"{key}: must be one of {', '.join(allowed)}, got {policy[key]!r}")
    threshold = policy["threshold"]
    if not isinstance(threshold, int | float) or isinstance(threshold, bool) or not 0 <= threshold <= 1:
        problems.append(f"threshold: must be a number in [0, 1], got {threshold!r}")
    for key in NULLABLE_KEYS:
        if policy[key] is not None and not isinstance(policy[key], str):
            problems.append(f"{key}: null or a repository reference string, got {policy[key]!r}")

    families = policy["model_families"]
    if not isinstance(families, dict) or not families:
        problems.append("model_families: must be a non-empty map of model id to weight-origin family")
        families = {}
    else:
        for model, family in families.items():
            if not isinstance(model, str) or not model.strip() or not isinstance(family, str) or not family.strip():
                problems.append(
                    f"model_families: every entry maps a model id to a family name, got {model!r}: {family!r}"
                )
                families = {}
                break

    referenced: list[str] = []
    seat1 = policy["seat1_model"]
    if not isinstance(seat1, str) or not seat1.strip():
        problems.append("seat1_model: must be a model id")
    else:
        referenced.append(seat1)
    challenger_pool = _string_list(policy["challenger_pool"], "challenger_pool", problems)
    referenced.extend(challenger_pool)
    free_pool = _string_list(policy["free_pool"], "free_pool", problems)
    referenced.extend(free_pool)
    free_substitutes = _string_list(policy["free_substitutes"], "free_substitutes", problems)
    referenced.extend(free_substitutes)
    for model in dict.fromkeys(referenced):
        if (families or {}) and model not in families:
            problems.append(f"model_families: {model} is referenced but has no declared family")

    endpoints = _endpoint_models(root)
    codex_models = endpoints.get(CODEX_ENDPOINT, [])
    for key, models in (("free_pool", free_pool), ("free_substitutes", free_substitutes)):
        for model in models:
            family = families.get(model)
            if family == OPENAI_FAMILY:
                problems.append(f"{key}: {model} belongs to the OpenAI family, which the free round excludes")
            if model in codex_models:
                problems.append(
                    f"{key}: {model} is served by the {CODEX_ENDPOINT} endpoint, which the free round excludes"
                )
    cost = _anfragen_values(root)
    substitutes = free_substitutes
    if substitutes and cost:
        values = []
        for model in substitutes:
            if model not in cost:
                problems.append(
                    f"free_substitutes: {model} has no declared anfragen_5h; the cost order cannot be checked"
                )
            else:
                values.append((cost[model], model))
        if len(values) == len(substitutes) and values != sorted(values, key=lambda item: (item[0], item[1])):
            problems.append(
                "free_substitutes: the order must be fewest requests per five hours first "
                "(most expensive first), ties by id"
            )

    go_models = endpoints.get(GO, [])
    if go_models:
        for model in dict.fromkeys(referenced):
            if model not in go_models:
                problems.append(f"{GO}: {model} is not in the endpoint's declared modelle set")
    else:
        problems.append(f"{GO}: the endpoint declaration with its modelle set is missing")

    _lens_problems(policy, root, problems)

    since = _iso_date(policy["seat1_since"], "seat1_since", problems)
    citation = policy["seat1_citation"]
    if not isinstance(citation, dict) or set(citation) - {"source", "date"}:
        problems.append("seat1_citation: a record with `source` and `date`, naming a dated precision source")
    else:
        _iso_date(citation.get("date"), "seat1_citation.date", problems)
        source = citation.get("source")
        if not isinstance(source, str) or not source.strip():
            problems.append("seat1_citation.source: must name the measured source")
        else:
            if _repository_file(root, source) is None:
                problems.append(f"seat1_citation.source: {source} does not resolve to a repository file")
    if since and isinstance(citation, dict) and isinstance(citation.get("date"), str) and citation["date"] > since:
        problems.append(
            f"seat1_citation.date {citation['date']} is after seat1_since {since}; "
            "the citation measures the seat from the day it was set"
        )

    if policy["mode"] == "shadow" and policy.get("rounds") == 1:
        problems.append("rounds: 1 omits the free round, which shadow mode must not (it collects the evidence)")
    if type(policy["lens_seats"]) is int and policy["lens_seats"] - 1 > len(challenger_pool):
        problems.append("challenger_pool: too few distinct challengers for the requested lens seats")
    if type(policy["free_seats"]) is int and policy["free_seats"] > len(free_pool):
        problems.append("free_pool: fewer distinct models than the requested free seats")

    _live_problems(policy, root, problems)
    return problems


def load_policy(root: Path) -> dict | None:
    """The validated declaration, or None when the section is absent; invalid refuses before any call."""
    section = read_declaration(root)
    if section is None:
        return None
    problems = validate_policy(section, root)
    if problems:
        raise PolicyRefused("; ".join(problems))
    return section


def freeze(policy: dict) -> dict:
    """The run's frozen copy: the values a resumed run reads, whatever the central file says later."""
    return json.loads(json.dumps(policy, sort_keys=True, ensure_ascii=True))


def policy_digest(policy: dict) -> str:
    """The digest that pins a run to its frozen policy (`resume` compares it)."""
    return "sha256:" + hashlib.sha256(json.dumps(policy, sort_keys=True, ensure_ascii=True).encode("utf-8")).hexdigest()


def seat_plan(policy: dict, klass: str, *, text_only: bool) -> dict:
    """The scheduling boundary: which rounds and seats the configuration asks for.

    `klass` is the change's declared class; a `bounded` change gets the focused
    round only (Q-19, criterion 26), a text-only change gets no loop round at
    all (criterion 30), and `rounds: 1` in live mode omits the free round.
    """
    if text_only:
        return {"mode": policy["mode"], "rounds": [], "text_only": True}
    lenses = [
        {"kind": "focused", "lens": lens["id"], "seats": policy["lens_seats"], "questions": lens["questions"]}
        for lens in policy["lenses"]
    ]
    rounds: list[dict] = [{"kind": "focused", "lenses": lenses, "seats": policy["lens_seats"]}]
    if policy["rounds"] == 2 and klass != "bounded":
        rounds.append({"kind": "free-round", "seats": policy["free_seats"]})
    return {"mode": policy["mode"], "rounds": rounds, "text_only": False}


def family_of(policy: dict, model: str) -> str | None:
    """The declared weight-origin family of a model id, or None when undeclared."""
    family = policy.get("model_families", {}).get(model)
    return str(family) if isinstance(family, str) else None


def sole_seat_family_problem(policy: dict, model: str, implementer_families: set[str]) -> str | None:
    """Why a sole reviewer may not sit: it belongs to an implementer family (criterion 3)."""
    family = family_of(policy, model)
    if family is None:
        return f"{model} has no declared family"
    if family in implementer_families:
        return f"the sole reviewer {model} belongs to the implementer family {family}"
    return None


def seat_family_problems(policy: dict, models: list[str], implementer_families: set[str]) -> list[str]:
    """The family conflicts of one lens's seats: an unknown family, or two seats of one implementer family.

    A diverse group with one self-family member beside others is no conflict:
    only a sole reviewer must sit outside every implementer family, and two
    members of one implementer family must never share a lens.
    """
    problems: list[str] = []
    if len(models) == 1:
        problem = sole_seat_family_problem(policy, models[0], implementer_families)
        if problem is not None:
            problems.append(problem)
        return problems
    seen_families: dict[str, str] = {}
    for model in models:
        family = family_of(policy, model)
        if family is None:
            problems.append(f"{model} has no declared family")
            continue
        if family in implementer_families and family in seen_families:
            problems.append(
                f"{model} and {seen_families[family]} both belong to the implementer family {family}; "
                "at most one seat per implementer family sits on a lens"
            )
        seen_families.setdefault(family, model)
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0], allow_abbrev=False)
    parser.add_argument("--check", action="store_true", help="validate the repository's own declaration")
    parser.add_argument("--root", default=".", type=Path, help="repository root (default: the working directory)")
    args = parser.parse_args(argv)
    if not args.check:
        parser.print_usage(sys.stderr)
        print("review-policy: nothing to do without --check.", file=sys.stderr)
        return 2
    try:
        policy = load_policy(args.root.resolve())
    except PolicyRefused as error:
        print(f"review-policy: refused before any call: {error}", file=sys.stderr)
        return 2
    if policy is None:
        print(f"review-policy: {ENDPOINTS_FILE} declares no {SECTION} section; runs keep the legacy route.")
        return 0
    print(f"review-policy: the {SECTION} declaration is valid (mode {policy['mode']}, rounds {policy['rounds']}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
