#!/usr/bin/env python3
"""stage2_session.py - the checked interactive session behind `stage2.py session`.

**What this is.** The mechanics of one interactive Pi or Codex session in a new
macOS Terminal window: the model resolved against the declaration, the handover
read as the first prompt, the runner-supplied Pi policy extension copied in and
confirmed loaded, and the dispatch to Terminal with an audit line in
`findings.md`. An `opencode-go/<model>` id names the endpoint, not the program:
it starts Pi (maintainer's answer Q-5); the OpenCode CLI is never called.
`scripts/stage2.py` is the only way a foreign model starts; this file runs only
through it and is never a second entry point.

**Why the runner module travels as a parameter.** Under `python3
scripts/stage2.py` the file runs as `__main__`, and an `import stage2` here
would load it a second time - with second `Refused` and `CallFailed` classes
that `main()` does not catch. So the helper receives the invoking module and
uses its exception types, its `preflight`, `checked_prompt` and `foreign_env`,
and its findings helpers.

**What a session refuses** (exit 2, before anything starts): a platform other
than macOS, an invocation outside the change's dedicated worktree
(`<main checkout>/.claude/worktrees/<change>`, attached branch, that directory
as the working one), a model the declaration does not clear for a session
transport, a handover that is missing, empty, unreadable, oversized, NUL-bound
or resolving outside the worktree, a missing CLI or `osascript`, a Pi that is not
the pinned version, a policy extension that did not load, an initial Go model
whose checked binding the record and the pinned catalog cannot establish, a prompt over 32 KiB, a launch file whose
content passes 64 KiB once quoted, a typed command over 1,023 UTF-8 bytes, a launch path with a control byte or
bytes that are not valid UTF-8, a launch-line tool (`/bin/sh`, `/bin/cat`, `/bin/rm`, `shasum`, `cut`) that is
missing, and a leak check that cannot measure or is not clean - scanned once after the handover is read and a
second time immediately before the window opens.

**What acceptance means.** Exit 0 says Terminal took the command, nothing
more: whether the CLI started, signed in or answered shows in the new window.
A dispatch that Terminal refuses exits 1 and says so in the audit.

**How the prompt travels.** Terminal is told one short command and the CLI
starts from a prompt-bearing launch file, `terminal-session.sh`, mode 0700 in
the attempt's owner-only private directory under `.stage2-sessions/`. The
launch file removes itself when the window runs it, so it cannot be replayed
without the runner. The limits, the digest check, the lifecycle and what the
audit line records are stated once, in `docs/WORKFLOW.md` ("The interactive
session"); this file's constants (`PROMPT_LIMIT`, `LAUNCH_FILE_LIMIT`,
`terminal_dispatch.TYPED_COMMAND_LIMIT`, `DIGEST_BITS`) own the numbers. The policy
extension bounds Pi's file tools and asks before a few shell commands; it is a
configuration, not confinement at the operating-system level, and a Pi session
signs in with the maintainer's own Pi agent directory, which the runner neither
reads nor writes.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

import model_admission
import stage2_go
import terminal_dispatch
import venv_guard  # noqa: F401
import yaml

SESSION_ROOT = ".stage2-sessions"
PROMPT_LIMIT = 32 * 1024
# The launch file holds the whole quoted command, prompt included; its exact content is bounded here.
LAUNCH_FILE_LIMIT = 64 * 1024
# Terminal's typed-line ceiling has one owner, the shared dispatch, which also refuses an over-long command.
TYPED_COMMAND_LIMIT = terminal_dispatch.TYPED_COMMAND_LIMIT
LAUNCHER_NAME = "terminal-session.sh"
# The tools the typed line and the launch file run, all absolute; `executables` refuses before dispatch
# when one is missing, so a window never opens on a line that cannot work.
SH = "/bin/sh"
CAT = "/bin/cat"
RM = "/bin/rm"
SHASUM = "/usr/bin/shasum"
CUT = "/usr/bin/cut"
# The one owner of the digest algorithm and width: the runner hashes with it and the typed line compares with it.
DIGEST_BITS = 256
DIGEST_HEX = DIGEST_BITS // 4
CLI_TIMEOUT = 30.0

# The one Terminal dispatch, shared with `/night` through
# `scripts/terminal_dispatch.py` (night-allow-list): the fixed AppleScript and
# the osascript call live there. These aliases keep the session's own names,
# and the dispatch below passes this module's timeout global, so its tests can
# shorten it without touching the shared constant.
SCRIPT_NAME = terminal_dispatch.SCRIPT_NAME
APPLESCRIPT = terminal_dispatch.APPLESCRIPT
OSASCRIPT_TIMEOUT = terminal_dispatch.OSASCRIPT_TIMEOUT

# The endpoints a session can dispatch, and the one CLI each drives. Anything
# else stays undeclared for sessions, whatever its modelle list says. The id
# `opencode-go/<model>` names the endpoint; the program that serves it is Pi.
TRANSPORTS = {"openai-codex": "codex", "opencode-go": "pi"}

LAUNCH_LIMITS = (
    "## The limits of this launch\n\n"
    "This session was started through `python3 scripts/stage2.py session`; the leak check covered this launch\n"
    "and this first prompt, a second time immediately before the terminal window opened. It scans nothing\n"
    "after that: not later edits, not later prompts, and not a model or agent switched in the user interface -\n"
    "stay with the model this session started with, and start any other model again through the runner. The\n"
    "terminal's tool permissions are a configuration, not a confinement at the operating-system level: shell\n"
    "commands that run, whether you approved them or the policy let them pass without a question, can read\n"
    "what the user can read."
)


def on_macos() -> bool:
    """Whether this machine dispatches to Terminal."""
    return sys.platform == "darwin"


# ---------------------------------------------------------------------------
# Where a session may run, and which model it may take
# ---------------------------------------------------------------------------


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=False)


def canonical_worktree(root: Path, change: str, runner) -> None:
    """Refuse every root but `<main checkout>/.claude/worktrees/<change>`, attached and current."""
    done = _git(root, "rev-parse", "--git-common-dir")
    if done.returncode != 0:
        raise runner.Refused(f"session runs in a worktree of the repository; git says: {done.stderr.strip()[:200]}")
    common = Path(done.stdout.strip())
    if not common.is_absolute():
        common = root / common
    main_checkout = common.resolve().parent
    canonical = main_checkout / ".claude" / "worktrees" / change
    if os.path.realpath(root) != os.path.realpath(canonical):
        raise runner.Refused(
            f"session runs in the change's dedicated worktree {canonical}, not in {root}; start it there."
        )
    # A symlink at the canonical path could alias the main checkout or any other tree: refuse the alias, and
    # refuse a root git itself names as the main working tree, whatever path led there (phase 6, F-5).
    if canonical.is_symlink() or os.path.realpath(root) == os.path.realpath(main_checkout):
        raise runner.Refused(
            f"{canonical} is a link, not a worktree of its own; the dedicated worktree is a real directory."
        )
    own = _git(root, "rev-parse", "--absolute-git-dir")
    if own.returncode != 0 or os.path.realpath(own.stdout.strip()) == os.path.realpath(common):
        raise runner.Refused("session runs in a linked worktree, never in the main checkout.")
    attached = _git(root, "symbolic-ref", "--quiet", "HEAD")
    if attached.returncode != 0:
        raise runner.Refused("session needs an attached branch; this worktree is in a detached HEAD.")
    here = Path.cwd()
    if os.path.realpath(here) != os.path.realpath(root):
        raise runner.Refused(f"session runs with the worktree root as its working directory, not {here}.")


def read_declaration(root: Path, runner) -> list[dict]:
    """The endpoint entries, or a refusal: unreadable, shapeless, unnamed or duplicate declarations refuse."""
    try:
        data = yaml.safe_load((root / "model-endpoints.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, UnicodeDecodeError, yaml.YAMLError):
        raise runner.Refused("model-endpoints.yaml cannot be read.") from None
    entries = data.get("endpunkte") if isinstance(data, dict) else None
    if not isinstance(entries, list) or not entries:
        raise runner.Refused("model-endpoints.yaml holds no list of endpoints.")
    named = []
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("name"), str) or not entry["name"]:
            raise runner.Refused("model-endpoints.yaml has an endpoint entry without a name.")
        # On Go the central list alone declares the members; its former list is not read at all.
        models = None if entry["name"] == model_admission.GO else entry.get("modelle")
        if models is not None and (not isinstance(models, list) or not all(isinstance(m, str) for m in models)):
            raise runner.Refused(f"the endpoint {entry['name']} declares modelle that is not a list of model ids.")
        named.append(entry)
    names = [entry["name"] for entry in named]
    duplicates = sorted({name for name in names if names.count(name) > 1})
    if duplicates:
        raise runner.Refused(
            f"model-endpoints.yaml declares {', '.join(duplicates)} twice; the declaration is ambiguous."
        )
    return named


def resolve_endpoint(root: Path, model: str, runner) -> tuple[tuple[str, str, None], str, str]:
    """The endpoint, the transport and the CLI's model selection for this exact id, or a refusal.

    A plain id selects only what `openai-codex` lists. A full `opencode-go/<model>` id selects `opencode-go`
    when that entry admits `<model>` for any purpose - the endpoint is called with the bare id, Pi's `--model` takes the
    provider/model pair. No alias, no suffix guessing, no approval of an endpoint the file does not name.
    """
    if not model or model.split() != [model]:
        raise runner.Refused("name the model exactly as model-endpoints.yaml lists it, one id without whitespace.")
    entries = read_declaration(root, runner)
    prefix = "opencode-go/"
    if model.startswith(prefix):
        name, bare = "opencode-go", model[len(prefix) :]
        if not bare or "/" in bare:
            raise runner.Refused(f"`{model}` is not one opencode-go/<model> id; the session guesses no model.")
        if not any(entry["name"] == name and bare in _members(entry, runner) for entry in entries):
            raise runner.Refused(f"no declared endpoint opencode-go lists {bare}; the session invents no approval.")
    else:
        name, bare = "openai-codex", model
        codex = next((entry for entry in entries if entry["name"] == name), None)
        if codex is None or model not in _members(codex, runner):
            listed = [entry["name"] for entry in entries if model in _members(entry, runner)]
            if "opencode-go" in listed:
                raise runner.Refused(
                    f"opencode-go takes the full id opencode-go/{model}; `{model}` alone selects nothing."
                )
            if listed:
                raise runner.Refused(
                    f"the endpoint {', '.join(sorted(listed))} lists {model} but has no session transport; "
                    f"session dispatches {' and '.join(sorted(TRANSPORTS))} only."
                )
            raise runner.Refused(f"no declared endpoint lists the model {model}; the session invents no approval.")
    problem = runner.declaration_problem(root, name, bare, model_admission.ANY)
    if problem:
        raise runner.Refused(problem)
    return (name, bare, None), TRANSPORTS[name], model


def _members(entry: dict, runner) -> list[str]:
    """The entry's declared members, on Go for any purpose."""
    try:
        return model_admission.members(entry, model_admission.ANY)
    except model_admission.DeclarationError as error:
        raise runner.Refused(str(error)) from None


