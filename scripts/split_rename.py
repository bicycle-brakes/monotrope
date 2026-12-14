#!/usr/bin/env python3
"""Rename the module at the test patch sites of one module's moved definitions (spec runner-modules, criterion 14).

    python3 scripts/split_rename.py <module> [test files ...]

A patch site names the runner module and a moved name:
`monkeypatch.setattr(stage2, "name", value)` (also `delattr`, `patch.object`),
the dotted string `"stage2.name"` as the first argument of such a call, and an
assignment to or deletion of `stage2.name`. Each gets the home module of the
name, read from `scripts/stage2_module_map.yaml`, and the file gets the import.
Reads of `stage2.name`, patches of other names and text inside strings stay. A
site whose name is not a literal is not derivable here and is rewritten by hand.

Without files it works on every `tests/*.py`. Exit: 0 done, 2 usage.
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

import venv_guard  # noqa: F401
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
MAP_PATH = REPO_ROOT / "scripts" / "stage2_module_map.yaml"
FACADE = "stage2"
PATCHERS = frozenset({"setattr", "delattr", "object"})
_IMPORT_LINE = re.compile(rb"^([ \t]*)import ([A-Za-z_][A-Za-z0-9_]*)\b")


def _sites(tree: ast.Module, moved: frozenset[str]) -> list[ast.expr]:
    """The nodes to rewrite: a `stage2` name, or a dotted string constant."""
    found: list[ast.expr] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Store | ast.Del):
            if isinstance(node.value, ast.Name) and node.value.id == FACADE and node.attr in moved:
                found.append(node.value)
            continue
        if not isinstance(node, ast.Call) or not node.args:
            continue
        func = node.func
        called = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", None)
        if called not in PATCHERS:
            continue
        first = node.args[0]
        if isinstance(first, ast.Constant) and isinstance(first.value, str):
            head, _, rest = first.value.partition(".")
            if head == FACADE and rest.split(".")[0] in moved:
                found.append(first)
        elif isinstance(first, ast.Name) and first.id == FACADE and len(node.args) > 1:
            name = node.args[1]
            if isinstance(name, ast.Constant) and name.value in moved:
                found.append(first)
    return found


def _with_import(data: bytes, module: str) -> bytes:
    """`import <module>` beside `import stage2`, in name order among the plain imports of that block."""
    lines = data.splitlines(keepends=True)
    matches = [_IMPORT_LINE.match(line) for line in lines]
    wanted = module.encode()
    tree = ast.parse(data)
    if any(
        isinstance(node, ast.Import) and any(alias.name == module and alias.asname is None for alias in node.names)
        for node in tree.body
    ):
        return data
    anchor = next(
        (i for i, match in enumerate(matches) if match and not match[1] and match[2] == FACADE.encode()), None
    )
    if anchor is None:
        prefix = [n for n in tree.body if isinstance(n, ast.ImportFrom) and n.module == "__future__"]
        if (
            tree.body
            and isinstance(tree.body[0], ast.Expr)
            and isinstance(tree.body[0].value, ast.Constant)
            and isinstance(tree.body[0].value.value, str)
        ):
            prefix.append(tree.body[0])
        place = max((n.end_lineno for n in prefix), default=0)
        lines.insert(place, b"import " + wanted + b"\n")
        return b"".join(lines)
    indent = matches[anchor][1]
    place = anchor + 1
    while place < len(lines) and matches[place] and matches[place][1] == indent and matches[place][2] < wanted:
        place += 1
    marker = b"  # noqa: E402" if b"noqa: E402" in lines[anchor] else b""
    lines.insert(place, indent + b"import " + wanted + marker + b"\n")
    return b"".join(lines)


def rename_source(data: bytes, module: str, moved: frozenset[str]) -> bytes:
    """`data` with every derivable patch site of a moved name pointing at `module`."""
    sites = _sites(ast.parse(data), moved)
    if not sites:
        return data
    starts = [0]
    for line in data.splitlines(keepends=True):
        starts.append(starts[-1] + len(line))
    spans = sorted(
        ((starts[n.lineno - 1] + n.col_offset, starts[n.end_lineno - 1] + n.end_col_offset) for n in sites),
        reverse=True,
    )
    for start, end in spans:
        data = data[:start] + data[start:end].replace(FACADE.encode(), module.encode(), 1) + data[end:]
    return _with_import(data, module)


def unrewritable_sites(data: bytes, moved: frozenset[str]) -> list[int]:
    """Line numbers of patch sites naming moved definitions that need a hand rewrite."""
    tree = ast.parse(data)
    rewritten = {id(node) for node in _sites(tree, moved)}
    lines = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and node.args:
            func = node.func
            called = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", None)
            if called not in PATCHERS | {"patch"}:
                continue
            first = node.args[0]
            if id(first) in rewritten:
                continue
            if isinstance(first, ast.Constant) and isinstance(first.value, str):
                parts = first.value.split(".")
                if len(parts) > 1 and parts[1] in moved:
                    lines.add(node.lineno)
            elif len(node.args) > 1 and isinstance(node.args[1], ast.Constant) and node.args[1].value in moved:
                lines.add(node.lineno)
        elif isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Store | ast.Del):
            if node.attr in moved and id(node.value) not in rewritten:
                lines.add(node.lineno)
    return sorted(lines)


def main(argv: list[str] | None = None) -> int:
    arguments = sys.argv[1:] if argv is None else argv
    modules = yaml.safe_load(MAP_PATH.read_text(encoding="utf-8"))["modules"]
    if not arguments or arguments[0] not in modules:
        print("usage: split_rename.py <module of the map> [test files ...]", file=sys.stderr)
        return 2
    module = arguments[0]
    moved = frozenset(modules[module]["definitions"])
    paths = [Path(item) for item in arguments[1:]] or sorted((REPO_ROOT / "tests").glob("*.py"))
    for path in paths:
        before = path.read_bytes()
        for line in unrewritable_sites(before, moved):
            print(f"{path}:{line}: patch site needs a hand rewrite", file=sys.stderr)
        after = rename_source(before, module, moved)
        if after != before:
            path.write_bytes(after)
            print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
