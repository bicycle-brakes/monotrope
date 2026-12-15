#!/usr/bin/env python3
"""Show that a cut of the runner is a pure move (spec runner-modules, criterion 15).

    python3 scripts/split_compare.py <module> --base <revision>

It compares the syntax trees of the base `scripts/stage2.py` with the head
`scripts/stage2.py` and `scripts/<module>.py`, both files whole. Every top-level
definition of the base stands unchanged in exactly one head file, neither holds
one the base did not have, statements without a name occur as often as before,
and the imports are the base's own plus imports of modules of the map. The one
tolerated edit is the `<module>.` qualifier at a read of a moved name.

Exit: 0 no difference, 1 differences (one per line), 2 usage or unreadable.
"""

from __future__ import annotations

import argparse
import ast
import copy
import subprocess
import sys
from collections import Counter
from pathlib import Path

import venv_guard  # noqa: F401
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
MAP_PATH = "scripts/stage2_module_map.yaml"
# The facade's forwarding definitions: they appear with the first cut and change with every cut.
FORWARDING = frozenset({"__getattr__", "_FacadeModule", "MOVED_NAMES"})


def _names(node: ast.stmt) -> list[str]:
    """The top-level names one statement defines."""
    if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
        return [node.name]
    if isinstance(node, ast.Assign):
        targets = node.targets
    elif isinstance(node, ast.AnnAssign):
        targets = [node.target]
    else:
        return []
    found: list[str] = []
    for target in targets:
        parts = target.elts if isinstance(target, ast.Tuple | ast.List) else [target]
        found.extend(part.id for part in parts if isinstance(part, ast.Name))
    return found


def _installs_facade(node: ast.stmt) -> bool:
    return isinstance(node, ast.Assign) and ast.unparse(node.targets[0]) == "sys.modules[__name__].__class__"


class _Unqualify(ast.NodeTransformer):
    """`<module>.name` read back to `name`, for a name the map gives that module."""

    def __init__(self, homes: dict[str, frozenset[str]], local: set[str]) -> None:
        self.homes = homes
        self.local = local

    def _scope(self, node: ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda) -> ast.AST:
        previous = self.local
        args = node.args
        local = {arg.arg for arg in (*args.posonlyargs, *args.args, *args.kwonlyargs)}
        local.update(arg.arg for arg in (args.vararg, args.kwarg) if arg)

        class Bindings(ast.NodeVisitor):
            def visit_Name(self, item: ast.Name) -> None:
                if isinstance(item.ctx, ast.Store):
                    local.add(item.id)

            def visit_FunctionDef(self, item: ast.FunctionDef) -> None:
                local.add(item.name)

            visit_AsyncFunctionDef = visit_FunctionDef

            def visit_Lambda(self, item: ast.Lambda) -> None:
                pass

            def visit_ClassDef(self, item: ast.ClassDef) -> None:
                local.add(item.name)

        body = node.body if isinstance(node.body, list) else [node.body]
        for statement in body:
            Bindings().visit(statement)
        self.local = previous | local
        self.generic_visit(node)
        self.local = previous
        return node

    visit_FunctionDef = _scope
    visit_AsyncFunctionDef = _scope
    visit_Lambda = _scope

    def visit_ClassDef(self, node: ast.ClassDef) -> ast.AST:
        previous = self.local
        bindings = {
            n.id
            for statement in node.body
            for n in ast.walk(statement)
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)
        }
        bindings.update(
            n.name for n in node.body if isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef)
        )
        self.local = previous | bindings
        self.generic_visit(node)
        self.local = previous
        return node

    def visit_Attribute(self, node: ast.Attribute) -> ast.AST:
        self.generic_visit(node)
        if (
            isinstance(node.ctx, ast.Load)
            and isinstance(node.value, ast.Name)
            and node.attr in self.homes.get(node.value.id, frozenset())
            and node.value.id not in self.local
            and node.attr not in self.local
        ):
            return ast.Name(id=node.attr, ctx=ast.Load())
        return node


def runner_names(facade_names: set[str], module_map: dict) -> set[str]:
    """Every definition of the runner: the facade's and each module's of the map, moved or not."""
    modules = module_map.get("modules", {}).values()
    return facade_names.union(*(entry.get("definitions", []) for entry in modules))


def parameter_reads(tree: ast.AST, names: set[str]) -> bool:
    """Whether a parameter reads an attribute matching a runner definition."""
    parameters = {node.arg for node in ast.walk(tree) if isinstance(node, ast.arg)}
    return any(
        isinstance(node, ast.Attribute)
        and isinstance(node.value, ast.Name)
        and node.value.id in parameters
        and node.attr in names
        for node in ast.walk(tree)
    )


def import_edges(imported: set[str], present: set[str]) -> set[str]:
    """The modules of the map a module imports, itself included: a self-import is a cycle."""
    return imported & present


def _shape(node: ast.stmt, homes: dict[str, frozenset[str]]) -> str:
    """The statement's tree without positions, with tolerated qualifiers removed."""
    return ast.dump(_Unqualify(homes, set()).visit(copy.deepcopy(node)))