# ---------------------------------------------------------------------------
# The handover as the first prompt
# ---------------------------------------------------------------------------


def handover_prompt(ctx, handover: str | None, runner) -> tuple[str, str]:
    """The prompt and the handover's source: its actual text first, then the rules and the launch limits."""
    root = Path(os.path.realpath(ctx.root))
    if handover is not None and not handover.strip():
        raise runner.Refused("--handover names no file; an empty value is refused, not read as the default handover.")
    if handover is not None:
        given = Path(handover).expanduser()
        path = given if given.is_absolute() else ctx.root / given
        resolved = Path(os.path.realpath(path))
        if resolved != root and root not in resolved.parents:
            raise runner.Refused(
                f"the handover {handover} resolves to {resolved}, outside the worktree; a session sends worktree text only."
            )
        source = resolved.relative_to(root).as_posix()
    else:
        source = f"plans/changes/{ctx.change}/handover.md"
        resolved = Path(os.path.realpath(ctx.folder / "handover.md"))
        if resolved != root and root not in resolved.parents:
            raise runner.Refused(
                f"the change handover resolves to {resolved}, outside the worktree; no session starts."
            )
    if not resolved.exists():
        raise runner.Refused(f"the handover {source} does not exist.")
    if not resolved.is_file():
        raise runner.Refused(f"the handover {source} is not a regular file.")
    try:
        text = resolved.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise runner.Refused(f"the handover {source} cannot be read as UTF-8: {error}") from error
    if not text.strip():
        raise runner.Refused(f"the handover {source} is empty; a session starts with something to hand over.")
    try:
        rules = (ctx.root / "AGENTS.md").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise runner.Refused(f"AGENTS.md cannot be read: {error}") from error
    prompt = "\n\n".join(
        [text.rstrip(), "## Repository agent rules\n\n" + rules.rstrip(), LAUNCH_LIMITS, runner.READ_REQUEST]
    )
    return prompt, source


