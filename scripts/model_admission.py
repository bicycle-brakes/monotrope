"""The one fail-closed admission decision and the one reader of the central endpoint list.

Every model call asks `decide` (or one of the readers it is built from) whether `model-endpoints.yaml`
admits it. The order of the checks is fixed: endpoint, exclusion, membership, terms, data-class clearance,
residency. A caller keeps its own role, launcher and frozen-selection checks and runs them first.

On `opencode-go` membership is the keys of `modelle_terms` with each record's `purposes`; every other
endpoint keeps its `modelle` list. A record marked `uebersprungen` stays a member - it is named and
refused by its terms - but is never selected.

This module reads no model, network or credential. It imports neither the runner nor a caller.
"""

from __future__ import annotations

import datetime as dt
import math
import re
from collections.abc import Callable
from pathlib import Path

import stage2_free
import venv_guard  # noqa: F401
import yaml

GO = "opencode-go"
ZEN = "opencode"
UNREADABLE = "model-endpoints.yaml cannot be read"
PURPOSES = ("research", "review_ladder", "flash", "spec_review_fallback")
ANY = "any"
# The size of the Flash swarm of a run without an availability preparation.
FLASH_SIZE = 3
# The endpoints whose models a subscription carries until a declared end date, with the subscription's name.
SUBSCRIPTION_TERMS_ENDPOINTS = {"glm-coding-plan": "Z.ai"}
# The endpoints that need no per-model terms reading. An endpoint with no rule at all is refused.
NO_TERMS_ENDPOINTS = ("openai-codex", "claude-code-plan")
DATE_ONLY = re.compile(r"\d{4}-\d{2}-\d{2}")


class DeclarationError(ValueError):
    """The declaration cannot answer a membership or free-policy question."""


# ---------------------------------------------------------------------------
# Reading the declaration
# ---------------------------------------------------------------------------


