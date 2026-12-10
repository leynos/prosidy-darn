"""Subprocess demonstration that hecate enforces the import boundary.

The tests invoke the pinned ``leynos/hecate`` checker out-of-process through
``uv tool run`` so the tool's own Cyclopts dependency never enters the project
virtual environment. A clean fixture tree must pass (exit 0), a tree with
forbidden domain-to-adapter and domain-to-external edges must fail (exit 1),
and a missing configuration must surface exit 2 as a harness failure rather
than a boundary violation.

The shared checker helpers and their unit tests live in
``tests/helpers/import_boundary.py`` and
``tests/test_import_boundary_helpers.py`` so this module stays focused on the
real subprocess boundary.
"""

from __future__ import annotations

import typing as typ

import pytest

from tests.helpers.import_boundary import (
    CLEAN_CONFIG,
    DIRTY_CONFIG,
    EXIT_CLEAN,
    EXIT_VIOLATIONS,
    require_hecate,
    run_import_boundary_check,
    violation_edges,
)

if typ.TYPE_CHECKING:
    import pathlib

# hecate is fetched and built on the first invocation; relax the strict default
# per-test timeout so a cold `uv tool run` does not trip the harness clock.
pytestmark = pytest.mark.timeout(300)


def test_clean_tree_passes_import_boundary_check() -> None:
    """Prove hecate exits 0 with no violations on the allowed-edge fixture."""
    require_hecate()

    exit_code, payload = run_import_boundary_check(CLEAN_CONFIG)

    assert exit_code == EXIT_CLEAN
    assert payload["ok"] is True
    assert payload["violations"] == []


def test_dirty_tree_fails_import_boundary_check() -> None:
    """Prove hecate exits 1 naming the forbidden edges on the dirty fixture."""
    require_hecate()

    exit_code, payload = run_import_boundary_check(DIRTY_CONFIG)

    assert exit_code == EXIT_VIOLATIONS
    assert payload["ok"] is False

    expected_edges = {
        (
            "fixture_pkg.fixture_domain.adapter_breach",
            "fixture_pkg.fixture_adapters.runtime",
        ),
        ("fixture_pkg.fixture_domain.external_breach", "pretend_framework"),
    }
    missing_edges = expected_edges - violation_edges(payload)
    assert missing_edges == set(), f"missing forbidden edges: {missing_edges}"


def test_missing_config_is_reported_as_a_configuration_error(
    tmp_path: pathlib.Path,
) -> None:
    """Prove the real exit-2 witness names the missing config, not a uv fault."""
    require_hecate()

    missing_config = tmp_path / "missing-hecate.toml"
    with pytest.raises(pytest.fail.Exception) as excinfo:
        run_import_boundary_check(missing_config)

    message = str(excinfo.value)
    assert "configuration or input error" in message
    assert str(missing_config) in message
    assert "configuration file does not exist" in message
