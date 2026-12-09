"""The shared route decision of the runner verbs: which declared route runs next, and why.

The registry (`model-registry.yaml`) declares each step's ordered routes. This module holds what every verb
shares and no verb may decide alone (spec criteria 2, 6, 7, 8 and 18):

- the closed vocabulary of route events and the one prose each event is described with;
- `decide`, a pure function over the ordered routes, the position, the attempts used and the latest event;
- `matches_failure`, the registry's declared usage-limit or unreachable patterns applied to a failed call;
- `RouteWalk`, the iterator a verb loops over: it repeats a route with attempts left, advances to the first
  later route that declares the latest event, skips an endpoint after a matching failure or a refusal and ends
  the step on `stop`.

Nothing here starts a model call, reads a file or imports the runner.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass

# The ordinary events a route declares in `on`; they repeat a route that has attempts left.
ORDINARY = ("call_failed", "check_failed", "timed_out", "unreadable")
# `limit` and `refused` advance to another endpoint whatever the later routes declare; `stop` ends the step.
EVENTS = (*ORDINARY, "limit", "refused", "stop")
UNDECLARABLE = ("limit", "refused", "stop")
LABEL = re.compile(r"[a-z0-9-]+")

DESCRIPTIONS = {
    "call_failed": "the previous attempt's model call failed",
    "check_failed": "the previous attempt's post-run check failed",
    "timed_out": "the previous attempt's call ran past its time limit",
    "unreadable": "the previous attempt's answer was unreadable",
    "limit": "the previous route's endpoint reported a usage limit or was unreachable",
    "refused": "admission refused the previous route",
    "stop": "the step ended without a further route",
}


@dataclass(frozen=True)
class Route:
    """One declared route of a step, as the registry reader normalises it."""

    endpoint: str
    model: str
    effort: str | None
    timeout_seconds: int | None
    attempts: int
    pause_seconds: int
    on: tuple[str, ...]
    label: str
    legacy_when: bool = False

    @property
    def triple(self) -> tuple[str, str, str | None]:
        """What the runner's call helpers take: (endpoint, model, effort)."""
        return (self.endpoint, self.model, self.effort)


@dataclass(frozen=True)
class Decision:
    """What follows an event: repeat the current route, move to `index`, or end the step."""

    action: str  # "repeat" | "advance" | "end"
    index: int | None = None


def describe(event: str) -> str:
    """The one prose of an event; a notice never words a trigger of its own."""
    return DESCRIPTIONS[event]


def describe_on(events: Sequence[str]) -> str:
    """The prose of a route's declared events, joined in the vocabulary's own words."""
    return "; or ".join(describe(event) for event in events)


def default_label(position: int) -> str:
    """The label of a route without one; `position` counts from 1."""
    return f"route-{position}"


def decide(
    routes: Sequence[Route],
    index: int,
    used: int,
    event: str,
    skipped: frozenset[str] = frozenset(),
) -> Decision:
    """The one decision of the step after `event` ended attempt `used` of `routes[index]`.

    `stop` ends the step. `limit` and `refused` never repeat: they advance to the next later route on an
    endpoint that has not been skipped, whatever that route declares in `on`. An ordinary event repeats the
    route while it has attempts left, then advances to the first later route that declares the event and sits
    on an endpoint that has not been skipped. No eligible route ends the step.
    """
    if event not in EVENTS:
        raise ValueError(f"unknown route event {event!r}")
    if event == "stop":
        return Decision("end")
    current = routes[index]
    if event in ORDINARY and used < current.attempts:
        return Decision("repeat", index)
    for later in range(index + 1, len(routes)):
        route = routes[later]
        if route.endpoint in skipped:
            continue
        if event in ("limit", "refused") or event in route.on:
            return Decision("advance", later)
    return Decision("end")


