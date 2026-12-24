"""Shared fixtures for RAECS gate tests.

SECURITY NOTE FOR MAINTAINERS: security-scan.sh inspects every tracked
text file for high-risk command and persistence patterns, and this
directory must stay clean under those rules. Never embed literal hostile
command strings here. When a test needs a hostile fixture, assemble the
string by concatenation and create it only inside a temporary directory.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def run_git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(
        [
            "git",
            "-C",
            str(repo),
            "-c",
            "user.name=RAECS Gate Test",
            "-c",
            "user.email=raecs-test@example.invalid",
            *args,
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=check,
    )


def make_clean_repo(source: Path | None = None, dest: Path | None = None) -> Path:
    """Copy the repository (without .git) into a fresh directory and commit it.

    Returns the fixture repository path. The fixture is fully committed, so
    git-based gates see a clean tree with exactly one baseline commit.
    """
    source = Path(source) if source is not None else REPO_ROOT
    if dest is None:
        holder = Path(tempfile.mkdtemp(prefix="raecs-fixture-"))
        dest = holder / "repo"
    else:
        dest = Path(dest)
    shutil.copytree(
        source,
        dest,
        ignore=shutil.ignore_patterns(
            ".git", "__pycache__", "*.pyc", "*.tar.gz", "EVIDENCE_CHAIN.sha256"
        ),
    )
    run_git(dest, "init", "-q")
    run_git(dest, "config", "user.name", "RAECS Gate Test")
    run_git(dest, "config", "user.email", "raecs-test@example.invalid")
    run_git(dest, "add", "-A")
    run_git(dest, "commit", "-qm", "fixture baseline")
    return dest


def base_env(repo: Path, extra: dict[str, str] | None = None) -> dict[str, str]:
    env = os.environ.copy()
    env.pop("GITHUB_EVENT_PATH", None)
    head = run_git(repo, "rev-parse", "HEAD").stdout.decode().strip()
    env["RAECS_BASE_SHA"] = head
    if extra:
        env.update(extra)
    return env


def run_gate(
    repo: Path,
    script: str,
    *args: str,
    extra_env: dict[str, str] | None = None,
    timeout: int = 300,
) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["bash", f"scripts/{script}", *args],
        cwd=repo,
        env=base_env(repo, extra_env),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
    )


def run_python_gate(
    repo: Path,
    script: str,
    *args: str,
    extra_env: dict[str, str] | None = None,
    timeout: int = 300,
) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["python3", script, *args],
        cwd=repo,
        env=base_env(repo, extra_env),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=timeout,
    )


def nested_gate_active() -> bool:
    """True while a release-gate run is already executing the test suite.

    Prevents recursive release-gate invocations: the gate itself runs
    unittest discovery, which would otherwise re-enter these tests.
    """
    return os.environ.get("RAECS_NESTED_GATE") == "1"


def combined(result: subprocess.CompletedProcess) -> str:
    return f"{result.stdout or ''}"
