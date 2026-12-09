"""A failure pattern's declared `exit_status` decides whether a failed call counts as limit or unreachable.

In `model-registry-admission` this file guarded the parity check between the registry and the runner's own
recognition. With `model-registry-routes` the registry is the runner's one source, so the parity check is
gone and the same fault is caught where the runner reads the pattern: `stage2_routes.matches_failure`.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import stage2_routes  # noqa: E402
from test_model_registry_admission import (  # noqa: E402
    GO,
    _first_failure,
    model_registry,
    registry_data,
    registry_root,
)


def test_failure_pattern_parity_detects_restrictive_exit_status(tmp_path: Path) -> None:
    for name in ("shipped", "restricted"):
        (tmp_path / name).mkdir()
    shipped = model_registry.load(registry_root(tmp_path / "shipped", registry_data())).failure_patterns(GO)
    assert stage2_routes.matches_failure(shipped, "429 Too Many Requests", 1), "the shipped pattern is not read"
    data = registry_data()
    for entry in data["failure_patterns"][GO]["limit_or_unreachable"]:
        entry["exit_status"] = [999]
    assert _first_failure(data)["exit_status"] == [999]
    restricted = model_registry.load(registry_root(tmp_path / "restricted", data)).failure_patterns(GO)
    assert not stage2_routes.matches_failure(restricted, "429 Too Many Requests", 1), "exit status was ignored"
    assert stage2_routes.matches_failure(restricted, "429 Too Many Requests", 999)
