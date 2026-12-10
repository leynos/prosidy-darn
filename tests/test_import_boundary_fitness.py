"""Subprocess demonstration that hecate enforces the import boundary.

The test invokes the pinned ``leynos/hecate`` checker out-of-process through
``uv tool run`` so the tool's own Cyclopts dependency never enters the project
virtual environment. It proves the architecture-fitness criterion recorded in
ADR-004: a clean fixture tree passes (exit 0) while a tree with forbidden
domain-to-adapter and domain-to-external edges fails (exit 1). A configuration
or input error (exit 2) is treated as a harness failure, not a boundary
violation.

Helper unit tests cover the pin lookup, skip reason, violation parsing, and
exit-2/non-JSON mapping without invoking the external tool. A separate
behavioural test exercises the pinned checker's real exit-2 path with a missing
configuration file.
"""

from __future__ import annotations

import functools
import json
import os
import pathlib
import re
import shutil
import subprocess  # noqa: S404 - fixed argument vectors, no shell, trusted inputs
import sys
import typing as typ

import pytest
from hypothesis import HealthCheck, assume, given, settings
from hypothesis import strategies as st

if typ.TYPE_CHECKING:
    import collections.abc as cabc

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
FIXTURES_DIR = pathlib.Path(__file__).resolve().parent / "fixtures" / "import_boundary"
CLEAN_TREE = FIXTURES_DIR / "clean"
DIRTY_TREE = FIXTURES_DIR / "dirty"
CLEAN_CONFIG = CLEAN_TREE / "hecate.toml"
DIRTY_CONFIG = DIRTY_TREE / "hecate.toml"
MAKEFILE = REPO_ROOT / "Makefile"

MODULE = sys.modules[__name__]
VALID_ENV_SHA = "0123456789abcdef0123456789abcdef01234567"
PINNED_MAKEFILE_SHA = "fedcba9876543210fedcba9876543210fedcba98"

HECATE_REPO_URL = "git+https://github.com/leynos/hecate.git"
GIT_SHA_PATTERN = re.compile(r"^[0-9a-f]{40}$")
HECATE_REF_PATTERN = re.compile(
    r"^HECATE_REF\s*\?=\s*(?P<ref>[0-9a-f]{40})\s*$",
    flags=re.MULTILINE,
)

EXIT_CLEAN = 0
EXIT_VIOLATIONS = 1
EXIT_CONFIG_ERROR = 2

# hecate is fetched and built on the first invocation; relax the strict default
# per-test timeout so a cold `uv tool run` does not trip the harness clock.
pytestmark = pytest.mark.timeout(300)


@functools.cache
def _hecate_ref() -> str | None:
    """Return the pinned hecate git reference from the environment or Makefile."""
    if (env_ref := os.environ.get("HECATE_REF")) and GIT_SHA_PATTERN.fullmatch(env_ref):
        return env_ref

    makefile = MAKEFILE.read_text(encoding="utf-8")
    match = HECATE_REF_PATTERN.search(makefile)
    if match is None:
        return None
    return match.group("ref")


def _hecate_command(*args: str) -> list[str]:
    """Build the ``uv tool run`` command that invokes the pinned hecate."""
    uv = shutil.which("uv") or "uv"
    spec = f"{HECATE_REPO_URL}@{_hecate_ref()}"
    return [uv, "tool", "run", "--python", "3.14", "--from", spec, "hecate", *args]


def _run(command: list[str]) -> subprocess.CompletedProcess[str]:
    """Run a fixed hecate command, capturing text output without a shell."""
    return subprocess.run(  # noqa: S603 - fixed argument vector, no shell, trusted inputs
        command,
        capture_output=True,
        text=True,
        check=False,
    )