def executables(transport: str, runner) -> tuple[str, str]:
    """The resolved CLI and osascript. A missing executable refuses before any dispatch (exit 2).

    The same holds for every tool the launch line runs (`/bin/sh`, `/bin/cat`, `/bin/rm`, `shasum`, `cut`):
    a window never opens on a line that could not work.

    Pi comes only from the repository wrapper (ADR 0019): the runner's own
    pinned install, checked against the manifest - never the `pi` on PATH.
    Codex stays a PATH lookup, and osascript is the only way a window opens.
    """
    if transport == "pi":
        cli = str(runner.PI_WRAPPER)
        if not Path(cli).is_file():
            raise runner.Refused(
                f"the repository Pi wrapper {cli} is missing; a session cannot start. "
                "Set the pinned install up with: bash tools/pi/install.sh (see tools/pi/README.md)."
            )
    else:
        cli = shutil.which("codex")
        if cli is None:
            raise runner.Refused("the codex CLI is not on PATH; a session cannot start.")
    terminal = shutil.which("osascript")
    if terminal is None:
        raise runner.Refused("osascript is not on PATH; session dispatch needs macOS Terminal.")
    for tool in (SH, CAT, RM, SHASUM, CUT):
        if not (Path(tool).is_file() and os.access(tool, os.X_OK)):
            raise runner.Refused(f"{tool} is missing or not executable; the launch line needs it; no session starts.")
    return cli, terminal


