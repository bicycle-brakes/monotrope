from pathlib import Path

import pytest
from test_runner_modules_contract import module_graph


@pytest.mark.parametrize("parameter", ["context", "services"])
def test_module_graph_rejects_moved_runner_parameter(tmp_path: Path, parameter: str) -> None:
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "stage2_module_map.yaml").write_text(
        "modules:\n  stage2_a:\n    definitions: [moved]\n  stage2_b:\n    definitions: []\n",
        encoding="utf-8",
    )
    (scripts / "stage2.py").write_text("pass\n", encoding="utf-8")
    (scripts / "stage2_a.py").write_text("def moved():\n    pass\n", encoding="utf-8")
    (scripts / "stage2_b.py").write_text(f"def use({parameter}):\n    {parameter}.moved()\n", encoding="utf-8")
    try:
        problems, _ = module_graph(tmp_path)
    except AttributeError as exc:
        pytest.fail(f"moved runner names are not collected for parameter detection: {exc}")
    assert "stage2_b takes a runner object" in problems
