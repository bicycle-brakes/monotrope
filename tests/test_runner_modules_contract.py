"""The architecture and compatibility contract of the runner split (spec runner-modules).

Each check is a function of a tree, so its test runs it twice: on this
repository, and on a small tree of its own with the fault planted. Until the
first module is cut, the checks of existing modules run over the empty set here,
and the planted trees are what shows that they bite.
"""

from __future__ import annotations

import ast
import importlib
import os
import subprocess
import sys
import types
import warnings
from collections import Counter
from collections.abc import Callable
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import pr_sync  # noqa: E402
import runner_clock_guard  # noqa: E402
import runner_sources  # noqa: E402
import split_compare  # noqa: E402
import split_rename  # noqa: E402
import stage2  # noqa: E402

# The `scripts/stage2_*.py` files that existed at caac1f7e5: outside the map until their own slice (criterion 4).
EXISTING = frozenset(
    {
        "stage2_availability",
        "stage2_free",
        "stage2_go",
        "stage2_research_dispatch",
        "stage2_research_history",
        "stage2_research_judge",
        "stage2_research_limits",
        "stage2_research_map",
        "stage2_research_refs",
        "stage2_research_report",
        "stage2_research_run",
        "stage2_research_snapshot",
        "stage2_research_store",
        "stage2_review_lenses",
        "stage2_review_policy",
        "stage2_review_start",
        "stage2_runs",
        "stage2_session",
        "stage2_swarm",
    }
)
SIZE_REPORT_LINES = 2000
# Reads through `stage2.`, `runner.` or `self.runner.` that are not reads of the facade: (file, name, reason).
EXEMPT_READS = (("lanes.py", "is_file", "`runner` there is the Path of a worktree's runner file"),)
CORE_STDLIB = frozenset(
    "__future__ bisect collections copy dataclasses difflib enum fnmatch functools hashlib heapq itertools "
    "json math operator os re shlex string textwrap types typing unicodedata".split()
)
CORE_OS_PATH = frozenset({"join", "split", "basename", "dirname", "normpath", "splitext"})
CORE_FORBIDDEN_CALLS = frozenset({"open", "print", "input", "eval", "exec", "__import__"})
MUTATORS = frozenset("append extend insert pop remove clear update add discard setdefault popitem sort reverse".split())
JSON_NAMES = frozenset({"str", "int", "float", "bool"})


# ---------------------------------------------------------------------------
# The map against the tree
# ---------------------------------------------------------------------------


def load_map(root: Path) -> dict:
    return yaml.safe_load((root / "scripts" / "stage2_module_map.yaml").read_text(encoding="utf-8"))


def existing_modules(root: Path) -> dict[str, Path]:
    paths = {name: root / "scripts" / f"{name}.py" for name in load_map(root)["modules"]}
    return {name: path for name, path in paths.items() if path.is_file()}


def definitions(body: list[ast.stmt]) -> list[str]:
    """Every name the module-level statements define, imports and the `__main__` block aside."""
    found: list[str] = []
    for node in body:
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
            found.append(node.name)
        elif isinstance(node, ast.Assign | ast.AnnAssign):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in targets:
                parts = target.elts if isinstance(target, ast.Tuple | ast.List) else [target]
                found.extend(part.id for part in parts if isinstance(part, ast.Name))
        elif isinstance(node, ast.If) and "__name__" not in ast.unparse(node.test):
            found += definitions(node.body) + definitions(node.orelse)
        elif isinstance(node, ast.Try):
            found += definitions(node.body) + definitions(node.orelse) + definitions(node.finalbody)
    return found


def _file_definitions(path: Path) -> set[str]:
    return set(definitions(ast.parse(path.read_text(encoding="utf-8")).body))


def map_problems(root: Path) -> list[str]:
    """Where the module map and the tree place a definition differently."""
    data = load_map(root)
    entries = {**data.get("modules", {}), "stage2": data.get("facade", {})}
    listed = Counter(name for entry in entries.values() for name in entry.get("definitions", []))
    problems = [f"listed more than once: {name}" for name, count in listed.items() if count > 1]
    facade = _file_definitions(root / "scripts" / "stage2.py")
    present = existing_modules(root)
    for module, entry in entries.items():
        if not str(entry.get("purpose", "")).strip() or not isinstance(entry.get("effects"), bool):
            problems.append(f"{module} has no purpose sentence or no `effects` flag")
        names = set(entry.get("definitions", []))
        if module in present:
            held = _file_definitions(present[module])
            problems += [f"{module} lacks the listed definition {name}" for name in sorted(names - held)]
            problems += [f"{module} holds the unlisted definition {name}" for name in sorted(held - names)]
        else:
            problems += [f"{name} of {module} does not stand in scripts/stage2.py" for name in sorted(names - facade)]
    moved = {name for module in present for name in entries[module].get("definitions", [])}
    problems += [f"a moved definition still stands in scripts/stage2.py: {name}" for name in sorted(moved & facade)]
    problems += [f"scripts/stage2.py defines {name}, listed nowhere" for name in sorted(facade - set(listed))]
    return problems


