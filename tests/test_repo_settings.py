"""Repository settings: the branch ruleset (RB-M6, RB-G7) and file ownership (RB-M7); a failed look is red.

**What RB-M6 asks.** The branch rules of the default branch are asserted from
within the repository, and they ask for what one GitHub account can hold:

1. a pull request is required,
2. the check `verify` is required, and it is pinned to GitHub Actions
   (`integration_id` 15368) — the job that runs the gate list, not a commit
   status that any token can post (RB-M6, F-3),
3. no force push,
4. no deletion,
5. no bypass — every ruleset that supplies (1) to (4), or (6) below, shows
   an empty bypass list.

The second approval (code-owner review, approval not by the last pusher) is not
asked for. It returns when a second identity exists, for example a GitHub App:
the maintainer, the agents and every token act under one account today, and
GitHub lets no author approve their own pull request (ADR 0008). A ruleset that
asks for more than the six still holds.

**What RB-G7 adds.** (6) Freshness before merging, in one of two forms: an
active `required_status_checks` rule with at least one check sets
`strict_required_status_checks_policy` to `true`, or an active `merge_queue`
rule lets GitHub check each group's merge candidate against current `main`
without a branch update first (bead coding-harness-eh42). The CI checks the
merge ref (`tests/test_ci.py`), and this makes it the merge that happens.
GitHub applies the most restrictive version of aggregated rules, so any
ruleset may supply it, and (5) then covers that ruleset. Decided 2026-10-08;
the queue joined as the second alternative on 2026-10-30.

**What RB-P4 adds.** New commits on decision paths carry a real identity and,
where the runner wrote them, an accepted assistant trailer; the window stands
in `decisions/adoption.yaml` under `commit_identity_anchor` (spec
commit-identity, bead coding-harness-5ane.21). The window holds the commits
after the anchor that were authored from 00:00 UTC on its recorded date (bead
coding-harness-vxe6). The check reads this repository's history, never GitHub.

**Why only the writer machine measures.** GitHub shows the bypass list of a
ruleset only to whoever may edit that ruleset ("Get a repository ruleset", REST
documentation). The workflow token of the hosted CI cannot, and a token that
could would be able to change the ruleset it checks. So the live check runs in
the gate `ruleset` (`decisions/gates.yaml`, `placement: writer`) on the
maintainer's machine, with the maintainer's own `gh` login, and nowhere else.
The other ruleset cases check answers the tests invent; the ownership tests
(RB-M7) read local files only. No test changes anything at GitHub.

**Not measured is red, never green.** `gh` missing, a network or login failure,
an answer that is not JSON or has the wrong shape, a ruleset that shows no
bypass list, a repository other than the one this checkout is of: each is a finding that begins `not measured:` and says which step
failed. An empty list of findings means the six requirements were seen to hold
— nothing else does.

**What RB-M7 adds.** Ownership: every path that allows only `human-decided` has
an entry of its own in the CODEOWNERS file that names a roster owner from
`provenance.yaml`, and no later entry takes that owner away.

**The return trigger.** When a second identity exists, a later rule-set version
asks for the second approval again and this file asks for it with the rule.
"""

from __future__ import annotations

import copy
import fnmatch
import functools
import json
import os
import re
import shlex
import subprocess
import sys
import urllib.parse
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
GATES = REPO_ROOT / "decisions" / "gates.yaml"

# The gate `ruleset` sets this variable; without it the live check is skipped
# and nothing is sent to GitHub. The floor gate `pytest` runs the whole suite in
# hosted CI and must not call GitHub.
LIVE_ENV = "RULESET_ASSERT"

# The check context the required-check rule must list: the hosted job that
# runs every verify gate.
REQUIRED_CHECK = "verify"

# RB-G7's strict alternative: the branch must be up to date with its target before
# it merges, so the merge ref the CI checked is the merge that happens; the other
# alternative is an active merge queue (`MERGE_QUEUE`, 6.0.0).
UP_TO_DATE = "branches up to date before merging"
UP_TO_DATE_OPTION = "Require branches to be up to date before merging"

# The rule type of the merge queue, RB-G7's second freshness alternative
# (2026-10-30): the merge result is tested on a candidate that already holds
# current `main`, so the branch need not be updated first.
MERGE_QUEUE = "merge_queue"

# The GitHub App id of GitHub Actions. A required check without it accepts a
# commit status of that name from anyone with a token — every agent here —
# without the job ever running.
GITHUB_ACTIONS_APP_ID = 15368

# A call that hangs must not hang `make verify`: an unreachable API is red.
GH_TIMEOUT_SECONDS = 60

# The rule types GitHub reports for a branch, and what each one asks for.
RULE_TYPES: dict[str, str] = {
    "pull_request": "pull request required",
    "required_status_checks": f"required check {REQUIRED_CHECK}",
    "non_fast_forward": "no force push",
    "deletion": "no deletion",
}

Api = Callable[[str], tuple[int, str]]
# The repository this checkout is of: `("owner/name", "")`, or `(None, reason)`.
Local = Callable[[], tuple[str | None, str]]


# --------------------------------------------------------------------------
# The measurement
# --------------------------------------------------------------------------


def gh_api(path: str) -> tuple[int, str]:
    """GET one API path through the `gh` login; `(exit code, stdout or stderr)`.

    `gh` fills `{owner}` and `{repo}` from `GH_REPO`, else from the default set
    with `gh repo set-default`, else from the remote — which need not be the
    repository this checkout is of, so `measure` compares (F-4). Only GET is
    ever sent: no `--method`, no field.
    """
    try:
        done = subprocess.run(
            ["gh", "api", path],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=GH_TIMEOUT_SECONDS,
        )
    except FileNotFoundError:
        return 127, "gh is not installed"
    except subprocess.TimeoutExpired:
        return 124, f"gh did not answer within {GH_TIMEOUT_SECONDS} s"
    return done.returncode, done.stdout if done.returncode == 0 else done.stderr


def local_repository(root: Path = REPO_ROOT) -> tuple[str | None, str]:
    """The repository this checkout is of, from its `origin` URL: `("owner/name", "")`.

    The URL forms git takes — `https://host/owner/name(.git)`,
    `git@host:owner/name(.git)`, `ssh://git@host/owner/name` — all end in
    `owner/name`. Anything else, or no `origin`, is `(None, reason)`.
    """
    try:
        done = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            cwd=root,
            capture_output=True,
            text=True,
            timeout=GH_TIMEOUT_SECONDS,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired) as error:
        return None, f"git remote get-url origin: {type(error).__name__}"
    url = done.stdout.strip()
    if done.returncode != 0 or not url:
        return None, "git remote get-url origin: " + (" ".join(done.stderr.split()) or "no origin")
    owner_and_name = [part for part in url.removesuffix("/").replace(":", "/").split("/") if part]
    if len(owner_and_name) < 3:
        return None, f"origin `{url}` does not read as owner/name"
    return f"{owner_and_name[-2]}/{owner_and_name[-1].removesuffix('.git')}", ""


def _lists_required_check(rule: dict[str, Any], *, pinned: bool = True) -> bool:
    """Does this `required_status_checks` rule list the check `verify`?

    With `pinned` the entry must also come from GitHub Actions
    (`integration_id`); a missing or other id is an unpinned check.
    """
    parameters = rule.get("parameters")
    checks = parameters.get("required_status_checks") if isinstance(parameters, dict) else None
    if not isinstance(checks, list):
        return False
    return any(
        isinstance(c, dict)
        and c.get("context") == REQUIRED_CHECK
        and (not pinned or c.get("integration_id") == GITHUB_ACTIONS_APP_ID)
        for c in checks
    )


def _checks_are_readable(rule: dict[str, Any]) -> bool:
    """Is every entry of a `required_status_checks` list an object with a non-empty `context`?

    An entry of another shape is an answer this file does not know; counting
    it as a check would let an unknown shape pass the floor (phase 6, F-2).
    """
    if rule.get("type") != "required_status_checks":
        return True
    parameters = rule.get("parameters")
    checks = parameters.get("required_status_checks") if isinstance(parameters, dict) else None
    if checks is None:
        return True
    return isinstance(checks, list) and all(
        isinstance(c, dict) and isinstance(c.get("context"), str) and c["context"] for c in checks
    )


