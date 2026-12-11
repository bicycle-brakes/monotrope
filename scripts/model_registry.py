"""The validated reader of `model-registry.yaml`: which model each workflow step uses.

`load` validates the whole file against `model-endpoints.yaml` and refuses, naming the section or record,
anything absent or malformed. The returned `Registry` resolves a declared name to a copy of its record and
refuses every unknown name. Reading and resolving start no model call.
"""

from __future__ import annotations

import copy
import datetime as dt
import re
from pathlib import Path

import model_admission
import stage2_routes
import venv_guard  # noqa: F401
import yaml

SECTIONS = (
    "schema_version",
    "steps",
    "stage1",
    "availability_probes",
    "research_swarm",
    "manual",
    "agents",
    "failure_patterns",
)
ROUTE_STEPS = ("bounded_explore", "draft", "spec_review", "implement", "repair", "review")
STEPS = ("explore", *ROUTE_STEPS, "review_loop")
STAGE1 = ("explore", "implement", "repair")
CLASSES = ("spike", "bounded", "feature", "architectural")
ROLES = ("topic_author", "finder_merge", "judge")
SEATS = ("repository", "online")
MANUAL = ("interview", "verify", "commit", "spike_spec_review", "spike_review")
EFFORTS = (None, "low", "medium", "high", "xhigh", "max")
ROUTE_REQUIRED = ("endpoint", "model", "effort", "timeout_seconds", "attempts")
ROUTE_OPTIONAL = ("when", "on", "label", "retry_pause_seconds")


class RegistryError(ValueError):
    """The registry is unreadable, malformed or does not declare the asked name."""


def _mapping(value: object, where: str) -> dict:
    if not isinstance(value, dict):
        raise RegistryError(f"{where} must be a mapping")
    return value


def _keys(value: dict, where: str, required: tuple[str, ...], optional: tuple[str, ...] = ()) -> None:
    for name in required:
        if name not in value:
            raise RegistryError(f"{where} lacks {name}")
    for name in value:
        if name not in required and name not in optional:
            raise RegistryError(f"{where} has an unknown key {name}")