def cut_closure_problems(root: Path) -> list[str]:
    data = load_map(root)
    cut = data.get("next_cut")
    if cut is None:
        return []
    modules = data["modules"]
    if cut not in modules:
        return [f"unknown next cut: {cut}"]
    if (root / "scripts" / f"{cut}.py").exists():
        return []
    forbidden = set(data.get("facade", {}).get("definitions", []))
    for name, entry in modules.items():
        if name != cut and not (root / "scripts" / f"{name}.py").exists():
            forbidden.update(entry.get("definitions", []))
    own = set(modules[cut]["definitions"])
    tree = ast.parse((root / "scripts" / "stage2.py").read_text(encoding="utf-8"))
    problems = []
    for node in tree.body:
        names = set(definitions([node])) & own
        if names:
            reads = {n.id for n in ast.walk(node) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
            problems.extend(
                f"{name} reads uncut {read}" for name in sorted(names) for read in sorted(reads & forbidden)
            )
    return problems


def unlisted_modules(root: Path) -> list[str]:
    listed = set(load_map(root)["modules"])
    return sorted(
        path.stem for path in (root / "scripts").glob("stage2_*.py") if path.stem not in listed | set(EXISTING)
    )


def test_module_map_matches_tree(tmp_path: Path) -> None:
    """Criteria 13 and 17. Planted fault: a definition the map lists nowhere, twice or in the wrong file."""
    assert map_problems(REPO_ROOT) == []
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "stage2.py").write_text("A = 1\nB = 2\n\n\ndef unlisted():\n    pass\n", encoding="utf-8")
    (scripts / "stage2_cut.py").write_text("C = 3\nD = 4\n", encoding="utf-8")
    entry = {"purpose": "One.", "effects": False}
    (scripts / "stage2_module_map.yaml").write_text(
        yaml.safe_dump(
            {
                "facade": {**entry, "definitions": ["A", "B"]},
                "modules": {
                    "stage2_cut": {**entry, "definitions": ["C", "E"]},
                    "stage2_later": {**entry, "definitions": ["A", "gone"]},
                },
            }
        ),
        encoding="utf-8",
    )
    problems = "\n".join(map_problems(tmp_path))
    for needle in (
        "listed more than once: A",
        "stage2_cut lacks the listed definition E",
        "stage2_cut holds the unlisted definition D",
        "gone of stage2_later does not stand",
        "defines unlisted, listed nowhere",
    ):
        assert needle in problems, needle


def test_no_unlisted_runner_module(tmp_path: Path) -> None:
    """Criterion 4. Planted fault: a new `stage2_*.py` file the map does not list."""
    assert unlisted_modules(REPO_ROOT) == []
    runner_sources.plant(tmp_path, "", "")
    (tmp_path / "scripts" / "stage2_stray.py").write_text("", encoding="utf-8")
    assert unlisted_modules(tmp_path) == ["stage2_stray"]


# ---------------------------------------------------------------------------
# The import graph
# ---------------------------------------------------------------------------


def _imported(tree: ast.Module) -> set[str]:
    """The first name of every module a file imports, `import_module` and `__import__` of a literal included."""
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.add(node.module.split(".")[0])
        elif isinstance(node, ast.Call) and node.args and isinstance(node.args[0], ast.Constant):
            called = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", None)
            if called in {"import_module", "__import__"}:
                found.add(str(node.args[0].value).split(".")[0])
    return found


def module_graph(root: Path) -> tuple[list[str], dict[str, set[str]]]:
    """(forbidden couplings, imports between the existing modules of the map)."""
    present = existing_modules(root)
    problems: list[str] = []
    edges: dict[str, set[str]] = {}
    facade = ast.parse((root / "scripts" / "stage2.py").read_text(encoding="utf-8"))
    runner_names = split_compare.runner_names(set(definitions(facade.body)), load_map(root))
    for name, path in present.items():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        imported = _imported(tree)
        if "stage2" in imported:
            problems.append(f"{name} imports the facade")
        parameters = {node.arg for node in ast.walk(tree) if isinstance(node, ast.arg)}
        runner_access = split_compare.parameter_reads(tree, runner_names)
        if "runner" in parameters or runner_access:
            problems.append(f"{name} takes a runner object")
        if any(isinstance(n, ast.Subscript) and ast.unparse(n.value) == "sys.modules" for n in ast.walk(tree)):
            problems.append(f"{name} reads sys.modules")
        edges[name] = split_compare.import_edges(imported, set(present))
    for node in ast.walk(facade):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
            continue
        target = node.func.value
        passed = [ast.unparse(arg) for arg in [*node.args, *(keyword.value for keyword in node.keywords)]]
        if isinstance(target, ast.Name) and target.id in present and "sys.modules[__name__]" in passed:
            problems.append(f"the facade passes itself to {target.id}")
    return problems, edges