def matches_failure(patterns: Sequence[dict], output: str, exit_status: int | None) -> bool:
    """Whether a failed call matches an endpoint's declared usage-limit or unreachable pattern.

    Only a non-zero exit is matched; a timeout, a failed check and an unreadable answer keep their own
    events whatever their text says. The pattern runs over the combined output; a declared `exit_status`
    list narrows a match and never matches alone.
    """
    if exit_status is None or exit_status == 0:
        return False
    for entry in patterns:
        if re.search(entry["pattern"], output, re.IGNORECASE) is None:
            continue
        statuses = entry.get("exit_status")
        if statuses is not None and exit_status not in statuses:
            continue
        return True
    return False


class RouteWalk:
    """Iterate `(attempt, route)` of a step; the loop body reports a failure with `fail`, `refuse` or `stop`.

    A body that finishes without reporting an event ends the walk (the step succeeded). After a reported
    event the walk asks `decide` what follows, announces an advance through `announce` and keeps the
    endpoints a recognised failure or a refusal skipped. `pause` holds the seconds the verb waits before a
    repeat of the route.
    """

    def __init__(
        self,
        routes: Sequence[Route],
        patterns: Callable[[str], Sequence[dict]] | None = None,
        announce: Callable[[str], None] = print,
    ) -> None:
        if not routes:
            raise ValueError("a step needs at least one route")
        self.routes = list(routes)
        self.patterns = patterns
        self.announce = announce
        self.skipped: set[str] = set()
        self.index = 0
        self.used = 0
        self.pause = 0
        self.event: str | None = None
        self.last_event: str | None = None
        for route in self.routes:
            if route.legacy_when:
                announce(
                    f"stage2: route {route.label}: the registry declares `when` without `on`; it is read as "
                    "all four ordinary events until the declaration moves to `on`."
                )

    @property
    def route(self) -> Route:
        return self.routes[self.index]

    def fail(self, event: str, output: str = "", exit_status: int | None = None) -> str:
        """Report that the current attempt ended with `event`; a matching failure becomes `limit`."""
        if event not in ORDINARY:
            raise ValueError(f"{event!r} is no ordinary event")
        if exit_status is not None and self.patterns is not None:
            found = self.patterns(self.route.endpoint)
            if matches_failure(found, output, exit_status):
                event = "limit"
        self.event = event
        return event

    def refuse(self, why: str = "") -> None:
        """Report that admission refused the current route; its endpoint is skipped."""
        route = self.route
        detail = f" ({why})" if why else ""
        self.announce(
            f"stage2: route {route.label} ({route.endpoint} · {route.model}) was refused by admission{detail}; "
            "the next declared route on another endpoint runs."
        )
        self.event = "refused"

    def continues(self) -> bool:
        """Whether the reported event leads to a repeat or a later route (asked before the verb stops)."""
        if self.event is None:
            return False
        skipped = set(self.skipped)
        if self.event in ("limit", "refused"):
            skipped.add(self.route.endpoint)
        decision = decide(self.routes, self.index, self.used + 1, self.event, frozenset(skipped))
        return decision.action != "end"

    def stop(self) -> None:
        """Report an outcome that ends the step without fallback (moved HEAD, a rollback, an exposed key)."""
        self.event = "stop"

    def __iter__(self) -> Iterator[tuple[int, Route]]:
        attempt = 0
        pause = 0
        while True:
            attempt += 1
            self.event = None
            self.pause = pause
            pause = 0
            yield attempt, self.route
            if self.event is None:
                return
            self.used += 1
            if self.event in ("limit", "refused"):
                self.skipped.add(self.route.endpoint)
            decision = decide(self.routes, self.index, self.used, self.event, frozenset(self.skipped))
            self.last_event = self.event
            if decision.action == "end":
                return
            if decision.action == "repeat":
                pause = self.route.pause_seconds
                continue
            self.index = decision.index if decision.index is not None else self.index
            self.used = 0
            route = self.route
            self.announce(f"stage2: route {route.label} runs because {describe(self.last_event)}.")