def read(root: Path) -> dict | str:
    """The parsed `model-endpoints.yaml`, or the problem text."""
    try:
        data = yaml.safe_load((root / "model-endpoints.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        return UNREADABLE
    if not isinstance(data, dict):
        return UNREADABLE
    return declaration_shape_problem(data) or data


def declaration_shape_problem(data: object) -> str | None:
    """Refuse malformed containers before either declaration reader traverses them."""
    if not isinstance(data, dict):
        return "model-endpoints.yaml must be a mapping"
    if "datenklassen" in data and not isinstance(data["datenklassen"], dict):
        return "model-endpoints.yaml datenklassen must be a mapping"
    endpoints = data.get("endpunkte", [])
    if not isinstance(endpoints, list):
        return "model-endpoints.yaml endpunkte must be a list"
    for index, entry in enumerate(endpoints):
        where = f"model-endpoints.yaml endpunkte[{index}]"
        if not isinstance(entry, dict):
            return f"{where} must be a mapping"
        if "modelle" in entry and (
            not isinstance(entry["modelle"], list) or any(not isinstance(item, str) for item in entry["modelle"])
        ):
            return f"{where}.modelle must be a list of strings"
        if "modelle_terms" in entry:
            terms = entry["modelle_terms"]
            if not isinstance(terms, dict):
                return f"{where}.modelle_terms must be a mapping"
            for model, record in terms.items():
                if not isinstance(model, str) or not isinstance(record, dict):
                    return f"{where}.modelle_terms.{model} must be a named mapping"
    return None


def endpoint_of(data: dict, name: object) -> dict | None:
    return next((e for e in data.get("endpunkte") or [] if isinstance(e, dict) and e.get("name") == name), None)


def terms_record(entry: dict, model: str) -> dict:
    """The model's record in `modelle_terms`, or an empty dict without one."""
    terms = entry.get("modelle_terms")
    record = terms.get(model) if isinstance(terms, dict) else None
    return record if isinstance(record, dict) else {}


def declared_ids(entry: dict) -> list[str]:
    """Every model the entry declares: on Go the keys of the central list, elsewhere `modelle`."""
    if entry.get("name") == GO:
        terms = entry.get("modelle_terms")
        return [str(model) for model in terms] if isinstance(terms, dict) else []
    models = entry.get("modelle")
    return [str(model) for model in models] if isinstance(models, list) else []


def _record_purpose_problem(model: object, record: object) -> str | None:
    purposes = record.get("purposes") if isinstance(record, dict) else None
    if (
        not isinstance(purposes, list)
        or not purposes
        or any(not isinstance(item, str) or item not in PURPOSES for item in purposes)
    ):
        return f"the {GO} record {model} has no usable purposes list: {purposes!r}"
    if ("flash" in purposes) != ("review_ladder" in purposes):
        return f"the {GO} record {model} must carry flash and review_ladder together, not {purposes!r}"
    return None


def purpose_problem(data: dict) -> str | None:
    """Why the declaration's purpose tags cannot be read, or None.

    Every Go record needs a known, non-empty list with `flash` and `review_ladder` together; no record of
    another endpoint carries `purposes`.
    """
    for entry in data.get("endpunkte") or []:
        if not isinstance(entry, dict):
            continue
        terms = entry.get("modelle_terms")
        if not isinstance(terms, dict):
            continue
        for model, record in terms.items():
            if entry.get("name") == GO:
                problem = _record_purpose_problem(model, record)
                if problem:
                    return problem
            elif isinstance(record, dict) and "purposes" in record:
                return (
                    f"the endpoint {entry.get('name')} record {model} carries purposes "
                    f"{record['purposes']!r}; only {GO} is purpose-based"
                )
    return None


def members(entry: dict, purpose: str = ANY) -> list[str]:
    """The declared members for a purpose, skipped records included; raises on unusable Go purposes."""
    if entry.get("name") != GO:
        return declared_ids(entry)
    terms = entry.get("modelle_terms")
    if not isinstance(terms, dict):
        return []
    for model, record in terms.items():
        problem = _record_purpose_problem(model, record)
        if problem:
            raise DeclarationError(problem)
    return [str(model) for model, record in terms.items() if purpose == ANY or purpose in record["purposes"]]


def request_value(entry: dict, model: str) -> float | None:
    """The declared cost value `anfragen_5h` (requests per 5 hours, more is cheaper), or None."""
    value = terms_record(entry, model).get("anfragen_5h")
    if isinstance(value, bool) or not isinstance(value, int | float) or value <= 0 or not math.isfinite(value):
        return None
    return float(value)


def ordered_models(entry: dict, models: list[str]) -> list[str]:
    """Cheapest first: `anfragen_5h` descending, ties by id, a model without the value last."""
    return sorted(
        set(models),
        key=lambda model: (request_value(entry, model) is None, -(request_value(entry, model) or 0.0), model),
    )


# ---------------------------------------------------------------------------
# Exclusions and terms
# ---------------------------------------------------------------------------


def exclusion_problem(data: object, model: str, data_class: str = "framework") -> str | None:
    """Why a class-scoped exclusion denies this model, or a malformed rule's fault, or None.

    Missing `klasse` means framework. Validate every entry, including other classes, before matching
    ids or prefixes in the requested class. An empty model checks only the declaration's shape.
    """
    if not isinstance(data, dict):
        return "model-endpoints.yaml has malformed exclusions: the declaration must be a mapping"
    entries = data.get("ausgeschlossen", [])
    if not isinstance(entries, list):
        return "model-endpoints.yaml has malformed exclusions: ausgeschlossen must be a list"
    full = model.lower()
    names = model.rsplit("/", 1)[-1].lower()
    denied = None
    for number, entry in enumerate(entries, 1):
        malformed = f"model-endpoints.yaml has a malformed exclusion at entry {number}"
        if not isinstance(entry, dict):
            return malformed + ": a mapping is required"
        excluded_class = entry.get("klasse", "framework")
        if not isinstance(excluded_class, str) or not excluded_class.strip():
            return malformed + ": klasse must name a data class"
        classes = data.get("datenklassen", {})
        if not isinstance(classes, dict) or excluded_class not in classes:
            return malformed + ": klasse names no declared data class"
        if "modelle" not in entry:
            continue  # A legacy prose-only decision has no machine-readable model ids.
        listed = entry.get("modelle")
        if not isinstance(listed, list) or any(not isinstance(item, str) or not item.strip() for item in listed):
            return malformed + ": modelle must be a list of nonempty model ids or prefixes"
        if excluded_class != data_class:
            continue
        for item in listed:
            prefix = item.strip().lower()
            if model and any(value == prefix or value.startswith(prefix) for value in (full, names)):
                reason = str(entry.get("was") or "excluded by the maintainer").strip()
                denied = f"the model {model} is excluded by model-endpoints.yaml: {reason}"
    return denied


def valid_date(text: str) -> bool:
    try:
        dt.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def valid_until(record: dict) -> tuple[dt.date | None, str]:
    """The record's parsed `valid_until`, or why it is not a usable end date (only a quoted ISO date counts)."""
    value = record.get("valid_until")
    if value is None:
        return None, "valid_until is missing"
    if not isinstance(value, str) or not DATE_ONLY.fullmatch(value) or not valid_date(value):
        return None, "valid_until is not a quoted ISO date YYYY-MM-DD"
    return dt.date.fromisoformat(value), ""


def _reading_problem(record: dict, model: str) -> str | None:
    """Why the record is a dated skip or no dated, sourced reading, or None."""
    if record.get("uebersprungen"):
        reason = record.get("grund") or "reason not stated"
        return f"the model {model} was skipped on {record.get('uebersprungen')}: {reason}"
    # Fail closed: an empty skip marker counts as absent only beside a valid
    # reading date, and `gelesen` must be an ISO date, not any truthy value.
    gelesen = record.get("gelesen")
    if not isinstance(gelesen, str) or not DATE_ONLY.fullmatch(gelesen) or not valid_date(gelesen):
        return f"the model {model} has no dated reading of its data terms (gelesen is not an ISO date YYYY-MM-DD)"
    source = record.get("quelle")
    if not isinstance(source, str) or not source.strip():
        return f"the model {model} has no dated reading of its data terms (gelesen/quelle missing)"
    return None


def _expiry_problem(record: dict, model: str, today: Callable[[], dt.date], expired: str | None = None) -> str | None:
    expiry, why = valid_until(record)
    if expiry is None:
        return f"the model {model} has no usable terms expiry ({why}); the reading grants no admission"
    if expiry < today():
        if expired is not None:
            return expired.format(expiry=expiry.isoformat())
        return f"the model {model}'s data terms expired on {expiry.isoformat()}; the reading admits no further call"
    return None


def terms_problem(entry: dict, model: str, today: Callable[[], dt.date]) -> str | None:
    """Why the paid model's data terms are unread or no longer valid, or None.

    A dated, sourced reading must rule out training and carry `valid_until`, valid through that UTC day.
    The declared dates rule: nothing is inferred, extended or renewed.
    """
    record = terms_record(entry, model)
    problem = _reading_problem(record, model)
    if problem:
        return problem
    retention = record.get("aufbewahrung")
    if not isinstance(retention, str) or not retention.strip():
        return f"the model {model} has no retention reading (aufbewahrung missing or unreadable)"
    if record.get("training") != "Not used":
        return f"the model {model} has disallowed or unread training terms (training must be Not used)"
    return _expiry_problem(record, model, today)


def subscription_terms_problem(entry: dict, model: str, today: Callable[[], dt.date]) -> str | None:
    """Why a subscription endpoint's model may not be called on its declared terms, or None."""
    record = terms_record(entry, model)
    subscription = SUBSCRIPTION_TERMS_ENDPOINTS.get(str(entry.get("name")), str(entry.get("name")))
    expired = f"the {subscription} subscription for {model} expired on {{expiry}}; no further call runs on it"
    return _reading_problem(record, model) or _expiry_problem(record, model, today, expired)


def applicable_terms_problem(entry: dict, model: str, today: Callable[[], dt.date]) -> str | None:
    """The terms rule of the endpoint that is called; an exemption elsewhere never carries over."""
    name = entry.get("name")
    if name == GO:
        return terms_problem(entry, model, today)
    if name in SUBSCRIPTION_TERMS_ENDPOINTS:
        return subscription_terms_problem(entry, model, today)
    if name in NO_TERMS_ENDPOINTS:
        return None
    return f"the endpoint {name} has no named terms, subscription or no-terms rule"


# ---------------------------------------------------------------------------
# The free rule
# ---------------------------------------------------------------------------


def _exception_problem(kind: str, record: object) -> str | None:
    """Why one include/exclude record of the free rule is not usable, or None."""
    if not isinstance(record, dict):
        return f"an entry of the free rule's {kind} list must be a record with id, date and reason"
    for name in ("id", "date", "reason"):
        value = record.get(name)
        if not isinstance(value, str) or not value.strip():
            return f"an entry of the free rule's {kind} list has no {name}"
    if not DATE_ONLY.fullmatch(record["date"]) or not valid_date(record["date"]):
        return f"the free rule's {kind} entry for {record['id']} has no ISO date (YYYY-MM-DD)"
    return None


def free_rule_problems(entry: dict) -> list[str]:
    """Everything that makes the entry's `free_stage` rule unusable."""
    rule = entry.get("free_stage")
    if not isinstance(rule, dict):
        return ["the endpoint declares no usable free_stage rule"]
    problems = []
    provider = rule.get("provider")
    if not isinstance(provider, str) or not provider.strip():
        problems.append("the free rule names no provider")
    elif provider == ZEN:
        problems.append("the free rule may not select the Zen provider")
    elif provider != GO:
        problems.append(f"the free rule provider must equal the launch provider {GO}")
    suffix = rule.get("id_suffix", "")
    if not isinstance(suffix, str):
        problems.append("the free rule's id_suffix is no string")
    includes = rule.get("include") or []
    if not suffix and not includes:
        problems.append("the free rule would select nothing: give an id_suffix or an include list")
    for kind in ("include", "exclude"):
        entries = rule.get(kind) or []
        if not isinstance(entries, list):
            problems.append(f"the free rule's {kind} list is no list")
            continue
        for record in entries:
            problem = _exception_problem(kind, record)
            if problem:
                problems.append(problem)
    if rule.get("input") != "implementation-diff":
        problems.append("the free rule's input must be implementation-diff")
    return problems


def free_policy(rule: dict) -> stage2_free.Policy:
    """The one shared free policy: the includes add to the suffix's ids."""
    return stage2_free.Policy(
        provider=rule["provider"],
        suffix=rule.get("id_suffix", ""),
        include=tuple(str(record["id"]) for record in rule.get("include") or []),
        exclude=tuple(str(record["id"]) for record in rule.get("exclude") or []),
        include_adds=True,
    )


def research_free_policy(data: dict) -> dict:
    """The same `free_stage` rule in the research catalog's form; raises when it is unusable."""
    entry = endpoint_of(data, GO)
    if entry is None:
        raise DeclarationError(f"model-endpoints.yaml declares no endpoint {GO}")
    problems = free_rule_problems(entry)
    if problems:
        raise DeclarationError("; ".join(problems))
    policy = free_policy(entry["free_stage"])
    return {
        "provider": policy.provider,
        "suffix": policy.suffix,
        "include": list(policy.include),
        "exclude": list(policy.exclude),
    }


# ---------------------------------------------------------------------------
# The decision
# ---------------------------------------------------------------------------


def decide(
    data: dict | str,
    endpoint: str,
    model: str,
    *,
    data_class: str = "framework",
    purpose: str = ANY,
    entry: dict | None = None,  # noqa: ARG001 - retained for existing callers; current declaration wins
    membership: str | None = "paid",
    unlisted: str | None = None,
    terms: bool = False,  # noqa: ARG001 - retained for existing callers
    today: Callable[[], dt.date] | None = None,
    clearance: bool = True,
    public_only: bool = False,
    residency: bool = True,
) -> str | None:
    """Why this call is not admitted, or None. The one fail-closed decision.

    `membership` is `paid` (the endpoint's declared members for `purpose`), `free` (not a declared paid
    model; the caller checked its frozen selection first) or None. Every endpoint enforces its own terms
    rule, except eligible free Go calls. Clearance binds every class but `public-web`; `public_only` demands an endpoint cleared
    for public data alone.
    """
    if isinstance(data, str):
        return data
    shape_problem = declaration_shape_problem(data)
    if shape_problem:
        return shape_problem
    found = endpoint_of(data, endpoint)
    if found is None:
        return f"model-endpoints.yaml declares no endpoint {endpoint}"
    excluded = exclusion_problem(data, model, data_class)
    if excluded:
        return excluded
    if membership == "paid":
        if endpoint == GO:
            problem = purpose_problem(data)
            if problem:
                return problem
        named = {**found, "name": endpoint}
        if model not in members(named, purpose):
            return unlisted or f"the endpoint {endpoint} does not list the model {model}"
    elif membership == "free":
        if model in declared_ids({**found, "name": endpoint}):
            return unlisted or f"the model {model} is {stage2_free.PAID_REASON}"
    if not (endpoint == GO and membership == "free"):
        today = today or (lambda: dt.datetime.now(dt.UTC).date())
        problem = applicable_terms_problem({**found, "name": endpoint}, model, today)
        if problem:
            return problem
    allowed = found.get("darf_sehen")
    if public_only:
        if allowed != ["public-web"]:
            return f"the endpoint {endpoint} is not cleared for public-web data only"
    # A list, not a string: `"framework" in "not-framework"` would be true.
    elif clearance and data_class != "public-web" and (not isinstance(allowed, list) or data_class not in allowed):
        return f"the endpoint {endpoint} may not see {data_class} content"
    if residency:
        stated = found.get("residenz")
        if not isinstance(stated, str) or not stated.strip() or stated == "nicht-erklaert":
            return f"the endpoint {endpoint} states no data residency"
    return None
