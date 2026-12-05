"""Checkout root and optional lmx-dev binary (Mac/WSL/Windows). 5 Dec 2026."""
from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def repo_root() -> Path:
    override = os.environ.get("LMX_ROOT")
    return Path(override).resolve() if override else ROOT


def lmx_dev(root: Path | None = None) -> Path | None:
    root = root or repo_root()
    for rel in (
        "build2/lmx_dev/native/lmx-dev.exe",
        "build2/lmx_dev/native/lmx-dev",
        "tools/lmx_dev/native/lmx-dev.exe",
        "tools/lmx_dev/native/lmx-dev",
    ):
        path = root / rel
        if path.is_file():
            return path
    return None


def run_under_driver(graph: Path, cwd: Path, args: list, timeout: int = 120):
    """Run graph args via lmx-dev sandbox-build when present, else invoke the Graph directly.

    Returns (command, log_text, process_returncode).
    """
    root = repo_root()
    graph = Path(graph)
    cwd = Path(cwd)
    cwd.mkdir(parents=True, exist_ok=True)
    driver = lmx_dev(root)
    if driver is not None:
        command = [
            str(driver),
            "--root",
            str(root),
            "sandbox-build",
            "--cwd",
            str(cwd),
            "--",
            str(graph),
            "0",
            "entry",
            "0",
            "--",
            *args,
        ]
        done = subprocess.run(
            command,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            stdin=subprocess.DEVNULL,
        )
        said = (done.stdout or "") + (done.stderr or "")
        match = re.search(r"^sandbox-build log:\s*(.+)$", said, re.MULTILINE)
        if match:
            log = Path(match.group(1).strip()).read_text(encoding="utf-8-sig", errors="replace")
        else:
            log = said
        return command, log, done.returncode
    command = [str(graph), "0", "entry", "0", "--", *args]
    done = subprocess.run(
        command,
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        stdin=subprocess.DEVNULL,
        cwd=str(cwd),
    )
    log = (done.stdout or "") + (done.stderr or "")
    return command, log, done.returncode
