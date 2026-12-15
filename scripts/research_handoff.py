"""research_handoff.py - the obligation inventory of one research run, derived from raw reports.

The research runner (`stage2_research_run.py`) persists the result and the handoff gate
(`check_research_handoff.py`) derives it again independently, so the two cannot drift: one
pure function, standard library only, no model, tracker or network.

An obligation is a question the maintainer owes an answer before the spec rests on the run:

- `decision` - every accepted raw report's `[DECISION]` question, whatever the judge made of its claims;
- `class` - a topic-3 class assessment that differs from the declared class;
- `disagreement` - a structured judge disagreement (the judge may add items, never remove one);
- `neighbour` - a topic-5 `contradicts` relation, an `unrelated` relation for a given path, and a
  suggested neighbour whose evidence is `split`.

A neighbour status is the runner's alone. A relation counts only when at least one listed claim is
runner-valid; three counting related/contradicts relations confirm a suggestion, three counting
unrelated relations reject it, every other case is split. A given path stays given. No judge
disposition enters this calculation: the function takes none.

A run started under the blocking rule (`blocking_rule=True`) also rates every item. The judge may
fold equal-text groups of decision questions into one item and rate it `blocking` or
`recommended`; every other reason is always `blocking`. A run without the rule derives exactly what
it always did: same items, same ids, no rating.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence

COUNTING_NEEDED = 3
NEIGHBOUR_KIND_ORDER = ("contradicts", "unrelated-given", "split")
BLOCKING, RECOMMENDED = "blocking", "recommended"


def _norm(text: str) -> str:
    return " ".join(str(text).casefold().split())


def _decision_questions(reports: Iterable[Mapping]) -> list[Mapping]:
    return [q for report in reports for q in report.get("questions", ()) if q["classification"] == "[DECISION]"]


def decision_items_problem(items: object, reports: Sequence[Mapping]) -> str | None:
    """Why the judge's decision items cannot be used, or None.

    Every `[DECISION]` question id of the run stands in exactly one item, equal-text questions stay
    together, every item carries one rating, and a recommended item carries a recommendation that
    says more than its questions do.
    """
    if not isinstance(items, list):
        return "the judge's decision_items must be a list"
    texts = {q["id"]: _norm(q["question"]) for q in _decision_questions(reports)}
    seen: dict[str, int] = {}
    for number, item in enumerate(items):
        if not isinstance(item, dict) or not {"questions", "rating"} <= set(item):
            return "a decision item needs its questions and its rating"
        if set(item) - {"questions", "rating", "recommendation"}:
            return "a decision item holds an unknown field"
        questions = item["questions"]
        if not isinstance(questions, list) or not questions or not all(isinstance(q, str) for q in questions):
            return "a decision item lists its question ids as a nonempty list of text"
        for question in questions:
            if question not in texts:
                return f"a decision item names the unknown question {question}"
            if question in seen:
                return f"the question {question} stands in the decision items twice"
            seen[question] = number
        rating = item["rating"]
        if rating not in (BLOCKING, RECOMMENDED):
            return f"a decision item has no valid rating (blocking or recommended): {rating!r}"
        recommendation = item.get("recommendation")
        if recommendation is not None and not isinstance(recommendation, str):
            return "a recommendation is one text"
        if rating == RECOMMENDED and (
            not _norm(recommendation or "") or _norm(recommendation or "") in {texts[q] for q in questions}
        ):
            return "a recommended item needs a recommendation that differs from its questions"
    missing = sorted(set(texts) - set(seen))
    if missing:
        return f"the decision items leave out the question {missing[0]}"
    placed: dict[str, int] = {}
    for question, number in seen.items():
        if placed.setdefault(texts[question], number) != number:
            return f"equal-text questions are rated or folded apart: {question}"
    return None


def _valid_claims(report: Mapping) -> set[str]:
    return {claim["id"] for claim in report.get("claims", ()) if claim.get("evidence_status") == "valid"}


def neighbour_records(packet: Sequence[Mapping], reports: Iterable[Mapping]) -> list[dict]:
    """One record per packet neighbour: its runner-derived status, reason and every seat's relation."""
    rows: dict[str, list[dict]] = {item["path"]: [] for item in packet}
    for report in reports:
        if report.get("topic") != 5:
            continue
        valid = _valid_claims(report)
        for relation in report.get("neighbour_relations", ()):
            if relation["path"] in rows:
                claims = list(relation["claims"])
                rows[relation["path"]].append(
                    {
                        "seat": report["seat"],
                        "relation": relation["relation"],
                        "claims": claims,
                        "counting": any(claim in valid for claim in claims),
                    }
                )
    records = []
    for item in sorted(packet, key=lambda entry: entry["path"]):
        seats = sorted(rows[item["path"]], key=lambda row: row["seat"])
        counting = [row for row in seats if row["counting"]]
        positive = sum(row["relation"] in ("related", "contradicts") for row in counting)
        negative = sum(row["relation"] == "unrelated" for row in counting)
        if item["status"] == "given":
            status, reason = "given", "supplied by the maintainer; the runner never removes it"
        elif len(counting) == COUNTING_NEEDED and positive == COUNTING_NEEDED:
            status, reason = "confirmed", "three counting related or contradicts relations"
        elif len(counting) == COUNTING_NEEDED and negative == COUNTING_NEEDED:
            status, reason = "rejected", "three counting unrelated relations"
        else:
            status = "split"
            reason = f"{len(counting)} counting relations ({positive} related or contradicts, {negative} unrelated)"
        records.append({"path": item["path"], "status": status, "reason": reason, "relations": seats})
    return records