def levels(edges: dict[str, set[str]]) -> tuple[dict[str, int], list[str]]:
    """(level of each module, derived from its imports; one cycle, empty when there is none)."""
    found: dict[str, int] = {}
    path: list[str] = []
    cycle: list[str] = []

    def visit(name: str) -> int:
        if name in found:
            return found[name]
        if name in path:
            if not cycle:
                cycle.extend([*path[path.index(name) :], name])
            return 0
        path.append(name)
        found_level = max((visit(dependency) + 1 for dependency in sorted(edges[name])), default=0)
        path.pop()
        found[name] = found_level
        return found_level

    for name in sorted(edges):
        visit(name)
    return found, cycle


def test_module_graph_is_acyclic(tmp_path: Path) -> None:
    """Criterion 4. Planted fault: a module imports the facade, takes a runner or closes a cycle."""
    assert cut_closure_problems(REPO_ROOT) == []
    problems, edges = module_graph(REPO_ROOT)
    derived, cycle = levels(edges)
    assert problems == [] and cycle == []
    if derived:
        warnings.warn(f"runner module levels: {sorted(derived.items(), key=lambda item: item[1])}", stacklevel=1)

    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "stage2_module_map.yaml").write_text(
        "modules:\n  stage2_a:\n    definitions: []\n  stage2_b:\n    definitions: []\n", encoding="utf-8"
    )
    (scripts / "stage2.py").write_text("import sys\nstage2_a.go(sys.modules[__name__])\n", encoding="utf-8")
    (scripts / "stage2_a.py").write_text("import stage2_b\n", encoding="utf-8")
    (scripts / "stage2_b.py").write_text("import stage2_a\nimport stage2\n\n\ndef f(runner):\n    pass\n", "utf-8")
    problems, edges = module_graph(tmp_path)
    assert problems == [
        "stage2_b imports the facade",
        "stage2_b takes a runner object",
        "the facade passes itself to stage2_a",
    ]
    assert levels(edges)[1] == ["stage2_a", "stage2_b", "stage2_a"]
    assert levels({"low": set(), "high": {"low"}}) == ({"low": 0, "high": 1}, [])


# ---------------------------------------------------------------------------
# Size, kit role
# ---------------------------------------------------------------------------


def report_sizes(root: Path) -> list[str]:
    """The modules of more than 2,000 physical lines, each named in a warning; nothing fails for size."""
    large = []
    for name, path in existing_modules(root).items():
        lines = len(path.read_text(encoding="utf-8").splitlines())
        if lines > SIZE_REPORT_LINES:
            warnings.warn(f"{name} has {lines} lines, more than {SIZE_REPORT_LINES}", stacklevel=1)
            large.append(name)
    return large


def test_module_size_is_reported(tmp_path: Path) -> None:
    """Criterion 19. Planted fault: a module above 2,000 lines goes unreported."""
    report_sizes(REPO_ROOT)
    runner_sources.plant(tmp_path, "", "# line\n" * (SIZE_REPORT_LINES + 1))
    with pytest.warns(UserWarning, match="stage2_planted has 2001 lines"):
        assert report_sizes(tmp_path) == ["stage2_planted"]
    runner_sources.plant(tmp_path, "", "# line\n" * SIZE_REPORT_LINES)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        assert report_sizes(tmp_path) == []


def kit_role_problems(root: Path) -> list[str]:
    """A module whose kit manifest entry is missing or has another role than the facade's."""
    rules = yaml.safe_load((root / "scripts" / "kit" / "manifest.yaml").read_text(encoding="utf-8"))["rules"]
    matching = [rule for rule in rules if "scripts/stage2.py".startswith(rule["prefix"])]
    facade = max(matching, key=lambda rule: len(rule["prefix"]))["rolle"]
    problems = []
    for name in existing_modules(root):
        own = [rule["rolle"] for rule in rules if rule["prefix"] == f"scripts/{name}.py"]
        if own != [facade]:
            problems.append(f"{name}: kit entries {own}, the facade's role is {facade}")
    return problems


def test_kit_role_matches_facade(tmp_path: Path) -> None:
    """Criterion 11. Planted fault: a module travels with another role than the facade, or only by the catch-all."""
    assert kit_role_problems(REPO_ROOT) == []
    runner_sources.plant(tmp_path, "", "")
    manifest = tmp_path / "scripts" / "kit" / "manifest.yaml"
    manifest.parent.mkdir()
    catch_all = {"prefix": "scripts/", "rolle": "bestand"}
    for extra, wanted in (
        ([], "kit entries []"),
        ([{"prefix": "scripts/stage2_planted.py", "rolle": "mechanismus"}], "kit entries ['mechanismus']"),
        ([{"prefix": "scripts/stage2_planted.py", "rolle": "bestand"}], ""),
    ):
        manifest.write_text(yaml.safe_dump({"rules": [catch_all, *extra]}), encoding="utf-8")
        problems = kit_role_problems(tmp_path)
        assert (wanted in problems[0]) if wanted else problems == [], problems


# ---------------------------------------------------------------------------
# The facade: compatibility and forwarding
# ---------------------------------------------------------------------------