def _supplying_rules(rules: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """The active rules that supply each of the four rule types."""
    supplied: dict[str, list[dict[str, Any]]] = {}
    for rule_type in RULE_TYPES:
        matching = [r for r in rules if r.get("type") == rule_type]
        if rule_type == "required_status_checks":
            matching = [r for r in matching if _lists_required_check(r)]
        supplied[rule_type] = matching
    return supplied


def _up_to_date_rules(rules: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The `required_status_checks` rules that set the up-to-date flag to `true` and list a check.

    Only the boolean counts: a missing key, `null` or the string "true" is not
    asked for. GitHub applies the most restrictive version of aggregated rules,
    so any such rule counts, not only the one that lists `verify`.
    """
    found = []
    for rule in rules:
        if rule.get("type") != "required_status_checks":
            continue
        parameters = rule.get("parameters")
        if not isinstance(parameters, dict):
            continue
        checks = parameters.get("required_status_checks")
        if parameters.get("strict_required_status_checks_policy") is True and isinstance(checks, list) and checks:
            found.append(rule)
    return found


def _merge_queue_rules(rules: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The active `merge_queue` rules: the second freshness alternative (2026-10-30).

    Any active rule counts, whatever parameters it carries — GitHub offers the
    queue only where it checks a candidate. Its ruleset is measured like every
    other supplier's (`_suppliers`).
    """
    return [r for r in rules if r.get("type") == MERGE_QUEUE]


def _suppliers(rules: list[dict[str, Any]]) -> list[Any]:
    """The `ruleset_id` of every rule that supplies one of the six requirements, once each."""
    ids: list[Any] = []
    for matching in [*_supplying_rules(rules).values(), _up_to_date_rules(rules), _merge_queue_rules(rules)]:
        for rule in matching:
            if rule.get("ruleset_id") not in ids:
                ids.append(rule.get("ruleset_id"))
    return sorted(ids, key=str)


def _actor(actor: Any) -> str:
    if not isinstance(actor, dict):
        return str(actor)
    return f"{actor.get('actor_type', 'actor')} {actor.get('actor_id', '?')}"


def ruleset_findings(rules: list[dict[str, Any]], rulesets: dict[Any, Any]) -> list[str]:
    """What fails the six requirements; empty only when all six were seen to hold.

    `rules` is the answer of the branch-rules endpoint (active rules only, each
    with the `ruleset_id` it comes from); `rulesets` maps a ruleset id to the
    detail GitHub returned for it, an id without an entry being one that could
    not be read.
    """
    if not rules:
        return ["no active rule on the default branch — nothing binds a merge"]

    findings: list[str] = []
    for rule_type, matching in _supplying_rules(rules).items():
        if matching:
            continue
        if rule_type == "required_status_checks" and any(
            r.get("type") == rule_type and _lists_required_check(r, pinned=False) for r in rules
        ):
            findings.append(
                f"required check {REQUIRED_CHECK} is not pinned to GitHub Actions "
                f"(integration_id {GITHUB_ACTIONS_APP_ID}) — a commit status posted under any token could satisfy it"
            )
        else:
            findings.append(f"{RULE_TYPES[rule_type]} is not asked for")
    if not _up_to_date_rules(rules) and not _merge_queue_rules(rules):
        findings.append(
            f'{UP_TO_DATE} is not asked for — tick "{UP_TO_DATE_OPTION}" or activate the merge queue '
            "in the ruleset (RB-G7)"
        )

    for ruleset_id in _suppliers(rules):
        detail = rulesets.get(ruleset_id)
        if not isinstance(detail, dict):
            findings.append(f"not measured: ruleset {ruleset_id} could not be read")
            continue
        bypass = detail.get("bypass_actors")
        if not isinstance(bypass, list):
            findings.append(
                f"not measured: ruleset {ruleset_id} shows no bypass list — "
                "GitHub shows it only to whoever may edit the ruleset"
            )
        elif bypass:
            actors = ", ".join(_actor(a) for a in bypass)
            findings.append(f"ruleset {ruleset_id} lets {actors} bypass it")
    return findings


def _read(api: Api, path: str) -> tuple[Any, str | None]:
    """One call: `(parsed JSON, None)`, or `(None, "not measured: <path>: <reason>")`."""
    code, text = api(path)
    if code != 0:
        reason = " ".join(str(text).split()) or "no message"
        return None, f"not measured: {path}: exit {code}: {reason}"
    try:
        return json.loads(text), None
    except (TypeError, ValueError):
        return None, f"not measured: {path}: the answer is not JSON"


def measure(api: Api = gh_api, local: Local = local_repository) -> list[str]:
    """Read the default branch, its active rules and each supplying ruleset.

    Returns the findings of `ruleset_findings`, or at once the one finding
    `not measured: <path>: <reason>` for the first call that fails or answers
    in a shape the check does not know. Every step goes through `api`, so a
    test can drive the whole measurement with invented answers; `local` names
    the repository this checkout is of, and an answer about another one — a
    `GH_REPO` or a `gh` default that points elsewhere — is not measured
    either (F-4).
    """
    repo_path = "repos/{owner}/{repo}"
    repo, failed = _read(api, repo_path)
    if failed:
        return [failed]
    branch = repo.get("default_branch") if isinstance(repo, dict) else None
    if not isinstance(branch, str) or not branch:
        return [f"not measured: {repo_path}: no default_branch in the answer"]

    here, why_not = local()
    if here is None:
        return [f"not measured: {repo_path}: cannot tell which repository this checkout is of ({why_not})"]
    measured = repo.get("full_name")
    if not isinstance(measured, str) or measured.lower() != here.lower():
        return [
            f"not measured: {repo_path}: it answers for {measured!r}, but this checkout is of {here!r} "
            "(origin) — `GH_REPO` or the `gh repo set-default` points elsewhere"
        ]

    rules_path = repo_path + "/rules/branches/" + urllib.parse.quote(branch, safe="")
    rules, failed = _read(api, rules_path)
    if failed:
        return [failed]
    if not isinstance(rules, list) or not all(isinstance(r, dict) for r in rules):
        return [f"not measured: {rules_path}: the answer is not a list of rules"]
    if not all(_checks_are_readable(r) for r in rules):
        return [f"not measured: {rules_path}: a required check is not an object with a context"]

    details: dict[Any, Any] = {}
    for ruleset_id in _suppliers(rules):
        if not isinstance(ruleset_id, int) or isinstance(ruleset_id, bool):
            continue  # `ruleset_findings` reports a rule without a readable origin
        ruleset_path = f"{repo_path}/rulesets/{ruleset_id}"
        detail, failed = _read(api, ruleset_path)
        if failed:
            return [failed]
        if not isinstance(detail, dict):
            return [f"not measured: {ruleset_path}: the answer is not a ruleset"]
        details[ruleset_id] = detail
    return ruleset_findings(rules, details)


# --------------------------------------------------------------------------
# Invented answers — the live answers of 2026-10-05, only the keys read above,
# plus the one key RB-G7 reads, set as the floor asks (live: false on 2026-10-08)
# --------------------------------------------------------------------------

RULESET_ID = 24528176
REPO_PATH = "repos/{owner}/{repo}"
HERE = "example/instance"  # the repository the stubs answer for, and the checkout is of


def _here() -> tuple[str | None, str]:
    return HERE, ""


def _measure(api: Api) -> list[str]:
    """`measure` for a checkout of `HERE`."""
    return measure(api, _here)


def _todays_rules() -> list[dict[str, Any]]:
    return [
        {"type": "deletion", "ruleset_id": RULESET_ID},
        {"type": "non_fast_forward", "ruleset_id": RULESET_ID},
        {
            "type": "pull_request",
            "parameters": {
                "required_approving_review_count": 0,
                "require_code_owner_review": False,
                "require_last_push_approval": False,
            },
            "ruleset_id": RULESET_ID,
        },
        {
            "type": "required_status_checks",
            "parameters": {
                "strict_required_status_checks_policy": True,
                "required_status_checks": [{"context": "verify", "integration_id": 15368}],
            },
            "ruleset_id": RULESET_ID,
        },
    ]


def _rules_with_a_null_check() -> list[dict[str, Any]]:
    """Phase 6, F-2: `verify` not strict, and a second rule strict over a check of no known shape."""
    rules = _todays_rules()
    rules[3]["parameters"]["strict_required_status_checks_policy"] = False
    rules.append(
        {
            "type": "required_status_checks",
            "parameters": {"strict_required_status_checks_policy": True, "required_status_checks": [None]},
            "ruleset_id": RULESET_ID,
        }
    )
    return rules


def _todays_ruleset() -> dict[str, Any]:
    return {"id": RULESET_ID, "bypass_actors": []}


def _todays_answers() -> dict[str, tuple[int, str]]:
    """The answers of the three endpoints, by path."""
    return {
        REPO_PATH: (0, json.dumps({"default_branch": "main", "full_name": HERE})),
        f"{REPO_PATH}/rules/branches/main": (0, json.dumps(_todays_rules())),
        f"{REPO_PATH}/rulesets/{RULESET_ID}": (0, json.dumps(_todays_ruleset())),
    }


def _stub_api(answers: dict[str, tuple[int, str]], calls: list[str] | None = None) -> Api:
    """An API that answers by path; a path it does not know is a 404."""

    def api(path: str) -> tuple[int, str]:
        if calls is not None:
            calls.append(path)
        return answers.get(path, (1, f"gh: Not Found (HTTP 404) for {path}"))

    return api


def _without(rules: list[dict[str, Any]], rule_type: str) -> list[dict[str, Any]]:
    return [r for r in rules if r["type"] != rule_type]


# --------------------------------------------------------------------------
# What holds
# --------------------------------------------------------------------------


def test_todays_ruleset_holds() -> None:
    assert ruleset_findings(_todays_rules(), {RULESET_ID: _todays_ruleset()}) == []


def test_a_stricter_ruleset_still_holds() -> None:
    """The six are a floor: asking for more is the upgrade the rule expects."""
    rules = _todays_rules()
    for rule in rules:
        if rule["type"] == "pull_request":
            rule["parameters"] = {
                "required_approving_review_count": 1,
                "require_code_owner_review": True,
                "require_last_push_approval": True,
            }
        if rule["type"] == "required_status_checks":
            rule["parameters"]["required_status_checks"].append({"context": "floor"})
    rules.append({"type": "required_linear_history", "ruleset_id": RULESET_ID})
    # a second ruleset that repeats a rule and also has an empty bypass list
    rules.append({"type": "deletion", "ruleset_id": 7})
    rulesets = {RULESET_ID: _todays_ruleset(), 7: {"id": 7, "bypass_actors": []}}
    assert ruleset_findings(rules, rulesets) == []


def test_the_measurement_holds_on_todays_answers() -> None:
    calls: list[str] = []
    assert _measure(_stub_api(_todays_answers(), calls)) == []
    assert calls == [
        REPO_PATH,
        f"{REPO_PATH}/rules/branches/main",
        f"{REPO_PATH}/rulesets/{RULESET_ID}",
    ]


def test_the_measurement_asks_for_the_branch_the_repository_names() -> None:
    """The default branch comes from the API, and a slash in it is escaped."""
    answers = _todays_answers()
    answers[REPO_PATH] = (0, json.dumps({"default_branch": "release/1", "full_name": HERE}))
    answers[f"{REPO_PATH}/rules/branches/release%2F1"] = answers.pop(f"{REPO_PATH}/rules/branches/main")
    assert _measure(_stub_api(answers)) == []


# --------------------------------------------------------------------------
# What goes red — each requirement that goes is a finding
# --------------------------------------------------------------------------


def test_the_ruleset_check_goes_red_when_a_bypass_is_added() -> None:
    ruleset = _todays_ruleset()
    ruleset["bypass_actors"] = [{"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"}]
    findings = ruleset_findings(_todays_rules(), {RULESET_ID: ruleset})
    assert findings == [f"ruleset {RULESET_ID} lets RepositoryRole 5 bypass it"]


# Listed here and not taken from RULE_TYPES: a requirement that fell out of that
# table would otherwise fall out of this test with it (planted fault F03).
THE_FOUR_RULE_TYPES = ("pull_request", "required_status_checks", "non_fast_forward", "deletion")


@pytest.mark.parametrize("rule_type", THE_FOUR_RULE_TYPES)
def test_the_ruleset_check_goes_red_when_a_rule_is_removed(rule_type: str) -> None:
    rules = _without(_todays_rules(), rule_type)
    findings = ruleset_findings(rules, {RULESET_ID: _todays_ruleset()})
    expected = [f"{RULE_TYPES[rule_type]} is not asked for"]
    if rule_type == "required_status_checks":
        # the flag lives in that rule, so it goes with it
        assert len(findings) == 2
        assert findings[0] == expected[0]
        assert findings[1].startswith(f"{UP_TO_DATE} is not asked for")
    else:
        assert findings == expected


def test_the_ruleset_check_goes_red_when_verify_is_not_required() -> None:
    rules = _todays_rules()
    for rule in rules:
        if rule["type"] == "required_status_checks":
            rule["parameters"]["required_status_checks"] = [{"context": "lint"}]
    findings = ruleset_findings(rules, {RULESET_ID: _todays_ruleset()})
    assert findings == [f"required check {REQUIRED_CHECK} is not asked for"]


@pytest.mark.parametrize(
    "entry",
    [
        pytest.param({"context": "verify"}, id="no-integration-id"),
        pytest.param({"context": "verify", "integration_id": None}, id="null-integration-id"),
        pytest.param({"context": "verify", "integration_id": 99999}, id="another-app"),
        pytest.param({"context": "verify", "integration_id": str(GITHUB_ACTIONS_APP_ID)}, id="id-as-a-string"),
    ],
)
def test_the_ruleset_check_goes_red_when_verify_is_not_pinned_to_github_actions(entry: dict[str, Any]) -> None:
    """An unpinned `verify` accepts a commit status posted by hand; it is a finding, not a pass (F-3)."""
    rules = _todays_rules()
    for rule in rules:
        if rule["type"] == "required_status_checks":
            rule["parameters"]["required_status_checks"] = [entry]
    findings = ruleset_findings(rules, {RULESET_ID: _todays_ruleset()})
    assert len(findings) == 1
    assert "not pinned to GitHub Actions" in findings[0]
    assert str(GITHUB_ACTIONS_APP_ID) in findings[0]


def test_one_pinned_verify_among_unpinned_ones_holds() -> None:
    """Rules add up: a second ruleset that lists an unpinned `verify` does not undo the pinned one."""
    rules = _todays_rules()
    rules.append(
        {
            "type": "required_status_checks",
            "parameters": {"required_status_checks": [{"context": "verify"}]},
            "ruleset_id": 7,
        }
    )
    assert ruleset_findings(rules, {RULESET_ID: _todays_ruleset(), 7: {"id": 7, "bypass_actors": []}}) == []


def _set_flag(rules: list[dict[str, Any]], value: Any, *, remove: bool = False) -> None:
    for rule in rules:
        if rule["type"] == "required_status_checks":
            if remove:
                rule["parameters"].pop("strict_required_status_checks_policy", None)
            else:
                rule["parameters"]["strict_required_status_checks_policy"] = value


@pytest.mark.parametrize(
    ("value", "remove"),
    [
        pytest.param(False, False, id="live-2026-10-08"),
        pytest.param(None, True, id="key-removed"),
        pytest.param(None, False, id="null"),
        pytest.param("true", False, id="string"),
    ],
)
def test_the_ruleset_check_goes_red_when_branches_need_not_be_up_to_date(value: Any, remove: bool) -> None:
    rules = _todays_rules()
    _set_flag(rules, value, remove=remove)
    findings = ruleset_findings(rules, {RULESET_ID: _todays_ruleset()})
    assert len(findings) == 1
    assert findings[0].startswith(UP_TO_DATE)
    assert UP_TO_DATE_OPTION in findings[0]


def _second_ruleset_rule(checks: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "type": "required_status_checks",
        "parameters": {"strict_required_status_checks_policy": True, "required_status_checks": checks},
        "ruleset_id": 7,
    }


def test_the_ruleset_check_goes_red_when_only_a_rule_without_checks_asks_for_it() -> None:
    rules = _todays_rules()
    _set_flag(rules, False)
    rules.append(_second_ruleset_rule([]))
    findings = ruleset_findings(rules, {RULESET_ID: _todays_ruleset(), 7: {"id": 7, "bypass_actors": []}})
    assert len(findings) == 1
    assert findings[0].startswith(UP_TO_DATE)


def test_up_to_date_from_a_second_ruleset_holds() -> None:
    rules = _todays_rules()
    _set_flag(rules, False)
    rules.append(_second_ruleset_rule([{"context": "floor"}]))
    rulesets = {RULESET_ID: _todays_ruleset(), 7: {"id": 7, "bypass_actors": []}}
    assert ruleset_findings(rules, rulesets) == []


def test_the_ruleset_check_goes_red_when_the_up_to_date_ruleset_can_be_bypassed() -> None:
    rules = _todays_rules()
    _set_flag(rules, False)
    rules.append(_second_ruleset_rule([{"context": "floor"}]))
    bypass = [{"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"}]
    rulesets = {RULESET_ID: _todays_ruleset(), 7: {"id": 7, "bypass_actors": bypass}}
    assert ruleset_findings(rules, rulesets) == ["ruleset 7 lets RepositoryRole 5 bypass it"]


# --------------------------------------------------------------------------
# The queue, the second freshness alternative (2026-10-30)
# --------------------------------------------------------------------------


QUEUE_RULESET_ID = 7


def _queue_rule(ruleset_id: int = QUEUE_RULESET_ID) -> dict[str, Any]:
    """An active `merge_queue` rule as the branch-rules endpoint reports it."""
    return {
        "type": MERGE_QUEUE,
        "parameters": {
            "merge_method": "MERGE",
            "grouping_strategy": "ALLGREEN",
            "min_pull_requests": 1,
            "max_pull_requests": 1,
        },
        "ruleset_id": ruleset_id,
    }


def _queue_ruleset(bypass_actors: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """The queue's ruleset detail: an empty bypass list, or the actors given."""
    ruleset: dict[str, Any] = {"id": QUEUE_RULESET_ID, "bypass_actors": []}
    if bypass_actors is not None:
        ruleset["bypass_actors"] = bypass_actors
    return ruleset


def _rules_with_a_queue() -> list[dict[str, Any]]:
    """Today's rules with the strict flag off, so the queue alone carries freshness."""
    rules = _todays_rules()
    _set_flag(rules, False)
    rules.append(_queue_rule())
    return rules


def _answers(rules: list[dict[str, Any]], details: dict[int, dict[str, Any] | None]) -> dict[str, tuple[int, str]]:
    """Endpoint answers for `measure`: the repository, the branch rules, one detail per ruleset.

    A detail of `None` is a ruleset the API will not show: `gh` exits 1.
    """
    answers = {REPO_PATH: (0, json.dumps({"default_branch": "main", "full_name": HERE}))}
    answers[f"{REPO_PATH}/rules/branches/main"] = (0, json.dumps(rules))
    for ruleset_id, detail in details.items():
        path = f"{REPO_PATH}/rulesets/{ruleset_id}"
        answers[path] = (0, json.dumps(detail)) if detail is not None else (1, f"gh: Not Found (HTTP 404) for {path}")
    return answers


_QUEUE_BYPASS = [{"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"}]


@pytest.mark.parametrize(
    ("value", "remove"),
    [
        pytest.param(False, False, id="strict-false"),
        pytest.param(None, True, id="strict-flag-removed"),
    ],
)
def test_merge_queue_supplies_freshness(value: Any, remove: bool) -> None:
    """A valid queue replaces the strict flag: with it active, the six hold (2026-10-30).

    Fault planted: an implementation that still demands the up-to-date flag
    rejects exactly these rules, and the activated repository reads red.
    """
    rules = _todays_rules()
    _set_flag(rules, value, remove=remove)
    rules.append(_queue_rule())
    rulesets: dict[int, dict[str, Any]] = {RULESET_ID: _todays_ruleset(), QUEUE_RULESET_ID: _queue_ruleset()}
    assert ruleset_findings(rules, rulesets) == []
    assert _measure(_stub_api(_answers(rules, rulesets))) == []


@pytest.mark.parametrize(
    ("detail", "finding"),
    [
        pytest.param(
            _queue_ruleset(_QUEUE_BYPASS),
            f"ruleset {QUEUE_RULESET_ID} lets RepositoryRole 5 bypass it",
            id="bypass-actor",
        ),
        pytest.param(
            {"id": QUEUE_RULESET_ID},
            f"not measured: ruleset {QUEUE_RULESET_ID} shows no bypass list",
            id="no-key",
        ),
        pytest.param(
            {"id": QUEUE_RULESET_ID, "bypass_actors": None},
            f"not measured: ruleset {QUEUE_RULESET_ID} shows no bypass list",
            id="null",
        ),
        pytest.param(
            {"id": QUEUE_RULESET_ID, "bypass_actors": "none"},
            f"not measured: ruleset {QUEUE_RULESET_ID} shows no bypass list",
            id="not-a-list",
        ),
        pytest.param(None, f"not measured: ruleset {QUEUE_RULESET_ID} could not be read", id="unreadable-detail"),
    ],
)
def test_queue_supplier_is_measured_without_bypass(detail: dict[str, Any] | None, finding: str) -> None:
    """The queue's ruleset sits under the same fail-closed bypass measurement as every supplier's.

    Fault planted: a measurement that skips queue suppliers passes a separate
    queue ruleset with bypass actors, a hidden list, or no readable detail.
    """
    rules = _rules_with_a_queue()
    rulesets: dict[int, dict[str, Any] | None] = {RULESET_ID: _todays_ruleset(), QUEUE_RULESET_ID: detail}
    findings = ruleset_findings(rules, rulesets)
    assert len(findings) == 1, findings
    assert findings[0].startswith(finding)
    measured = _measure(_stub_api(_answers(rules, rulesets)))
    assert len(measured) == 1, measured
    if detail is None:
        assert measured[0].startswith(f"not measured: {REPO_PATH}/rulesets/{QUEUE_RULESET_ID}")
    else:
        assert measured[0] == findings[0]


@pytest.mark.parametrize(
    ("without", "detail", "finding"),
    [
        pytest.param(
            "pull_request",
            _queue_ruleset(),
            f"{RULE_TYPES['pull_request']} is not asked for",
            id="no-pull-request",
        ),
        pytest.param(
            "required_status_checks",
            _queue_ruleset(),
            f"required check {REQUIRED_CHECK} is not asked for",
            id="no-required-check",
        ),
        pytest.param(
            "non_fast_forward",
            _queue_ruleset(),
            f"{RULE_TYPES['non_fast_forward']} is not asked for",
            id="no-force-push",
        ),
        pytest.param(
            "deletion",
            _queue_ruleset(),
            f"{RULE_TYPES['deletion']} is not asked for",
            id="no-deletion",
        ),
        pytest.param(
            "unpinned",
            _queue_ruleset(),
            "required check verify is not pinned to GitHub Actions",
            id="unpinned-verify",
        ),
        pytest.param(
            None,
            _queue_ruleset(_QUEUE_BYPASS),
            f"ruleset {QUEUE_RULESET_ID} lets RepositoryRole 5 bypass it",
            id="supplier-bypass",
        ),
        pytest.param(
            None,
            None,
            f"not measured: ruleset {QUEUE_RULESET_ID} could not be read",
            id="failed-measurement",
        ),
    ],
)
def test_queue_preserves_the_other_ruleset_requirements(
    without: str | None, detail: dict[str, Any] | None, finding: str
) -> None:
    """With the queue carrying freshness, every other floor requirement is still measured.

    Fault planted: a check that reads the queue as "protected" and stops there
    passes a ruleset that lost a rule, an unpinned `verify`, or a supplier it
    cannot measure.
    """
    rules = _rules_with_a_queue()
    if without == "unpinned":
        for rule in rules:
            if rule["type"] == "required_status_checks":
                rule["parameters"]["required_status_checks"] = [{"context": "verify"}]
    elif without is not None:
        rules = _without(rules, without)
    rulesets: dict[int, dict[str, Any] | None] = {RULESET_ID: _todays_ruleset(), QUEUE_RULESET_ID: detail}
    findings = ruleset_findings(rules, rulesets)
    assert len(findings) == 1, findings
    assert findings[0].startswith(finding)
    measured = _measure(_stub_api(_answers(rules, rulesets)))
    assert len(measured) == 1, measured
    if detail is None:
        assert measured[0].startswith(f"not measured: {REPO_PATH}/rulesets/{QUEUE_RULESET_ID}")
    else:
        assert measured[0] == findings[0]


def test_the_ruleset_check_goes_red_on_an_empty_rule_list() -> None:
    findings = ruleset_findings([], {})
    assert findings
    assert "nothing binds a merge" in findings[0]


# --------------------------------------------------------------------------
# Not measured is not a pass
# --------------------------------------------------------------------------


@pytest.mark.parametrize(
    "ruleset",
    [
        pytest.param({"id": RULESET_ID}, id="no-key"),
        pytest.param({"id": RULESET_ID, "bypass_actors": None}, id="null"),
        pytest.param({"id": RULESET_ID, "bypass_actors": "none"}, id="not-a-list"),
        pytest.param(None, id="no-detail"),
    ],
)
def test_a_hidden_bypass_list_is_not_a_pass(ruleset: dict[str, Any] | None) -> None:
    """What GitHub returns to a token without write access: no bypass key at all."""
    rulesets = {} if ruleset is None else {RULESET_ID: ruleset}
    findings = ruleset_findings(_todays_rules(), rulesets)
    assert len(findings) == 1
    assert findings[0].startswith("not measured:")
    assert str(RULESET_ID) in findings[0]


def _no_gh_on_path(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Api:
    """The real `gh_api`, with a `PATH` that holds no `gh`."""
    monkeypatch.setenv("PATH", str(tmp_path))
    return gh_api


def _slow_gh_on_path(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Api:
    """The real `gh_api`, a `gh` that never answers, and a limit of one second."""
    gh = tmp_path / "gh"
    gh.write_text("#!/bin/sh\nexec /bin/sleep 5\n", encoding="utf-8")
    gh.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path))
    monkeypatch.setitem(globals(), "GH_TIMEOUT_SECONDS", 1)
    return gh_api


def _failing(path: str, code: int, text: str) -> Api:
    answers = _todays_answers()
    answers[path] = (code, text)
    return _stub_api(answers)


@pytest.mark.parametrize(
    ("case", "step", "cause"),
    [
        pytest.param("no-gh", REPO_PATH, "gh is not installed", id="no-gh"),
        pytest.param("no-answer", REPO_PATH, "did not answer", id="no-answer"),
        pytest.param("exit-1", REPO_PATH, "gh auth login", id="exit-1"),
        pytest.param("not-json", REPO_PATH, "not JSON", id="not-json"),
        pytest.param(
            "empty-list-for-the-repository", REPO_PATH, "no default_branch", id="empty-list-for-the-repository"
        ),
        pytest.param("no-default-branch", REPO_PATH, "no default_branch", id="no-default-branch"),
        pytest.param("rules-exit-1", f"{REPO_PATH}/rules/branches/main", "HTTP 403", id="rules-exit-1"),
        pytest.param(
            "rules-exit-1-with-a-valid-answer",
            f"{REPO_PATH}/rules/branches/main",
            "exit 1",
            id="rules-exit-1-with-a-valid-answer",
        ),
        pytest.param(
            "rules-not-a-list", f"{REPO_PATH}/rules/branches/main", "not a list of rules", id="rules-not-a-list"
        ),
        pytest.param(
            "rules-with-a-string", f"{REPO_PATH}/rules/branches/main", "not a list of rules", id="rules-with-a-string"
        ),
        pytest.param(
            "rules-with-a-check-that-is-no-object",
            f"{REPO_PATH}/rules/branches/main",
            "not an object with a context",
            id="rules-with-a-check-that-is-no-object",
        ),
        pytest.param("ruleset-exit-1", f"{REPO_PATH}/rulesets/{RULESET_ID}", "HTTP 404", id="ruleset-exit-1"),
        pytest.param("ruleset-not-json", f"{REPO_PATH}/rulesets/{RULESET_ID}", "not JSON", id="ruleset-not-json"),
        pytest.param("ruleset-a-list", f"{REPO_PATH}/rulesets/{RULESET_ID}", "not a ruleset", id="ruleset-a-list"),
    ],
)
def test_an_unreachable_api_is_not_a_pass(
    case: str, step: str, cause: str, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Every way the look can fail is one finding that names the step and the cause."""
    rules_path = f"{REPO_PATH}/rules/branches/main"
    ruleset_path = f"{REPO_PATH}/rulesets/{RULESET_ID}"
    apis: dict[str, Callable[[], Api]] = {
        "no-gh": lambda: _no_gh_on_path(monkeypatch, tmp_path),
        "no-answer": lambda: _slow_gh_on_path(monkeypatch, tmp_path),
        "exit-1": lambda: _failing(REPO_PATH, 1, "gh: To get started with GitHub CLI, run: gh auth login"),
        "not-json": lambda: _failing(REPO_PATH, 0, "<html>offline portal</html>"),
        "empty-list-for-the-repository": lambda: _failing(REPO_PATH, 0, "[]"),
        "no-default-branch": lambda: _failing(REPO_PATH, 0, json.dumps({"default_branch": ""})),
        "rules-exit-1": lambda: _failing(rules_path, 1, "HTTP 403"),
        "rules-exit-1-with-a-valid-answer": lambda: _failing(rules_path, 1, json.dumps(_todays_rules())),
        "rules-not-a-list": lambda: _failing(rules_path, 0, "{}"),
        "rules-with-a-string": lambda: _failing(rules_path, 0, '["deletion"]'),
        "rules-with-a-check-that-is-no-object": lambda: _failing(rules_path, 0, json.dumps(_rules_with_a_null_check())),
        "ruleset-exit-1": lambda: _failing(ruleset_path, 1, "HTTP 404"),
        "ruleset-not-json": lambda: _failing(ruleset_path, 0, "not json"),
        "ruleset-a-list": lambda: _failing(ruleset_path, 0, "[]"),
    }
    findings = _measure(apis[case]())
    assert len(findings) == 1
    assert findings[0].startswith("not measured:")
    assert step in findings[0]
    assert cause in findings[0]


def test_the_measurement_goes_red_when_it_measured_another_repository() -> None:
    """`gh` fills `{owner}/{repo}` from `GH_REPO` or its default; another repository is not measured (F-4)."""
    calls: list[str] = []
    answers = _todays_answers()
    answers[REPO_PATH] = (0, json.dumps({"default_branch": "main", "full_name": "someone/else"}))
    findings = _measure(_stub_api(answers, calls))
    assert len(findings) == 1
    assert findings[0].startswith("not measured:")
    assert "someone/else" in findings[0]
    assert HERE in findings[0]
    assert calls == [REPO_PATH], "the rules of another repository must not be read"


def test_the_measurement_does_not_mind_the_case_of_the_repository_name() -> None:
    answers = _todays_answers()
    answers[REPO_PATH] = (0, json.dumps({"default_branch": "main", "full_name": HERE.upper()}))
    assert _measure(_stub_api(answers)) == []


@pytest.mark.parametrize("answer", [{"default_branch": "main"}, {"default_branch": "main", "full_name": ""}])
def test_an_answer_without_a_repository_name_is_not_measured(answer: dict[str, Any]) -> None:
    answers = _todays_answers()
    answers[REPO_PATH] = (0, json.dumps(answer))
    findings = _measure(_stub_api(answers))
    assert len(findings) == 1
    assert findings[0].startswith("not measured:")


def test_a_checkout_that_cannot_name_its_repository_is_not_measured() -> None:
    calls: list[str] = []
    findings = measure(_stub_api(_todays_answers(), calls), lambda: (None, "no origin"))
    assert len(findings) == 1
    assert findings[0].startswith("not measured:")
    assert "no origin" in findings[0]
    assert calls == [REPO_PATH]


@pytest.mark.parametrize(
    ("url", "name"),
    [
        pytest.param("https://github.com/Owner/Name.git", "Owner/Name", id="https-git"),
        pytest.param("https://github.com/Owner/Name", "Owner/Name", id="https"),
        pytest.param("https://github.com/Owner/Name/", "Owner/Name", id="https-slash"),
        pytest.param("https://user:token@github.com/Owner/Name.git", "Owner/Name", id="https-userinfo"),
        pytest.param("git@github.com:Owner/Name.git", "Owner/Name", id="scp-like"),
        pytest.param("ssh://git@github.com/Owner/Name.git", "Owner/Name", id="ssh"),
        pytest.param("ssh://git@github.com:22/Owner/Name.git", "Owner/Name", id="ssh-port"),
        pytest.param("https://git.example.org/group/Owner/Name.git", "Owner/Name", id="nested-path"),
    ],
)
def test_the_checkout_names_its_repository_by_its_origin(url: str, name: str, tmp_path: Path) -> None:
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "remote", "add", "origin", url], check=True)
    assert local_repository(tmp_path) == (name, "")


@pytest.mark.parametrize("url", [None, "name-only"])
def test_a_checkout_without_a_readable_origin_names_no_repository(url: str | None, tmp_path: Path) -> None:
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    if url:
        subprocess.run(["git", "-C", str(tmp_path), "remote", "add", "origin", url], check=True)
    name, reason = local_repository(tmp_path)
    assert name is None
    assert reason


def test_a_missing_gh_says_so(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Without `gh` the message names the cause, so `make verify` offline reads clearly."""
    assert _no_gh_on_path(monkeypatch, tmp_path)(REPO_PATH) == (127, "gh is not installed")


# --------------------------------------------------------------------------
# The live check and its gate
# --------------------------------------------------------------------------


@pytest.mark.skipif(
    os.environ.get(LIVE_ENV) != "1",
    reason="reads GitHub; runs in the gate ruleset on a writer machine (decisions/gates.yaml)",
)
def test_master_has_a_ruleset_with_required_checks() -> None:
    """The live ruleset of the default branch holds the six requirements.

    The name `master` is the one RB-M6 has carried since 1.0.0; the branch is
    whatever the API calls the default.
    """
    findings = measure()
    message = "\n".join(findings)
    if any(f.startswith("not measured:") for f in findings):
        message += (
            "\nThe gate `ruleset` needs network and a `gh` login on this machine; "
            "not measured is red, never green (RB-M6)."
        )
    assert not findings, message


def _run_the_live_test(*, variable: bool, path: str) -> subprocess.CompletedProcess[str]:
    """Run only the live test in a pytest of its own, with `path` as `PATH`."""
    env = {k: v for k, v in os.environ.items() if k != LIVE_ENV}
    env["PATH"] = path
    if variable:
        env[LIVE_ENV] = "1"
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "tests/test_repo_settings.py::test_master_has_a_ruleset_with_required_checks",
            "-q",
            "-rs",
            "-p",
            "no:cacheprovider",
        ],
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )


def _assertion_message(output: str) -> str:
    """The failure message of the run: pytest's `E` lines, not the source it prints.

    The traceback shows the line that appends the hint as source, so a search of
    the whole output finds the hint's words even when the hint is never appended
    (F-7). Only the lines that begin `E` carry what the assertion said.
    """
    return "\n".join(line for line in output.splitlines() if line.startswith("E"))


def test_the_assertion_message_is_read_from_the_e_lines_only() -> None:
    output = (
        "    message += 'a hint, as source'\n>   assert not findings, message\nE   AssertionError: said this\nE   more"
    )
    assert _assertion_message(output) == "E   AssertionError: said this\nE   more"


def test_the_live_check_goes_red_without_gh_when_the_gate_turns_it_on(tmp_path: Path) -> None:
    """With the variable set and no `gh`, the live check fails — it neither skips nor passes."""
    done = _run_the_live_test(variable=True, path=str(tmp_path))
    assert done.returncode == 1, done.stdout + done.stderr
    message = _assertion_message(done.stdout)
    assert "not measured:" in message
    assert "needs network and a `gh` login" in message
    assert "skipped" not in done.stdout


def test_the_live_check_calls_nothing_without_the_variable(tmp_path: Path) -> None:
    """Without the variable the live check is skipped, names the gate, and never calls `gh`."""
    log = tmp_path / "calls.log"
    gh = tmp_path / "gh"
    gh.write_text(f'#!/bin/sh\necho "$@" >> "{log}"\nexit 1\n', encoding="utf-8")
    gh.chmod(0o755)
    done = _run_the_live_test(variable=False, path=str(tmp_path))
    assert done.returncode == 0, done.stdout + done.stderr
    assert "1 skipped" in done.stdout
    assert "gate ruleset" in done.stdout
    assert not log.exists(), "gh was called without the variable"


def _the_ruleset_gate() -> dict[str, Any]:
    gates = yaml.safe_load(GATES.read_text(encoding="utf-8"))["gates"]
    found = [g for g in gates if g.get("id") == "ruleset"]
    assert len(found) == 1, "decisions/gates.yaml must hold exactly one gate `ruleset`"
    return found[0]


LIVE_TEST = "tests/test_repo_settings.py::test_master_has_a_ruleset_with_required_checks"

# Run in a pytest of its own with the gate's arguments: which tests would run,
# after every `-k`, `-m`, `--deselect` and `--ignore` of the command, and
# whether the run is only a collection. Written as a plugin so the answer does
# not depend on how verbose the arguments make pytest's own listing.
_WHAT_WOULD_RUN = """
import json, sys
import pytest

class Plugin:
    ids, dry = [], False
    def pytest_runtestloop(self, session):
        option = session.config.option
        self.ids = [item.nodeid for item in session.items]
        self.dry = bool(option.collectonly or option.setuponly or option.setupplan)
        return True

plugin = Plugin()
pytest.main(sys.argv[1:], plugins=[plugin])
print("WOULD-RUN " + json.dumps({"ids": plugin.ids, "dry": plugin.dry}))
"""


@functools.cache
def _what_would_run(arguments: tuple[str, ...], env: tuple[tuple[str, str], ...]) -> dict[str, Any] | str:
    """The tests a pytest with these arguments and variables would run, or why it would not start."""
    done = subprocess.run(
        [sys.executable, "-c", _WHAT_WOULD_RUN, "-q", "-p", "no:cacheprovider", *arguments],
        cwd=REPO_ROOT,
        env={**os.environ, **dict(env)},
        capture_output=True,
        text=True,
        timeout=120,
    )
    lines = [line for line in done.stdout.splitlines() if line.startswith("WOULD-RUN ")]
    if not lines:
        return " ".join((done.stdout + done.stderr).split())[-300:] or "no output"
    return json.loads(lines[-1].removeprefix("WOULD-RUN "))


def _command_findings(command: str) -> list[str]:
    """Does this gate command actually run the live test?

    Not "does it start with the right words": a suffix such as `-k "not master"`,
    a `--deselect`, a `--collect-only`, another file or a swallowed exit code
    switches the live check off with every other test green (F-5). The command
    must be `NAME=value … python3 -m pytest …` with nothing around it, set
    `RULESET_ASSERT=1`, and a pytest started with its arguments and variables
    must select the live test and run it.
    """
    lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    try:
        tokens = list(lexer)
    except ValueError as error:
        return [f"command cannot be read: {error}"]
    env: dict[str, str] = {}
    while tokens and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", tokens[0]):
        name, _, value = tokens.pop(0).partition("=")
        env[name] = value
    findings: list[str] = []
    if env.get(LIVE_ENV) != "1":
        findings.append(f"command must set {LIVE_ENV}=1 in front of pytest")
    if tokens[:3] != ["python3", "-m", "pytest"]:
        findings.append("command must run `python3 -m pytest …` and nothing else")
    if any(set(t) <= set("();<>|&") or "`" in t or t.startswith("$(") for t in tokens):
        findings.append("command must not chain, redirect or substitute: an exit code could be swallowed")
    if findings:
        return findings
    would = _what_would_run(tuple(tokens[3:]), tuple(sorted(env.items())))
    if isinstance(would, str):
        return [f"pytest does not start with the command's arguments: {would}"]
    if would["dry"]:
        findings.append("command only collects or sets up; it runs no test")
    if LIVE_TEST not in would["ids"]:
        findings.append(f"command does not run `{LIVE_TEST}`")
    return findings


def _gate_findings(gate: dict[str, Any]) -> list[str]:
    """What is wrong with how a gate turns the live check on."""
    findings = _command_findings(str(gate.get("command", "")))
    for key, want in (("job", "verify"), ("enforcement", "block"), ("placement", "writer"), ("floor", False)):
        if gate.get(key) != want:
            findings.append(f"{key} must be {want!r}, is {gate.get(key)!r}")
    return findings


def test_the_ruleset_gate_turns_the_live_check_on() -> None:
    """The variable the file reads is the one the gate sets, on the writer machine."""
    assert _gate_findings(_the_ruleset_gate()) == []


@pytest.mark.parametrize(
    ("key", "value"),
    [
        pytest.param("command", "RULESET_CHECK=1 python3 -m pytest tests/test_repo_settings.py -q", id="variable"),
        pytest.param("command", "python3 -m pytest tests/test_repo_settings.py -q", id="no-variable"),
        pytest.param(
            "command", f"{LIVE_ENV}=0 python3 -m pytest tests/test_repo_settings.py -q -rs", id="variable-off"
        ),
        pytest.param(
            "command",
            f'{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -rs -k "not master"',
            id="k-suffix",
        ),
        pytest.param(
            "command",
            f"{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -rs --deselect {LIVE_TEST}",
            id="deselect",
        ),
        pytest.param(
            "command",
            f"{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -rs --deselect tests/test_repo_settings.py",
            id="deselect-the-file",
        ),
        pytest.param(
            "command",
            f'{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -rs -m "no_such_marker"',
            id="marker",
        ),
        pytest.param(
            "command",
            f"{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -rs --collect-only",
            id="collect-only",
        ),
        pytest.param("command", f"{LIVE_ENV}=1 python3 -m pytest tests/test_ci.py -q -rs", id="another-file"),
        pytest.param(
            "command",
            f"{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py::test_todays_ruleset_holds -q -rs",
            id="another-test",
        ),
        pytest.param(
            "command", f"{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -rs || true", id="swallowed-exit"
        ),
        pytest.param(
            "command",
            f"""PYTEST_ADDOPTS='-k "not master"' {LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -rs""",
            id="addopts-in-front",
        ),
        pytest.param(
            "command", f"{LIVE_ENV}=1 python -m pytest tests/test_repo_settings.py -q -rs", id="another-interpreter"
        ),
        pytest.param("placement", "both", id="placement"),
        pytest.param("enforcement", "report", id="enforcement"),
        pytest.param("job", "drift", id="job"),
        pytest.param("floor", True, id="floor"),
    ],
)
def test_the_ruleset_gate_check_goes_red_when_the_gate_drifts(key: str, value: Any) -> None:
    gate = copy.deepcopy(_the_ruleset_gate())
    gate[key] = value
    assert _gate_findings(gate)


@pytest.mark.parametrize(
    "command",
    [
        pytest.param(f"{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -rs", id="the-gate-as-it-is"),
        pytest.param(f"{LIVE_ENV}=1 python3 -m pytest {LIVE_TEST} -q", id="the-live-test-alone"),
        pytest.param(f"{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -k master", id="selected-by-name"),
        pytest.param(f"{LIVE_ENV}=1 python3 -m pytest tests -q -x", id="the-whole-suite"),
    ],
)
def test_the_gate_command_may_run_the_live_test_in_other_ways(command: str) -> None:
    """The tie asks whether the live test runs, not whether the words are the usual ones."""
    assert _command_findings(command) == []


@pytest.mark.parametrize(
    "tail", ["|| true", "; true", "&& true", "| tee /dev/null", "> /dev/null", "$(true)", "`true`"]
)
def test_the_gate_command_goes_red_when_it_chains_or_redirects(tail: str) -> None:
    """The live test would run, but a trailing `|| true` swallows its exit code: that is named, not a side effect."""
    findings = _command_findings(f"{LIVE_ENV}=1 python3 -m pytest tests/test_repo_settings.py -q -rs {tail}")
    assert any("must not chain" in f for f in findings), findings


# --------------------------------------------------------------------------
# RB-M7 — the owners file covers every decision path with an entry of its own
# --------------------------------------------------------------------------
#
# A decision path is a `provenance.yaml` prefix whose `allowed` classes are exactly
# `[human-decided]`. Its own entry is a CODEOWNERS pattern for the same root-anchored
# paths; a catch-all names nobody for a path. GitHub uses the first file of
# `.github/`, the root, `docs/`, and the last matching pattern of a path wins, so
# the check reads that file and that order. It reads local files only; the roster
# is the non-null `handle`s under `roles:` of the local `provenance.yaml`, so an
# instance with other owners passes with its own handles (bead coding-harness-5ane.25).

CODEOWNERS_LOCATIONS = (".github/CODEOWNERS", "CODEOWNERS", "docs/CODEOWNERS")


def _decision_paths_and_roster(root: Path) -> tuple[list[str], set[str], list[str]]:
    """`(decision path prefixes, roster handles in lower case, findings)` of the local map."""
    try:
        data = yaml.safe_load((root / "provenance.yaml").read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as error:
        return [], set(), [f"provenance.yaml could not be read or parsed: {error}"]
    if not isinstance(data, dict):
        return [], set(), ["provenance.yaml is not a mapping"]
    entries = data.get("paths")
    prefixes: list[str] = []
    for entry in entries if isinstance(entries, list) else []:
        if (
            isinstance(entry, dict)
            and isinstance(entry.get("prefix"), str)
            and entry["prefix"]
            and entry.get("allowed") == ["human-decided"]
        ):
            prefixes.append(entry["prefix"])
    roles = data.get("roles")
    roster = {
        role["handle"].lower()
        for role in (roles.values() if isinstance(roles, dict) else [])
        if isinstance(role, dict) and isinstance(role.get("handle"), str) and role["handle"].strip()
    }
    findings = []
    if not prefixes:
        findings.append("provenance.yaml names no decision path (allowed: [human-decided]); nothing is measured")
    if not roster:
        findings.append("provenance.yaml roles name no handle; no owner can be a roster owner")
    return prefixes, roster, findings


def _codeowners_file(root: Path) -> Path | None:
    """The file GitHub uses: the first that exists in `.github/`, the root, then `docs/`."""
    for location in CODEOWNERS_LOCATIONS:
        if (root / location).is_file():
            return root / location
    return None


def _codeowners_entries(text: str) -> list[tuple[str, list[str]]]:
    """`(pattern, owners)` per rule line in file order; comments are skipped.

    A pattern with brackets, a backslash escape or a leading `!` is one `_pattern_regex` cannot read: it fails closed.
    """
    entries = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        tokens = line.split()
        if any(char in tokens[0] for char in "[]\\") or tokens[0].startswith("!"):
            raise ValueError(f"unsupported CODEOWNERS pattern: {tokens[0]}")
        owners = []
        for token in tokens[1:]:
            if token.startswith("#"):
                break
            owners.append(token.lower())
        entries.append((tokens[0], owners))
    return entries


def _anchored(pattern: str) -> bool:
    return pattern.startswith("/") or "/" in pattern.rstrip("/")


@functools.cache
def _pattern_regex(pattern: str) -> re.Pattern[str]:
    """A CODEOWNERS pattern as a regular expression over a root-relative path."""
    body = pattern.lstrip("/")
    directory = body.endswith("/")
    body = body.rstrip("/")
    out = []
    index = 0
    while index < len(body):
        if body.startswith("**/", index):
            out.append("(?:.*/)?")
            index += 3
        elif body.startswith("**", index):
            out.append(".*")
            index += 2
        elif body[index] == "*":
            out.append("[^/]*")
            index += 1
        elif body[index] == "?":
            out.append("[^/]")
            index += 1
        else:
            out.append(re.escape(body[index]))
            index += 1
    start = "" if _anchored(pattern) else "(?:.*/)?"
    tail = "/.*" if directory else "(?:/.*)?"
    return re.compile(f"^{start}{''.join(out)}{tail}$")


def _is_own_entry(pattern: str, prefix: str) -> bool:
    """Does the pattern cover exactly the root-anchored paths of the decision path `prefix`?"""
    if not _anchored(pattern):
        return False
    body = pattern.lstrip("/")
    base = prefix.rstrip("/")
    if prefix.endswith("/"):
        return body in {base, base + "/", base + "/**"}
    return body == base


def _files_below(root: Path, prefix: str) -> list[str]:
    """Root-relative files plus direct and nested probes for a directory."""
    if not prefix.endswith("/"):
        return [prefix]
    files = [prefix + name for name in ("codeowners-probe.md", "codeowners-probe.yaml", "nested/codeowners-probe.md")]
    base = root / prefix
    if base.is_dir():
        files.extend(
            str(path.relative_to(root)).replace(os.sep, "/") for path in sorted(base.rglob("*")) if path.is_file()
        )
    return files


def _candidate_inside(pattern: str, prefix: str) -> str | None:
    """A concrete path inside the directory `prefix` that `pattern` would match, or None.

    Wildcard segments are filled with the decision path's own segments where they line up,
    and with a placeholder below it, so a later line such as `/docs/*/*.rst` is caught for a
    file that does not exist yet (phase-6 rows R-1 of rounds 1 and 2).
    """
    body = pattern.lstrip("/")
    base = [part for part in prefix.rstrip("/").split("/") if part]
    segments = [part for part in body.split("/") if part]
    built: list[str] = []
    for index, segment in enumerate(segments):
        if segment == "**":
            built.extend(base[len(built) :] or ["x"])
            continue
        if index < len(base) and fnmatch.fnmatchcase(base[index], segment):
            built.append(base[index])
        else:
            built.append(segment.replace("**", "x").replace("*", "x").replace("?", "x"))
    if body.endswith("/") or len(built) <= len(base):
        built.append("x.md")
    leaf = (segments[-1] if segments else "x").replace("**", "x").replace("*", "x").replace("?", "x")
    # The aligned path, and the pattern's last segment directly in and one level below the
    # decision path: an unanchored pattern such as `*.rst` matches at any depth.
    for candidate in ("/".join(built), prefix + leaf, prefix + "x/" + leaf):
        if candidate.startswith(prefix) and _pattern_regex(pattern).match(candidate):
            return candidate
    return None


def codeowners_findings(root: Path) -> list[str]:
    """What fails RB-M7 in `root`; empty only when every decision path is covered by an effective own entry."""
    prefixes, roster, findings = _decision_paths_and_roster(root)
    if findings:
        return findings
    source = _codeowners_file(root)
    if source is None:
        return [f"no CODEOWNERS file in {', '.join(CODEOWNERS_LOCATIONS)}"]
    try:
        entries = _codeowners_entries(source.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError) as error:
        return [f"{source.relative_to(root)} could not be read or parsed: {error}"]
    for prefix in prefixes:
        own = [(p, owners) for p, owners in entries if _is_own_entry(p, prefix)]
        if not own:
            findings.append(f"{prefix}: no entry of its own in {source.relative_to(root)}")
            continue
        named = {o for o in own[-1][1] if o in roster}
        if not named:
            findings.append(f"{prefix}: its own entry names no roster owner")
            continue
        own_index = max(i for i, (p, _) in enumerate(entries) if _is_own_entry(p, prefix))
        later_inside = [
            candidate
            for pattern, owners in entries[own_index + 1 :]
            if prefix.endswith("/") and not named & set(owners)
            for candidate in [_candidate_inside(pattern, prefix)]
            if candidate is not None
        ]
        if later_inside:
            # A later line for a path inside the decision path, even one no file has yet
            # (a future ADR), would take it from the owner once the file exists.
            findings.append(f"{later_inside[0]}: a later entry takes {', '.join(sorted(named))} away from {prefix}")
            continue
        for file in _files_below(root, prefix):
            effective: list[str] = []
            for pattern, owners in entries:
                if _pattern_regex(pattern).match(file):
                    effective = owners
            if not named & set(effective):
                findings.append(f"{file}: a later entry takes {', '.join(sorted(named))} away from {prefix}")
                break
    return findings


def test_a_later_wildcard_line_reaching_into_a_decision_path_goes_red(tmp_path: Path) -> None:
    """Phase-6 round 2, row R-1: a wildcard line that would take a future file is caught; one outside is not."""
    root = _instance(tmp_path, "/docs/adr/ @owner\n/decisions/gates.yaml @owner\n/docs/*/*.rst @other\n")
    assert any("docs/adr/" in finding for finding in codeowners_findings(root)), codeowners_findings(root)
    (tmp_path / "outside").mkdir()
    outside = _instance(tmp_path / "outside", "/docs/adr/ @owner\n/decisions/gates.yaml @owner\n/tools/*.md @other\n")
    (tmp_path / "anywhere").mkdir()
    anywhere = _instance(tmp_path / "anywhere", "/docs/adr/ @owner\n/decisions/gates.yaml @owner\n*.rst @other\n")
    assert any("docs/adr/" in finding for finding in codeowners_findings(anywhere)), codeowners_findings(anywhere)
    assert codeowners_findings(outside) == []


def test_a_later_line_for_a_future_file_in_a_decision_path_goes_red(tmp_path: Path) -> None:
    """Phase-6 row R-1: a later line naming another owner for a file that does not exist yet is caught."""
    root = _instance(tmp_path, "/docs/adr/ @owner\n/decisions/gates.yaml @owner\n/docs/adr/future.md @other\n")
    findings = codeowners_findings(root)
    assert any("docs/adr/future.md" in finding for finding in findings), findings
    (tmp_path / "same").mkdir()
    same = _instance(tmp_path / "same", "/docs/adr/ @owner\n/decisions/gates.yaml @owner\n/docs/adr/future.md @owner\n")
    assert codeowners_findings(same) == []


def _instance(
    tmp_path: Path,
    codeowners: str | None,
    *,
    decision: tuple[str, ...] = ("docs/adr/", "decisions/gates.yaml"),
    roster: tuple[str | None, ...] = ("@owner",),
    location: str = ".github/CODEOWNERS",
    allowed: Any = ("human-decided",),
) -> Path:
    """A throwaway instance: a local `provenance.yaml`, the files below its decision paths, an owners file."""
    paths: list[dict[str, Any]] = []
    for prefix in decision:
        entry: dict[str, Any] = {"prefix": prefix}
        if allowed is not None:
            entry["allowed"] = list(allowed) if isinstance(allowed, tuple) else allowed
        paths.append(entry)
    paths.append({"prefix": "docs/", "allowed": ["human-written"]})
    roles = {f"role-{i}": {"handle": handle} for i, handle in enumerate(roster)}
    (tmp_path / "provenance.yaml").write_text(yaml.safe_dump({"paths": paths, "roles": roles}), encoding="utf-8")
    for prefix in decision:
        target = tmp_path / prefix
        if prefix.endswith("/"):
            (target / "sub").mkdir(parents=True, exist_ok=True)
            (target / "sub" / "0001-x.md").write_text("x", encoding="utf-8")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("x", encoding="utf-8")
    if codeowners is not None:
        (tmp_path / location).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / location).write_text(codeowners, encoding="utf-8")
    return tmp_path


_FULL = "* @owner\n/docs/adr/ @owner\n/decisions/gates.yaml @owner\n"


def test_codeowners_covers_every_human_decided_path() -> None:
    """RB-M7 on this repository: every decision path has an own, effective entry with a roster owner."""
    findings = codeowners_findings(REPO_ROOT)
    assert not findings, "\n".join(findings)


def test_codeowners_equivalent_patterns_and_roster(tmp_path: Path) -> None:
    """Equivalent root-anchored patterns, several owners and trailing comments cover; an unknown owner does not."""
    for text in (
        "/docs/adr/ @owner\n/decisions/gates.yaml @owner\n",
        "docs/adr/ @owner\ndecisions/gates.yaml @owner\n",
        "/docs/adr/** @owner\n/decisions/gates.yaml @owner\n",
        "/docs/adr @owner\n/decisions/gates.yaml @owner\n",
        "/docs/adr/ @other @owner # decisions\n/decisions/gates.yaml @Owner # case\n",
    ):
        assert codeowners_findings(_instance(tmp_path, text)) == [], text
    unknown = "/docs/adr/ @stranger\n/decisions/gates.yaml @owner\n"
    findings = codeowners_findings(_instance(tmp_path, unknown))
    assert findings == ["docs/adr/: its own entry names no roster owner"]
    assert codeowners_findings(_instance(tmp_path, "/docs/adr/* @owner\n/decisions/gates.yaml @owner\n"))


def test_codeowners_later_override_goes_red(tmp_path: Path) -> None:
    """A later pattern that takes the own entry's owner away fails; one that keeps the owner passes."""
    taken = _FULL + "/docs/adr/sub/0001-x.md @other\n"
    assert any("takes" in f for f in codeowners_findings(_instance(tmp_path, taken)))
    broad = _FULL + "*.md @other\n"
    assert any("takes" in f for f in codeowners_findings(_instance(tmp_path, broad)))
    for extension in ("md", "yaml"):
        shallow = _FULL + f"/docs/adr/*.{extension} @other\n"
        assert any("takes" in f for f in codeowners_findings(_instance(tmp_path, shallow)))
    kept = _FULL + "/docs/adr/sub/0001-x.md @other @owner\n"
    assert codeowners_findings(_instance(tmp_path, kept)) == []


@pytest.mark.parametrize(
    "line",
    ["docs/adr/[0-9]*.md @other", "[Section]", "docs/adr/a\\ b.md @other", "!docs/adr/ @other"],
    ids=["range", "leading-bracket", "escape", "negation"],
)
def test_codeowners_unreadable_pattern_goes_red(tmp_path: Path, line: str) -> None:
    """A pattern the check cannot read is a finding, never a silently skipped line."""
    findings = codeowners_findings(_instance(tmp_path, f"{_FULL}{line}\n"))
    assert findings == [
        f".github/CODEOWNERS could not be read or parsed: unsupported CODEOWNERS pattern: {line.split()[0]}"
    ]


def test_codeowners_missing_entry_goes_red(tmp_path: Path) -> None:
    """A catch-all does not stand in for an own entry."""
    findings = codeowners_findings(_instance(tmp_path, "* @owner\n/docs/adr/ @owner\n"))
    assert findings == ["decisions/gates.yaml: no entry of its own in .github/CODEOWNERS"]
    assert codeowners_findings(_instance(tmp_path, "* @owner\n"))


def test_codeowners_new_decision_path_goes_red(tmp_path: Path) -> None:
    """A prefix added to the decision paths without an own entry fails."""
    root = _instance(tmp_path, _FULL, decision=("docs/adr/", "decisions/gates.yaml", "decisions/new.yaml"))
    assert codeowners_findings(root) == ["decisions/new.yaml: no entry of its own in .github/CODEOWNERS"]


def test_codeowners_missing_file_goes_red(tmp_path: Path) -> None:
    findings = codeowners_findings(_instance(tmp_path, None))
    assert len(findings) == 1
    assert findings[0].startswith("no CODEOWNERS file")


def test_codeowners_file_precedence(tmp_path: Path) -> None:
    """The first of `.github/`, the root, `docs/` decides; a lower one never does."""
    root = _instance(tmp_path, "/docs/adr/ @stranger\n", location=".github/CODEOWNERS")
    (root / "CODEOWNERS").write_text(_FULL, encoding="utf-8")
    (root / "docs" / "CODEOWNERS").write_text(_FULL, encoding="utf-8")
    assert codeowners_findings(root)  # the bad .github file wins over the good ones
    (root / ".github" / "CODEOWNERS").unlink()
    assert codeowners_findings(root) == []  # now the root file wins
    (root / "CODEOWNERS").write_text("/docs/adr/ @stranger\n", encoding="utf-8")
    assert codeowners_findings(root)  # the bad root file wins over the good docs file
    (root / "CODEOWNERS").unlink()
    assert codeowners_findings(root) == []


@pytest.mark.parametrize(
    "allowed",
    [None, "human-decided", ["human-decided", "human-written"], [], {"human-decided": True}],
    ids=["missing", "string", "mixed", "empty", "reshaped"],
)
def test_codeowners_empty_or_malformed_decision_paths_go_red(tmp_path: Path, allowed: Any) -> None:
    """No decision path, however it came about, is not a pass."""
    root = _instance(tmp_path, _FULL, allowed=allowed)
    findings = codeowners_findings(root)
    assert findings
    assert "names no decision path" in findings[0]
    (root / "provenance.yaml").write_text("paths: [", encoding="utf-8")
    assert codeowners_findings(root)


def test_codeowners_empty_roster_goes_red(tmp_path: Path) -> None:
    root = _instance(tmp_path, _FULL, roster=(None, ""))
    assert codeowners_findings(root) == ["provenance.yaml roles name no handle; no owner can be a roster owner"]
    assert codeowners_findings(_instance(tmp_path, _FULL, roster=("@owner",))) == []


def test_codeowners_malformed_map_reports_cause(tmp_path: Path) -> None:
    root = _instance(tmp_path, _FULL)
    (root / "provenance.yaml").write_text("paths: [", encoding="utf-8")
    finding = codeowners_findings(root)[0]
    assert "could not be read or parsed" in finding
    assert "line 1" in finding


# RB-P4: real identities and assistant trailers on new decision-path commits
# (spec commit-identity, bead coding-harness-5ane.21). The window, the reader
# and the planted-fault evidence share one path: `history_findings`, the same
# function the reserved live test calls — the evidence never bypasses the live
# reader (criterion 12).
# --------------------------------------------------------------------------

sys.path.insert(0, str(REPO_ROOT / "scripts"))
import adoption  # noqa: E402

ENFORCER_TEST = "test_recent_commits_carry_a_real_identity_and_trailers"
RUNNER_NAME = "stage2-runner"
RUNNER_EMAIL = "stage2-runner@invalid"
RUNNER_IDENTITY = f"{RUNNER_NAME} <{RUNNER_EMAIL}>"
ROSTER_NAME = "Maintainer Example"
ROSTER_EMAIL = "maintainer.example@invalid"
ROSTER_IDENTITY = f"{ROSTER_NAME} <{ROSTER_EMAIL}>"
OTHER_IDENTITY = "Erika Muster <erika.muster@invalid>"
# The committer GitHub writes on a squash or rebase merge in its web interface (review row L1-20).
WEB_MERGE_COMMITTER_EMAIL = "noreply@github.com"
WEB_MERGE_COMMITTER = f"GitHub <{WEB_MERGE_COMMITTER_EMAIL}>"
# The accepted assistant trailer keys (answer 6), case-folded: git compares keys without case.
ACCEPTED_TRAILER_KEYS = frozenset({"co-authored-by", "assisted-by"})
GIT_TIMEOUT_SECONDS = 60
# The overrides every history read carries (review row L2-7). `-c` outranks every
# configuration level, so neither the developer's nor the repository's own settings bend
# the output this reader parses: no signature block beside the fields, no quoted or
# wrapped path, a root commit's files listed. The global configuration itself is not
# scrubbed, because a CI checkout may need its `safe.directory` entry to read at all.
READ_OVERRIDES = (
    "-c",
    "core.quotePath=false",
    "-c",
    "log.showSignature=false",
    "-c",
    "log.showRoot=true",
    "-c",
    "color.ui=never",
    "-c",
    "diff.relative=false",
)
# One record per commit in one `git log` pass (review row L2-8): the markers are control
# characters a commit's sha, identities and message do not carry; a record that does not
# parse is a fault, never a narrower window.
RECORD_START = "\x01"
FIELD_BREAK = "\x02"
HEADER_END = "\x03"
WINDOW_FORMAT = "--format=%x01%H%x02%at%x02%an <%ae>%x02%cn <%ce>%x02%B%x03"


class CommitIdentityFault(Exception):
    """The history or its trailers cannot be read. A skip would hide an unread window."""


@dataclass(frozen=True)
class Commit:
    """One in-scope candidate: both claimed identities, the message, and its sha."""

    sha: str
    author: str
    committer: str
    message: str


def _git_done(
    root: Path,
    *args: str,
    allow: dict[int, str] | None = None,
    env: dict[str, str] | None = None,
    stdin: str | None = None,
) -> subprocess.CompletedProcess[str]:
    """One git call, kept whole: the caller reads the exit code when silence is ambiguous.

    The same fail-closed shape as the runner's own `run_git`: an answer the code was not
    allowed to give raises `CommitIdentityFault` — an unreadable history is never a
    result (spec criterion 9).
    """
    verb = _verb(args)
    try:
        done = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
            env={**(os.environ if env is None else env), "LC_ALL": "C"},
            input=stdin,
            timeout=GIT_TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired as error:
        # A git call that never answers left the window unread: a named fault, never a
        # bare `TimeoutExpired` beside the file's own rule (criterion 9, review row L2-8).
        raise CommitIdentityFault(f"git {verb} did not answer within {GIT_TIMEOUT_SECONDS} s") from error
    except OSError as error:
        raise CommitIdentityFault(f"git {verb} could not be started: {error}") from error
    if done.returncode != 0 and (allow is None or done.returncode not in allow):
        raise CommitIdentityFault(f"git {verb} failed (exit {done.returncode}): {done.stderr.strip()}")
    return done


def _verb(args: tuple[str, ...]) -> str:
    """The git subcommand among `args`, past any `-c key=value` overrides, for a fault's message."""
    index = 0
    while index < len(args) and args[index] == "-c":
        index += 2
    return args[index] if index < len(args) else "?"


def _git(root: Path, *args: str, **kwargs: Any) -> str:
    """The stdout of one git call whose exit code the caller does not need to read."""
    return _git_done(root, *args, **kwargs).stdout


def _trailers(root: Path, message: str) -> list[str]:
    """The message's trailers, read the way the runner reads its own records.

    `git interpret-trailers --parse` is the reading path the bead trailer uses; its
    configuration is scrubbed, so no local trailer template can bend the parse. A fault
    here raises; an empty list is a result, an unreadable message is not.
    """
    scrubbed = {
        **os.environ,
        "GIT_CONFIG_SYSTEM": os.devnull,
        "GIT_CONFIG_GLOBAL": os.devnull,
        "GIT_CEILING_DIRECTORIES": str(root),
    }
    parsed = _git(root, "interpret-trailers", "--parse", stdin=message, env=scrubbed)
    return [line for line in parsed.splitlines() if line]


def email_of(identity: str) -> str:
    """The address inside `Name <address>`, or the whole string when no brackets stand (S-14)."""
    found = re.search(r"<([^>]*)>", identity)
    return (found.group(1) if found else identity).strip().casefold()


def _parts(identity: str) -> tuple[str, str]:
    """The name and the address inside `Name <address>`, for planting a commit under it."""
    name, _, rest = identity.partition(" <")
    return name, rest.rstrip(">")


def window_skips(root: Path, anchor: str) -> str | None:
    """The named reason the window cannot be checked, or None when it can (criteria 7 and 8).

    A shallow clone has no complete history to check (the maintainer's answer of
    2026-12-02, point 1). An anchor outside this history is a missing window, not a
    fault: nothing is checked until main is merged in (decisions.md#Q-2, S-18).
    """
    if _git(root, "rev-parse", "--is-shallow-repository").strip() == "true":
        return "the repository is a shallow clone; its history is incomplete, so the window is not checked"
    # An anchor that names no commit here (a typo in a receiving repository's record, or a
    # commit this clone never fetched) is a named skip, not a git fault (review row L1-16);
    # this repository's CI demands separately that its own anchor resolves (criterion 14).
    resolved = _git(root, "rev-parse", "--verify", "--quiet", f"{anchor}^{{commit}}", allow={1: ""}).strip()
    if not resolved:
        return f"the anchor {anchor[:12]} names no commit in this history; nothing is checked until main is merged in"
    probe = _git_done(root, "merge-base", "--is-ancestor", resolved, "HEAD", allow={1: ""})
    if probe.returncode != 0:
        return f"the anchor {anchor[:12]} is not an ancestor of HEAD; nothing is checked until main is merged in"
    return None


def provenance_map(root: Path) -> dict[str, Any]:
    """The roster and its paths, read live (the maintainer's answer of 2026-12-02, point 2).

    An unreadable map is a fault, not an empty roster: an empty roster would reject
    every commit, a fault names the reading that failed.
    """
    try:
        text = (root / "provenance.yaml").read_text(encoding="utf-8")
    except OSError as exc:
        raise CommitIdentityFault(f"provenance.yaml cannot be read ({exc})") from None
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        raise CommitIdentityFault(f"provenance.yaml is not valid YAML ({' '.join(str(exc).split())})") from None
    if not isinstance(data, dict):
        raise CommitIdentityFault("provenance.yaml is not a YAML mapping")
    return data


def human_decided_prefixes(provenance: dict[str, Any]) -> list[str]:
    """The prefixes whose only allowed class is `human-decided` (answer 2).

    A malformed map is a fault, never a narrower set (review rows L1-5, L1-14): no `paths:`
    list, an entry that is no mapping, a missing or empty `prefix`, an `allowed` that is no
    list of class names — each raises `CommitIdentityFault`, and so does a map that names no
    decision path at all, which would otherwise read as an empty, clean window.
    """
    entries = provenance.get("paths")
    if not isinstance(entries, list) or not entries:
        raise CommitIdentityFault("provenance.yaml holds no `paths:` list to read the decision paths from")
    prefixes: list[str] = []
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise CommitIdentityFault(f"provenance.yaml `paths:` entry {index} is not a mapping: {entry!r}")
        prefix = entry.get("prefix")
        if not isinstance(prefix, str) or not prefix.strip():
            raise CommitIdentityFault(f"provenance.yaml `paths:` entry {index} names no `prefix`: {entry!r}")
        allowed = entry.get("allowed")
        if not isinstance(allowed, list) or not allowed or not all(isinstance(c, str) for c in allowed):
            raise CommitIdentityFault(f"provenance.yaml `paths:` entry {prefix!r} has no `allowed:` list of classes")
        if set(allowed) == {"human-decided"}:
            prefixes.append(prefix)
    if not prefixes:
        raise CommitIdentityFault("provenance.yaml names no path whose only allowed class is human-decided")
    return prefixes


def under_prefix(path: str, prefix: str) -> bool:
    """Whether `path` lies under `prefix`, at a path boundary and in git's exact case (review row L1-7).

    A prefix with a trailing `/` is a directory; one without names a file or a directory, so
    `docs/adr` holds `docs/adr` and `docs/adr/x.md`, never `docs/address.md`.
    """
    if prefix.endswith("/"):
        return path.startswith(prefix)
    return path == prefix or path.startswith(prefix + "/")


def roster_emails(provenance: dict[str, Any]) -> set[str]:
    """The roster's addresses (S-14: the email decides; a listed name with another address fails).

    `roles:` carries each role's identities as one list of handles and addresses; only
    the strings holding an `@` are addresses.
    """
    roles = provenance.get("roles")
    if not isinstance(roles, dict):
        raise CommitIdentityFault("provenance.yaml holds no `roles:` mapping to read the roster from")
    emails: set[str] = set()
    for role in roles.values():
        if not isinstance(role, dict):
            continue
        for identity in role.get("identities") or []:
            if isinstance(identity, str) and "@" in identity:
                emails.add(identity.strip().casefold())
    return emails


def allowed_emails(provenance: dict[str, Any]) -> set[str]:
    """The roster's addresses plus the explicitly permitted runner address (answer 5)."""
    return {*roster_emails(provenance), RUNNER_EMAIL}


def in_scope_commits(root: Path, anchor: str, day: date, prefixes: list[str]) -> list[Commit]:
    """The window's commits: after the anchor, no merges, touching a decision path (answers 1-3).

    A commit authored before 00:00 UTC on the anchor's `day` is outside the window, however
    it came into `anchor..HEAD`; the date filter runs on records already read and counted.

    `--no-renames` counts a moved file at its old and its new path (S-29); `log.showRoot`
    lists the files of a window that starts at the repository's first commit; `-z` hands
    the paths over unquoted, whatever their letters (review row L2-7). The window is read
    in one `git log` pass (review row L2-8), and the records it yields are counted against
    `git rev-list`: a record that does not parse, or a count that differs, is a fault.
    """
    span = f"{anchor}..HEAD"
    listing = _git(
        root,
        *READ_OVERRIDES,
        "log",
        "--no-merges",
        "--no-renames",
        "--no-color",
        "--name-only",
        "-z",
        WINDOW_FORMAT,
        span,
    )
    counted = _git(root, "rev-list", "--no-merges", "--count", span).strip()
    if not counted.isdigit():
        raise CommitIdentityFault(f"git rev-list counted no number of commits in {span}: {counted!r}")
    chunks = listing.split(RECORD_START)
    if chunks[0].strip("\n\0"):
        raise CommitIdentityFault(f"the window's log begins outside a record: {chunks[0][:80]!r}")
    commits: list[Commit] = []
    boundary = adoption.anchor_boundary(day)
    for chunk in chunks[1:]:
        header, ended, tail = chunk.partition(HEADER_END)
        fields = header.split(FIELD_BREAK, 4)
        if not ended or len(fields) != 5 or not all(fields[:4]) or not re.fullmatch(r"-?[0-9]+", fields[1]):
            raise CommitIdentityFault(f"a record of the window cannot be read: {header[:80]!r}")
        sha, authored, author, committer, message = fields
        touched = [name for name in (part.lstrip("\n") for part in tail.split("\0")) if name]
        decided = any(under_prefix(name, prefix) for prefix in prefixes for name in touched)
        if decided and int(authored) >= boundary:
            commits.append(Commit(sha=sha, author=author, committer=committer, message=message))
    if len(chunks) - 1 != int(counted):
        raise CommitIdentityFault(
            f"the window's log holds {len(chunks) - 1} records where git counts {counted} commits in {span}"
        )
    return commits


def committer_allowed(commit: Commit, allowed: set[str]) -> bool:
    """Whether the commit's committer identity is allowed.

    An allowed address passes. The hosting service's web-merge committer passes only beside an
    allowed author: a squash or rebase merge in the web interface writes it as the committer and
    keeps the author, so the commit is judged by its author (review row L1-20) — never on its own.
    """
    committer = email_of(commit.committer)
    if committer in allowed:
        return True
    return committer == WEB_MERGE_COMMITTER_EMAIL and email_of(commit.author) in allowed


def identity_findings(commit: Commit, allowed: set[str]) -> list[str]:
    """A commit's identity findings: both claimed identities must be allowed (criteria 2, 4 and 5)."""
    findings: list[str] = []
    if email_of(commit.author) not in allowed:
        findings.append(
            f"{commit.sha[:12]}: author identity {commit.author} is outside the roster and the runner permit"
        )
    if not committer_allowed(commit, allowed):
        findings.append(
            f"{commit.sha[:12]}: committer identity {commit.committer} is outside the roster and the runner permit"
        )
    return findings


def attribution_findings(root: Path, commit: Commit, allowed: set[str]) -> list[str]:
    """A commit's attribution findings: the runner alone must carry an accepted trailer (criteria 3-5).

    The obligation follows the identity (S-16, reading A): author or committer under the
    runner address demands a trailer, and either accepted key satisfies it (S-15,
    reading A — the key counts, its value is not judged). Assistance is not inferred
    from an absent trailer on a roster commit (a non-goal).
    """
    claimed = (email_of(commit.author), email_of(commit.committer))
    if RUNNER_EMAIL not in claimed:
        return []
    if identity_findings(commit, allowed):
        return []  # an identity finding already rejects this commit; a trailer would not save it
    # Git matches trailer keys without regard to case, so `Co-authored-by:` and `Assisted-By:`
    # are the accepted trailers too (review rows L1-15, L1-23).
    keys = {line.split(":", 1)[0].strip().casefold() for line in _trailers(root, commit.message) if ":" in line}
    if not (ACCEPTED_TRAILER_KEYS & keys):
        return [f"{commit.sha[:12]}: a runner commit carries no assistant trailer (Co-Authored-By or Assisted-by)"]
    return []


def commit_findings(root: Path, commit: Commit, allowed: set[str]) -> list[str]:
    """One in-scope commit's findings: identity first, then attribution (criteria 2-5)."""
    return [*identity_findings(commit, allowed), *attribution_findings(root, commit, allowed)]


def history_findings(root: Path) -> tuple[str | None, list[str]]:
    """The window's findings, or the named reason it is not checked (criteria 1-9).

    The reason is the reserved live test's skip: no anchor configured (a kit probe and
    a receiving repository before their maintainer records one, S-17), an anchor
    outside this history, a shallow clone, an empty window (S-28 — an empty set is no
    result, RB-G7). An unreadable window raises `CommitIdentityFault` instead: a git
    fault is never a result (criterion 9). A date mismatch raises `NotRecorded`.
    """
    record = adoption.commit_identity_anchor(root)
    if record.commit is None:
        return record.reason, []
    not_checkable = window_skips(root, record.commit)
    if not_checkable is not None:
        return not_checkable, []
    try:
        date_fault = adoption.anchor_day_fault(root, record.commit, record.day)
    except adoption.NotRecorded as exc:
        raise CommitIdentityFault(str(exc)) from exc
    if date_fault is not None:
        raise adoption.NotRecorded(date_fault)
    provenance = provenance_map(root)
    commits = in_scope_commits(root, record.commit, record.day, human_decided_prefixes(provenance))
    if not commits:
        return "no commit after the anchor in its dated window touches a decision path; an empty set is no result", []
    allowed = allowed_emails(provenance)
    findings: list[str] = []
    for commit in commits:
        findings.extend(commit_findings(root, commit, allowed))
    return None, findings


def ci_anchor_findings(root: Path) -> list[str]:
    """The demand this repository's CI alone makes: its configured anchor must resolve (S-18).

    The history check skips while no anchor stands — a probe and a receiving repository
    stay green — so this repository needs the counterpart (criterion 14): here the anchor
    must stand and resolve. A missing key, a key that names no commit, an unresolvable
    anchor, and a mismatched anchor date are each a finding (review row L1-11: a demand that
    sleeps while the key is missing lets the blocking check vanish unnoticed). The function
    travels with this file (`mechanismus`); its application to this repository's own record
    stands in `tests/test_this_repository_adoption.py`, which does not travel (manifest:
    bestand, S-26 as corrected by review row L2-4). Only the checked-out record counts: a
    branch whose own record drops the key is a finding even where `main` still names one
    (review row L2-5).
    """
    try:
        record = adoption.commit_identity_anchor(root, checkout_only=True)
    except adoption.NotRecorded as exc:
        return [str(exc)]
    if record.commit is None:
        return [f"{record.reason} — this repository's window cannot resolve, so the identity check never runs"]
    resolved = _git(
        root,
        "rev-parse",
        "--verify",
        "--quiet",
        f"{record.commit}^{{commit}}",
        allow={1: ""},
    ).strip()
    if not resolved:
        return [f"the configured anchor {record.commit[:12]} cannot be resolved; the window would never check"]
    date_fault = adoption.anchor_day_fault(root, resolved, record.day)
    return [] if date_fault is None else [date_fault]


def rule_split_findings(text: str, enforcers: str) -> list[str]:
    """The rule set's RB-P4 split, read against criteria 10 and 11.

    The checked row names the enforcer and blocks at level 4; a remaining row keeps
    the ramp registered at level 2, the rule's existing level (S-22). When no row
    names the enforcer, the single finding says so, and it is red like every other
    finding (review row L1-13). An enforcer that does not exist in the test file is
    named too (criterion 10: the rule names no existing enforcer).
    """
    rows = [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in text.splitlines()
        if line.lstrip().startswith(("| **RB-P4", "| **RB-P6"))
    ]
    checked = [row for row in rows if ENFORCER_TEST in " ".join(row)]
    if not checked:
        return ["the rule set names no RB-P4 row with the enforcer; the checked scope has no blocking rule"]
    findings: list[str] = []
    for row in checked:
        level = row[2] if len(row) > 2 else ""
        if level != "4":
            summary = " | ".join(row)
            findings.append(f"the checked row blocks at level {level or '?'}, not at the blocking level 4: {summary}")
        if any("Ramp:commit-identity" in cell for cell in row):
            findings.append("the checked row still points at the ramp; the ramp belongs to the unchecked remainder")
    if not re.search(rf"^def {re.escape(ENFORCER_TEST)}\(", enforcers, re.MULTILINE):
        findings.append(f"the named enforcer does not exist: tests/test_repo_settings.py has no def {ENFORCER_TEST}(")
    remainder = [row for row in rows if row not in checked]
    keepers = [row for row in remainder if any("Ramp:commit-identity" in cell for cell in row)]
    if not keepers:
        findings.append("no remaining row (RB-P6) keeps the ramp registered for the unchecked scope (criterion 11)")
    elif not any(len(row) > 2 and row[2] == "2" for row in keepers):
        findings.append("the row keeping the ramp is not the remainder at the rule's existing level 2 (criterion 11)")
    return findings


def _drop_object(root: Path, sha: str) -> None:
    """One loose object, gone: the next read of it fails the way a damaged history does."""
    loose = root / ".git" / "objects" / sha[:2] / sha[2:]
    loose.unlink()


def _anchor_day(root: Path, anchor: str) -> str:
    """The UTC day `anchor` was committed on; a fixed day for an anchor no object answers."""
    resolved = _git(root, "rev-parse", "--verify", "--quiet", f"{anchor}^{{commit}}", allow={1: ""}).strip()
    if not resolved:
        return "2026-12-05"
    instant = _git(root, *READ_OVERRIDES, "log", "-1", "--format=%ct", resolved, "--")
    return datetime.fromtimestamp(int(instant.strip()), tz=UTC).date().isoformat()


def _record_anchor(root: Path, anchor: str) -> None:
    """The anchor, recorded the way a receiving repository records it — in one place (criterion 15)."""
    record = root / "decisions" / "adoption.yaml"
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text(
        "schema_version: 1\n"
        "adopted:\n"
        "  interview-minimums: 2026-10-08\n"
        "commit_identity_anchor:\n"
        f"  commit: {anchor}\n"
        f"  date: {_anchor_day(root, anchor)}\n",
        encoding="utf-8",
    )


def _plant(
    root: Path,
    relative: str,
    message: str,
    *,
    author: str,
    committer: str,
    trailer: str | None = None,
) -> str:
    """One planted commit, recorded through the repository's own git; its sha comes back.

    The committer's identity goes through the commit's configuration, the author's
    through `--author`; an assistant trailer is appended the way the runner writes
    one below a message without trailers — its own final paragraph (criterion 13's shape).
    """
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"planted: {relative}\n", encoding="utf-8")
    _git(root, "add", "-A")
    full_message = message if trailer is None else f"{message}\n\n{trailer}"
    name, address = _parts(committer)
    _git(
        root,
        "-c",
        "commit.gpgsign=false",
        "-c",
        f"user.name={name}",
        "-c",
        f"user.email={address}",
        "commit",
        "--quiet",
        "--author",
        author,
        "-m",
        full_message,
    )
    return _git(root, "rev-parse", "HEAD").strip()


def _history_repo(
    tmp_path: Path,
    *,
    pre: list[tuple[str, str, str, str]] | None = None,
    decided_prefix: str = "decisions",
) -> tuple[Path, str]:
    """A repository with a roster, decision paths and a committed anchor; the window starts at its seed.

    The seed commit carries the roster and the paths. `pre` plants commits before the
    anchor stands, so the anchor reaches them and they stay outside the window
    (criterion 6): the anchor is the newest commit before the record commit, and the
    window begins after it. The record commit itself stays in the window under the
    roster identity: a hand-made commit on a decision path needs no trailer
    (criterion 4). `decided_prefix` names the prefix whose only allowed class is
    `human-decided`; a prefix the tree never touches keeps the window empty (criterion 8).
    """
    root = tmp_path / "history"
    root.mkdir(parents=True)
    _git(root, "init", "--quiet", "--initial-branch=main")
    _git(root, "config", "user.name", ROSTER_NAME)
    _git(root, "config", "user.email", ROSTER_EMAIL)
    (root / "provenance.yaml").write_text(
        "paths:\n"
        f"  - {{prefix: '{decided_prefix}/', allowed: [human-decided]}}\n"
        "  - {prefix: 'src/', allowed: [agent, human]}\n"
        "roles:\n"
        "  framework-architect:\n"
        "    handle: '@maintainer'\n"
        "    identities:\n"
        f"      - '{ROSTER_NAME}'\n"
        f"      - '{ROSTER_EMAIL}'\n",
        encoding="utf-8",
    )
    (root / "src").mkdir()
    (root / "src" / "seed.py").write_text("VALUE = 0\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "seed: roster and paths")
    for relative, message, author, committer in pre or []:
        _plant(root, relative, message, author=author, committer=committer)
    anchor = _git(root, "rev-parse", "HEAD").strip()
    _record_anchor(root, anchor)
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "record: the anchor stands")
    return root, anchor


def _adoption_tree(root: Path, *, anchor: str | None, drop: bool = False) -> Path:
    """A git repository whose adoption record stands committed; `anchor` says what it names.

    `anchor` of None names no key, the empty string names the key without a commit,
    `"seed"` names the repository's own seed commit, any other string stands verbatim
    (an unresolvable sha shows the resolution demand). `drop` rewrites the record
    without the key and commits the rewrite, so the tree holds a record that named the
    key before and names it no more. The record is committed, so the ever-declared
    probe (`git log -S`) has history to read.
    """
    root.mkdir(parents=True)
    _git(root, "init", "--quiet", "--initial-branch=main")
    _git(root, "config", "user.name", ROSTER_NAME)  # CI has no global identity
    _git(root, "config", "user.email", ROSTER_EMAIL)
    (root / "note.md").write_text("seed\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "seed")
    if anchor == "seed":
        anchor = _git(root, "rev-parse", "HEAD").strip()
    record = root / "decisions" / "adoption.yaml"
    record.parent.mkdir(parents=True)
    body = "schema_version: 1\nadopted:\n  interview-minimums: 2026-10-08\n"
    if anchor is not None:
        body += "commit_identity_anchor:\n"
        body += f"  commit: {anchor}\n  date: {_anchor_day(root, anchor)}\n" if anchor else "  date: 2026-12-05\n"
    record.write_text(body, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "record: the adoption record stands")
    if drop:
        record.write_text("schema_version: 1\nadopted:\n  interview-minimums: 2026-10-08\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "--quiet", "-m", "record: the anchor is gone")
    return root


def test_recent_commits_carry_a_real_identity_and_trailers() -> None:
    """Criterion 1: the reserved live check passes on the actual in-scope history.

    The window stands in `decisions/adoption.yaml` under `commit_identity_anchor`
    (decisions.md#Q-3); until the maintainer records the first anchor value the case
    skips with the record's own reason. Every skip names why the window is not
    checked; a git fault fails instead (criterion 9).
    """
    try:
        reason, findings = history_findings(REPO_ROOT)
    except (CommitIdentityFault, adoption.NotRecorded) as exc:
        pytest.fail(str(exc))
    if reason is not None:
        pytest.skip(reason)
    assert findings == [], "\n".join(findings)


def test_commit_identity_goes_red_on_a_planted_invalid_identity(tmp_path: Path) -> None:
    """Criterion 2, refuted by: a planted in-scope commit with an unrelated identity passes."""
    root, _ = _history_repo(tmp_path)
    sha = _plant(
        root,
        "decisions/rule.md",
        "decide: the rule moves",
        author=OTHER_IDENTITY,
        committer=OTHER_IDENTITY,
    )
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert any(sha[:12] in finding and "author identity" in finding for finding in findings), findings
    assert any(sha[:12] in finding and "committer identity" in finding for finding in findings), findings


def test_commit_attribution_goes_red_on_a_planted_missing_trailer(tmp_path: Path) -> None:
    """Criterion 3, refuted by: a planted runner commit with neither trailer passes."""
    root, _ = _history_repo(tmp_path)
    sha = _plant(
        root,
        "decisions/attempt.md",
        "runner: the attempt stands",
        author=RUNNER_IDENTITY,
        committer=RUNNER_IDENTITY,
    )
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert any(sha[:12] in finding and "no assistant trailer" in finding for finding in findings), findings
    assert not any(sha[:12] in finding and "outside the roster" in finding for finding in findings), findings
    # S-16, reading A: the runner as committer beside a roster author demands the trailer too.
    mixed = _plant(
        root,
        "decisions/mixed.md",
        "runner: the runner finished a hand-made commit",
        author=ROSTER_IDENTITY,
        committer=RUNNER_IDENTITY,
    )
    _, findings = history_findings(root)
    assert any(mixed[:12] in finding and "no assistant trailer" in finding for finding in findings), findings


def test_roster_commit_without_assistance_is_accepted(tmp_path: Path) -> None:
    """Criterion 4, refuted by: an unattributed hand-made roster commit fails."""
    root, _ = _history_repo(tmp_path)
    _plant(
        root,
        "decisions/note.md",
        "decide: written by hand",
        author=ROSTER_IDENTITY,
        committer=ROSTER_IDENTITY,
    )
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert findings == [], findings


def test_runner_commit_with_assistant_trailer_is_accepted(tmp_path: Path) -> None:
    """Criterion 5, refuted by: a runner commit with an accepted trailer is rejected."""
    root, _ = _history_repo(tmp_path)
    _plant(
        root,
        "decisions/first.md",
        "runner: the first attempt",
        author=RUNNER_IDENTITY,
        committer=RUNNER_IDENTITY,
        trailer="Assisted-by: stage2 glm-5.3-flash",
    )
    _plant(
        root,
        "decisions/second.md",
        "runner: the second attempt",
        author=ROSTER_IDENTITY,
        committer=RUNNER_IDENTITY,
        trailer="Co-Authored-By: claude-opus-5-5 <assistance@example.invalid>",
    )
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert findings == [], findings


def test_web_merge_committer_is_judged_by_its_author(tmp_path: Path) -> None:
    """Review row L1-20, refuted by: a web squash merge of a roster commit fails the check.

    A squash or rebase merge in GitHub's web interface is no merge commit: it keeps the
    author and writes `GitHub <noreply@github.com>` as the committer. Beside a roster author
    it passes; beside a foreign author the author is still rejected; and beside the runner
    as author the trailer is still demanded.
    """
    root, _ = _history_repo(tmp_path)
    _plant(
        root,
        "decisions/squashed.md",
        "decide: squashed in the web interface",
        author=ROSTER_IDENTITY,
        committer=WEB_MERGE_COMMITTER,
    )
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert findings == [], findings
    foreign = _plant(
        root,
        "decisions/foreign.md",
        "decide: a foreign author squashed in",
        author=OTHER_IDENTITY,
        committer=WEB_MERGE_COMMITTER,
    )
    runner = _plant(
        root,
        "decisions/runner.md",
        "runner: squashed without its trailer",
        author=RUNNER_IDENTITY,
        committer=WEB_MERGE_COMMITTER,
    )
    _, findings = history_findings(root)
    assert any(foreign[:12] in finding and "author identity" in finding for finding in findings), findings
    assert any(runner[:12] in finding and "no assistant trailer" in finding for finding in findings), findings


@pytest.mark.parametrize(
    ("path", "prefix", "inside"),
    [
        pytest.param("docs/adr/0001.md", "docs/adr/", True, id="under-a-directory"),
        pytest.param("docs/adr/0001.md", "docs/adr", True, id="under-a-bare-directory"),
        pytest.param("docs/adr", "docs/adr", True, id="the-path-itself"),
        pytest.param("docs/address.md", "docs/adr", False, id="a-sibling-sharing-the-letters"),
        pytest.param("Docs/ADR/0001.md", "docs/adr/", False, id="another-case"),
    ],
)
def test_decision_paths_match_at_a_path_boundary(path: str, prefix: str, inside: bool) -> None:
    """Review row L1-7: a bare prefix holds its own path and what lies below it, nothing beside it."""
    assert under_prefix(path, prefix) is inside


def test_a_trailer_key_in_another_case_is_accepted(tmp_path: Path) -> None:
    """Review rows L1-15, L1-23: git compares trailer keys without case, so the check does too."""
    root, _ = _history_repo(tmp_path)
    _plant(
        root,
        "decisions/lower.md",
        "runner: a lower-case key",
        author=RUNNER_IDENTITY,
        committer=RUNNER_IDENTITY,
        trailer="Co-authored-by: claude-sonnet-5-5 <assistance@example.invalid>",
    )
    _plant(
        root,
        "decisions/upper.md",
        "runner: an upper-case key",
        author=RUNNER_IDENTITY,
        committer=RUNNER_IDENTITY,
        trailer="Assisted-By: stage2 glm-5.3-flash",
    )
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert findings == [], findings


def test_the_reader_is_not_bent_by_git_configuration(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Review row L2-7, refuted by: a developer's git settings move a commit out of the window.

    Git quotes a path with letters outside ASCII by default (`core.quotePath`), and a
    signature setting adds lines beside the fields the reader parses. With both set in the
    global and the repository configuration, a violation on a decision path whose file
    name carries an umlaut is still found — the fail-open direction of a blocking rule.
    """
    root, _ = _history_repo(tmp_path)
    sha = _plant(
        root,
        "decisions/überblick.md",
        "decide: a decision path with an umlaut",
        author=OTHER_IDENTITY,
        committer=OTHER_IDENTITY,
    )
    settings = "[core]\n\tquotePath = true\n[log]\n\tshowSignature = true\n"
    configured = tmp_path / "gitconfig"
    configured.write_text(settings, encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(configured))
    _git(root, "config", "core.quotePath", "true")
    _git(root, "config", "log.showSignature", "true")
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert any(sha[:12] in finding and "author identity" in finding for finding in findings), findings


@pytest.mark.parametrize(
    "paths",
    [
        pytest.param(None, id="no-paths"),
        pytest.param("decisions/", id="paths-not-a-list"),
        pytest.param(["decisions/"], id="entry-not-a-mapping"),
        pytest.param([{"allowed": ["human-decided"]}], id="entry-without-prefix"),
        pytest.param([{"prefix": "decisions/"}], id="entry-without-allowed"),
        pytest.param([{"prefix": "decisions/", "allowed": "human-decided"}], id="allowed-not-a-list"),
        pytest.param([{"prefix": "src/", "allowed": ["agent"]}], id="no-decision-path"),
    ],
)
def test_a_malformed_path_map_is_a_fault(paths: Any) -> None:
    """Review rows L1-5, L1-14: a broken map fails by name, never narrows the decision paths."""
    provenance: dict[str, Any] = {} if paths is None else {"paths": paths}
    with pytest.raises(CommitIdentityFault) as raised:
        human_decided_prefixes(provenance)
    assert "provenance.yaml" in str(raised.value), str(raised.value)


def test_an_anchor_naming_no_commit_skips_with_reason(tmp_path: Path) -> None:
    """Review row L1-16: a configured anchor that resolves to no object is a named skip, not a fault."""
    root, _ = _history_repo(tmp_path)
    _record_anchor(root, "f" * 40)
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "record: an anchor no object answers")
    reason, findings = history_findings(root)
    assert findings == [], findings
    assert reason is not None and "names no commit" in reason, reason


def test_out_of_scope_identity_violations_are_ignored(tmp_path: Path) -> None:
    """Criterion 6, refuted by: a planted violation in an excluded case fails the check.

    Three exclusions in one window: a commit the anchor reaches (planted before the
    anchor stands), a merge commit under a foreign identity, and a commit outside the
    decision paths. The merge brings a roster commit on a decision path with it — the
    merge itself is excluded, its roster parent passes on its own terms.
    """
    root, _ = _history_repo(
        tmp_path,
        pre=[("decisions/old.md", "decide: before the window", OTHER_IDENTITY, OTHER_IDENTITY)],
    )
    _git(root, "checkout", "--quiet", "-b", "side")
    _plant(
        root,
        "decisions/side.md",
        "decide: the side branch joins",
        author=ROSTER_IDENTITY,
        committer=ROSTER_IDENTITY,
    )
    _git(root, "checkout", "--quiet", "main")
    name, address = _parts(OTHER_IDENTITY)
    _git(
        root,
        "-c",
        f"user.name={name}",
        "-c",
        f"user.email={address}",
        "merge",
        "--quiet",
        "--no-ff",
        "-m",
        "merge: the side joins under a foreign identity",
        "side",
    )
    _plant(
        root,
        "src/alien.py",
        "grow: not a decision path",
        author=OTHER_IDENTITY,
        committer=OTHER_IDENTITY,
    )
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert findings == [], findings


def test_shallow_history_skips_with_reason(tmp_path: Path) -> None:
    """Criterion 7, refuted by: a shallow checkout silently passes or fails as though complete.

    The same planted fault fails the full repository and is not even seen in the
    shallow clone of it: the clone's window is skipped with its named reason, never
    judged on incomplete history (the pre-mortem's own fear).
    """
    origin, _ = _history_repo(tmp_path)
    _plant(
        origin,
        "decisions/late.md",
        "decide: after the anchor",
        author=OTHER_IDENTITY,
        committer=OTHER_IDENTITY,
    )
    reason_full, findings_full = history_findings(origin)
    assert reason_full is None and findings_full, (reason_full, findings_full)
    _git(tmp_path, "clone", "--quiet", "--depth", "1", "--no-local", f"file://{origin}", "shallow")
    reason, findings = history_findings(tmp_path / "shallow")
    assert findings == [], findings
    assert reason is not None and "shallow" in reason, reason


def test_missing_anchor_skips_with_reason(tmp_path: Path) -> None:
    """Criterion 8, refuted by: a probe or receiving repository fails or passes silently.

    Four named skips: no record at all, a record without the key, an anchor outside
    the history (an older branch, decisions.md#Q-2), and an empty window (S-28).
    """
    root, _ = _history_repo(tmp_path)
    # no record at all: the kit probe's state (S-7)
    bare = tmp_path / "bare"
    bare.mkdir()
    _git(bare, "init", "--quiet", "--initial-branch=main")
    _git(bare, "config", "user.name", "Probe Tester")  # CI has no global identity
    _git(bare, "config", "user.email", "probe@example.invalid")
    (bare / "note.md").write_text("probe\n", encoding="utf-8")
    _git(bare, "add", "-A")
    _git(bare, "commit", "--quiet", "-m", "seed: a probe copy has no decisions record")
    reason, findings = history_findings(bare)
    assert findings == [], findings
    assert reason is not None and "does not exist" in reason, reason
    # a record without the key: a receiving repository before its maintainer records one
    reason, findings = history_findings(_adoption_tree(tmp_path / "keyless", anchor=None))
    assert findings == [], findings
    assert reason is not None and "no anchor is configured" in reason, reason
    # an anchor outside the history: an older branch waits for main (S-19, reading B)
    _git(root, "checkout", "--quiet", "--orphan", "fresh")
    _git(root, "rm", "--quiet", "-rf", "--ignore-unmatch", ".")
    _plant(
        root,
        "decisions/orphan.md",
        "decide: an orphan start the anchor does not reach",
        author=OTHER_IDENTITY,
        committer=OTHER_IDENTITY,
    )
    reason, findings = history_findings(root)
    assert findings == [], findings
    assert reason is not None and "not an ancestor" in reason, reason
    # an empty window: the seed prefix no path uses, so no commit touches a decision path
    empty_root, _ = _history_repo(tmp_path / "empty", decided_prefix="nowhere")
    _plant(
        empty_root,
        "src/grow.py",
        "grow: outside the decision paths",
        author=OTHER_IDENTITY,
        committer=OTHER_IDENTITY,
    )
    reason, findings = history_findings(empty_root)
    assert findings == [], findings
    assert reason is not None and "no commit after the anchor" in reason, reason


def test_unreadable_history_goes_red(tmp_path: Path) -> None:
    """Criterion 9, refuted by: a history-reading error is treated as a pass or a skip."""
    root, _ = _history_repo(tmp_path)
    reason, findings = history_findings(root)
    assert reason is None and findings == [], (reason, findings)
    head = _git(root, "rev-parse", "HEAD").strip()
    _drop_object(root, head)
    with pytest.raises(CommitIdentityFault) as raised:
        history_findings(root)
    assert "git" in str(raised.value), str(raised.value)


def test_commit_identity_reader_goes_red_on_real_git_fault(tmp_path: Path) -> None:
    """Criterion 12, refuted by: the evidence only invents records or bypasses the live reader.

    The planted violation is found through `history_findings` — the live check's own
    path — and when its object is gone that same path raises: the evidence really
    reads the planted commits, it does not compare invented records.
    """
    root, _ = _history_repo(tmp_path)
    sha = _plant(
        root,
        "decisions/planted.md",
        "decide: the planted fault",
        author=OTHER_IDENTITY,
        committer=OTHER_IDENTITY,
    )
    reason, findings = history_findings(root)
    assert reason is None and any(sha[:12] in finding for finding in findings), (reason, findings)
    _drop_object(root, sha)
    with pytest.raises(CommitIdentityFault) as raised:
        history_findings(root)
    assert "git" in str(raised.value), str(raised.value)


def test_commit_identity_rule_names_blocking_enforcer() -> None:
    """Criteria 10 and 11 on the rule set: the split stands, and every departure from it is red.

    The split landed with rule set 10.0.0 (plan step 4). A rule set that loses the RB-P4
    row or its enforcer reference fails here like any other broken split — it never
    skips (review row L1-13). The shape itself is proven on synthetic text below.
    """
    text = (REPO_ROOT / "docs" / "governance" / "regelwerk.md").read_text(encoding="utf-8")
    enforcers = (REPO_ROOT / "tests" / "test_repo_settings.py").read_text(encoding="utf-8")
    findings = rule_split_findings(text, enforcers)
    assert findings == [], "\n".join(findings)


@pytest.mark.parametrize(
    ("broken", "expected"),
    [
        pytest.param(
            (
                "| **RB-P4** | Commits | 2 | "
                "`tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers` | P L I |",
                "| **RB-P6** | Commits outside | 2 | `Ramp:commit-identity` | P L I |",
            ),
            ["blocks at level 2"],
            id="checked-scope-stays-unraised",
        ),
        pytest.param(
            (
                "| **RB-P4** | Commits on decision paths | 4 | "
                "`tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers` "
                "`Ramp:commit-identity` | P L I |",
            ),
            ["still points at the ramp", "no remaining row (RB-P6)"],
            id="checked-scope-keeps-the-ramp",
        ),
        pytest.param(
            (
                "| **RB-P4** | Commits on decision paths | 4 | "
                "`tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers` | P L I |",
                "| **RB-P6** | Commits outside | 5 | `Ramp:commit-identity` | P L I |",
            ),
            ["not the remainder at the rule's existing level 2"],
            id="remainder-leaves-its-level",
        ),
    ],
)
def test_the_rule_split_check_goes_red_on_a_broken_split(broken: tuple[str, ...], expected: list[str]) -> None:
    """The mutation counterpart of criterion 10: each broken shape is named, never passed."""
    enforcers = f"def {ENFORCER_TEST}() -> None:\n    pass\n"
    findings = rule_split_findings("\n".join(broken), enforcers)
    assert findings, "a broken split went unnamed"
    for phrase in expected:
        assert any(phrase in finding for finding in findings), (phrase, findings)


def test_the_rule_split_check_names_a_missing_enforcer() -> None:
    """Criterion 10's other refutation: the rule names no existing enforcer."""
    landed = (
        "| **RB-P4** | Commits on decision paths | 4 | "
        "`tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers` | P L I |",
        "| **RB-P6** | Commits outside | 2 | `Ramp:commit-identity` | P L I |",
    )
    findings = rule_split_findings("\n".join(landed), "")
    assert any("the named enforcer does not exist" in finding for finding in findings), findings


def test_the_rule_split_check_accepts_the_landed_shape() -> None:
    """The shape the orchestrator's held edit must produce: level 4 checked, level 2 remainder."""
    landed = (
        "| **RB-P4** | Commits on decision paths | 4 | "
        "`tests/test_repo_settings.py::test_recent_commits_carry_a_real_identity_and_trailers` | P L I |",
        "| **RB-P6** | Commits outside | 2 | `Ramp:commit-identity` | P L I |",
    )
    enforcers = f"def {ENFORCER_TEST}() -> None:\n    pass\n"
    assert rule_split_findings("\n".join(landed), enforcers) == []


def test_ci_anchor_missing_goes_red(tmp_path: Path) -> None:
    """Criterion 14, refuted by: CI passes when the anchor cannot be resolved.

    The demand has teeth in four states — a record that never named the key, a configured
    anchor that does not resolve, a key that stands without a commit, and an anchor the
    record named before and the tree lost — and holds only for a resolvable anchor
    (review row L1-11: it never sleeps while the key is missing).
    """
    findings = ci_anchor_findings(_adoption_tree(tmp_path / "never", anchor=None))
    assert len(findings) == 1 and "no anchor is configured" in findings[0], findings
    resolvable = _adoption_tree(tmp_path / "resolvable", anchor="seed")
    assert _git(resolvable, "rev-parse", "HEAD").strip()
    assert ci_anchor_findings(resolvable) == []
    findings = ci_anchor_findings(_adoption_tree(tmp_path / "unresolvable", anchor="f" * 40))
    assert len(findings) == 1 and "cannot be resolved" in findings[0], findings
    findings = ci_anchor_findings(_adoption_tree(tmp_path / "commitless", anchor=""))
    assert len(findings) == 1 and "names no commit" in findings[0], findings
    findings = ci_anchor_findings(_adoption_tree(tmp_path / "removed", anchor="seed", drop=True))
    assert len(findings) == 1 and "no anchor is configured" in findings[0], findings


def test_ci_anchor_requires_checkout_record_when_main_has_anchor(tmp_path: Path) -> None:
    """Review row L2-5, refuted by: a branch that drops its own anchor passes on `main`'s copy.

    Criterion 14 exists so the blocking check cannot vanish unnoticed. `main` still names
    the anchor; the branch's own record drops the key, committed and uncommitted. The demand
    reads the checked-out record only, so both are a finding — while the history check
    itself may still borrow `main`'s anchor for a branch that predates the key (Q-2).
    """
    root = _adoption_tree(tmp_path / "branch", anchor="seed")
    _git(root, "checkout", "--quiet", "-b", "without-anchor")
    record = root / "decisions" / "adoption.yaml"
    record.write_text("schema_version: 1\nadopted:\n  interview-minimums: 2026-10-08\n", encoding="utf-8")
    try:
        uncommitted = ci_anchor_findings(root)
        _git(root, "add", "-A")
        _git(root, "commit", "--quiet", "-m", "record: the branch drops the anchor")
        committed = ci_anchor_findings(root)
    except TypeError as error:
        pytest.fail(f"the demand cannot be held to the checked-out record alone: {error}")
    assert len(uncommitted) == 1 and "no anchor is configured" in uncommitted[0], uncommitted
    assert len(committed) == 1 and "no anchor is configured" in committed[0], committed
    assert adoption.commit_identity_anchor(root).commit is not None, "the history check lost main's anchor"


def test_receiving_repository_can_configure_anchor(tmp_path: Path) -> None:
    """Criterion 15, refuted by: an alternate anchor cannot be set in one place.

    Two trees, two anchors: each reads its own value, and no script besides the one
    reader defines the key — a second definition would make one tree read the other's
    value or a constant.
    """
    first = _adoption_tree(tmp_path / "one", anchor="a")
    second = _adoption_tree(tmp_path / "two", anchor="b")
    assert adoption.commit_identity_anchor(first).commit == "a"
    assert adoption.commit_identity_anchor(second).commit == "b"
    definitions = [
        path.name
        for path in sorted((REPO_ROOT / "scripts").glob("*.py"))
        if path.name != "adoption.py" and "commit_identity_anchor" in path.read_text(encoding="utf-8")
    ]
    assert definitions == [], "the anchor has a definition outside the one reader (scripts/adoption.py)"


# The dated window (bead coding-harness-vxe6): the anchor of these cases is committed on
# 2026-03-10, so the window begins at 2026-03-10T00:00:00 UTC.
ANCHOR_NOON = "2026-03-10T12:00:00+0000"
BEFORE_BOUNDARY = "2026-03-09T23:59:59+0000"
AT_BOUNDARY = "2026-03-10T00:00:00+0000"


def _dated(monkeypatch: pytest.MonkeyPatch, author: str, committer: str | None = None) -> None:
    """The author and committer instants of every commit made from here on."""
    monkeypatch.setenv("GIT_AUTHOR_DATE", author)
    monkeypatch.setenv("GIT_COMMITTER_DATE", author if committer is None else committer)


def _foreign(root: Path, relative: str) -> str:
    """One decision-path commit under an identity outside the roster."""
    return _plant(root, relative, "decide: foreign", author=OTHER_IDENTITY, committer=OTHER_IDENTITY)


def _runner_without_trailer(root: Path, relative: str) -> str:
    """One decision-path runner commit that lacks its assistant trailer."""
    return _plant(root, relative, "runner: no trailer", author=RUNNER_IDENTITY, committer=RUNNER_IDENTITY)


def test_old_branch_commits_before_anchor_date_are_excluded(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Old work merged after the anchor is not judged; the same shape authored later is."""
    _dated(monkeypatch, ANCHOR_NOON)
    root, anchor = _history_repo(
        tmp_path, pre=[("src/before.py", "grow: before the anchor", ROSTER_IDENTITY, ROSTER_IDENTITY)]
    )
    _git(root, "checkout", "--quiet", "-b", "old", f"{anchor}~1")
    _dated(monkeypatch, BEFORE_BOUNDARY)
    old = [_foreign(root, "decisions/old.md"), _runner_without_trailer(root, "decisions/old-runner.md")]
    _git(root, "checkout", "--quiet", "main")
    _dated(monkeypatch, ANCHOR_NOON)
    _git(root, "merge", "--quiet", "--no-ff", "-m", "merge: the old branch", "old")
    window = _git(root, "rev-list", f"{anchor}..HEAD").split()
    assert set(old) <= set(window), "the case needs the old commits inside anchor..HEAD"
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert findings == [], findings
    late = _foreign(root, "decisions/late.md")
    _, findings = history_findings(root)
    assert findings and all(late[:12] in finding for finding in findings), findings


def test_anchor_date_boundary_checks_identity_and_trailers(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A violation at midnight UTC or later is reported; one second earlier it is not."""
    _dated(monkeypatch, ANCHOR_NOON)
    root, _ = _history_repo(tmp_path)
    _dated(monkeypatch, BEFORE_BOUNDARY)
    early = [_foreign(root, "decisions/early.md"), _runner_without_trailer(root, "decisions/early-runner.md")]
    _dated(monkeypatch, AT_BOUNDARY)
    foreign = _foreign(root, "decisions/at.md")
    runner = _runner_without_trailer(root, "decisions/at-runner.md")
    reason, findings = history_findings(root)
    assert reason is None, reason
    assert any(foreign[:12] in finding and "author identity" in finding for finding in findings), findings
    assert any(runner[:12] in finding and "no assistant trailer" in finding for finding in findings), findings
    assert not any(sha[:12] in finding for sha in early for finding in findings), findings


def test_window_uses_author_instant_in_utc(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Neither the committer's instant nor an offset's local calendar day decides inclusion."""
    _dated(monkeypatch, ANCHOR_NOON)
    root, _ = _history_repo(tmp_path)
    cases = {
        "recommitted-old": ("2026-03-09T23:00:00+0000", "2026-03-11T12:00:00+0000", False),
        "local-day-later": ("2026-03-10T01:00:00+0200", "2026-03-10T01:00:00+0200", False),
        "local-day-earlier": ("2026-03-09T22:00:00-0300", "2026-03-09T22:00:00-0300", True),
        "old-committer": ("2026-03-10T05:00:00+0000", "2026-03-08T12:00:00+0000", True),
    }
    planted: dict[str, str] = {}
    for name, (author, committer, _inside) in cases.items():
        _dated(monkeypatch, author, committer)
        planted[name] = _foreign(root, f"decisions/{name}.md")
    reason, findings = history_findings(root)
    assert reason is None, reason
    for name, (_author, _committer, inside) in cases.items():
        assert any(planted[name][:12] in finding for finding in findings) is inside, (name, findings)


@pytest.mark.parametrize("fault", ["unreadable-instant", "missing-record", "missing-object"])
def test_date_filter_preserves_history_read_faults(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, fault: str) -> None:
    """A fault on a commit the date filter would drop is still a fault, never a narrower window."""
    _dated(monkeypatch, ANCHOR_NOON)
    root, _ = _history_repo(tmp_path)
    _dated(monkeypatch, BEFORE_BOUNDARY)
    old = _foreign(root, "decisions/old.md")
    _dated(monkeypatch, ANCHOR_NOON)
    _plant(root, "decisions/new.md", "decide: new", author=ROSTER_IDENTITY, committer=ROSTER_IDENTITY)
    assert history_findings(root) == (None, [])
    if fault == "missing-object":
        _drop_object(root, old)
    else:
        real_git = _git

        def damaged(where: Path, *args: str, **kwargs: Any) -> str:
            listing = real_git(where, *args, **kwargs)
            if WINDOW_FORMAT not in args:
                return listing
            chunks = listing.split(RECORD_START)
            index = next(i for i, chunk in enumerate(chunks) if chunk.startswith(old))
            if fault == "missing-record":
                del chunks[index]
            else:
                fields = chunks[index].split(FIELD_BREAK)
                fields[1] = "soon"
                chunks[index] = FIELD_BREAK.join(fields)
            return RECORD_START.join(chunks)

        monkeypatch.setattr(sys.modules[__name__], "_git", damaged)
    with pytest.raises(CommitIdentityFault):
        history_findings(root)


@pytest.mark.parametrize("value", ["{commit: abc}", "{commit: abc, date: soon}", "{commit: abc, date: 2026-02-30}"])
def test_ci_anchor_invalid_date_is_a_named_finding(tmp_path: Path, value: str) -> None:
    record = tmp_path / "decisions" / "adoption.yaml"
    record.parent.mkdir()
    record.write_text(f"schema_version: 1\ncommit_identity_anchor: {value}\n", encoding="utf-8")
    try:
        findings = ci_anchor_findings(tmp_path)
    except adoption.NotRecorded as exc:
        pytest.fail(f"CI must return a date finding, but raised: {exc}")
    assert len(findings) == 1 and "date" in findings[0]