def _parts(
    source: str, homes: dict[str, frozenset[str]], *, facade: bool
) -> tuple[dict[str, list[str]], Counter, list[ast.stmt]]:
    """(definitions per name in order, unnamed statements, import statements) of one file.

    Only a facade file has forwarding definitions: in a module they count like any other.
    """
    body = ast.parse(source).body
    if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0].value, "value", None), str):
        docstring, body = body[0], body[1:]
    else:
        docstring = None
    definitions: dict[str, list[str]] = {}
    unnamed: Counter = Counter()
    imports: list[ast.stmt] = []
    for node in body:
        if isinstance(node, ast.Import | ast.ImportFrom):
            imports.append(node)
        elif facade and (_installs_facade(node) or FORWARDING.intersection(_names(node))):
            continue
        elif names := _names(node):
            for name in names:
                definitions.setdefault(name, []).append(_shape(node, homes))
        else:
            unnamed[_shape(node, homes)] += 1
    if docstring is not None:
        definitions.setdefault("(module docstring)", []).append(ast.dump(docstring))
    return definitions, unnamed, imports


def compare(base: str, facade: str, module_source: str, module: str, homes: dict[str, frozenset[str]]) -> list[str]:
    """Every way the head differs from a pure move of definitions into `module`; empty for a pure move."""
    old, old_unnamed, old_imports = _parts(base, homes, facade=True)
    new, new_unnamed, new_imports = _parts(facade, homes, facade=True)
    moved, moved_unnamed, moved_imports = _parts(module_source, homes, facade=False)
    moved.pop("(module docstring)", None)
    problems: list[str] = []
    for name, shapes in old.items():
        places = [side[name] for side in (new, moved) if name in side]
        if not places:
            problems.append(f"missing definition: {name}")
        elif len(places) > 1:
            problems.append(f"definition in both head files: {name}")
        elif places[0][-1] != shapes[-1]:
            problems.append(f"changed definition: {name}")
    for side, where in ((new, "scripts/stage2.py"), (moved, f"scripts/{module}.py")):
        for name, shapes in side.items():
            if name not in old:
                problems.append(f"added definition in {where}: {name}")
            elif Counter(shapes[:-1]) - Counter(old[name][:-1]):
                problems.append(f"added definition in {where}: {name} (an earlier one)")

    def ordered(source: str, *, is_facade: bool) -> list[str]:
        body = ast.parse(source).body
        if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0].value, "value", None), str):
            body = body[1:]
        return [
            _shape(node, homes)
            for node in body
            if not isinstance(node, ast.Import | ast.ImportFrom)
            and not (is_facade and (_installs_facade(node) or FORWARDING.intersection(_names(node))))
        ]

    original = ordered(base, is_facade=True)
    for source, is_facade in ((facade, True), (module_source, False)):
        sequence = ordered(source, is_facade=is_facade)
        remaining = iter(original)
        if any(not any(item == candidate for candidate in remaining) for item in sequence):
            problems.append("definition or statement order differs from base")
    together = new_unnamed + moved_unnamed
    problems += [f"missing statement: {shape[:80]}" for shape in old_unnamed - together]
    problems += [f"added statement: {shape[:80]}" for shape in together - old_unnamed]
    base_imports = Counter(ast.dump(node) for node in old_imports)
    facade_imports = Counter(ast.dump(node) for node in new_imports)
    problems += [f"import dropped from scripts/stage2.py: {shape}" for shape in base_imports - facade_imports]
    for node in (*new_imports, *moved_imports):
        of_map = isinstance(node, ast.Import) and all(a.name in homes and not a.asname for a in node.names)
        if ast.dump(node) not in base_imports and not of_map:
            problems.append(f"import that the base does not have: {ast.unparse(node)}")
    for node in moved_imports:
        bound = {alias.asname or alias.name.split(".")[0] for alias in node.names}
        for name in sorted(bound & set(moved)):
            problems.append(f"an import in scripts/{module}.py binds a name the moved code defines: {name}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compare a cut of the runner with its base.")
    parser.add_argument("module")
    parser.add_argument("--base", required=True)
    args = parser.parse_args(argv)
    done = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "show", f"{args.base}:scripts/stage2.py"],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    try:
        modules = yaml.safe_load((REPO_ROOT / MAP_PATH).read_text(encoding="utf-8"))["modules"]
        homes = {name: frozenset(entry["definitions"]) for name, entry in modules.items()}
        facade = (REPO_ROOT / "scripts" / "stage2.py").read_text(encoding="utf-8")
        moved = (REPO_ROOT / "scripts" / f"{args.module}.py").read_text(encoding="utf-8")
        if done.returncode != 0 or args.module not in homes:
            print(f"cannot read base {args.base} or the module {args.module}", file=sys.stderr)
            return 2
        problems = compare(done.stdout, facade, moved, args.module, homes)
    except (OSError, SyntaxError, KeyError, yaml.YAMLError) as error:
        print(f"not compared: {error}", file=sys.stderr)
        return 2
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
