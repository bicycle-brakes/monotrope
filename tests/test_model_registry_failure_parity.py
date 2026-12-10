from pathlib import Path

from test_model_registry_admission import _first_failure, model_registry, parity_problems, registry_data, registry_root


def test_failure_pattern_parity_detects_restrictive_exit_status(tmp_path: Path) -> None:
    data = registry_data()
    _first_failure(data)["exit_status"] = [999]
    problems = parity_problems(model_registry.load(registry_root(tmp_path, data)))
    assert any("failure pattern" in problem for problem in problems), "exit status divergence passed"
