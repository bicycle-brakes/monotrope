#!/usr/bin/env python3
"""Spike only (bead coding-harness-363r.9): one writing deepseek-v4.1-flash attempt through the pinned Pi, measured.

This is not a runner route and nothing imports it. It rebuilds an already merged change from the spec and
plan its first implement attempt saw, in a scratch clone at that attempt's baseline, and measures the
result against the merged tests. Every foreign call goes through the runner's own checks, imported from
`scripts/stage2.py`:

- the pinned Pi (`require_pi`), the OpenCode Go key from the secrets file (`reviewer_key`), the scrub of
  every secret (`secret_values`, `scrub`) and the credential scan of changed files (`remove_changed_credential`);
- admission and leak check (`checked_prompt`) against this worktree's current declaration, plus a second
  leak check over the scratch clone the model can read;
- the live catalog refresh (`discover_free`), the filtered overlay (`activate_overlay`, `check_overlay`),
  the address assessment (`stage2_go.assess`) and the final Go send boundary (`dispatch_go`) around `launch`.

What differs from `run_reviewer`: the tools are `read,grep,find,ls,edit,write` (no shell), the runner's own
path lock (`scripts/stage2_repository_pathlock.mjs`) is loaded with `edit` and `write` added to its locked
tools and `.git` refused for them, the output is Pi's JSON event stream (for tokens and cost), and the
working directory is the scratch clone. The admission purpose is `any`: no `implement` purpose exists in
`model-endpoints.yaml`, so membership of any declared subgroup stands in; terms, exclusion, clearance and
residency are checked in full.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SPIKE = Path(__file__).resolve().parent
REPO = SPIKE.parents[3]
sys.path.insert(0, str(REPO / "scripts"))

import leakcheck  # noqa: E402
import model_admission  # noqa: E402
import stage2  # noqa: E402
import stage2_go  # noqa: E402

MODEL = "deepseek-v4.1-flash"
ENDPOINT = (stage2.OPENCODE, MODEL, None)
WRITE_TOOLS = "read,grep,find,ls,edit,write"
PYTHON = REPO / ".venv" / "bin" / "python"
NO_HOOKS = ("-c", "core.hooksPath=/dev/null")

LOCK_EDITS = (
    (
        'const LOCKED_TOOLS = ["read", "grep", "find", "ls"];',
        'const LOCKED_TOOLS = ["read", "grep", "find", "ls", "edit", "write"];',
    ),
    (
        'const GLOB_FIELDS = { grep: ["glob"], find: ["pattern"], read: [], ls: [] };',
        'const GLOB_FIELDS = { grep: ["glob"], find: ["pattern"], read: [], ls: [], edit: [], write: [] };',
    ),
    (
        "export default function (pi) {\n  registerPathLock(pi);\n}",
        "export default function (pi) {\n"
        "  const root = process.cwd();\n"
        '  pi.on("tool_call", async (event) => {\n'
        "    const name = event && event.toolName;\n"
        "    const args = (event && event.input) || {};\n"
        '    if ((name === "edit" || name === "write") && typeof args.path === "string") {\n'
        "      let rel;\n"
        "      try {\n"
        "        rel = path.relative(realTarget(root), realTarget(piResolve(normalize(args.path), root)));\n"
        "      } catch {\n"
        '        return { block: true, reason: "the spike cannot resolve this path inside the worktree" };\n'
        "      }\n"
        '      if (rel.split(path.sep)[0] === ".git") return { block: true, reason: "the spike refuses writes under .git" };\n'
        "    }\n"
        "    const reason = gate(name, args, root);\n"
        "    return reason === null ? undefined : { block: true, reason };\n"
        "  });\n"
        "}",
    ),
)


def write_lock(destination: Path) -> None:
    """The runner's path lock with edit and write locked too; every edit must apply exactly once."""
    text = (REPO / "scripts" / "stage2_repository_pathlock.mjs").read_text(encoding="utf-8")
    for old, new in LOCK_EDITS:
        if text.count(old) != 1:
            raise SystemExit(f"spike: the path lock changed; cannot patch {old[:40]!r}")
        text = text.replace(old, new)
    destination.write_text(text, encoding="utf-8")


def git(root: Path, *args: str, check: bool = True) -> str:
    done = subprocess.run(["git", *NO_HOOKS, *args], cwd=root, capture_output=True, text=True, check=False)
    if check and done.returncode != 0:
        raise SystemExit(f"spike: git {' '.join(args)} failed: {done.stderr.strip()}")
    return done.stdout


