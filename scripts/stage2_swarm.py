#!/usr/bin/env python3
"""The research swarm's declaration, catalog and permission layer: phase 1 of a `feature` or `architectural` change.

The run itself is `scripts/stage2_research_run.py`; `run` below delegates to it. This module holds what
the preparation and the run share and what needs no model: the Go catalog selection, the six-seat
declaration check, the per-invocation role permissions, the slot graph and the public-call helpers.
The runner module (`scripts/stage2.py`) is passed in as `runner` and is never imported here - stage2.py
runs as `__main__`, so importing it would execute the module a second time.

Eleven topics (1-8 repository, 9-11 online), a finder trio, an Opus map merge, an Opus public sentence and
an Opus judge: `39 + 3N` calls for `N` selected free models, and at most `108 + 6N` when every
topic report takes its one correction and every required slot takes one substitute (ADR 0020 point 9 as amended). Every seat is named by the run's frozen
selection, never by a hardcoded roster (ADR 0020 draft, Q-12 to Q-14).
"""

from __future__ import annotations

import json
import os
import subprocess
from collections.abc import Sequence
from pathlib import Path

import stage2_free
import stage2_go

# The free researcher's whole tool surface, as Pi's `--tools` allow-list: the
# extension's two tools and no built-in one (the extension's own gate stays).
PUBLIC_TOOLS = "public_search,public_fetch"


class ResearchCatalogError(ValueError):
    """A failed preflight (1) or invalid declaration (2), before model calls."""

    def __init__(self, message: str, exit_code: int = 1):
        super().__init__(message)
        self.exit_code = exit_code


def validate_research_free_policy(policy: dict) -> None:
    """Validate the entire selection policy before reading network sources."""
    keys = {"provider", "suffix", "include", "exclude"}
    if not isinstance(policy, dict) or set(policy) != keys:
        raise ResearchCatalogError("invalid free selection policy keys", 2)
    if policy["provider"] != "opencode-go" or policy["suffix"] != "-free":
        raise ResearchCatalogError("invalid free provider or suffix", 2)
    for key in ("include", "exclude"):
        values = policy[key]
        if (
            not isinstance(values, list)
            or any(not isinstance(item, str) or not item.endswith("-free") or item == "-free" for item in values)
            or len(set(values)) != len(values)
        ):
            raise ResearchCatalogError(f"invalid free selection {key}", 2)


class _CatalogObject(dict):
    def __init__(self, pairs):
        super().__init__(pairs)
        seen = set()
        self.duplicate_keys = set()
        for key, _ in pairs:
            if key in seen:
                self.duplicate_keys.add(key)
            seen.add(key)
        self.duplicates = bool(self.duplicate_keys)


def _catalog_json(body):
    def reject(value):
        raise ValueError(f"non-finite JSON value: {value}")

    return json.loads(body, object_pairs_hook=_CatalogObject, parse_constant=reject)


def _catalog_duplicates(value):
    if isinstance(value, dict):
        return getattr(value, "duplicates", False) or any(_catalog_duplicates(item) for item in value.values())
    return isinstance(value, list) and any(_catalog_duplicates(item) for item in value)


def _identity_doubt(entries):
    """A repeated key of the collection itself, or a repeated `id` key inside one of its entries.

    Only these, with equal ids under two entries, are document-level (decisions.md S-44, S-50); any other repeated
    key inside one entry makes that entry malformed, never the whole source (deep review RS-3-5).
    """
    values = entries.values() if isinstance(entries, dict) else entries if isinstance(entries, list) else ()
    return bool(getattr(entries, "duplicate_keys", ())) or any(
        "id" in getattr(entry, "duplicate_keys", ()) for entry in values
    )