# ---------------------------------------------------------------------------
# The runner-supplied Pi policy, copied in and confirmed loaded
# ---------------------------------------------------------------------------

# The one extension a Pi session loads: plain ESM with no imports beyond node's own, so a copy runs anywhere.
# Its handlers are tested without Pi in tests/test_stage2_session_policy.py.
POLICY_SOURCE = Path(__file__).resolve().parent / "stage2_session_policy.mjs"
POLICY_FILE = "stage2-session-policy.mjs"
# The flag that extension registers; `pi --help` lists it when the file is loaded.
POLICY_FLAG = "--stage2-session-policy"
# The sidecar beside the policy copy that binds the checked initial Go model,
# and the fields of the checked definition that cross into it: the model's own
# facts and its checked base, never a credential, header or request parameter.
MODEL_SIDECAR = "checked-model.json"
MODEL_SIDECAR_FIELDS = (
    "id",
    "name",
    "api",
    "baseUrl",
    "reasoning",
    "input",
    "contextWindow",
    "maxTokens",
    "cost",
    "compat",
    "thinkingLevelMap",
    "inputLimits",
)


def install_policy(private: Path, runner) -> Path:
    """Copy the extension into the session's private directory; the copy, not the source, is what Pi loads.

    The extension refuses writes to its own file, and a copy under `.stage2-sessions/` is one the session's
    file tools may not touch either, whereas `scripts/` holds a tracked file of the worktree.
    """
    copy = private / POLICY_FILE
    try:
        shutil.copyfile(POLICY_SOURCE, copy)
    except OSError as error:
        raise runner.Refused(f"the policy extension {POLICY_SOURCE.name} could not be copied: {error}") from error
    return copy


def confirm_loaded(root: Path, cli: str, extension: Path, runner) -> None:
    """Refuse unless Pi, started with only this extension, lists the extension's flag.

    This confirms that the extension *loaded*, not how it behaves; its handlers are tested without Pi
    (maintainer's answer Q-1). No model is called and no output is printed. A scratch `HOME` and agent
    directory keep this call from reading anything of the maintainer's; only the flag line is looked for.
    """
    with tempfile.TemporaryDirectory(prefix="stage2-session-") as scratch:
        env = runner.foreign_env({"HOME": scratch, "PI_CODING_AGENT_DIR": scratch})
        try:
            done = subprocess.run(
                [cli, "--no-extensions", "-e", str(extension), "--offline", "--no-approve", "--help"],
                cwd=root,
                env=env,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=CLI_TIMEOUT,
                check=False,
            )
        except subprocess.TimeoutExpired as error:
            raise runner.Refused(
                f"pi --help did not answer within {CLI_TIMEOUT:g}s; the policy extension is not confirmed loaded."
            ) from error
        except OSError as error:
            raise runner.Refused(f"pi --help could not be started: {error}") from error
    if done.returncode != 0:
        raise runner.Refused(f"pi --help exited {done.returncode}; the policy extension is not confirmed loaded.")
    if not re.search(rf"(?<![\w-]){re.escape(POLICY_FLAG)}(?![\w-])", done.stdout):
        raise runner.Refused(
            "pi did not list the policy extension's flag; the extension did not load, and no session starts."
        )


