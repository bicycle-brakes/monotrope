"""Changed-line review formalities: card, time ledger and Markdown errors on lines this change wrote.

Reviewers hunt defects, not artifact formats; this gate checks the formats
mechanically and blocks only on lines the change wrote against the merge base
of HEAD and the target base commit. Locally that base is `origin/main` after a
fetch; CI passes the pull request's base commit with `--base` — the same
resolution serves both callers (criterion 14). An untouched legacy line's lint
error never blocks here; the standing report-only lint stays the stock view.

Semantic card-scope equivalence is NOT measured by this gate. The appetite
comparison below is mechanical; anything semantic stays a named follow-up
printed beside the findings, never a claimed proof (spec, formality inventory).
"""

from __future__ import annotations

import argparse
import ast
import re
import subprocess
import sys
from pathlib import Path

import stage2 as runner
import time_records

HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(?P<start>\d+)(?:,(?P<count>\d+))? @@")
# markdownlint-cli2 names no column for a finding that concerns a whole line.
LINT_LINE = re.compile(r"^(?P<file>.+?):(?P<line>\d+)(?::(?P<column>\d+))? (?P<rule>\S+) (?P<message>.*)$")
CARD_APPETITE = re.compile(r"^Appetite:\s*(\d+)", re.M)
SPEC_APPETITE = re.compile(r"^appetite:\s*(\d+)", re.M)
NOT_MEASURED = (
    "not measured by this gate: semantic card-scope equivalence (card scope against spec and "
    "decisions) stays the recorded follow-up; this gate does not claim to have proved it"
)


def written_lines(diff: str) -> dict[str, set[int]]:
    """Added line numbers per file, from a `-U0` unified diff.

    A line is written when the change added it; context and deleted lines are
    not written. Deletions do not consume new-file numbering.
    """
    written: dict[str, set[int]] = {}
    file: str | None = None
    new_line = 0
    for line in diff.splitlines():
        if line.startswith('+++ "'):
            try:
                decoded = ast.literal_eval(line[4:]).encode("latin-1").decode("utf-8")
            except (ValueError, SyntaxError, UnicodeError):
                raise ValueError(f"cannot parse diff path: {line}") from None
            if not decoded.startswith("b/"):
                raise ValueError(f"cannot parse diff path: {line}")
            file = decoded[2:]
            written.setdefault(file, set())
            continue
        if line.startswith("+++ b/"):
            file = line[len("+++ b/") :]
            written.setdefault(file, set())
            continue
        if line.startswith("+++ "):
            file = None  # `/dev/null` and foreign prefixes mark no writable file
            continue
        if line.startswith(
            ("diff ", "index ", "--- ", "new file mode", "deleted file mode", "rename ", "similarity ", "Binary ")
        ):
            continue
        hunk = HUNK.match(line)
        if hunk is not None:
            new_line = int(hunk.group("start"))
            continue
        if file is None:
            continue
        if line.startswith("+"):
            written[file].add(new_line)
            new_line += 1
        elif line.startswith("-") or line.startswith("\\"):
            pass
        else:
            new_line += 1  # defensive: `-U0` yields no context lines
    return written


def new_file_lines(path: Path) -> set[int]:
    """Every line of a file the change wrote whole: an untracked new file is all written lines."""
    try:
        text = path.read_bytes().decode("utf-8", errors="replace")
    except OSError:
        return set()
    count = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    return set(range(1, count + 1))


def blocking_errors(lint_output: str, written: dict[str, set[int]]) -> list[str]:
    """The markdownlint findings that block: only on a file and line the change wrote.

    An error on a changed line always blocks; the same defect on a legacy line
    is reported stock elsewhere and never blocks here (criterion 14).
    """
    problems: list[str] = []
    for line in lint_output.splitlines():
        matched = LINT_LINE.match(line)
        if matched is None:
            if line.strip() and not line.startswith(("markdownlint-cli2 ", "Finding:", "Summary:")):
                problems.append(f"unrecognised markdownlint output: {line}")
            continue
        if int(matched.group("line")) in written.get(matched.group("file"), set()):
            problems.append(line)
    return problems


def card_appetite_problems(plan_text: str, spec_text: str) -> list[str]:
    """The card sits with its five labels, and the appetite matches the spec frontmatter mechanically."""
    problems: list[str] = []
    problem = runner.card_problem(plan_text)
    if problem is not None:
        problems.append(f"plan card: {problem}")
    card = CARD_APPETITE.search(plan_text)
    spec = SPEC_APPETITE.search(spec_text)
    if card is None or spec is None:
        problems.append("appetite: the card and the spec frontmatter must each carry a whole-number appetite")
    elif card.group(1) != spec.group(1):
        problems.append(f"appetite: the card says {card.group(1)} h but the spec frontmatter says {spec.group(1)} h")
    return problems