def facade_reads(root: Path) -> set[tuple[str, str]]:
    """(file, name) of every read of the facade in a non-test script.

    The facade is `stage2`, `runner`, `self.runner` or an import alias of `stage2`; a read is an
    attribute, a `getattr` with a literal name or a `from stage2 import`. A parameter or a field
    that holds the facade under another name is not followed.
    """
    found: set[tuple[str, str]] = set()
    for path in sorted((root / "scripts").rglob("*.py")):
        if path.name.startswith("test_"):
            continue
        nodes = list(ast.walk(ast.parse(path.read_text(encoding="utf-8"))))
        receivers = {"stage2", "runner", "self.runner"} | {
            alias.asname
            for node in nodes
            if isinstance(node, ast.Import)
            for alias in node.names
            if alias.name == "stage2" and alias.asname
        }
        for node in nodes:
            match node:
                case ast.ImportFrom(module="stage2"):
                    found.update((path.name, alias.name) for alias in node.names)
                    continue
                case ast.Attribute(value=base, attr=name):
                    pass
                case ast.Call(func=ast.Name(id="getattr"), args=[base, ast.Constant(value=str() as name), *_]):
                    pass
                case _:
                    continue
            if isinstance(base, ast.Name | ast.Attribute) and ast.unparse(base) in receivers:
                found.add((path.name, name))
    return found


def unresolved_reads(root: Path, resolves: Callable[[str], bool]) -> list[tuple[str, str]]:
    exempt = {(file, name) for file, name, _reason in EXEMPT_READS}
    return sorted(read for read in facade_reads(root) - exempt if not resolves(read[1]))


def moved_homes(root: Path) -> dict[str, types.ModuleType]:
    """Each moved name and its imported home module."""
    modules = load_map(root)["modules"]
    homes: dict[str, types.ModuleType] = {}
    for module in existing_modules(root):
        homes.update(dict.fromkeys(modules[module]["definitions"], importlib.import_module(module)))
    return homes


def forwarding_problems(facade: types.ModuleType, homes: dict[str, types.ModuleType]) -> list[str]:
    """Where the facade does not forward a moved name to its home module at each access."""
    problems = []
    for name, home in homes.items():
        if name in vars(facade):
            problems.append(f"the facade holds a copy of {name}")
        original = getattr(home, name)
        marker = object()
        setattr(home, name, marker)
        try:
            if getattr(facade, name, None) is not marker:
                problems.append(f"a patch on the home of {name} is not visible through the facade")
        finally:
            setattr(home, name, original)
        held = vars(facade).get(name, marker)
        try:
            setattr(facade, name, marker)
        except AttributeError:
            continue
        problems.append(f"the facade accepts an assignment to {name}")
        if held is marker:
            vars(facade).pop(name, None)
        else:
            vars(facade)[name] = held
    return problems


class _Refusing(types.ModuleType):
    def __setattr__(self, name: str, value: object) -> None:
        if name == "moved":
            raise AttributeError(f"{name} lives in its home module")
        super().__setattr__(name, value)


def _planted_facade(home: types.ModuleType, *, refuses: bool, copies: bool) -> types.ModuleType:
    facade = (_Refusing if refuses else types.ModuleType)("planted_facade")
    vars(facade)["__getattr__"] = lambda name: getattr(home, name)
    if copies:
        vars(facade)["moved"] = home.moved
    return facade


def test_facade_compatibility(tmp_path: Path) -> None:
    """Criterion 1. Planted fault: a name a script reads from the facade no longer resolves."""
    assert facade_reads(REPO_ROOT), "no read of the facade was found; the scan proves nothing"
    assert unresolved_reads(REPO_ROOT, lambda name: hasattr(stage2, name)) == []
    stale = [(file, name) for file, name, _reason in EXEMPT_READS if (file, name) not in facade_reads(REPO_ROOT)]
    assert stale == [], "an exemption names a read that no longer stands"
    assert forwarding_problems(stage2, moved_homes(REPO_ROOT)) == []
    assert "RUNNER_HELD" in definitions(runner_sources.runner_tree(REPO_ROOT).body)

    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "reader.py").write_text(
        "stage2.gone\nself.runner.also_gone\nrunner.here\nother.unrelated\n"
        "import stage2 as seen\nseen.aliased\ngetattr(stage2, 'fetched')\nfrom stage2 import imported\n",
        encoding="utf-8",
    )
    assert unresolved_reads(tmp_path, lambda name: name == "here") == [
        ("reader.py", "aliased"),
        ("reader.py", "also_gone"),
        ("reader.py", "fetched"),
        ("reader.py", "gone"),
        ("reader.py", "imported"),
    ]


def test_facade_forwards_moved_names() -> None:
    """Criterion 1. Planted fault: a patch on a home is invisible through the facade, or the facade takes one."""
    assert forwarding_problems(stage2, moved_homes(REPO_ROOT)) == []
    home = types.ModuleType("planted_home")
    home.moved = 1
    homes = {"moved": home}
    assert forwarding_problems(_planted_facade(home, refuses=True, copies=False), homes) == []
    accepting = forwarding_problems(_planted_facade(home, refuses=False, copies=False), homes)
    assert accepting == ["the facade accepts an assignment to moved"]
    copying = forwarding_problems(_planted_facade(home, refuses=True, copies=True), homes)
    assert copying == [
        "the facade holds a copy of moved",
        "a patch on the home of moved is not visible through the facade",
    ]
    assert home.moved == 1