def checked_session_model(root: Path, bare: str, runner) -> tuple[dict, stage2_go.Assessment]:
    """The checked definition a session's initial Go model binds, resolved offline.

    The definition's own fields come from the pinned install's shipped catalog
    (a runner-owned file, never the user's agent directory). Its explicit base
    is preserved; only an omitted base takes the record's wire-API default.
    A same-host path move carries a notice into the launch audit. No
    credential-bearing file is read, and the user's saved
    login stays where it is: the binding composes with it inside Pi.
    """
    try:
        policy = stage2_go.load_address_policy(root)
    except stage2_go.RecordUnusable as error:
        raise runner.Refused(f"the Go address record is unusable: {error}") from None
    catalog = (
        Path(runner.PI_WRAPPER).resolve().parent
        / "node_modules"
        / "@earendil-works"
        / "pi-ai"
        / "dist"
        / "providers"
        / "data"
        / f"{stage2_go.PROVIDER}.json"
    )
    try:
        data = json.loads(catalog.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        raise runner.Refused(
            f"the pinned install's {stage2_go.PROVIDER} catalog cannot be read; "
            "the session cannot bind its model offline."
        ) from None
    sections = [(api, part) for api, part in data.items() if isinstance(part, dict) and f"chat:{bare}" in part]
    if len(sections) != 1:
        raise runner.Refused(
            f"the pinned install's catalog carries {bare} under {len(sections)} wire apis; "
            "the session binds no ambiguous model."
        )
    api, part = sections[0]
    definition = part[f"chat:{bare}"]
    if not isinstance(definition, dict) or ("api" in definition and definition["api"] != api):
        raise runner.Refused(
            f"the pinned install's catalog section and entry disagree on the wire api for {bare}; "
            "the session binds no inconsistent model."
        )
    verdict = stage2_go.assess(policy, bare, {**definition, "api": api})
    if not verdict.admitted:
        raise runner.Refused(verdict.problem)
    return {name: verdict.definition[name] for name in MODEL_SIDECAR_FIELDS if name in verdict.definition}, verdict


def confirm_binding(root: Path, cli: str, extension: Path, bare: str, runner) -> None:
    """Refuse unless Pi, loaded with the policy and the checked-model sidecar, resolves the bound model.

    This proves the installed Pi accepts the binding - the definition's schema
    and its registration - before the window opens; that the resolved base
    stays the checked one is held against real Pi by
    `tests/test_pi_contract.py`. No model is called and no output is printed;
    a scratch `HOME` and agent directory keep this call from reading anything
    of the maintainer's.
    """
    with tempfile.TemporaryDirectory(prefix="stage2-session-") as scratch:
        env = runner.foreign_env({"HOME": scratch, "PI_CODING_AGENT_DIR": scratch})
        try:
            done = subprocess.run(
                [cli, "--no-extensions", "-e", str(extension), "--offline", "--no-approve", "--list-models"],
                cwd=root,
                env=env,
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=CLI_TIMEOUT,
                check=False,
            )
        except subprocess.TimeoutExpired as error:
            raise runner.Refused(
                f"pi --list-models did not answer within {CLI_TIMEOUT:g}s; the checked model binding is not confirmed."
            ) from error
        except OSError as error:
            raise runner.Refused(f"pi --list-models could not be started: {error}") from error
    if done.returncode != 0:
        raise runner.Refused(f"pi --list-models exited {done.returncode}; the checked model binding is not confirmed.")
    if not re.search(rf"\b{re.escape(stage2_go.PROVIDER)}\s+{re.escape(bare)}\b", done.stdout):
        raise runner.Refused(
            f"pi did not resolve {stage2_go.PROVIDER}/{bare} from the checked binding; no session starts."
        )


# ---------------------------------------------------------------------------
# Launch files, the shell command and the dispatch
# ---------------------------------------------------------------------------


def prepare(root: Path, transport: str, cli: str, runner) -> Path:
    """A fresh owner-only (mode 0700) directory `<transport>-<attempt id>` under `.stage2-sessions/`.

    The mode is forced before any content is written, whatever the umask says. The directory then gets the fixed
    AppleScript and, for Pi, the policy extension; the launch file follows in `run`. The attempt id in the name is
    the one the audit line carries. Nothing user-owned is written or replaced: a preparation failure removes only
    what this call created, and an attempt path that already exists is refused, never deleted.
    """
    base = root / SESSION_ROOT
    if base.is_symlink() or (base.exists() and not base.is_dir()):
        raise runner.Refused(
            f"{SESSION_ROOT}/ is a link or not a directory; the runner writes session policies only into a real directory there."
        )
    private = base / f"{transport}-{uuid.uuid4().hex[:12]}"
    try:
        private.mkdir(parents=True)
    except FileExistsError as error:
        # Not created by this call: it may be the user's own, so it stays untouched.
        raise runner.Refused(f"the session directory {private} already exists; it is left as it is.") from error
    except OSError as error:
        raise runner.Refused(f"the session directory {private} could not be created: {error}") from error
    try:
        # Owner-only before any content is written, whatever the umask says.
        private.chmod(0o700)
    except OSError as error:
        shutil.rmtree(private, ignore_errors=True)
        raise runner.Refused(f"the session directory {private} could not be created: {error}") from error
    script = private / SCRIPT_NAME
    try:
        script.write_text(APPLESCRIPT, encoding="utf-8")
    except OSError as error:
        shutil.rmtree(private, ignore_errors=True)
        raise runner.Refused(f"the launch script {script} could not be written: {error}") from error
    if transport == "pi":
        try:
            confirm_loaded(root, cli, install_policy(private, runner), runner)
        except BaseException:  # any failure, an unwritable temp directory or Ctrl-C included
            shutil.rmtree(private, ignore_errors=True)
            raise
    return private


def cli_argv(transport: str, root: Path, cli: str, model: str, prompt: str, extension: Path | None = None) -> list[str]:
    """The one interactive form per transport: no headless verb, no fallback, no extra writable directory.

    The prompt can begin with `---` (a handover's frontmatter) or with a word that is a subcommand. Codex
    and Pi get it after `--`, the end of their options. Pi reads a prompt that starts with `@` as a file name,
    which is why `run` refuses such a prompt; Pi has no print or RPC mode here, so the window stays interactive.
    """
    if transport == "codex":
        return [
            cli,
            "--no-daemon",
            "--model",
            model,
            "--cd",
            str(root),
            "--sandbox",
            "workspace-write",
            "--ask-for-approval",
            "on-request",
            "--",
            prompt,
        ]
    # Discovery is off like in the reviewer call (spec criterion 11): no MCP servers (an MCP file tool would
    # bypass the policy's worktree bounds), skills, prompt templates or themes. Context files stay on, so the
    # session reads the repository's AGENTS.md (maintainer, 2026-10-09).
    return [
        cli,
        "--no-extensions",
        "--no-mcp",
        "--no-skills",
        "--no-prompt-templates",
        "--no-themes",
        "-e",
        str(extension),
        "--offline",
        "--no-approve",
        "--model",
        model,
        "--",
        prompt,
    ]


def launch_file_content(root: Path, env: dict[str, str], argv: list[str]) -> str:
    """The launch file's content: a line that removes the file, then the one command that starts the CLI.

    The first line deletes the file as the shell begins reading it (`$0` is its path; the open file stays
    readable), so a launch file that has run cannot be replayed without the runner. `cd`, the `/usr/bin/env -i`
    assignments and every argument are quoted separately, so paths and prompt text stay data: quotes,
    substitutions and newlines in them execute nothing extra. The absolute `env` does not depend on the PATH it
    is about to replace; `argv` already starts with the CLI.
    """
    assignments = [f"{shlex.quote(key)}={shlex.quote(value)}" for key, value in sorted(env.items())]
    command = " ".join(
        ["cd", shlex.quote(str(root)), "&&", "exec", "/usr/bin/env", "-i", *assignments]
        + [shlex.quote(argument) for argument in argv]
    )
    return f'{RM} -f -- "$0"\n{command}'


def write_launcher(private: Path, content: str, runner) -> tuple[Path, str]:
    """Write the exact launch-file content, mode 0700, and return it with its digest (`DIGEST_BITS`).

    The content is the whole launch file, prompt included, with no wrapper bytes; its UTF-8 size is bounded
    by `LAUNCH_FILE_LIMIT` and anything longer, or not encodable as UTF-8, refuses before the file exists.
    """
    try:
        data = content.encode("utf-8")
    except UnicodeEncodeError as error:
        raise runner.Refused(
            f"the launch file content is not valid UTF-8 ({error.reason}); no session starts."
        ) from error
    if len(data) > LAUNCH_FILE_LIMIT:
        raise runner.Refused(
            f"the launch file content is {len(data)} UTF-8 bytes; the launch transport takes at most {LAUNCH_FILE_LIMIT}."
        )
    launcher = private / LAUNCHER_NAME
    try:
        fd = os.open(launcher, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o700)
        try:
            os.fchmod(fd, 0o700)
            view = memoryview(data)
            while view:
                view = view[os.write(fd, view) :]
        finally:
            os.close(fd)
    except OSError as error:
        raise runner.Refused(f"the launch file {launcher} could not be written: {error}") from error
    return launcher, hashlib.new(f"sha{DIGEST_BITS}", data).hexdigest()


def terminal_command(launcher: Path, digest: str, runner) -> str:
    """The one short line Terminal is told to type: verify the recorded digest, then run the launch file.

    The body is single-quoted POSIX sh grammar, so zsh, bash and fish pass it to `/bin/sh` unchanged. The digest
    is a literal of this line, which no process can rewrite from the launch file's side; the path is data after
    the body, so quotes in it execute nothing. The check first requires a regular file, so a FIFO or a device put
    in its place cannot block the read; a missing, unreadable, non-regular or changed launch file fails the
    comparison and nothing starts. A change between this check and the execution is not excluded.
    """
    text = str(launcher)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as error:
        raise runner.Refused(f"the launch file path is not valid UTF-8 ({error.reason}); no session starts.") from error
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise runner.Refused("the launch file path contains a control byte; the terminal line editor would act on it.")
    body = (
        f'[ -f "$1" ] && [ "$({CAT} "$1" | {SHASUM} -a {DIGEST_BITS} | {CUT} -c1-{DIGEST_HEX})" = {digest} ] '
        f'|| {{ echo "launcher digest check failed" >&2; exit 1; }}; exec {SH} "$1"'
    )
    command = f"{SH} -c {shlex.quote(body)} sh {shlex.quote(text)}"
    size = len(command.encode("utf-8"))
    if size > TYPED_COMMAND_LIMIT or "\n" in command:
        raise runner.Refused(
            f"the dispatched command is {size} UTF-8 bytes; Terminal takes at most {TYPED_COMMAND_LIMIT} per line."
        )
    return command


def dispatch(terminal: str, script: Path, command: str) -> tuple[bool, str]:
    """Hand the one command line to Terminal through the shared dispatch. Returns (accepted, why-not)."""
    return terminal_dispatch.dispatch(terminal, script, command, OSASCRIPT_TIMEOUT)


# ---------------------------------------------------------------------------
# The audit line in findings.md
# ---------------------------------------------------------------------------


def audit_line(
    runner,
    attempt: str,
    selection: str,
    endpoint: tuple[str, str, None],
    source: str,
    result,
    launcher: Path,
    digest: str,
) -> str:
    """One line with the date, the launch facts and the counts the scan measured - pending until dispatch.

    It names the launch file and its expected digest, and says the window reads the file once and removes it:
    an accepted dispatch is not a started session while that file is still needed, so it must not be cleaned
    away (`.stage2-sessions/`) before the window has run it.
    """
    return (
        f"Stage-2 session, {runner.today()}: attempt {attempt} · model {selection} · endpoint {endpoint[0]} · "
        f"handover {source} · leak check clean over {result.files} files, {result.commits} commits, "
        f"{result.rules} rules · launch file {launcher} (sha{DIGEST_BITS} {digest}), needed until the window "
        "has run and removed it · dispatch pending."
    )


def write_pending(ctx, runner, line: str, producer: str) -> None:
    """Persist the pending audit before anything is dispatched; an unwritable audit starts no session."""
    try:
        if not ctx.findings.exists():
            ctx.findings.write_text(runner.findings_header(ctx, producer), encoding="utf-8")
        runner.append(ctx.findings, line)
    except OSError as error:
        raise runner.CallFailed(
            f"the pending audit could not be written: {error}; no session starts and its launch file is removed."
        ) from error


def finalize(ctx, runner, attempt: str, status: str) -> None:
    """Turn this attempt's `dispatch pending.` into its end state; nothing else in the file moves."""
    try:
        text = ctx.findings.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise runner.CallFailed(
            f"the audit for attempt {attempt} cannot be read: {error}; the pending line stands."
        ) from error
    lines = text.splitlines()
    pending = " · dispatch pending."
    # Only the line's own ending is the status: a handover path may contain the same words (phase 6, F-7).
    hits = [i for i, line in enumerate(lines) if f"attempt {attempt} ·" in line and line.endswith(pending)]
    if len(hits) != 1:
        state = "missing" if not hits else "not unique"
        raise runner.CallFailed(f"the pending audit line for attempt {attempt} is {state}; the status stays open.")
    lines[hits[0]] = lines[hits[0]][: -len(pending)] + f" · dispatch {status}."
    # Written beside the file and moved over it: a failed write leaves the old record whole (phase 6, F-6).
    staged = ctx.findings.with_name(f".{ctx.findings.name}.{attempt}.tmp")
    try:
        staged.write_text("\n".join(lines) + ("\n" if text.endswith("\n") else ""), encoding="utf-8")
        staged.replace(ctx.findings)
    except OSError as error:
        staged.unlink(missing_ok=True)
        raise runner.CallFailed(
            f"the audit for attempt {attempt} could not be updated: {error}; the pending line stands."
        ) from error
    try:
        runner.stamp_updated(ctx.findings)
    except OSError as error:
        raise runner.CallFailed(f"the audit for attempt {attempt} was updated but not re-stamped: {error}.") from error


# ---------------------------------------------------------------------------
# The one entry, called from stage2.py only
# ---------------------------------------------------------------------------


def run(root: Path, change: str, model: str, handover: str | None, runner) -> None:
    """One checked session: worktree, declaration, handover, two scans, policy, dispatch, audit."""
    root = Path(root)
    if not on_macos():
        raise runner.Refused("session dispatches to macOS Terminal; this platform is not supported.")
    canonical_worktree(root, change, runner)
    endpoint, transport, selection = resolve_endpoint(root, model, runner)
    ctx = runner.preflight(root, change, endpoint, purpose=model_admission.ANY)
    prompt, source = handover_prompt(ctx, handover, runner)
    if "\x00" in prompt:
        raise runner.Refused("the handover text holds a NUL byte; the launch transport cannot carry it.")
    if len(prompt.encode("utf-8")) > PROMPT_LIMIT:
        raise runner.Refused(
            f"the prompt is {len(prompt.encode('utf-8'))} UTF-8 bytes; a session takes at most {PROMPT_LIMIT}."
        )
    cli, terminal = executables(transport, runner)
    for label, value in (("worktree path", str(root)), ("CLI path", cli)):
        try:
            value.encode("utf-8")
        except UnicodeEncodeError:
            raise runner.Refused(f"the {label} is not valid UTF-8; the launch file cannot carry it.") from None
    if transport == "pi":
        if prompt.startswith("@"):
            raise runner.Refused(
                "the handover text starts with `@`; Pi would read the rest as a file name, so no session starts."
            )
        runner.require_pi()
    runner.checked_prompt(ctx, endpoint, prompt)
    private = prepare(root, transport, cli, runner)
    producer = "codex" if transport == "codex" else "pi"
    try:
        destination = None
        address_notice = None
        if transport == "pi":
            # The initial model binds offline, before anything dispatches: the
            # checked definition goes into the private launch directory as the
            # sidecar the policy copy reads, and the installed Pi must resolve
            # it - otherwise the preparation refuses and no session starts.
            binding, verdict = checked_session_model(root, endpoint[1], runner)
            address_notice = verdict.notice
            try:
                # The extension's binding record: the provider and the checked
                # definition it registers - the flat effective definition itself
                # stays the dispatch destination.
                (private / MODEL_SIDECAR).write_text(
                    json.dumps({"provider": stage2_go.PROVIDER, "model": binding}), encoding="utf-8"
                )
            except OSError as error:
                raise runner.Refused(
                    f"the checked model could not be written into the private launch directory: {error}"
                ) from error
            confirm_binding(root, cli, private / POLICY_FILE, endpoint[1], runner)
            destination = binding
        # The launch file is prepared before the second scan, which stays immediately before audit and dispatch.
        launcher, digest = write_launcher(
            private,
            launch_file_content(
                root,
                runner.foreign_env({}),
                cli_argv(transport, root, cli, selection, prompt, private / POLICY_FILE),
            ),
            runner,
        )
        command = terminal_command(launcher, digest, runner)
        result = runner.checked_prompt(ctx, endpoint, prompt)
        # One id for the directory name and the audit line: a reader finds the file from the line.
        attempt = private.name.removeprefix(f"{transport}-")

        def send():
            line = audit_line(runner, attempt, selection, endpoint, source, result, launcher, digest)
            if address_notice:
                line = f"Address notice: {address_notice}\n\n{line}"
            write_pending(ctx, runner, line, producer)
            return dispatch(terminal, private / SCRIPT_NAME, command)

        if endpoint[0] == "opencode-go":
            accepted, detail = runner.dispatch_go(
                root, endpoint[1], send, destination=destination, configuration=private / MODEL_SIDECAR
            )
        else:
            accepted, detail = send()
    except BaseException:  # any failure before the dispatch, Ctrl-C included, leaves no private directory
        shutil.rmtree(private, ignore_errors=True)
        raise
    if not accepted:
        shutil.rmtree(private, ignore_errors=True)
        finalize(ctx, runner, attempt, f"failed ({detail})")
        raise runner.CallFailed(f"Terminal dispatch failed: {detail}")
    finalize(ctx, runner, attempt, "accepted")
    print(
        f"session: Terminal accepted the launch of {selection} in {root} (attempt {attempt}); acceptance is "
        "not a statement about the CLI, the login or the model - what follows shows in the new window. "
        f"The launch file {launcher} stays until that window has run and removed it; do not clean "
        f"{SESSION_ROOT}/ before."
    )