def select_research_catalog(
    bridge,
    policy,
    fixed_ids,
    *,
    expected_version,
    measured_wire_apis,
    address,
    paid,
    exclusion,
):
    """Intersect a fresh pinned Pi response with capability evidence, never a cache union.

    The bridge transports raw source bodies. Python retains duplicate identity and
    malformed-field evidence that the runtime's permissive parser would discard.
    This selects a roster and classifies every seat candidate (`fixed_ids`, the
    preferred models) and every paid model of the fresh overlay; it does not
    authorize or dispatch any model. A candidate that is absent, baseline-only,
    non-chat, malformed or on an unmeasured wire API is skipped with its raw
    evidence, never a failure of the whole preflight (Q-12, Q-14). Its
    destination is assessed against the one address record (`address`, the
    loaded `stage2_go` policy): any path on the recorded host is admissible, a
    move from the recorded path and an explicit base on an unrecorded wire api
    are kept as notices, a foreign destination refuses the candidate alone
    (go-access-point). Notices are collected before the eligibility filters:
    a candidate excluded later — `wire-api-not-measured`, a veto of the free
    selection included — keeps its notice in `address_notices`, each model
    once. The free candidates are chosen by the one free
    selection (`stage2_free`) the review loop uses as well: `paid` (the endpoint's `modelle`) and `exclusion`
    (the declaration's public-web exclusion) are its hard vetoes, so an id admitted as paid is dropped here
    with the reason `paid-admitted` and never reaches a probe (bead coding-harness-wb40).
    """
    validate_research_free_policy(policy)
    provider = policy["provider"]
    sources = bridge.get("sources", {})
    pi = sources.get("pi", {})
    runtime = bridge.get("pi_runtime", {})
    if (
        bridge.get("exit_code") != 0
        or bridge.get("pi_version") != expected_version
        or pi.get("status") != 200
        or runtime.get("aborted")
        or runtime.get("errors")
        or provider not in bridge.get("models_store", {})
    ):
        raise ResearchCatalogError(bridge.get("reason") or "pi-refresh-failed")
    try:
        raw = _catalog_json(pi["body"])
    except (KeyError, TypeError, ValueError) as error:
        raise ResearchCatalogError("pi-malformed") from error
    if _identity_doubt(raw) or (isinstance(raw, dict) and _identity_doubt(raw.get("models"))):
        raise ResearchCatalogError("duplicate Pi identity or key")
    if isinstance(raw, dict):
        raw = raw["models"] if isinstance(raw.get("models"), list) else list(raw.values())
    if not isinstance(raw, list):
        raise ResearchCatalogError("pi-malformed")
    models = {}
    for item in raw:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"]:
            # The pinned parser ignores non-model entries. Only fixed/free
            # identities need candidate validation; other entries grant no seat.
            continue
        if item["id"] in models:
            raise ResearchCatalogError("duplicate Pi identity")
        models[item["id"]] = item

    def pi_reason(item):
        if _catalog_duplicates(item):
            return "pi-malformed"
        kind = item.get("type", "chat")
        inputs = item.get("input")
        if (
            kind not in ("chat", "image", "classifier")
            or not isinstance(inputs, list)
            or any(not isinstance(x, str) for x in inputs)
        ):
            return "pi-malformed"
        if kind != "chat" or "text" not in inputs:
            return "not-chat"
        if item.get("provider", provider) != provider:
            return "pi-malformed"
        base = item.get("baseUrl")
        if "baseUrl" in item and not isinstance(base, str):
            # An explicit null or non-string base is unreadable to the one
            # policy (`stage2_go.assess`); it is never treated as absent.
            return "pi-malformed"
        if base is None:
            # A row without a base resolves offline from the record for its
            # wire api; an unmapped api has no default and no origin to check.
            if address.default_base(item.get("api")) is None:
                return "no-recorded-base"
            return None
        return None

    baseline = set(bridge.get("baseline", []))
    wire_apis = list(measured_wire_apis)

    def seat_reason(ident):
        item = models.get(ident)
        if item is None:
            return "baseline-only" if ident in baseline else "not-in-fresh-pi"
        reason = pi_reason(item)
        if reason:
            return reason
        verdict = stage2_go.assess(address, ident, item)
        if not verdict.admitted:
            return "destination-refused"
        return None if item.get("api") in wire_apis else "wire-api-not-measured"

    metadata = sources.get("models_dev", {})
    capability_reason = None
    capabilities = {}
    if metadata.get("status") != 200 or metadata.get("outcome") != "ok":
        capability_reason = metadata.get("outcome") or "unavailable"
    else:
        try:
            document = _catalog_json(metadata["body"])
            block = document.get(provider) if isinstance(document, dict) else None
            capabilities = block.get("models") if isinstance(block, dict) else None
            if not isinstance(capabilities, dict):
                capability_reason = "malformed"
                capabilities = {}
            elif (
                provider in getattr(document, "duplicate_keys", set())
                or "models" in getattr(block, "duplicate_keys", set())
                or _identity_doubt(capabilities)
            ):
                capability_reason = "duplicate-id"
            else:
                identities = [
                    entry.get("id")
                    for entry in capabilities.values()
                    if isinstance(entry, dict) and isinstance(entry.get("id"), str)
                ]
                if len(identities) != len(set(identities)):
                    capability_reason = "duplicate-id"
        except (KeyError, TypeError, ValueError):
            capability_reason = "malformed"
            capabilities = {}

    def evidence_of(ident, pi_keys=("type", "input", "provider", "baseUrl")):
        item = models.get(ident)
        entry = capabilities.get(ident)
        evidence = {
            key: {"present": True, "value": entry[key]}
            if isinstance(entry, dict) and key in entry
            else {"present": False}
            for key in ("id", "tool_call", "status")
        }
        evidence["entry"] = {"present": True, "value": entry} if ident in capabilities else {"present": False}
        evidence["pi"] = {
            key: {"present": True, "value": item[key]} if isinstance(item, dict) and key in item else {"present": False}
            for key in pi_keys
        }
        return evidence

    def metadata_reason(ident):
        """Why models.dev does not show tool support for the id, or None when it does."""
        entry = capabilities.get(ident)
        if capability_reason:
            return "capability-unavailable"
        if ident not in capabilities:
            return "metadata-missing"
        if (
            not isinstance(entry, dict)
            or _catalog_duplicates(entry)
            or entry.get("id") != ident
            or "tool_call" in entry
            and type(entry["tool_call"]) is not bool
            or "status" in entry
            and not isinstance(entry["status"], str)
        ):
            return "metadata-malformed"
        if not entry.get("tool_call", False):
            return "no-tool-support"
        if entry.get("status") == "deprecated":
            return "deprecated"
        return None

    def address_notice(ident: str) -> str | None:
        """The address-drift notice of an admissible candidate, or None."""
        item = models.get(ident)
        if item is None:
            return None
        # The row's own keys only: an absent base stays absent and resolves
        # from the record for its api, an explicit null is refused, and no
        # absent base is turned into an explicit null here.
        probe = {key: item[key] for key in ("api", "baseUrl") if key in item}
        verdict = stage2_go.assess(address, ident, probe)
        return verdict.notice if verdict.admitted else None

    candidates = []
    free_input = []
    notices: list[str] = []
    noticed: set[str] = set()

    def collect_notice(ident: str) -> None:
        """Keep a candidate's drift notice once, ahead of every eligibility filter."""
        if ident in noticed:
            return
        noticed.add(ident)
        if (notice := address_notice(ident)) is not None:
            notices.append(notice)

    ids = sorted(
        {ident for ident in models if ident.endswith("-free")}
        | {ident for ident in bridge.get("baseline", []) if ident.endswith("-free")}
    )
    for ident in ids:
        item = models.get(ident)
        evidence = evidence_of(ident)
        reason = "not-in-fresh-pi" if item is None else pi_reason(item)
        if reason is None:
            reason = metadata_reason(ident)
        # The notice is collected whatever the filters decide: an
        # address-admissible row excluded later keeps its notice.
        collect_notice(ident)
        candidates.append({"id": ident, "reason": reason, "evidence": evidence})
        definition = None
        if item is not None:
            definition = {"api": item.get("api")}
            if item.get("baseUrl") is not None:
                definition["baseUrl"] = item["baseUrl"]
        free_input.append(stage2_free.Candidate(provider, ident, definition, reason))
    chosen = stage2_free.select(
        free_input,
        stage2_free.Policy(
            provider=provider,
            suffix=policy["suffix"],
            include=tuple(policy["include"]),
            exclude=tuple(policy["exclude"]),
            include_adds=False,
        ),
        fresh=set(models),
        paid=paid,
        exclusion=exclusion,
        address=address,
    )
    # The shared selection keeps notices of eligible ids only; each of them was
    # collected above from the same row, so this adds nothing twice.
    notices.extend(notice for notice in chosen.notices if notice not in notices)
    veto_codes = {"paid": "paid-admitted", "excluded": "excluded-by-declaration", "plain": "pi-malformed"}
    for candidate in candidates:
        ident = candidate["id"]
        if ident in chosen.vetoed:
            candidate["reason"] = veto_codes[chosen.vetoed[ident].kind]
            candidate["detail"] = chosen.vetoed[ident].reason
        elif ident in chosen.refused_destination:
            candidate["reason"] = "destination-refused"
            candidate["detail"] = chosen.dropped.get(ident, chosen.refused_destination[ident])
        elif candidate["reason"] is None:
            if chosen.skipped.get(ident) in (stage2_free.SKIP_EXCLUDED, stage2_free.SKIP_NOT_INCLUDED):
                candidate["reason"] = chosen.skipped[ident]
    seat_models = []
    for ident in sorted({*fixed_ids, *(name for name in models if not name.endswith("-free"))}):
        reason = seat_reason(ident)
        collect_notice(ident)
        seat_models.append(
            {
                "id": ident,
                "reason": reason,
                "evidence": evidence_of(ident, ("type", "input", "provider", "baseUrl", "api")),
                "tool_support": metadata_reason(ident) if reason is None else "not-assessed",
            }
        )
    eligible = set(chosen.eligible)
    for ident in policy["include"]:
        veto = chosen.vetoed.get(ident)
        if ident not in eligible:
            if veto:
                raise ResearchCatalogError(f"explicit free include is ineligible: {ident}: {veto.reason}", 2)
            raise ResearchCatalogError(f"explicit free include is ineligible: {ident}")
    selected = set(chosen.selected)
    return {
        "selected": sorted(selected),
        "N": len(selected),
        "policy": {**policy, "include": list(policy["include"]), "exclude": list(policy["exclude"])},
        "pi_version": bridge["pi_version"],
        "raw_pi_ids": sorted(models),
        "selection_outcome": "selected"
        if selected
        else ("capability-unavailable" if capability_reason else "measured-empty"),
        "fixed": list(fixed_ids),
        "address_notices": sorted(notices),
        "models_store": bridge["models_store"],
        "sources": {
            name: {key: value for key, value in source.items() if key != "body"} for name, source in sources.items()
        },
        "candidates": candidates,
        "models": seat_models,
        "measured_wire_apis": wire_apis,
        "capability_status": "capability-unavailable" if capability_reason else "available",
        "capability_reason": capability_reason,
    }