@functools.cache
def _hecate_unavailable_reason() -> str | None:
    """Return why hecate cannot run, or ``None`` when it is available.

    A successful ``hecate --version`` confirms ``uv tool run`` can fetch and
    execute the pinned tool at that moment. It does not guarantee that a later
    invocation cannot fail for tool-fetch or environment reasons.
    """
    if _hecate_ref() is None:
        return "HECATE_REF is not set and no Makefile HECATE_REF pin was found"
    if shutil.which("uv") is None:
        return "uv executable is not available on PATH"
    try:
        probe = _run(_hecate_command("--version"))
    except OSError as error:  # pragma: no cover - environment-dependent
        return f"could not launch uv tool run: {error}"
    if probe.returncode != 0:
        return (
            f"uv tool run could not fetch hecate (exit {probe.returncode}): "
            f"{probe.stderr.strip()}"
        )
    return None


def _require_hecate() -> None:
    """Skip the calling test when the pinned hecate tool cannot run."""
    reason = _hecate_unavailable_reason()
    if reason is not None:
        pytest.skip(reason)


def _run_import_boundary_check(config: pathlib.Path) -> tuple[int, dict[str, object]]:
    """Run hecate against one fixture config, returning its exit code and JSON."""
    result = _run(_hecate_command("check", "--config", str(config), "--format", "json"))
    if result.returncode == EXIT_CONFIG_ERROR:
        pytest.fail(
            "hecate reported a configuration or input error (exit 2) for "
            f"{config}: {result.stderr.strip()}"
        )
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError as error:
        pytest.fail(
            f"hecate did not emit JSON for {config} (exit {result.returncode}): "
            f"{error}; stdout={result.stdout!r}; stderr={result.stderr.strip()!r}"
        )
    if not isinstance(data, dict):
        pytest.fail(f"hecate JSON for {config} was not an object: {data!r}")
    return result.returncode, typ.cast("dict[str, object]", data)


def _violation_edges(payload: dict[str, object]) -> set[tuple[str, str]]:
    """Extract the module-dotted string edges from a hecate JSON payload."""
    violations = payload["violations"]
    assert isinstance(violations, list)
    edges: set[tuple[str, str]] = set()
    for entry in violations:
        assert isinstance(entry, dict)
        violation = typ.cast("dict[str, object]", entry)
        importer = violation["importer"]
        imported = violation["imported"]
        assert isinstance(importer, str)
        assert isinstance(imported, str)
        edges.add((importer, imported))
    return edges


def test_clean_tree_passes_import_boundary_check() -> None:
    """Prove hecate exits 0 with no violations on the allowed-edge fixture."""
    _require_hecate()

    exit_code, payload = _run_import_boundary_check(CLEAN_CONFIG)

    assert exit_code == EXIT_CLEAN
    assert payload["ok"] is True
    assert payload["violations"] == []


def test_dirty_tree_fails_import_boundary_check() -> None:
    """Prove hecate exits 1 naming the forbidden edges on the dirty fixture."""
    _require_hecate()

    exit_code, payload = _run_import_boundary_check(DIRTY_CONFIG)

    assert exit_code == EXIT_VIOLATIONS
    assert payload["ok"] is False

    expected_edges = {
        (
            "fixture_pkg.fixture_domain.adapter_breach",
            "fixture_pkg.fixture_adapters.runtime",
        ),
        ("fixture_pkg.fixture_domain.external_breach", "pretend_framework"),
    }
    missing_edges = expected_edges - _violation_edges(payload)
    assert missing_edges == set(), f"missing forbidden edges: {missing_edges}"


@pytest.fixture(autouse=True)
def _clear_process_local_caches() -> cabc.Iterator[None]:
    """Clear cached pin and availability lookups between tests."""
    _hecate_ref.cache_clear()
    _hecate_unavailable_reason.cache_clear()
    yield
    _hecate_ref.cache_clear()
    _hecate_unavailable_reason.cache_clear()