def time_entry_problems(plan_text: str) -> list[str]:
    """Every non-blank line under `## Time used` is one fixed runner record; nothing is invented."""
    problems: list[str] = []
    heading = time_records.TIME_HEADING.search(plan_text)
    if heading is None:
        return problems
    rest = plan_text[heading.end() :]
    following = time_records.FOLLOWING_HEADING.search(rest)
    section = rest[: following.start()] if following else rest
    for line in section.splitlines():
        if not line.strip():
            continue
        if time_records.RECORD.search(line) is None:
            problems.append(f"time ledger: {line.strip()[:80]!r} is not a runner-measured record (time_records.RECORD)")
    return problems


def merge_base_command(base: str) -> list[str]:
    """The one merge-base resolution, identical for the local and the hosted caller (criterion 14)."""
    return ["git", "merge-base", "HEAD", base]


def resolve_base(base: str | None) -> str:
    """The caller's base ref: CI passes the PR base commit, local defaults to `origin/main`."""
    return base if base else "origin/main"


def tool_failure_problems(returncode: int, stderr: str) -> list[str]:
    """A lint tool that did not run fails the gate — a missing tool is never a silent pass."""
    if returncode in (0, 1):  # 1 means lint findings, which the caller parses
        return []
    return [
        f"markdownlint did not run (exit {returncode}); a missing tool fails the gate, "
        f"it never passes it: {stderr.strip()[:200]}"
    ]


def touched_changes(root: Path, written: dict[str, set[int]]) -> list[str]:
    """The open changes whose folder this branch wrote to and whose plan and spec both stand."""
    names = {path.split("/")[2] for path in written if path.startswith("plans/changes/") and path.count("/") >= 3}
    folder = root / "plans" / "changes"
    return sorted(
        name
        for name in names
        if name != "archive" and (folder / name / "plan.md").is_file() and (folder / name / "spec.md").is_file()
    )


def run(
    root: Path,
    change: str | None,
    base: str | None,
    *,
    diff_text: str | None = None,
    lint_output: str | None = None,
) -> list[str]:
    """Every blocking problem of one change, or of every change the branch touches when none is named.

    The two stand-ins keep the parser offline-testable.
    """
    problems: list[str] = []
    untracked: list[str] = []
    if diff_text is None:
        resolved = resolve_base(base)
        merged = subprocess.run(merge_base_command(resolved), cwd=root, capture_output=True, text=True)
        if merged.returncode != 0:
            problems.append(f"merge-base against {resolved} failed: {merged.stderr.strip()}")
            return problems
        diffed = subprocess.run(["git", "diff", "-U0", merged.stdout.strip()], cwd=root, capture_output=True, text=True)
        if diffed.returncode != 0:
            problems.append(f"git diff against {resolved} failed: {diffed.stderr.strip()}")
            return problems
        # `git diff` against a commit leaves out a file the change wrote but has not added yet; locally
        # that is every new file before its commit, so the gate would pass its errors (criterion 14).
        listed = subprocess.run(
            ["git", "ls-files", "--others", "--exclude-standard", "-z"], cwd=root, capture_output=True, text=True
        )
        if listed.returncode != 0:
            problems.append(f"git ls-files for the untracked files failed: {listed.stderr.strip()}")
            return problems
        untracked = [path for path in listed.stdout.split("\0") if path]
        diff_text = diffed.stdout
    written = written_lines(diff_text)
    for path in untracked:
        written[path] = new_file_lines(root / path)
    for name in [change] if change is not None else touched_changes(root, written):
        plans = root / "plans" / "changes" / name
        plan_text = (plans / "plan.md").read_text(encoding="utf-8")
        spec_text = (plans / "spec.md").read_text(encoding="utf-8")
        found = [*card_appetite_problems(plan_text, spec_text), *time_entry_problems(plan_text)]
        problems.extend(found if change is not None else [f"{name}: {problem}" for problem in found])
    markdown_paths = sorted(path for path in written if path.endswith(".md"))
    if lint_output is None and markdown_paths:
        linted = subprocess.run(
            ["npx", "--yes", "markdownlint-cli2", *markdown_paths],
            cwd=root,
            capture_output=True,
            text=True,
        )
        failed = tool_failure_problems(linted.returncode, linted.stderr)
        if failed:
            return [*problems, *failed]
        lint_output = f"{linted.stdout}\n{linted.stderr}"  # the findings stand on standard error
    if lint_output is not None:
        problems.extend(blocking_errors(lint_output, written))
    return problems


def main(argv: list[str] | None = None) -> int:
    """Exit 0 when nothing the change wrote breaks a formality; 1 with the findings and the named gap."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0], allow_abbrev=False)
    parser.add_argument("--root", default=".", type=Path, help="repository root (default: the working directory)")
    parser.add_argument(
        "--change", default=None, help="one change under plans/changes/<name>; default: every change the branch touches"
    )
    parser.add_argument(
        "--base", default=None, help="target base commit (CI); default `origin/main` (local, after a fetch)"
    )
    args = parser.parse_args(argv)
    problems = run(args.root, args.change, args.base)
    for problem in problems:
        print(problem)
    print(NOT_MEASURED)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