def clone(tree: Path, commit: str) -> None:
    """A scratch clone at `commit`: not a registered worktree, no hooks, no lane setup."""
    if tree.exists():
        raise SystemExit(f"spike: {tree} exists; choose a fresh output directory")
    subprocess.run(
        ["git", "clone", "--quiet", "--shared", "--no-checkout", str(REPO), str(tree)],
        check=True,
        capture_output=True,
    )
    git(tree, "checkout", "--quiet", "--detach", commit)


def status(root: Path) -> str:
    return git(root, "status", "--porcelain=v1", "--untracked-files=all")


def repo_status() -> str:
    """This worktree's status without the spike's own folder and index, which the operator edits meanwhile."""
    own = (f"plans/changes/{SPIKE.parent.name}/", "plans/INDEX.md")
    return "\n".join(line for line in status(REPO).splitlines() if not any(mark in line for mark in own))


def summarize(events: list[dict]) -> dict:
    """Turns, tool calls, blocked calls, usage and the stop reasons of Pi's JSON event stream."""
    usage = {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0, "cost": 0.0}
    tools: dict[str, int] = {}
    blocked: list[str] = []
    errors: list[str] = []
    stops: list[str] = []
    targets: list[str] = []
    turns = 0
    final = ""
    for event in events:
        kind = event.get("type")
        if kind == "turn_end":
            turns += 1
        elif kind == "tool_execution_start" and event.get("toolName") in ("edit", "write"):
            targets.append(f"{event.get('toolName')} {(event.get('args') or {}).get('path')}")
        elif kind == "tool_execution_end":
            name = str(event.get("toolName"))
            tools[name] = tools.get(name, 0) + 1
            if event.get("isError"):
                text = json.dumps(event.get("result"))[:300]
                blocked.append(f"{name}: {text}")
        elif kind == "message_end":
            message = event.get("message") or {}
            if message.get("role") != "assistant":
                continue
            stops.append(str(message.get("stopReason")))
            if message.get("errorMessage"):
                errors.append(str(message["errorMessage"])[:500])
            used = message.get("usage") or {}
            for field in ("input", "output", "cacheRead", "cacheWrite"):
                usage[field] += int(used.get(field) or 0)
            usage["cost"] += float((used.get("cost") or {}).get("total") or 0.0)
            texts = [part.get("text", "") for part in message.get("content") or [] if part.get("type") == "text"]
            if texts:
                final = "\n".join(texts)
    return {
        "turns": turns,
        "tool_calls": tools,
        "tool_errors": blocked,
        "write_targets": targets,
        "provider_errors": errors,
        "stop_reasons": stops,
        "usage": usage,
        "final_text": final[-4000:],
    }


