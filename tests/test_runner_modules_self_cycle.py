"""Regression proof for a mapped module importing itself."""

from pathlib import Path

import pytest
import runner_sources
from test_runner_modules_contract import levels, module_graph


def test_module_graph_detects_self_import(tmp_path: Path) -> None:
    """Criterion 4. Planted fault: a module imports itself and no cycle is reported."""
    runner_sources.plant(tmp_path, "", "import stage2_planted\n")
    try:
        problems, edges = module_graph(tmp_path)
    except AttributeError as exc:
        pytest.fail(f"the comparison script derives no import edges that keep a self-import: {exc}")
    assert problems == []
    assert levels(edges)[1] == ["stage2_planted", "stage2_planted"]