# ---------------------------------------------------------------------------
# Role identities and per-invocation permissions (plan step 2; spec criteria 11, 37, 40)
# ---------------------------------------------------------------------------

GO_ENDPOINT = "opencode-go"
CLAUDE_ENDPOINT = "claude-code-plan"
PRIVATE_ROLES = ("finder", "repository", "finder_merge", "topic_author", "judge")
PUBLIC_ROLES = ("online", "online_free")
OPUS_ROLES = ("finder_merge", "topic_author", "judge")
ROLE_CLASS = {**dict.fromkeys(PRIVATE_ROLES, "framework"), **dict.fromkeys(PUBLIC_ROLES, "public-web")}
# The one program that serves an endpoint: pinned Pi for Go, the official read-only Claude Code for the plan.
LAUNCHERS = {GO_ENDPOINT: "pi", CLAUDE_ENDPOINT: "claude-code"}


def _declared_endpoint(data: dict, name: str) -> dict:
    for candidate in data.get("endpunkte") or []:
        if isinstance(candidate, dict) and candidate.get("name") == name:
            return candidate
    return {}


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


def invocation_problem(
    data: dict,
    role: str,
    endpoint: str,
    model: str,
    *,
    data_class: str | None = None,
    selected_free: Sequence[str] = (),
) -> str | None:
    """Why this role may not launch this model on this endpoint with this data class, or None.

    The decision is per invocation: the role fixes the data class and the launcher, so an endpoint's own
    permission (the Go endpoint may see framework content) never widens what an online seat carries, and a
    `-free` model, permitted dynamically for the public role alone, never fills a private role (criteria 11, 40).
    """
    if role not in ROLE_CLASS:
        return f"unknown research role {role}"
    wanted = ROLE_CLASS[role]
    if data_class is not None and data_class != wanted:
        return f"the {role} role carries {wanted} data only, not {data_class}"
    if endpoint not in LAUNCHERS:
        return f"no launcher serves the endpoint {endpoint}"
    excluded = exclusion_problem(data, model if isinstance(model, str) else "", wanted)
    if excluded:
        return excluded
    free = isinstance(model, str) and model.endswith("-free")
    if role == "online_free":
        policy = (data.get("research_swarm") or {}).get("online_free")
        try:
            validate_research_free_policy(policy)  # type: ignore[arg-type]
        except ResearchCatalogError as error:
            return str(error)
        if endpoint != policy["provider"]:
            return f"free models run on {policy['provider']} only, not {endpoint}"
        if not model.endswith(policy["suffix"]) or model == policy["suffix"]:
            return f"{model} does not carry the {policy['suffix']} suffix"
        if model in policy["exclude"]:
            return f"{model} is excluded by the free selection policy"
        if policy["include"] and model not in policy["include"]:
            return f"{model} is not among the policy's explicit includes"
        # The current declaration decides, never the frozen selection: an id admitted as paid is no free member.
        veto = stage2_free.model_veto(model, paid=_declared_endpoint(data, endpoint).get("modelle") or [], plain=False)
        if veto:
            return f"{model} is {veto.reason}"
        if model not in set(selected_free):
            return f"{model} is not in this run's frozen free selection"
        return None
    if free:
        return f"a -free model never fills the {role} role"
    if role in OPUS_ROLES and (endpoint != CLAUDE_ENDPOINT or not model.startswith("claude-opus")):
        return f"the {role} role is Opus on {CLAUDE_ENDPOINT}"
    if role == "online" and endpoint != GO_ENDPOINT:
        return f"online seats run on {GO_ENDPOINT}"
    found = _declared_endpoint(data, endpoint)
    if not found:
        return f"model-endpoints.yaml declares no endpoint {endpoint}"
    terms = found.get("modelle_terms")
    if model not in (found.get("modelle") or []) and not (isinstance(terms, dict) and model in terms):
        return f"the endpoint {endpoint} does not declare the model {model}"
    if role in PRIVATE_ROLES:
        allowed = found.get("darf_sehen")
        if not isinstance(allowed, list) or "framework" not in allowed:
            return f"the endpoint {endpoint} may not see framework content"
        residency = found.get("residenz")
        if not isinstance(residency, str) or not residency.strip() or residency == "nicht-erklaert":
            return f"the endpoint {endpoint} states no data residency"
    return None