# ---------------------------------------------------------------------------
# The rules for `*_core.py`
# ---------------------------------------------------------------------------


def _json_annotation(node: ast.expr | None, typed_dicts: set[str]) -> bool:
    if isinstance(node, ast.Constant):
        return node.value is None
    if isinstance(node, ast.Name):
        return node.id in JSON_NAMES | typed_dicts
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
        return _json_annotation(node.left, typed_dicts) and _json_annotation(node.right, typed_dicts)
    if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name):
        if node.value.id == "list":
            return _json_annotation(node.slice, typed_dicts)
        if node.value.id == "dict" and isinstance(node.slice, ast.Tuple) and len(node.slice.elts) == 2:
            key, value = node.slice.elts
            return ast.unparse(key) == "str" and _json_annotation(value, typed_dicts)
    return False


def _mutable(node: ast.expr | None) -> bool:
    if isinstance(node, ast.Dict | ast.List | ast.Set | ast.ListComp | ast.DictComp | ast.SetComp):
        return True
    if isinstance(node, ast.Tuple):
        return any(_mutable(item) for item in node.elts)
    if isinstance(node, ast.Call):
        called = ast.unparse(node.func)
        if called.endswith("MappingProxyType") and node.args and isinstance(node.args[0], ast.Dict):
            return any(_mutable(item) for item in node.args[0].values)
        return called in {"dict", "list", "set"}
    return False


