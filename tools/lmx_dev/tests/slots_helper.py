"""The slots directory of the test process (tests/__init__.py) filled and emptied, for the tests of a run that finds the
machine full."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import time

from tools.lmx_dev import slots
from tools.lmx_dev.lock_owner import OWNER


def directory() -> Path:
    return Path(os.environ[slots.ENVIRONMENT])


def names() -> list[str]:
    """The slot directories that exist now, by name."""
    return sorted(path.name for path in directory().iterdir() if slots.SLOT_NAME.match(path.name)) if directory().is_dir() else []


def fill(operation: str = "check:translate", peak: int = 600) -> list[Path]:
    """Every slot of the directory taken by this process; the directories made, for empty()."""
    directory().mkdir(parents=True, exist_ok=True)
    made = []
    for number in range(1, slots.settings({})["limit"] + 1):
        path = directory() / f"{number}.d"
        path.mkdir()
        (path / OWNER).write_text(json.dumps({"pid": os.getpid(), "created": time.time(), "operation": operation,
                                              "peakMiB": peak}), encoding="utf-8")
        made.append(path)
    return made


def empty(made: list[Path]) -> None:
    """Remove the slot directories fill() made and nothing else."""
    for path in made:
        shutil.rmtree(path, ignore_errors=True)