def role_launches(data: dict, roles: dict, selected_free: Sequence[str]) -> list[dict]:
    """Every launch identity of one run, or ResearchCatalogError (exit 2) naming the first unpermitted role.

    `roles` is the resolved set (`stage2_availability.research_roles`) built from the consumed seat selection
    and the declaration; `selected_free` is the run's frozen free selection. Nothing is returned for a set with
    a refused member, so no launch starts before the whole set is checked.
    """
    block = data.get("research_swarm")
    validate_research_free_policy(block.get("online_free") if isinstance(block, dict) else None)  # type: ignore[arg-type]
    plan = (
        [("finder", seat) for seat in roles["finder_agents"]]
        + [("finder_merge", roles["finder_merge"]), ("topic_author", roles["topic_author"])]
        + [("repository", seat) for seat in roles["repository_agents"]]
        + [("online", seat) for seat in roles["online_agents"]]
        + [("online_free", {"endpoint": GO_ENDPOINT, "model": ident}) for ident in selected_free]
        + [("judge", roles["judge"])]
    )
    launches = []
    for role, seat in plan:
        problem = invocation_problem(data, role, seat["endpoint"], seat["model"], selected_free=selected_free)
        if problem:
            raise ResearchCatalogError(f"{role} {seat['endpoint']}/{seat['model']}: {problem}", 2)
        launches.append(
            {
                "role": role,
                "endpoint": seat["endpoint"],
                "model": seat["model"],
                "program": LAUNCHERS[seat["endpoint"]],
                "data_class": ROLE_CLASS[role],
            }
        )
    return launches