def derive_inventory(
    *,
    run_id: str,
    declared_class: str,
    packet: Sequence[Mapping],
    reports: Sequence[Mapping],
    disagreements: Sequence[Mapping],
    blocking_rule: bool = False,
    decision_items: Sequence[Mapping] | None = None,
) -> dict:
    """The run's neighbour records and its numbered obligation items (`H-1`, `H-2`, ...).

    ``decision_items`` are the judge's validated folds and ratings (`decision_items_problem`);
    they count only under ``blocking_rule``. Without them every item is one equal-text group.
    """
    drafts: list[tuple[tuple, dict]] = []
    if blocking_rule:
        drafts.extend(_rated_decisions(reports, decision_items))
    else:
        groups: dict[str, dict] = {}
        for question in _decision_questions(reports):
            group = groups.setdefault(
                _norm(question["question"]), {"summary": question["question"], "questions": set(), "claims": set()}
            )
            group["questions"].add(question["id"])
            group["claims"].update(question["claims"])
        for group in groups.values():
            questions = sorted(group["questions"])
            drafts.append(
                (
                    (0, questions[0]),
                    {
                        "reason": "decision",
                        "summary": group["summary"],
                        "questions": questions,
                        "claims": sorted(group["claims"]),
                    },
                )
            )
    differing: dict[str, dict] = {}
    for report in reports:
        assessment = report.get("class_assessment")
        if report.get("topic") == 3 and assessment and assessment["class"] != declared_class:
            entry = differing.setdefault(assessment["class"], {"claims": set(), "seats": set()})
            entry["claims"].update(assessment["claims"])
            entry["seats"].add(report["seat"])
    for assessed, entry in sorted(differing.items()):
        drafts.append(
            (
                (1, assessed),
                {
                    "reason": "class",
                    "summary": f"topic 3 assesses the class {assessed}; the declared class is {declared_class}",
                    "questions": [],
                    "claims": sorted(entry["claims"]),
                },
            )
        )
    summaries: dict[tuple[str, ...], dict[str, str]] = {}
    for item in disagreements:
        claims = tuple(sorted(set(item["claims"])))
        summaries.setdefault(claims, {}).setdefault(_norm(item["summary"]), item["summary"])
    for claims, distinct in summaries.items():
        first, *others = distinct.values()
        body = {"reason": "disagreement", "summary": first, "questions": [], "claims": list(claims)}
        if blocking_rule and others:
            body["summaries"] = [first, *others]
        drafts.append(((2, *claims), body))
    neighbours = neighbour_records(packet, reports)
    for record in neighbours:
        wanted = {
            "contradicts": [row for row in record["relations"] if row["relation"] == "contradicts"],
            "unrelated-given": (
                [row for row in record["relations"] if row["relation"] == "unrelated"]
                if record["status"] == "given"
                else []
            ),
            "split": record["relations"] if record["status"] == "split" else [],
        }
        for kind in NEIGHBOUR_KIND_ORDER:
            rows = wanted[kind]
            if not rows:
                continue
            drafts.append(
                (
                    (3, record["path"], NEIGHBOUR_KIND_ORDER.index(kind)),
                    {
                        "reason": "neighbour",
                        "kind": kind,
                        "path": record["path"],
                        "summary": f"{kind} for {record['path']}: {record['reason']}",
                        "questions": [],
                        "claims": sorted({claim for row in rows for claim in row["claims"]}),
                    },
                )
            )
    drafts.sort(key=lambda pair: pair[0])
    items = [{"id": f"H-{number}", **body} for number, (_key, body) in enumerate(drafts, 1)]
    result = {"run_id": run_id, "declared_class": declared_class, "neighbours": neighbours, "items": items}
    if blocking_rule:
        for item in items:
            item.setdefault("rating", BLOCKING)
        result["blocking_rule"] = True
    return result


def _rated_decisions(reports: Sequence[Mapping], decision_items: Sequence[Mapping] | None) -> list[tuple[tuple, dict]]:
    """One rated draft per resulting decision item, each keeping every member's id, claims and summary."""
    questions = {q["id"]: q for q in _decision_questions(reports)}
    if decision_items is None:
        units: dict[str, list[str]] = {}
        for ident, question in questions.items():
            units.setdefault(_norm(question["question"]), []).append(ident)
        decision_items = [{"questions": idents, "rating": BLOCKING} for idents in units.values()]
    drafts = []
    for entry in decision_items:
        members = [questions[ident] for ident in sorted(entry["questions"])]
        body = {
            "reason": "decision",
            "summary": members[0]["question"],
            "questions": [member["id"] for member in members],
            "claims": sorted({claim for member in members for claim in member["claims"]}),
            "members": [
                {"question": member["id"], "claims": sorted(member["claims"]), "summary": member["question"]}
                for member in members
            ],
            "rating": entry["rating"],
        }
        recommendation = entry.get("recommendation") or ""
        if _norm(recommendation) and _norm(recommendation) not in {_norm(m["question"]) for m in members}:
            body["recommendation"] = recommendation
        drafts.append(((0, members[0]["id"]), body))
    return drafts


def other_summaries(item: Mapping) -> list[str]:
    """The distinct member questions or disagreement summaries an item holds beside its own summary line."""
    texts = [member["summary"] for member in item.get("members", ())] or list(item.get("summaries", ()))
    distinct: dict[str, str] = {}
    for text in texts:
        distinct.setdefault(_norm(text), text)
    distinct.pop(_norm(item.get("summary", "")), None)
    return list(distinct.values())