def run(args: argparse.Namespace) -> int:
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    tree = out / "tree"
    stage2.require_pi()
    if args.attempt == 1:
        clone(tree, args.base)
    else:
        # The runner's retry starts from the restored baseline with the earlier attempt's diagnostics.
        git(tree, "reset", "--quiet", "--hard", args.base)
        git(tree, "clean", "-fdq")
    baseline = git(tree, "rev-parse", "HEAD").strip()
    repo_before = repo_status()
    diagnostics = [Path(p).read_text(encoding="utf-8") for p in args.diagnostics or []]

    tree_ctx = stage2.Context(tree, args.change, tree / "plans" / "changes" / args.change, args.bead)
    prompt = stage2.implementation_prompt(tree_ctx, baseline, diagnostics, None, ENDPOINT)
    (out / f"prompt-{args.attempt}.md").write_text(prompt, encoding="utf-8")

    # Admission and the leak check against this worktree's current declaration (the runner's one guard),
    # named after the spike's own change folder: the rebuilt change is archived on current main ...
    ctx = stage2.Context(REPO, SPIKE.parent.name, SPIKE.parent, "coding-harness-363r.9", purpose=model_admission.ANY)
    stage2.checked_prompt(ctx, ENDPOINT, prompt)
    # ... and a second leak check over the scratch clone, which is what the model's read tools reach.
    scanned = leakcheck.check(args.change, leakcheck.default_denylist(), tree, [("prompt", prompt)])
    print(scanned.verdict.render())
    if scanned.verdict.exit_code() != 0:
        raise SystemExit("spike: the leak check over the scratch clone is not clean; no call starts.")

    key = stage2.reviewer_key()
    secrets = [key, *(value for value in stage2.secret_values() if value != key)]
    store = stage2.discover_free(REPO, allow_empty=True).get("models_store")
    if not store:
        raise SystemExit("spike: no refreshed provider definitions; no call starts.")
    minutes = stage2.call_limit(REPO, "implement")
    record: dict = {"case": args.case, "attempt": args.attempt, "baseline": baseline, "model": MODEL}
    with tempfile.TemporaryDirectory(prefix="stage2-") as tmp:
        scratch = Path(tmp)
        agent = scratch / "agent"
        agent.mkdir()
        (agent / "settings.json").write_text(json.dumps(stage2.PI_AGENT_SETTINGS), encoding="utf-8")
        policy = stage2_go.load_address_policy(REPO)
        (agent / "models-store.json").write_text(json.dumps(store), encoding="utf-8")
        _dropped, notices = stage2.activate_overlay(agent, store, policy)
        for notice in notices:
            print(f"Address notice: {notice}", file=sys.stderr)
        home = scratch / "home"
        home.mkdir()
        stage2.check_overlay(agent, home, MODEL, policy=policy)
        row = stage2_go.definition_of(store, stage2_go.PROVIDER, MODEL)
        if row is None:
            raise SystemExit(f"spike: the refreshed definitions of {MODEL} are missing or duplicated.")
        assessment = stage2_go.assess(policy, MODEL, row)
        if not assessment.admitted:
            raise SystemExit(f"spike: {assessment.problem}")
        record["catalog_definition"] = {
            k: row.get(k) for k in ("id", "api", "reasoning", "contextWindow", "maxTokens", "cost")
        }
        lock = scratch / "repository-pathlock.mjs"
        write_lock(lock)
        prompt_file = scratch / "work-prompt.md"
        prompt_file.write_text(prompt, encoding="utf-8")
        command = [
            str(stage2.PI_WRAPPER),
            "--mode",
            "json",
            "--no-session",
            "--no-approve",
            "--no-extensions",
            "-e",
            str(lock),
            "--no-mcp",
            "--no-skills",
            "--no-context-files",
            "--no-prompt-templates",
            "--no-themes",
            "--offline",
            "--tools",
            WRITE_TOOLS,
            "--thinking",
            "max",
            "--model",
            f"{stage2.OPENCODE}/{MODEL}",
            "--append-system-prompt",
            str(prompt_file),
            f"Run the phase for {args.change} exactly as the appended instructions say.",
        ]
        env = stage2.foreign_env({"HOME": str(home), "PI_CODING_AGENT_DIR": str(agent), "OPENCODE_API_KEY": key})
        started = time.monotonic()
        record["started_utc"] = stage2.utc_now().isoformat(timespec="seconds")
        try:
            done = stage2.dispatch_go(
                REPO,
                MODEL,
                stage2.launch,
                command,
                tree,
                env,
                secrets,
                admission=None,
                destination=assessment.definition,
                configuration=agent / "models.json",
                timeout=minutes * 60.0,
                limit=f"the implement call limit of {minutes} minutes",
            )
            record["exit"] = done.returncode
            stdout, stderr = done.stdout or "", done.stderr or ""
        except stage2.StepTimedOut as error:
            record["exit"] = "timeout"
            stdout, stderr = "", str(error)
        record["seconds"] = round(time.monotonic() - started, 1)
        record["ended_utc"] = stage2.utc_now().isoformat(timespec="seconds")
    stdout, stderr = stage2.scrub(stdout, secrets), stage2.scrub(stderr, secrets)
    (out / f"events-{args.attempt}.jsonl").write_text(stdout, encoding="utf-8")
    (out / f"stderr-{args.attempt}.txt").write_text(stderr[-20000:], encoding="utf-8")
    events = []
    for line in stdout.split("\n"):
        line = line.strip()
        if line:
            with contextlib.suppress(ValueError):
                events.append(json.loads(line))
    record.update(summarize(events))
    record["credential_removed_from"] = [p.as_posix() for p in stage2.remove_changed_credential(tree, key)]
    record["changed"] = status(tree).splitlines()
    record["repo_status_unchanged"] = repo_status() == repo_before
    git(tree, "add", "-A")
    (out / f"attempt-{args.attempt}.diff").write_text(git(tree, "diff", "--cached", baseline), encoding="utf-8")
    record["diffstat"] = git(tree, "diff", "--cached", "--shortstat", baseline).strip()
    git(tree, "reset", "--quiet")
    (out / f"attempt-{args.attempt}.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in record.items() if k != "final_text"}, indent=2))
    return 0


SUMMARY = re.compile(r"=+ (.*) in [0-9.]+s")


def pytest(root: Path, files: list[str], extra: tuple[str, ...] = ()) -> dict:
    present = [f for f in files if (root / f).is_file()]
    if not present:
        return {"files": files, "result": "no test file"}
    started = time.monotonic()
    done = subprocess.run(
        [str(PYTHON), "-m", "pytest", "-q", "-p", "no:cacheprovider", *extra, *present],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    lines = (done.stdout or "").strip().splitlines()
    found = next((SUMMARY.search(line) for line in reversed(lines) if SUMMARY.search(line)), None)
    failed = [line for line in lines if line.startswith("FAILED") or line.startswith("ERROR")]
    return {
        "files": present,
        "exit": done.returncode,
        "summary": found.group(1) if found else (lines[-1] if lines else ""),
        "failed": failed[:40],
        "seconds": round(time.monotonic() - started, 1),
    }


def ruff(root: Path, files: list[str]) -> dict:
    present = [f for f in files if f.endswith(".py") and (root / f).is_file()]
    if not present:
        return {"files": [], "exit": 0}
    # The runner's format step first (FORMAT_COMMIT_HEADING in scripts/stage2.py): safe fixes, then format.
    fix = subprocess.run(
        [str(PYTHON), "-m", "ruff", "check", "--fix", "--no-cache", *present], cwd=root, capture_output=True, text=True
    )
    subprocess.run([str(PYTHON), "-m", "ruff", "format", "--no-cache", *present], cwd=root, capture_output=True)
    done = subprocess.run(
        [str(PYTHON), "-m", "ruff", "check", "--no-cache", *present], cwd=root, capture_output=True, text=True
    )
    form = subprocess.run(
        [str(PYTHON), "-m", "ruff", "format", "--check", "--no-cache", *present],
        cwd=root,
        capture_output=True,
        text=True,
    )
    return {
        "files": present,
        "exit": done.returncode or form.returncode,
        "format_step": (fix.stdout or "")[-1000:],
        "check": (done.stdout or "")[-3000:],
        "format": (form.stdout or "")[-1000:],
    }


def evaluate(args: argparse.Namespace) -> int:
    """Own checks on the model's tree, then the merged tests on the model's code, Sonnet's attempt and the merge."""
    out = Path(args.out).resolve()
    tree = out / "tree"
    result: dict = {"case": args.case}
    changed = [line[3:] for line in status(tree).splitlines()]
    code = [f for f in changed if f.endswith(".py")]
    tests = [f for f in code if f.startswith("tests/")]
    result["changed_files"] = changed
    result["own_ruff"] = ruff(tree, code)
    result["own_tests"] = pytest(tree, sorted(set(tests) | set(args.hidden)), tuple(args.pytest_arg or ()))
    # The merged tests replace the model's own test files; the model's versions are kept beside.
    saved = {}
    for name in args.hidden:
        path = tree / name
        if path.is_file():
            saved[name] = path.read_bytes()
        path.write_text(git(REPO, "show", f"{args.merged}:{name}"), encoding="utf-8")
    result["merged_tests_on_model_code"] = pytest(tree, args.hidden, tuple(args.pytest_arg or ()))
    for name in args.hidden:
        if name in saved:
            (tree / name).write_bytes(saved[name])
        else:
            git(tree, "checkout", "--quiet", "--", name, check=False)
    others = (
        ("merged_tests_on_baseline", git(tree, "rev-parse", "HEAD").strip()),
        ("merged_tests_on_sonnet_attempt", args.sonnet),
        ("merged_tests_on_merge", args.merged),
    )
    for label, commit in others:
        other = out / f"check-{label}"
        if other.exists():
            shutil.rmtree(other)
        clone(other, commit)
        for name in args.hidden:
            (other / name).write_text(git(REPO, "show", f"{args.merged}:{name}"), encoding="utf-8")
        result[label] = pytest(other, args.hidden, tuple(args.pytest_arg or ()))
        shutil.rmtree(other)
    (out / "evaluation.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="verb", required=True)
    one = sub.add_parser("run")
    one.add_argument("--case", required=True)
    one.add_argument("--change", required=True)
    one.add_argument("--bead", required=True)
    one.add_argument("--base", required=True)
    one.add_argument("--out", required=True)
    one.add_argument("--attempt", type=int, default=1)
    one.add_argument("--diagnostics", action="append")
    two = sub.add_parser("evaluate")
    two.add_argument("--case", required=True)
    two.add_argument("--out", required=True)
    two.add_argument("--merged", required=True)
    two.add_argument("--sonnet", required=True)
    two.add_argument("--hidden", action="append", required=True)
    two.add_argument("--pytest-arg", action="append")
    three = sub.add_parser("summarize")
    three.add_argument("events")
    args = parser.parse_args(argv)
    if args.verb == "summarize":
        lines = Path(args.events).read_text(encoding="utf-8").split("\n")
        events = []
        for line in lines:
            with contextlib.suppress(ValueError):
                events.append(json.loads(line))
        print(json.dumps(summarize([e for e in events if isinstance(e, dict)]), indent=2))
        return 0
    return run(args) if args.verb == "run" else evaluate(args)


if __name__ == "__main__":
    raise SystemExit(main())