def research_slot_plan(roles, selected_free):
    """Describe the amended graph; dispatch and runtime barriers are separate gates."""
    validate_research_free_policy(
        {"provider": "opencode-go", "suffix": "-free", "include": selected_free, "exclude": []}
    )
    if not isinstance(roles, dict):
        raise ResearchCatalogError("invalid research role declaration", 2)
    for name in ("finder_agents", "repository_agents", "online_agents"):
        seats = roles.get(name)
        if not isinstance(seats, list) or len(seats) != 3:
            raise ResearchCatalogError(f"{name} must declare three required seats", 2)
    all_roles = [seat for name in ("finder_agents", "repository_agents", "online_agents") for seat in roles[name]] + [
        roles.get(name) for name in ("finder_merge", "topic_author", "judge")
    ]
    for role in all_roles:
        if not isinstance(role, dict) or any(
            not isinstance(role.get(key), str) or not role[key] for key in ("endpoint", "model")
        ):
            raise ResearchCatalogError("invalid research role identity", 2)
        if role["model"].endswith("-free"):
            raise ResearchCatalogError("free seats belong only to the dynamic online roster", 2)
    graph = []

    def add(stage, role, topic=None, required=True):
        graph.append(
            {
                **role,
                "id": f"{stage}-{topic or 0}-{len(graph) + 1}",
                "stage": stage,
                "topic": topic,
                "required": required,
            }
        )

    for role in roles["finder_agents"]:
        add("finders", role)
    add("merge", roles["finder_merge"])
    add("sentence", roles["topic_author"])
    for topic in range(1, 12):
        for role in roles["repository_agents"] if topic <= 8 else roles["online_agents"]:
            add("topics", role, topic)
    for topic in range(9, 12):
        for ident in selected_free:
            add("topics", {"endpoint": "opencode-go", "model": ident}, topic, False)
    add("judge", roles["judge"])
    return graph