def _write_makefile(path: pathlib.Path, pin: str | None) -> pathlib.Path:
    """Write a minimal Makefile with or without a ``HECATE_REF ?=`` pin."""
    content = f"HECATE_REF ?= {pin}\n" if pin is not None else "all:\n\t@true\n"
    path.write_text(content, encoding="utf-8")
    return path


def _completed_process(
    returncode: int, *, stdout: str = "", stderr: str = ""
) -> subprocess.CompletedProcess[str]:
    """Build a completed-process result without launching a subprocess."""
    return subprocess.CompletedProcess(
        args=["hecate"], returncode=returncode, stdout=stdout, stderr=stderr
    )


def test_hecate_ref_prefers_a_valid_environment_sha(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """Return a valid 40-character environment SHA instead of the pin."""
    makefile = _write_makefile(tmp_path / "Makefile", PINNED_MAKEFILE_SHA)
    monkeypatch.setattr(MODULE, "MAKEFILE", makefile)
    monkeypatch.setenv("HECATE_REF", VALID_ENV_SHA)

    assert _hecate_ref() == VALID_ENV_SHA


@pytest.mark.parametrize(
    "env_value",
    [
        pytest.param("A" * 40, id="uppercase"),
        pytest.param("0123456789abcdef", id="too-short"),
        pytest.param(VALID_ENV_SHA + "0", id="too-long"),
        pytest.param(" " + VALID_ENV_SHA, id="leading-space"),
        pytest.param("", id="empty"),
    ],
)
def test_hecate_ref_falls_back_to_the_makefile_pin(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: pathlib.Path,
    env_value: str,
) -> None:
    """Fall back to the Makefile pin for every invalid environment value."""
    makefile = _write_makefile(tmp_path / "Makefile", PINNED_MAKEFILE_SHA)
    monkeypatch.setattr(MODULE, "MAKEFILE", makefile)
    monkeypatch.setenv("HECATE_REF", env_value)

    assert _hecate_ref() == PINNED_MAKEFILE_SHA


# The function-scoped fixtures isolate the cached pin lookup per example.
@given(text=st.text(alphabet=st.characters(blacklist_characters="\x00")))
@settings(
    max_examples=50,
    deadline=None,
    suppress_health_check=[HealthCheck.function_scoped_fixture],
)
def test_hecate_ref_falls_back_for_arbitrary_non_sha_text(
    text: str,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: pathlib.Path,
) -> None:
    """Fall back to the Makefile pin for any text that is not a full SHA."""
    assume(GIT_SHA_PATTERN.fullmatch(text) is None)
    _hecate_ref.cache_clear()
    makefile = _write_makefile(tmp_path / "Makefile", PINNED_MAKEFILE_SHA)
    monkeypatch.setattr(MODULE, "MAKEFILE", makefile)
    monkeypatch.setenv("HECATE_REF", text)

    assert _hecate_ref() == PINNED_MAKEFILE_SHA


def test_hecate_ref_returns_none_without_a_pin(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """Return ``None`` when neither the environment nor the Makefile pins."""
    makefile = _write_makefile(tmp_path / "Makefile", None)
    monkeypatch.setattr(MODULE, "MAKEFILE", makefile)
    monkeypatch.delenv("HECATE_REF", raising=False)

    assert _hecate_ref() is None


def test_require_hecate_skips_without_a_pin(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """Skip with the missing-pin reason when no pin exists."""
    makefile = _write_makefile(tmp_path / "Makefile", None)
    monkeypatch.setattr(MODULE, "MAKEFILE", makefile)
    monkeypatch.delenv("HECATE_REF", raising=False)

    with pytest.raises(pytest.skip.Exception, match="HECATE_REF is not set"):
        _require_hecate()


def test_require_hecate_skips_with_the_computed_reason(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Skip the caller with the reason reported by the availability probe."""
    reason = "hecate is unavailable in this unit test"
    monkeypatch.setattr(MODULE, "_hecate_unavailable_reason", lambda: reason)

    with pytest.raises(pytest.skip.Exception, match=reason):
        _require_hecate()


def test_violation_edges_extracts_importer_imported_pairs() -> None:
    """Deduplicate the module-dotted edges in a well-formed payload."""
    payload: dict[str, object] = {
        "violations": [
            {"importer": "fixture_pkg.domain", "imported": "fixture_pkg.adapters"},
            {"importer": "fixture_pkg.domain", "imported": "pretend_framework"},
            {"importer": "fixture_pkg.domain", "imported": "fixture_pkg.adapters"},
        ]
    }

    assert _violation_edges(payload) == {
        ("fixture_pkg.domain", "fixture_pkg.adapters"),
        ("fixture_pkg.domain", "pretend_framework"),
    }


@pytest.mark.parametrize(
    ("payload", "expected_error"),
    [
        pytest.param({"violations": "not-a-list"}, AssertionError, id="not-a-list"),
        pytest.param(
            {"violations": ["not-a-dict"]}, AssertionError, id="entry-not-a-dict"
        ),
        pytest.param(
            {"violations": [{"importer": "only-importer"}]},
            KeyError,
            id="missing-imported",
        ),
        pytest.param(
            {"violations": [{"importer": None, "imported": "target"}]},
            AssertionError,
            id="non-string-importer",
        ),
        pytest.param(
            {"violations": [{"importer": "source", "imported": 17}]},
            AssertionError,
            id="non-string-imported",
        ),
        pytest.param({}, KeyError, id="missing-violations"),
    ],
)
def test_violation_edges_rejects_malformed_payloads(
    payload: dict[str, object], expected_error: type[BaseException]
) -> None:
    """Reject payloads that do not match the documented violation shape."""
    with pytest.raises(expected_error):
        _violation_edges(payload)


@pytest.mark.parametrize(
    ("result", "expected_message"),
    [
        pytest.param(
            _completed_process(EXIT_CONFIG_ERROR, stderr="bad config"),
            "configuration or input error",
            id="exit-2",
        ),
        pytest.param(
            _completed_process(EXIT_CLEAN, stdout="not json"),
            "did not emit JSON",
            id="non-json",
        ),
        pytest.param(
            _completed_process(EXIT_CLEAN, stdout="[]"),
            "was not an object",
            id="non-object-json",
        ),
    ],
)
def test_import_boundary_check_maps_failures_to_harness_errors(
    monkeypatch: pytest.MonkeyPatch,
    result: subprocess.CompletedProcess[str],
    expected_message: str,
) -> None:
    """Map checker failures to the documented harness-failure messages."""
    monkeypatch.setattr(MODULE, "_run", lambda _command: result)

    with pytest.raises(pytest.fail.Exception, match=expected_message):
        _run_import_boundary_check(CLEAN_CONFIG)


def test_missing_config_is_reported_as_a_configuration_error(
    tmp_path: pathlib.Path,
) -> None:
    """Prove the real exit-2 witness names the missing config, not a uv fault."""
    _require_hecate()

    missing_config = tmp_path / "missing-hecate.toml"
    with pytest.raises(pytest.fail.Exception) as excinfo:
        _run_import_boundary_check(missing_config)

    message = str(excinfo.value)
    assert "configuration or input error" in message
    assert str(missing_config) in message
    assert "configuration file does not exist" in message


def test_unrelated_exit_2_failure_lacks_the_missing_config_diagnostic(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Distinguish an unrelated exit-2 error from the missing-config witness."""
    monkeypatch.setattr(
        MODULE,
        "_run",
        lambda _command: _completed_process(
            EXIT_CONFIG_ERROR, stderr="unrelated checker failure"
        ),
    )

    with pytest.raises(pytest.fail.Exception) as excinfo:
        _run_import_boundary_check(CLEAN_CONFIG)

    message = str(excinfo.value)
    assert "unrelated checker failure" in message
    assert "configuration file does not exist" not in message
