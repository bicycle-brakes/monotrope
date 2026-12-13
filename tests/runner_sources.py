"""Where the runner's source stands: `scripts/stage2.py` and every module of the module map.

A test that reads the runner's source reads it through this module, so a
definition that moves into a module of the map (`scripts/stage2_module_map.yaml`,
spec runner-modules, criterion 13) stays inside the check. A name may be
spelled `name` or `<module>.name` there. `ROOT` is read at each call, so a test
plants a fault by pointing it at a tree of its own.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import runner_clock_guard

ROOT = Path(__file__).resolve().parents[1]
_FUTURE = re.compile(r"(?m)^from __future__ import .*$")


def runner_paths(root: Path | None = None) -> list[Path]:
    """The facade first, then each module of the map that exists."""
    root = root or ROOT
    modules = [root / "scripts" / f"{name}.py" for name in runner_clock_guard.mapped_modules(root)]
    return [root / "scripts" / "stage2.py", *(path for path in modules if path.is_file())]


def runner_source(root: Path | None = None) -> str:
    """The runner's text as one parsable source: a later file's `__future__` line is blanked."""
    texts = [path.read_text(encoding="utf-8") for path in runner_paths(root)]
    return "\n".join([texts[0], *(_FUTURE.sub("", text) for text in texts[1:])])


def runner_trees(root: Path | None = None) -> list[ast.Module]:
    """One tree per runner file; every node remembers its file, for `at`."""
    trees = []
    for path in runner_paths(root):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            node.runner_file = path.name  # type: ignore[attr-defined]
        trees.append(tree)
    return trees


def at(node: ast.AST) -> str:
    """`file:line` of a node of a runner tree; line numbers restart in every file."""
    return f"{node.runner_file}:{node.lineno}"  # type: ignore[attr-defined]


def runner_tree(root: Path | None = None) -> ast.Module:
    """One tree over every runner file's top-level statements."""
    return ast.Module(body=[node for tree in runner_trees(root) for node in tree.body], type_ignores=[])


def name_of(node: ast.AST | None, root: Path | None = None) -> str | None:
    """The runner name `node` reads: `name`, or `<module>.name` with a module of the map or the facade."""
    if isinstance(node, ast.Name):
        return node.id
    qualifiers = {"stage2", *runner_clock_guard.mapped_modules(root or ROOT)}
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id in qualifiers:
        return node.attr
    return None


def plant(root: Path, facade: str, module: str) -> Path:
    """A tree whose map lists one module, `stage2_planted`: the place a planted fault stands."""
    scripts = root / "scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    (scripts / "stage2.py").write_text(facade, encoding="utf-8")
    (scripts / "stage2_planted.py").write_text(module, encoding="utf-8")
    (scripts / "stage2_module_map.yaml").write_text(
        "modules:\n  stage2_planted:\n    definitions: []\n", encoding="utf-8"
    )
    return root