SEAT_KEYS = {"endpoint", "model"}


def seat_problems(data: dict) -> list[str]:
    """What the six research seats and the availability rule require, as the problems found (Q-12, Q-14).

    Each trio is exactly three seats, each either pinned to one `{endpoint, model}` with no fallback list
    or an open `{endpoint: opencode-go}` seat that preparation fills from the admitted pool, cheapest first,
    for the maintainer to confirm or replace before the run (Q-18). A model is declared by its endpoint's `modelle` or, for research only, by a `modelle_terms` record,
    so a record alone admits it and the review ladder never changes. A `-free` id never fills a seat,
    online seats run on `opencode-go`, and repository seats need an endpoint cleared for `framework`
    with a stated residency. One model fills at most one seat of a trio.
    """
    from stage2_availability import rule_problem

    block = data.get("research_swarm")
    if not isinstance(block, dict):
        return ["no research_swarm block"]
    problems: list[str] = []

    def endpoint(name: object) -> dict:
        for candidate in data.get("endpunkte") or []:
            if isinstance(candidate, dict) and candidate.get("name") == name:
                return candidate
        return {}

    for key, label in (("repository_seats", "repository"), ("online_seats", "online")):
        seats = block.get(key)
        if not isinstance(seats, list) or len(seats) != 3:
            problems.append(f"{key} must list exactly three seats")
            continue
        seen: set[tuple[str, str]] = set()
        for number, seat in enumerate(seats, 1):
            where = f"{label} seat {number}"
            if isinstance(seat, dict) and set(seat) == {"endpoint"}:
                if seat["endpoint"] != "opencode-go":
                    problems.append(f"{where}: only an opencode-go seat may be open")
                elif label == "repository" and not {"framework"} <= set(
                    endpoint("opencode-go").get("darf_sehen") or []
                ):
                    problems.append(f"{where}: endpoint opencode-go may not see framework content")
                continue
            if not isinstance(seat, dict) or set(seat) != SEAT_KEYS:
                problems.append(f"{where} needs endpoint and model, or endpoint opencode-go alone: no fallback list")
                continue
            name, model = seat["endpoint"], seat["model"]
            if not all(isinstance(value, str) and value for value in (name, model)):
                problems.append(f"{where} needs one endpoint name and one model id")
                continue
            entry = endpoint(name)
            terms = entry.get("modelle_terms")
            if not entry:
                problems.append(f"{where}: endpoint {name} is not declared")
            elif model not in (entry.get("modelle") or []) and not (isinstance(terms, dict) and model in terms):
                problems.append(f"{where}: {name}/{model} is not declared")
            if model.endswith("-free"):
                problems.append(f"{where}: a -free model never fills a seat")
            if label == "online" and name != "opencode-go":
                problems.append(f"{where}: online seats run on opencode-go")
            if label == "repository" and entry:
                allowed = entry.get("darf_sehen")
                residency = entry.get("residenz")
                if not isinstance(allowed, list) or "framework" not in allowed:
                    problems.append(f"{where}: endpoint {name} may not see framework content")
                if not isinstance(residency, str) or not residency.strip() or residency == "nicht-erklaert":
                    problems.append(f"{where}: endpoint {name} states no data residency")
            if (name, model) in seen:
                problems.append(f"{where}: {name}/{model} already fills another seat of the trio")
            seen.add((name, model))
    slugs = block.get("intelligence_slugs", {})
    if not isinstance(slugs, dict) or not all(
        isinstance(k, str) and isinstance(v, str) and v for k, v in slugs.items()
    ):
        problems.append("intelligence_slugs maps a model id to one Artificial Analysis slug")
    problems.extend(rule_problem(block.get("availability_preflight"), wire_apis=True))
    return problems


# ---------------------------------------------------------------------------


def _git(root: Path, *args: str) -> str:
    done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=False)
    return done.stdout if done.returncode == 0 else ""


def tracked_paths(root: Path) -> set[str]:
    return {path for path in _git(root, "ls-files", "-z").split("\0") if path}


# ---------------------------------------------------------------------------
# The public call and its receipts
# ---------------------------------------------------------------------------


def public_env(own: dict[str, str]) -> dict[str, str]:
    """Only executable lookup is inherited; home/config/credential paths belong to this scratch run."""
    return {**({"PATH": os.environ["PATH"]} if "PATH" in os.environ else {}), **own}


def parse_receipts(text: str) -> list[dict]:
    """The receipt JSON lines, skipping lines that do not parse."""
    parsed: list[dict] = []
    for line in text.split("\n"):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            parsed.append(event)
    return parsed


def run(root: Path, change: str, runner, klass: str, selection: dict) -> None:
    """The whole phase-1 research run (`stage2_research_run`); raises the runner's Refused (2) or CallFailed (1)."""
    import stage2_research_run

    stage2_research_run.run(root, change, runner, klass, selection)