def _text(value: object, where: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise RegistryError(f"{where} must be a non-empty string")
    return value


def _whole(value: object, where: str, minimum: int = 1) -> int:
    if type(value) is not int or value < minimum:
        raise RegistryError(f"{where} must be a whole number of at least {minimum}")
    return value


class _Declaration:
    """What the registry may name: the endpoints, their models and the data classes."""

    def __init__(self, data: dict) -> None:
        self.data = data
        classes = data.get("datenklassen")
        self.classes = set(classes) if isinstance(classes, dict) else set()

    def endpoint(self, name: object, where: str) -> dict:
        entry = model_admission.endpoint_of(self.data, name) if isinstance(name, str) else None
        if entry is None:
            raise RegistryError(f"{where} names an undeclared endpoint {name!r}")
        return entry

    def model(self, endpoint: object, model: object, where: str) -> None:
        # On Go a key of the central list declares the model, whatever its purpose, skip or expiry.
        entry = self.endpoint(endpoint, where)
        if not isinstance(model, str) or model not in model_admission.declared_ids(entry):
            raise RegistryError(f"{where} names a model {model!r} that {endpoint} does not declare")

    def data_class(self, value: object, where: str) -> None:
        if not isinstance(value, str) or value not in self.classes:
            raise RegistryError(f"{where} names an unknown data_class {value!r}")


def _route(route: object, where: str, first: bool, declared: _Declaration) -> None:
    route = _mapping(route, where)
    _keys(route, where, ROUTE_REQUIRED, ROUTE_OPTIONAL)
    declared.model(route["endpoint"], route["model"], where)
    if route["effort"] not in EFFORTS:
        raise RegistryError(f"{where} has an unknown effort {route['effort']!r}")
    _whole(route["attempts"], f"{where}.attempts")
    if route["timeout_seconds"] is not None:
        _whole(route["timeout_seconds"], f"{where}.timeout_seconds")
    if "retry_pause_seconds" in route:
        _whole(route["retry_pause_seconds"], f"{where}.retry_pause_seconds", 0)
    if "label" in route:
        label = route["label"]
        if not isinstance(label, str) or stage2_routes.LABEL.fullmatch(label) is None:
            raise RegistryError(f"{where}.label must be lower-case letters, digits and hyphens")
    if "on" in route and "when" in route:
        raise RegistryError(f"{where} declares both on and the legacy when")
    if "on" in route:
        if first:
            raise RegistryError(f"{where}.on is refused on the first route")
        events = route["on"]
        if not isinstance(events, list) or not events:
            raise RegistryError(f"{where}.on must be a non-empty list of route events")
        for event in events:
            if event in stage2_routes.UNDECLARABLE:
                raise RegistryError(f"{where}.on may not declare {event}: it is decided by the runner")
            if event not in stage2_routes.ORDINARY:
                raise RegistryError(f"{where}.on names an unknown event {event!r}")
    if "when" in route:
        _text(route["when"], f"{where}.when")
    if not first and "on" not in route and "when" not in route:
        raise RegistryError(f"{where} lacks on (or the legacy when)")


def _route_step(record: object, where: str, declared: _Declaration, first_round: bool = False) -> None:
    record = _mapping(record, where)
    _keys(record, where, ("data_class", "routes"), ("first_round",) if first_round else ())
    declared.data_class(record["data_class"], where)
    routes = record["routes"]
    if not isinstance(routes, list) or not routes:
        raise RegistryError(f"{where}.routes must be a non-empty list")
    labels: set[str] = set()
    for number, route in enumerate(routes):
        _route(route, f"{where}.routes[{number}]", number == 0, declared)
        label = route.get("label", stage2_routes.default_label(number + 1))
        if label in labels:
            raise RegistryError(f"{where}.routes[{number}].label {label!r} repeats within the step")
        labels.add(label)
    if "first_round" in record:
        _mapping(record["first_round"], f"{where}.first_round")


def _policy(record: object, where: str, declared: _Declaration, timed: bool = False, counted: bool = False) -> None:
    record = _mapping(record, where)
    required = ("policy", "endpoint", "data_class", *(("reviewer_timeout_seconds",) if timed else ()))
    _keys(record, where, required, ("preferred", "count") if counted else ("preferred",))
    if record["policy"] != "cost_filled":
        raise RegistryError(f"{where}.policy must be cost_filled")
    declared.endpoint(record["endpoint"], where)
    declared.data_class(record["data_class"], where)
    if timed:
        _whole(record["reviewer_timeout_seconds"], f"{where}.reviewer_timeout_seconds")
    if "preferred" in record:
        preferred = record["preferred"]
        if not isinstance(preferred, list):
            raise RegistryError(f"{where}.preferred must be a list")
        for number, item in enumerate(preferred):
            place = f"{where}.preferred[{number}]"
            item = _mapping(item, place)
            _keys(item, place, ("endpoint", "model"))
            declared.model(item["endpoint"], item["model"], place)
    if "count" in record:
        size = _whole(record["count"], f"{where}.count")
        if size < len(record.get("preferred", [])):
            raise RegistryError(f"{where}.count is smaller than the preferred-seat list")


def _steps(steps: object, declared: _Declaration) -> None:
    steps = _mapping(steps, "steps")
    _keys(steps, "steps", STEPS)
    explore = _mapping(steps["explore"], "steps.explore")
    _keys(explore, "steps.explore", ("by_class",))
    by_class = _mapping(explore["by_class"], "steps.explore.by_class")
    _keys(by_class, "steps.explore.by_class", CLASSES)
    for klass, target in by_class.items():
        if not isinstance(target, str) or (target != "research_swarm" and target not in steps):
            raise RegistryError(
                f"steps.explore.by_class.{klass} must name a declared step or research_swarm: {target!r}"
            )
    for name in ROUTE_STEPS:
        _route_step(steps[name], f"steps.{name}", declared, first_round=name == "spec_review")
    _policy(steps["review_loop"], "steps.review_loop", declared, timed=True)


def _probes(probes: object) -> None:
    probes = _mapping(probes, "availability_probes")
    _keys(probes, "availability_probes", ("paid", "free"))
    for name, record in probes.items():
        where = f"availability_probes.{name}"
        record = _mapping(record, where)
        _keys(record, where, ("timeout_seconds", "retry_timeout_seconds"))
        first = _whole(record["timeout_seconds"], f"{where}.timeout_seconds")
        retry = _whole(record["retry_timeout_seconds"], f"{where}.retry_timeout_seconds")
        if retry < first:
            raise RegistryError(f"{where}.retry_timeout_seconds is smaller than timeout_seconds")


def _research(block: object, declared: _Declaration) -> None:
    block = _mapping(block, "research_swarm")
    _keys(block, "research_swarm", ("roles", "seats"))
    roles = _mapping(block["roles"], "research_swarm.roles")
    _keys(roles, "research_swarm.roles", ROLES)
    for name, record in roles.items():
        where = f"research_swarm.roles.{name}"
        record = _mapping(record, where)
        _keys(record, where, ("data_class", "endpoint", "model", "effort"))
        declared.data_class(record["data_class"], where)
        declared.model(record["endpoint"], record["model"], where)
        if record["effort"] not in EFFORTS:
            raise RegistryError(f"{where} has an unknown effort {record['effort']!r}")
    seats = _mapping(block["seats"], "research_swarm.seats")
    _keys(seats, "research_swarm.seats", SEATS)
    for name, record in seats.items():
        _policy(record, f"research_swarm.seats.{name}", declared, counted=True)


def _manual(block: object) -> None:
    block = _mapping(block, "manual")
    _keys(block, "manual", MANUAL)
    for name, record in block.items():
        where = f"manual.{name}"
        record = _mapping(record, where)
        _keys(record, where, ("phase", "model"))
        _text(record["phase"], f"{where}.phase")
        _text(record["model"], f"{where}.model")


def _agents(block: object, declared: _Declaration) -> None:
    block = _mapping(block, "agents")
    if not block:
        raise RegistryError("agents is empty")
    for name, model in block.items():
        # `.claude/agents/` runs on the Claude Code plan: only a model it lists is declared for an agent.
        declared.model("claude-code-plan", model, f"agents.{name}")


def _evidence(evidence: object, where: str) -> str:
    evidence = _mapping(evidence, where)
    context = ("change", "round", "model")
    _keys(evidence, where, ("date", "line"), ("run", "time", *context))
    if "run" in evidence:
        _text(evidence["run"], f"{where}.run")
    else:
        for name in context:
            if name not in evidence:
                raise RegistryError(f"{where} lacks run, or change, round and model: {name} is missing")
    if "change" in evidence:
        _text(evidence["change"], f"{where}.change")
    if "model" in evidence:
        _text(evidence["model"], f"{where}.model")
    if "round" in evidence:
        _whole(evidence["round"], f"{where}.round")
    if "time" in evidence:
        _text(evidence["time"], f"{where}.time")
    date = evidence["date"]
    if type(date) is not dt.date:
        if not isinstance(date, str) or not model_admission.DATE_ONLY.fullmatch(date):
            raise RegistryError(f"{where}.date is not an ISO date")
        if not model_admission.valid_date(date):
            raise RegistryError(f"{where}.date is not an ISO date")
    return _text(evidence["line"], f"{where}.line")


def _failures(block: object, declared: _Declaration) -> None:
    block = _mapping(block, "failure_patterns")
    for endpoint, record in block.items():
        where = f"failure_patterns.{endpoint}"
        declared.endpoint(endpoint, where)
        record = _mapping(record, where)
        _keys(record, where, ("limit_or_unreachable",))
        entries = record["limit_or_unreachable"]
        if not isinstance(entries, list):
            raise RegistryError(f"{where}.limit_or_unreachable must be a list")
        for number, entry in enumerate(entries):
            place = f"{where}.limit_or_unreachable[{number}]"
            entry = _mapping(entry, place)
            _keys(entry, place, ("pattern", "evidence"), ("exit_status",))
            pattern = _text(entry["pattern"], f"{place}.pattern")
            try:
                compiled = re.compile(pattern, re.IGNORECASE)
            except re.error as error:
                raise RegistryError(f"{place}.pattern is no valid regular expression: {error}") from None
            if "exit_status" in entry:
                statuses = entry["exit_status"]
                if not isinstance(statuses, list) or not statuses or any(type(s) is not int for s in statuses):
                    raise RegistryError(f"{place}.exit_status must be a list of whole numbers")
            line = _evidence(entry["evidence"], f"{place}.evidence")
            if not compiled.search(line):
                raise RegistryError(f"{place}.pattern does not match its recorded line")


class Registry:
    """The validated registry. Every accessor returns a copy and refuses an unknown name."""

    def __init__(self, data: dict) -> None:
        self._data = data

    def _get(self, block: dict, name: str, what: str):
        if name not in block:
            raise RegistryError(f"the registry declares no {what} {name}")
        return copy.deepcopy(block[name])

    def step(self, name: str) -> dict:
        return self._get(self._data["steps"], name, "step")

    def stage1(self, name: str) -> dict:
        return self._get(self._data["stage1"], name, "stage1 route")

    def routes(self, name: str, stage1: bool = False) -> list[stage2_routes.Route]:
        """The step's ordered routes, normalised: a default label, `on` (a legacy `when` reads as all four).

        `stage1` selects the `--stage2-off` routes of the verb instead of its foreign-model routes.
        """
        record = self.stage1(name) if stage1 else self.step(name)
        found: list[stage2_routes.Route] = []
        for number, item in enumerate(record["routes"], 1):
            legacy = "when" in item and "on" not in item
            if "on" in item:
                events = tuple(item["on"])
            elif legacy or number > 1:
                events = stage2_routes.ORDINARY
            else:
                events = ()
            found.append(
                stage2_routes.Route(
                    endpoint=item["endpoint"],
                    model=item["model"],
                    effort=item["effort"],
                    timeout_seconds=item["timeout_seconds"],
                    attempts=item["attempts"],
                    pause_seconds=item.get("retry_pause_seconds", 0),
                    on=events,
                    label=item.get("label", stage2_routes.default_label(number)),
                    legacy_when=legacy and number > 1,
                    step=name,
                )
            )
        return found

    def trio_count(self, name: str) -> int | None:
        """The declared seat count of a research trio, or None while the declaration omits it."""
        return self.seat(name).get("count")

    def reviewer_timeout_seconds(self) -> int:
        """The limit of one reviewer call of a review-loop round."""
        return self.step("review_loop")["reviewer_timeout_seconds"]

    def probe(self, name: str) -> dict:
        return self._get(self._data["availability_probes"], name, "availability probe")

    def research_role(self, name: str) -> dict:
        return self._get(self._data["research_swarm"]["roles"], name, "research role")

    def seat(self, name: str) -> dict:
        return self._get(self._data["research_swarm"]["seats"], name, "research seat")

    def manual(self, name: str) -> dict:
        return self._get(self._data["manual"], name, "manual phase")

    def agent(self, name: str) -> str:
        return self._get(self._data["agents"], name, "agent")

    def agents(self) -> dict:
        return copy.deepcopy(self._data["agents"])

    def failure_patterns(self, endpoint: str) -> list:
        """The endpoint's declared usage-limit or unreachable patterns; none when it has no record.

        An endpoint a route names without a pattern record simply recognises no failure: its failed call
        takes the ordinary retry and fallback path, never an error of the registry (criteria 7 and 8).
        """
        block = self._data["failure_patterns"]
        if endpoint not in block:
            return []
        return copy.deepcopy(block[endpoint]["limit_or_unreachable"])

    def data_class(self, name: str, stage1: bool = False) -> str:
        """The data class the step's declaration admits its calls for (the shared admission's class)."""
        record = self.stage1(name) if stage1 else self.step(name)
        return record["data_class"]

    def explore_target(self, klass: str) -> str:
        """What phase 1 runs for a change class: `research_swarm` or the name of a declared route step."""
        by_class = self.step("explore")["by_class"]
        if klass not in by_class:
            raise RegistryError(f"the registry declares no explore route for the class {klass}")
        return by_class[klass]

    def review_loop_endpoint(self) -> str:
        """The endpoint whose models the review loop's rounds are derived from."""
        return self.step("review_loop")["endpoint"]


class _UniqueRegistryLoader(yaml.SafeLoader):
    """The safe loader, refusing a key written twice in one mapping instead of keeping the last value."""

    def construct_mapping(self, node, deep=False):
        if isinstance(node, yaml.MappingNode):
            seen = set()
            for key_node, _ in node.value:
                # A merge key or a collection as a key stays the safe loader's to handle.
                if not isinstance(key_node, yaml.ScalarNode) or key_node.tag == "tag:yaml.org,2002:merge":
                    continue
                key = self.construct_object(key_node, deep=deep)
                if key in seen:
                    raise RegistryError(f"duplicate registry key {key!r}")
                seen.add(key)
        return super().construct_mapping(node, deep=deep)


def load_for(root: Path, fallback: Path) -> Registry:
    """The registry of the working tree `root`, or the `fallback` checkout's when the tree carries none.

    A tree with its own `model-registry.yaml` is always read from itself, never mixed with the fallback.
    """
    return load(root if (root / "model-registry.yaml").is_file() else fallback)


def load(root: Path) -> Registry:
    """The validated registry of this repository, or `RegistryError` naming the fault."""
    try:
        data = yaml.load((root / "model-registry.yaml").read_text(encoding="utf-8"), Loader=_UniqueRegistryLoader)
    except (OSError, UnicodeDecodeError, ValueError, yaml.YAMLError) as error:
        raise RegistryError(f"model-registry.yaml cannot be read: {error}") from error
    endpoints = model_admission.read(root)
    if isinstance(endpoints, str):
        raise RegistryError(endpoints)
    data = _mapping(data, "model-registry.yaml")
    _keys(data, "model-registry.yaml", SECTIONS)
    if data["schema_version"] != 1 or type(data["schema_version"]) is not int:
        raise RegistryError("schema_version must be 1")
    declared = _Declaration(endpoints)
    _steps(data["steps"], declared)
    stage1 = _mapping(data["stage1"], "stage1")
    _keys(stage1, "stage1", STAGE1)
    for name, record in stage1.items():
        _route_step(record, f"stage1.{name}", declared)
    _probes(data["availability_probes"])
    _research(data["research_swarm"], declared)
    _manual(data["manual"])
    _agents(data["agents"], declared)
    _failures(data["failure_patterns"], declared)
    return Registry(data)