def core_problems(source: str, cores: set[str]) -> list[str]:
    """Where a core has an effect, mutable state or a signature that is not JSON (criterion 3)."""
    tree = ast.parse(source)
    problems: list[str] = []
    module_names = set(definitions(tree.body))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            problems += [f"imports {a.name}" for a in node.names if a.name.split(".")[0] not in CORE_STDLIB | cores]
        elif isinstance(node, ast.ImportFrom):
            module = str(node.module)
            barred = module == "os" or (module == "functools" and {a.name for a in node.names} & {"lru_cache", "cache"})
            if barred or module.split(".")[0] not in CORE_STDLIB | cores:
                problems.append(f"imports from {module}")
        elif isinstance(node, ast.Attribute):
            text = ast.unparse(node)
            allowed = {"os.path", *(f"os.path.{name}" for name in CORE_OS_PATH)}
            if (text.startswith("os.") and text not in allowed) or text in {"functools.lru_cache", "functools.cache"}:
                problems.append(f"uses {text}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in CORE_FORBIDDEN_CALLS:
                problems.append(f"calls {node.func.id}")
            owner = node.func.value if isinstance(node.func, ast.Attribute) else None
            if isinstance(owner, ast.Name) and owner.id in module_names and node.func.attr in MUTATORS:
                problems.append(f"mutates {owner.id}")
        elif isinstance(node, ast.Global):
            problems.append(f"assigns the module-level name {', '.join(node.names)}")
        elif (
            isinstance(node, ast.Subscript)
            and isinstance(node.ctx, ast.Store | ast.Del)
            and isinstance(node.value, ast.Name)
            and node.value.id in module_names
        ):
            problems.append(f"mutates {node.value.id}")
    typed_dicts = {
        node.name
        for node in tree.body
        if isinstance(node, ast.ClassDef) and any(ast.unparse(base).endswith("TypedDict") for base in node.bases)
    }
    for node in tree.body:
        if isinstance(node, ast.Assign | ast.AnnAssign) and _mutable(node.value):
            problems.append(f"holds a mutable module-level object at line {node.lineno}")
        if isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
            arguments = [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
            arguments += [arg for arg in (node.args.vararg, node.args.kwarg) if arg]
            if not all(_json_annotation(a, typed_dicts) for a in [*(x.annotation for x in arguments), node.returns]):
                problems.append(f"{node.name} has a signature that is not JSON types")
    return problems


def test_core_modules_follow_the_core_rules() -> None:
    """Criterion 3. Planted fault: a core with an effect, mutable state or a signature outside JSON types."""
    present = existing_modules(REPO_ROOT)
    cores = {name for name in present if name.endswith("_core")}
    for name in sorted(cores):
        assert core_problems(present[name].read_text(encoding="utf-8"), cores) == [], name
    clean = (
        "import os\nimport re\n\nKEYS = ('a', re.compile('b'))\n\n\n"
        "def join(parts: list[str], extra: dict[str, int] | None) -> str:\n    return os.path.join(*parts)\n"
    )
    assert core_problems(clean, set()) == []
    for planted, wanted in (
        ("import subprocess\n", "imports subprocess"),
        ("import os\nX = os.environ\n", "uses os.environ"),
        ("from functools import cache\n", "imports from functools"),
        ("def _f():\n    open('x')\n", "calls open"),
        ("CACHE = {}\n", "mutable module-level object"),
        ("X = ([],)\n", "mutable module-level object"),
        ("SEEN = frozenset()\n\n\ndef _f():\n    SEEN.add(1)\n", "mutates SEEN"),
        ("N = 0\n\n\ndef _f():\n    global N\n    N = 1\n", "assigns the module-level name N"),
        ("def f(x: tuple) -> str:\n    return ''\n", "not JSON types"),
        ("def f(x: str):\n    return x\n", "not JSON types"),
    ):
        assert any(wanted in problem for problem in core_problems(planted, set())), planted


# ---------------------------------------------------------------------------
# The guards, the pull-request helper and the full check
# ---------------------------------------------------------------------------


def test_the_clock_guard_covers_every_module_of_the_map(tmp_path: Path) -> None:
    """Criterion 13. Planted fault: a module of the map reads the clock outside the runtime guard."""
    runner_sources.plant(tmp_path, "", "")
    planted = str((tmp_path / "scripts" / "stage2_planted.py").resolve())
    assert planted in runner_clock_guard.guarded_files(tmp_path)
    for module in load_map(REPO_ROOT)["modules"]:
        assert str((REPO_ROOT / "scripts" / f"{module}.py").resolve()) in runner_clock_guard.GUARDED_FILES


def _git(root: Path, *args: str) -> None:
    identity = ["-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid"]
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env |= {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1"}
    subprocess.run(["git", "-C", str(root), *identity, *args], env=env, capture_output=True, check=True, timeout=60)


def _commit_all(root: Path) -> None:
    _git(root, "add", "-A")
    _git(root, "commit", "--quiet", "-m", "fixture")


def test_pr_sync_finds_the_held_tuple_in_a_module_of_the_map(tmp_path: Path) -> None:
    """Criterion 13. Planted fault: the tuple moved into a module and the helper reads the facade alone."""
    runner_sources.plant(tmp_path, "X = 1\n", 'RUNNER_HELD = (\n    "prompts/",\n)\n')
    _git(tmp_path, "init", "--quiet")
    _commit_all(tmp_path)
    assert pr_sync.committed_runner_held(tmp_path) == ("prompts/",)
    (tmp_path / "scripts" / "stage2_module_map.yaml").unlink()
    _commit_all(tmp_path)
    with pytest.raises(pr_sync.Failed, match="declares no RUNNER_HELD"):
        pr_sync.committed_runner_held(tmp_path)


@pytest.mark.parametrize("path", ["scripts/stage2.py", "tests/test_stage2.py"])
def test_stage1_runner_changes_require_full_check(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, path: str) -> None:
    """Criterion 16. Planted fault: a change to the runner or its test file takes a targeted check."""
    for name in ("scripts/stage2.py", "tests/test_stage2.py", "tests/test_other.py"):
        target = tmp_path / name
        target.parent.mkdir(exist_ok=True)
        target.write_text("def test_nothing():\n    pass\n", encoding="utf-8")
    _git(tmp_path, "init", "--quiet")
    _commit_all(tmp_path)
    (tmp_path / path).write_text("def test_nothing():\n    assert True\n", encoding="utf-8")
    monkeypatch.setattr(stage2.touch_map, "Snapshot", lambda *_args, **_kwargs: None)
    monkeypatch.setattr(stage2.touch_map, "WorktreeSnapshot", lambda *_args, **_kwargs: None)
    monkeypatch.setattr(stage2.touch_map, "links", lambda _snapshot: set())
    chosen = stage2.targeted_selection(tmp_path, dict(os.environ), "HEAD")
    assert chosen.fallback is not None and path in chosen.fallback, chosen.fallback
    assert chosen.tests == []
    if path != "scripts/stage2.py":
        return
    # The counterpart: without the shared-infrastructure entry, the same change goes targeted.
    monkeypatch.setattr(stage2, "SHARED_INFRASTRUCTURE", ())
    monkeypatch.setattr(stage2.touch_map, "links", lambda _snapshot: {("tests/test_other.py", path, "tests")})
    monkeypatch.setattr(stage2, "format_targets", lambda _root, _env: [])
    monkeypatch.setattr(stage2.ci_gates, "gates", lambda: [])
    assert stage2.targeted_selection(tmp_path, dict(os.environ), "HEAD").fallback is None


# ---------------------------------------------------------------------------
# The rename and comparison scripts
# ---------------------------------------------------------------------------


def test_rename_script_rewrites_patch_sites_and_nothing_else() -> None:
    """Criteria 13 and 14. Planted fault: a patch site is missed, or a string or a read is changed."""
    head = b"import stage2  # noqa: E402\nimport stage2_go  # noqa: E402\n"
    body = (
        b"\n\ndef test_a(monkeypatch):\n"
        b'    monkeypatch.setattr(stage2, "moved", 1)\n'
        b'    monkeypatch.setattr("stage2.moved", 1)\n'
        b"    stage2.moved = 2\n"
        b'    monkeypatch.setattr(stage2, "kept", 1)\n'
        b"    assert stage2.moved\n"
        b"""    planted = 'monkeypatch.setattr(stage2, "moved", 1)'\n"""
    )
    renamed = body
    for old, new in (
        (b'    monkeypatch.setattr(stage2, "moved"', b'    monkeypatch.setattr(stage2_moved, "moved"'),
        (b'setattr("stage2.moved"', b'setattr("stage2_moved.moved"'),
        (b"    stage2.moved = 2\n", b"    stage2_moved.moved = 2\n"),
    ):
        renamed = renamed.replace(old, new, 1)
    expected = head + b"import stage2_moved  # noqa: E402\n" + renamed
    assert split_rename.rename_source(head + body, "stage2_moved", frozenset({"moved"})) == expected
    assert split_rename.rename_source(head + body, "stage2_moved", frozenset({"absent"})) == head + body


BASE_RUNNER = '''"""Facade."""

import os
import stage2_free

LIMIT = 3
print(LIMIT)


def helper():
    """Read."""
    return LIMIT


@staticmethod
def decorated(value=1):
    return value


def stays():
    return helper()
'''
HEAD_FACADE = '''"""Facade."""

import os
import stage2_free
import stage2_moved

print(stage2_moved.LIMIT)


def __getattr__(name):
    return getattr(stage2_moved, name)


def stays():
    return stage2_moved.helper()
'''
HEAD_MODULE = '''"""Moved."""

import os

LIMIT = 3


def helper():
    """Read."""
    return LIMIT


@staticmethod
def decorated(value=1):
    return value
'''
HOMES = {"stage2_moved": frozenset({"LIMIT", "helper", "decorated"})}


def test_compare_script_accepts_a_pure_move() -> None:
    assert split_compare.compare(BASE_RUNNER, HEAD_FACADE, HEAD_MODULE, "stage2_moved", HOMES) == []


@pytest.mark.parametrize(
    ("side", "old", "new", "wanted"),
    [
        ("module", "return LIMIT", "return LIMIT + 1", "changed definition: helper"),
        ("module", "@staticmethod", "@classmethod", "changed definition: decorated"),
        ("module", "value=1", "value=2", "changed definition: decorated"),
        ("module", '"""Read."""', '"""Reads."""', "changed definition: helper"),
        ("module", "LIMIT = 3", "LIMIT = 4", "changed definition: LIMIT"),
        ("module", "LIMIT = 3\n", "", "missing definition: LIMIT"),
        ("module", "LIMIT = 3\n", "LIMIT = 3\nEXTRA = 1\n", "added definition in scripts/stage2_moved.py: EXTRA"),
        (
            "module",
            "LIMIT = 3\n",
            "LIMIT = 3\nMOVED_NAMES = ()\n",
            "added definition in scripts/stage2_moved.py: MOVED",
        ),
        ("facade", "print(stage2_moved.LIMIT)\n", "", "missing statement"),
        ("facade", "print(stage2_moved.LIMIT)\n", "print(stage2_moved.LIMIT)\nprint(2)\n", "added statement"),
        ("module", "import os\n", "import os\nimport sys\n", "import that the base does not have"),
        ("module", "import os\n", "import os\nimport stage2_free as helper\n", "binds a name"),
        ("facade", "import stage2_free\n", "", "import dropped"),
        ("facade", "def stays():\n", "def stays():\n    stage2_moved.LIMIT = 1\n", "changed definition: stays"),
    ],
)
def test_compare_script_reports_each_kind_of_difference(side: str, old: str, new: str, wanted: str) -> None:
    """Criteria 13 and 15. Planted fault: one kind of difference goes unreported."""
    sources = {"facade": HEAD_FACADE, "module": HEAD_MODULE}
    assert old in sources[side], "the planted fault does not apply"
    sources[side] = sources[side].replace(old, new, 1)
    problems = split_compare.compare(BASE_RUNNER, sources["facade"], sources["module"], "stage2_moved", HOMES)
    assert any(wanted in problem for problem in problems), problems


def test_module_graph_rejects_runner_with_another_parameter_name(tmp_path: Path) -> None:
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "stage2_module_map.yaml").write_text("modules:\n  stage2_a:\n    definitions: []\n")
    (scripts / "stage2.py").write_text("def today(): pass\n")
    (scripts / "stage2_a.py").write_text("def go(context):\n    return context.today()\n")
    try:
        problems, _ = module_graph(tmp_path)
    except AttributeError as exc:
        pytest.fail(f"Runner parameter detection is unavailable: {exc}")
    assert any("takes a runner object" in problem for problem in problems), problems


def test_rename_import_is_visible_to_each_patch_scope() -> None:
    source = (
        b"import stage2\n\ndef first():\n    import stage2_moved\n"
        b"\ndef second(monkeypatch):\n    monkeypatch.setattr(stage2, 'moved', 1)\n"
    )
    renamed = split_rename.rename_source(source, "stage2_moved", frozenset({"moved"}))
    tree = ast.parse(renamed)
    assert any(isinstance(n, ast.Import) and n.names[0].name == "stage2_moved" for n in tree.body)


def test_compare_nested_parameter_does_not_shadow_outer_global() -> None:
    base = "def outer():\n    def inner(helper):\n        return helper\n    return helper()\n"
    head = "import stage2_moved\ndef outer():\n    def inner(helper):\n        return helper\n    return stage2_moved.helper()\n"
    assert split_compare.compare(base, head, "", "stage2_moved", {"stage2_moved": frozenset({"helper"})}) == []


def test_compare_rejects_shadowed_module_qualifier() -> None:
    homes = {"stage2_moved": frozenset({"helper"})}
    base = "def f(stage2_moved):\n    return helper()\n"
    head = "def f(stage2_moved):\n    return stage2_moved.helper()\n"
    assert any("changed definition: f" in p for p in split_compare.compare(base, head, "", "stage2_moved", homes))


def test_compare_rejects_duplicate_definition() -> None:
    definition = "@staticmethod\ndef f():\n    return 1\n"
    problems = split_compare.compare(definition, definition * 2, "", "stage2_moved", {})
    assert any("added definition" in p for p in problems), problems


def test_rename_alias_import_is_not_the_plain_import() -> None:
    """Criterion 14. Planted fault: `import <module> as <alias>` counts as the plain import."""
    source = (
        b"import stage2\nimport stage2_moved as alias\n\n\n"
        b"def f(monkeypatch):\n    monkeypatch.setattr(stage2, 'moved', 1)\n"
    )
    renamed = split_rename.rename_source(source, "stage2_moved", frozenset({"moved"}))
    assert any(
        isinstance(n, ast.Import) and any(a.name == "stage2_moved" and a.asname is None for a in n.names)
        for n in ast.parse(renamed).body
    )


def _rename_report(
    tmp_path: Path, capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch, source: bytes
) -> tuple[Path, str]:
    """Run the rename script on one file that it must leave unchanged; return the file and the report."""
    path = tmp_path / "test_example.py"
    path.write_bytes(source)
    map_path = tmp_path / "map.yaml"
    map_path.write_text("modules:\n  stage2_moved:\n    definitions: [moved]\n")
    monkeypatch.setattr(split_rename, "MAP_PATH", map_path)
    assert split_rename.main(["stage2_moved", str(path)]) == 0
    assert path.read_bytes() == source
    return path, capsys.readouterr().err


def test_rename_reports_a_dotted_patch_string(
    tmp_path: Path, capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Criterion 14. Planted fault: `patch("stage2.<name>")` passes without a report."""
    source = b"def f():\n    patch('stage2.moved', 1)\n"
    path, report = _rename_report(tmp_path, capsys, monkeypatch, source)
    assert f"{path}:2:" in report


def test_rename_reports_the_runner_under_another_name(
    tmp_path: Path, capsys: pytest.CaptureFixture, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Criterion 14. Planted fault: a patch through another name of the runner passes without a report."""
    source = b"def f(monkeypatch, runner):\n    monkeypatch.setattr(runner, 'moved', 1)\n    runner.moved = 2\n"
    path, report = _rename_report(tmp_path, capsys, monkeypatch, source)
    assert f"{path}:2:" in report and f"{path}:3:" in report


@pytest.mark.parametrize(
    ("base", "facade", "module", "wanted"),
    [
        pytest.param("X = 1\nY = X\n", "Y = X\nX = 1\n", "", "order differs", id="facade-definition-order"),
        pytest.param("X = 1\nprint(X)\n", "print(X)\nX = 1\n", "", "order differs", id="facade-statement-order"),
        pytest.param("X = 1\nY = 2\n", "", "Y = 2\nX = 1\n", "order differs", id="module-definition-order"),
        pytest.param("X = 1\nprint(X)\n", "", "print(X)\nX = 1\n", "order differs", id="module-statement-order"),
        pytest.param("X = 1\n", "", "", "missing definition: X", id="missing"),
        pytest.param("X = 1\n", "X = 1\nX = 1\n", "", "added definition", id="doubled-in-one-file"),
        pytest.param("X = 1\n", "X = 1\n", "X = 1\n", "definition in both head files", id="doubled-across-files"),
        pytest.param("X = 1\n", "X = 1\nY = 2\n", "", "added definition", id="added"),
        pytest.param(
            "class C:\n    x = 1\n    y = x\n",
            "class C:\n    x = 1\n    y = stage2_moved.x\n",
            "",
            "changed definition: C",
            id="class-body-binding",
        ),
    ],
)
def test_compare_reports_order_count_and_binding_faults(base: str, facade: str, module: str, wanted: str) -> None:
    """Criterion 15. Planted fault: a reordering, a miscount or a class-body binding goes unreported."""
    problems = split_compare.compare(base, facade, module, "stage2_moved", {"stage2_moved": frozenset({"x"})})
    assert any(wanted in problem for problem in problems), problems


def test_next_cut_rejects_read_of_later_module(tmp_path: Path) -> None:
    """Criterion 4. Planted fault: a definition of the next cut reads a name of a later module."""
    assert load_map(REPO_ROOT).get("next_cut") in load_map(REPO_ROOT)["modules"]
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "stage2_module_map.yaml").write_text(
        "next_cut: stage2_findings\nfacade: {definitions: []}\nmodules:\n"
        "  stage2_findings: {definitions: [first]}\n  stage2_later: {definitions: [later]}\n"
    )
    (scripts / "stage2.py").write_text("def first():\n    return later()\ndef later(): pass\n")
    assert cut_closure_problems(tmp_path) == ["first reads uncut later"]
