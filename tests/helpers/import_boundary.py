"""Shared Hecate fixture-checker helpers for import-boundary tests.

The helpers build the pinned ``uv tool run`` command, probe whether the tool is
available, run the checker against a fixture configuration, and parse its JSON
payload. Keeping them here lets the subprocess demonstration, the helper unit
tests, and any future import-boundary consumer share one contract without
duplicating command construction or failure mapping.

The fixture roots and the Makefile pin path are resolved from the repository
root, so callers may run from any working directory.
"""

from __future__ import annotations

import functools
import json
import os
import pathlib
import re
import shutil
import subprocess  # noqa: S404 - fixed argument vectors, no shell, trusted inputs
import typing as typ

import pytest

__all__ = [
    "CLEAN_CONFIG",
    "CLEAN_TREE",
    "DIRTY_CONFIG",
    "DIRTY_TREE",
    "EXIT_CLEAN",
    "EXIT_CONFIG_ERROR",
    "EXIT_VIOLATIONS",
    "FIXTURES_DIR",
    "GIT_SHA_PATTERN",
    "HECATE_REF_PATTERN",
    "HECATE_REPO_URL",
    "MAKEFILE",
    "REPO_ROOT",
    "hecate_command",
    "hecate_ref",
    "hecate_unavailable_reason",
    "require_hecate",
    "run",
    "run_import_boundary_check",
    "violation_edges",
]

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures" / "import_boundary"
CLEAN_TREE = FIXTURES_DIR / "clean"
DIRTY_TREE = FIXTURES_DIR / "dirty"
CLEAN_CONFIG = CLEAN_TREE / "hecate.toml"
DIRTY_CONFIG = DIRTY_TREE / "hecate.toml"
MAKEFILE = REPO_ROOT / "Makefile"

HECATE_REPO_URL = "git+https://github.com/leynos/hecate.git"
GIT_SHA_PATTERN = re.compile(r"^[0-9a-f]{40}$")
HECATE_REF_PATTERN = re.compile(
    r"^HECATE_REF\s*\?=\s*(?P<ref>[0-9a-f]{40})\s*$",
    flags=re.MULTILINE,
)

EXIT_CLEAN = 0
EXIT_VIOLATIONS = 1
EXIT_CONFIG_ERROR = 2


@functools.cache
def hecate_ref() -> str | None:
    """Return the pinned hecate git reference from the environment or Makefile."""
    if (env_ref := os.environ.get("HECATE_REF")) and GIT_SHA_PATTERN.fullmatch(env_ref):
        return env_ref

    makefile = MAKEFILE.read_text(encoding="utf-8")
    match = HECATE_REF_PATTERN.search(makefile)
    if match is None:
        return None
    return match.group("ref")


def hecate_command(*args: str) -> list[str]:
    """Build the ``uv tool run`` command that invokes the pinned hecate."""
    uv = shutil.which("uv") or "uv"
    spec = f"{HECATE_REPO_URL}@{hecate_ref()}"
    return [uv, "tool", "run", "--python", "3.14", "--from", spec, "hecate", *args]


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    """Run a fixed hecate command, capturing text output without a shell."""
    return subprocess.run(  # noqa: S603 - fixed argument vector, no shell, trusted inputs
        command,
        capture_output=True,
        text=True,
        check=False,
    )


@functools.cache
def hecate_unavailable_reason() -> str | None:
    """Return why hecate cannot run, or ``None`` when it is available.

    A successful ``hecate --version`` confirms ``uv tool run`` can fetch and
    execute the pinned tool at that moment. It does not guarantee that a later
    invocation cannot fail for tool-fetch or environment reasons.
    """
    if hecate_ref() is None:
        return "HECATE_REF is not set and no Makefile HECATE_REF pin was found"
    if shutil.which("uv") is None:
        return "uv executable is not available on PATH"
    try:
        probe = run(hecate_command("--version"))
    except OSError as error:  # pragma: no cover - environment-dependent
        return f"could not launch uv tool run: {error}"
    if probe.returncode != 0:
        return (
            f"uv tool run could not fetch hecate (exit {probe.returncode}): "
            f"{probe.stderr.strip()}"
        )
    return None


def require_hecate() -> None:
    """Skip the calling test when the pinned hecate tool cannot run."""
    reason = hecate_unavailable_reason()
    if reason is not None:
        pytest.skip(reason)


def run_import_boundary_check(config: pathlib.Path) -> tuple[int, dict[str, object]]:
    """Run hecate against one fixture config, returning its exit code and JSON."""
    result = run(hecate_command("check", "--config", str(config), "--format", "json"))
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


def _violation_fields(entry: object) -> tuple[str, str]:
    """Return the string ``importer`` and ``imported`` fields of one entry."""
    if not isinstance(entry, dict):
        message = "each violation must be an object"
        raise TypeError(message)
    violation = typ.cast("dict[str, object]", entry)
    importer = violation["importer"]
    imported = violation["imported"]
    if not isinstance(importer, str) or not isinstance(imported, str):
        message = "violation importer and imported must be strings"
        raise TypeError(message)
    return importer, imported


def violation_edges(payload: dict[str, object]) -> set[tuple[str, str]]:
    """Extract the module-dotted string edges from a hecate JSON payload."""
    violations = payload["violations"]
    if not isinstance(violations, list):
        message = "violations must be a list"
        raise TypeError(message)
    return {_violation_fields(entry) for entry in violations}
