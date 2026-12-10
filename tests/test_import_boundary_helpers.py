"""Unit tests for the shared Hecate import-boundary helpers.

The tests exercise the pin lookup, availability skip, violation parsing, and
exit-2/non-JSON mapping without launching the external checker. The real
subprocess demonstration lives in ``tests/test_import_boundary_fitness.py``.
"""

from __future__ import annotations

import pathlib
import subprocess  # noqa: S404 - only constructs CompletedProcess; launches nothing
import typing as typ

import pytest
from hypothesis import HealthCheck, assume, given, settings
from hypothesis import strategies as st

from tests.helpers import import_boundary as boundary

if typ.TYPE_CHECKING:
    import collections.abc as cabc

VALID_ENV_SHA = "0123456789abcdef0123456789abcdef01234567"
PINNED_MAKEFILE_SHA = "fedcba9876543210fedcba9876543210fedcba98"
HEX_DIGITS = frozenset("0123456789abcdef")
NEAR_SHA_ALPHABET = "0123456789abcdefg"


def _is_valid_environment_sha(value: str) -> bool:
    """Return whether ``value`` is exactly 40 lowercase hexadecimal characters."""
    return len(value) == 40 and all(character in HEX_DIGITS for character in value)


@pytest.fixture(autouse=True)
def _clear_process_local_caches() -> cabc.Iterator[None]:
    """Clear cached pin and availability lookups between tests."""
    boundary.hecate_ref.cache_clear()
    boundary.hecate_unavailable_reason.cache_clear()
    yield
    boundary.hecate_ref.cache_clear()
    boundary.hecate_unavailable_reason.cache_clear()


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
    monkeypatch.setattr(boundary, "MAKEFILE", makefile)
    monkeypatch.setenv("HECATE_REF", VALID_ENV_SHA)

    assert boundary.hecate_ref() == VALID_ENV_SHA


@pytest.mark.parametrize(
    "env_value",
    [
        pytest.param("A" * 40, id="uppercase"),
        pytest.param("0123456789abcdef", id="too-short"),
        pytest.param(VALID_ENV_SHA + "0", id="too-long"),
        pytest.param(" " + VALID_ENV_SHA, id="leading-space"),
        pytest.param("0" * 39 + "g", id="non-hex"),
        pytest.param("0" * 39 + "G", id="uppercase-non-hex"),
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
    monkeypatch.setattr(boundary, "MAKEFILE", makefile)
    monkeypatch.setenv("HECATE_REF", env_value)

    assert boundary.hecate_ref() == PINNED_MAKEFILE_SHA


# The cached lookup is cleared inside each example; the function-scoped
# fixtures provide the temporary Makefile and monkeypatch context.
@given(
    text=st.one_of(
        st.text(
            alphabet=st.characters(
                blacklist_categories=("Cs",),
                blacklist_characters="\x00",
            )
        ),
        st.text(alphabet=NEAR_SHA_ALPHABET, min_size=40, max_size=40),
    )
)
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
    assume(not _is_valid_environment_sha(text))
    boundary.hecate_ref.cache_clear()
    makefile = _write_makefile(tmp_path / "Makefile", PINNED_MAKEFILE_SHA)
    monkeypatch.setattr(boundary, "MAKEFILE", makefile)
    monkeypatch.setenv("HECATE_REF", text)

    assert boundary.hecate_ref() == PINNED_MAKEFILE_SHA


def test_hecate_ref_returns_none_without_a_pin(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """Return ``None`` when neither the environment nor the Makefile pins."""
    makefile = _write_makefile(tmp_path / "Makefile", None)
    monkeypatch.setattr(boundary, "MAKEFILE", makefile)
    monkeypatch.delenv("HECATE_REF", raising=False)

    assert boundary.hecate_ref() is None


def test_require_hecate_skips_without_a_pin(
    monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path
) -> None:
    """Skip with the missing-pin reason when no pin exists."""
    makefile = _write_makefile(tmp_path / "Makefile", None)
    monkeypatch.setattr(boundary, "MAKEFILE", makefile)
    monkeypatch.delenv("HECATE_REF", raising=False)

    with pytest.raises(pytest.skip.Exception, match="HECATE_REF is not set"):
        boundary.require_hecate()


def test_require_hecate_skips_with_the_computed_reason(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Skip the caller with the reason reported by the availability probe."""
    reason = "hecate is unavailable in this unit test"
    monkeypatch.setattr(boundary, "hecate_unavailable_reason", lambda: reason)

    with pytest.raises(pytest.skip.Exception, match=reason):
        boundary.require_hecate()


def test_violation_edges_extracts_importer_imported_pairs() -> None:
    """Deduplicate the module-dotted edges in a well-formed payload."""
    payload: dict[str, object] = {
        "violations": [
            {"importer": "fixture_pkg.domain", "imported": "fixture_pkg.adapters"},
            {"importer": "fixture_pkg.domain", "imported": "pretend_framework"},
            {"importer": "fixture_pkg.domain", "imported": "fixture_pkg.adapters"},
        ]
    }

    assert boundary.violation_edges(payload) == {
        ("fixture_pkg.domain", "fixture_pkg.adapters"),
        ("fixture_pkg.domain", "pretend_framework"),
    }


@pytest.mark.parametrize(
    ("payload", "expected_error"),
    [
        pytest.param({"violations": "not-a-list"}, TypeError, id="not-a-list"),
        pytest.param({"violations": ["not-a-dict"]}, TypeError, id="entry-not-a-dict"),
        pytest.param(
            {"violations": [{"importer": "only-importer"}]},
            KeyError,
            id="missing-imported",
        ),
        pytest.param(
            {"violations": [{"importer": None, "imported": "target"}]},
            TypeError,
            id="non-string-importer",
        ),
        pytest.param(
            {"violations": [{"importer": "source", "imported": 17}]},
            TypeError,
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
        boundary.violation_edges(payload)


@pytest.mark.parametrize(
    ("result", "expected_message"),
    [
        pytest.param(
            _completed_process(boundary.EXIT_CONFIG_ERROR, stderr="bad config"),
            "configuration or input error",
            id="exit-2",
        ),
        pytest.param(
            _completed_process(boundary.EXIT_CLEAN, stdout="not json"),
            "did not emit JSON",
            id="non-json",
        ),
        pytest.param(
            _completed_process(boundary.EXIT_CLEAN, stdout="[]"),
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
    monkeypatch.setattr(boundary, "run", lambda _command: result)

    with pytest.raises(pytest.fail.Exception, match=expected_message):
        boundary.run_import_boundary_check(boundary.CLEAN_CONFIG)


def test_unrelated_exit_2_failure_lacks_the_missing_config_diagnostic(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Distinguish an unrelated exit-2 error from the missing-config witness."""
    monkeypatch.setattr(
        boundary,
        "run",
        lambda _command: _completed_process(
            boundary.EXIT_CONFIG_ERROR, stderr="unrelated checker failure"
        ),
    )

    with pytest.raises(pytest.fail.Exception) as excinfo:
        boundary.run_import_boundary_check(boundary.CLEAN_CONFIG)

    message = str(excinfo.value)
    assert "unrelated checker failure" in message
    assert "configuration file does not exist" not in message
