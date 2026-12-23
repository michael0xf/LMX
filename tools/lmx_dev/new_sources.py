"""What the checks of the sources under src/ and lmx-dev/ share: the settings, the slot of a run, the runs' folders and the status.

The checks themselves are two: the native kernel-3 checker (native_syntax.py) and the kernel's own tool (tool_checks.py).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import shutil
import sys

from . import host, slots

# The folder name of a run: UTC second, then twelve hex digits. Lexical order is chronological.
RUN_FOLDER = re.compile(r"^\d{8}-\d{6}-[0-9a-f]{12}$")


def selected(root: Path, file: str | None, closure: str) -> bool:
    """Whether a source lies where the kernel's own tool checks it, no closure being named."""
    if closure or not file:
        return False
    source = (root / file).resolve()
    return any(source.is_relative_to(root / part) for part in ("src", "lmx-dev"))


def options(runner) -> dict:
    """The settings of the service: the built-in defaults, and over them what its optional file names."""
    built_in = {"lock": str(runner.root / "build/lmx_dev/machine.lock.d"),
                "runs": str(runner.root / "build/lmx_dev/runs"), "busy_markers": [],
                "memory_start_mb": 0, "memory_floor_mb": 0, "slots": {}}
    return dict(built_in, **runner.load()) if runner.config.exists() else built_in


def settings(runner) -> dict:
    """The settings of a source check."""
    config = options(runner)
    checks = config.get("sourceChecks", {})
    if not isinstance(checks, dict):
        raise ValueError("sourceChecks must be an object")
    if checks.get("enabled", True) is not True:
        from .runner import Unavailable
        raise Unavailable("Source checks are disabled in the service configuration")
    keep = checks.get("keepRuns", 3)
    if keep is not None and (type(keep) is not int or keep < 1):
        raise ValueError("sourceChecks.keepRuns must be a positive integer or null (unlimited)")
    return dict(config, _keep_runs=keep)


# How many of the newest run folders have their receipt read for the expected peak of a work.
RECEIPTS_READ = 40


def work_key(root: Path, sources, entry: str, *what) -> str:
    """What identifies the work of a run for its expected peak: the repository-relative sources, the entry and what else
    changes the memory the work takes."""
    names = sorted(path.relative_to(root).as_posix() if path.is_absolute() else path.as_posix()
                   for path in (Path(source) for source in sources))
    # what is not there names nothing
    told = [part for part in what if part != ""]
    return hashlib.sha256(json.dumps([names, entry, *told], separators=(",", ":")).encode()).hexdigest()[:16]


def measured_peak(receipt: dict) -> int | None:
    """The peak of one receipt, in MiB: the translator's own measure (timings.peakRssBytes), else the service's sampling of
    the worker tree (peakRssMiB); None where the receipt has neither."""
    exact = (receipt.get("timings") or {}).get("peakRssBytes") if isinstance(receipt.get("timings"), dict) else None
    if type(exact) is int and exact > 0:
        return -(-exact // (1024 * 1024))
    sampled = receipt.get("peakRssMiB")
    return sampled if type(sampled) is int and sampled > 0 else None


def expected_peak_mb(folders: list[Path], key: str, default: int) -> int:
    """The peak a run of a work announces to the slots: the greatest its own receipts measured for the same work
    (receipt.workKey), rounded up to 16 MiB; the default where the work has no receipt of a completed run yet. The receipts
    are those of the newest run folders."""
    best = None
    for folder in folders:
        try:
            receipts = sorted((path for path in folder.glob("*/receipt.json") if RUN_FOLDER.match(path.parent.name)),
                              key=lambda path: path.parent.name)[-RECEIPTS_READ:]
        except OSError:
            continue
        for path in receipts:
            try:
                receipt = json.loads(path.read_bytes())
            except (OSError, ValueError):
                continue  # a receipt being written or gone
            if not isinstance(receipt, dict) or receipt.get("workKey") != key or receipt.get("execution") != "completed":
                continue
            peak = measured_peak(receipt)
            if peak is not None:
                best = peak if best is None else max(best, peak)
    return -(-best // 16) * 16 if best else default


def run_slot(config: dict, operation: str, held_lock: bool, detail: str = "", root: Path | None = None,
             jobs: int = 1, key: str | None = None, folders: list[Path] | None = None):
    """The slot of one run (slots.py): the one this process holds for its whole run when `held_lock`, else a new one.
    The peak it announces is the one its own receipts measured for the work (`key`, read in `folders`), else the
    configuration's peak of the operation, times the workers of a batch. A run that may not start now is refused with
    NotAdmitted: the reason slots.py names, with the holders and the numbers."""
    from .runner import NotAdmitted
    slot_settings = slots.settings(config)
    try:
        if held_lock:
            return slots.held(slot_settings)
        peaks = slot_settings["peaksMb"]
        peak = peaks.get(operation, peaks["default"]) * jobs
        if key is not None:
            peak = expected_peak_mb(folders or [], key, peak)
        return slots.admit(slot_settings, operation, peak, detail, root)
    except slots.Busy as error:
        raise NotAdmitted(error) from None


def native_slot(config: Path, root: Path, operation: str, detail: str, held_lock: bool = False):
    """The slot of a check by the native checker: one source, or the fences of a page. It needs nothing of the service
    configuration but its slots, so the configuration is read for them alone: a file that is no configuration leaves
    the defaults. A run that may not start now is refused with NotAdmitted."""
    from .runner import NotAdmitted
    try:
        data = json.loads(config.read_bytes()) if config.exists() else {}
    except (OSError, ValueError):
        data = {}
    try:
        found = slots.settings(data if isinstance(data, dict) else {})
        if held_lock:
            return slots.held(found)
        return slots.admit(found, operation, found["peaksMb"].get(operation, found["peaksMb"]["default"]), detail, root)
    except slots.Busy as error:
        raise NotAdmitted(error) from None


def prune_runs(runs: Path, keep: int, current: str) -> list[str]:
    """Delete completed folders older than the newest keep, after a final receipt.

    Missing, unreadable or running receipts and the current folder are retained.
    A run created before its receipt is safe: it is skipped as unreadable until
    the owning request finishes.
    """
    try:
        root = runs.resolve(strict=True)
        entries = list(runs.iterdir())
    except OSError:
        return []
    folders = []
    for path in entries:
        if not RUN_FOLDER.match(path.name) or not path.is_dir() or path.is_symlink():
            continue
        is_junction = getattr(path, "is_junction", None)
        if is_junction is not None and is_junction():
            continue
        try:
            if path.resolve(strict=True).parent == root:
                folders.append(path)
        except OSError:
            continue
    folders.sort(key=lambda path: path.name)
    removed = []
    for folder in folders[:max(0, len(folders) - keep)]:
        if folder.name == current:
            continue
        try:
            state = json.loads((folder / "receipt.json").read_bytes()).get("execution")
        except (OSError, ValueError, AttributeError):
            continue
        if state in (None, "running"):
            continue
        try:
            shutil.rmtree(folder)
        except OSError as error:
            print(f"runs: could not delete {folder.name}: {error}", file=sys.stderr)
            continue
        removed.append(folder.name)
    return removed


def status(runner) -> dict:
    """What answers check_file for the sources under src/ and lmx-dev/: the native checker and the kernel's own tool."""
    from . import native_syntax, tool_checks
    seed = runner.root / "seed/linux/lmx.c"
    answer = {"name": tool_checks.NAME, "automaticRoots": ["src/", "lmx-dev/"],
              "producer": "the kernel's own tool " + host.where() + ": compiled from " + ("seed/linux/lmx.c" if seed.is_file()
                                                                           else native_syntax.TOOL + " (the checkout has no seed)"),
              "configured": (runner.root / tool_checks.SCRIPT).is_file(),
              "executesProgram": False,
              "phases": dict({"syntax": "native kernel-3 checker"}, **tool_checks.PHASES),
              # the native kernel-3 checker answers check:syntax of every .lm2, .lm3 and .lmx source of the repository while
              # its pin is fresh (native_syntax.py); the JavaScript parser of lmx-dev/js-parser is the highlighter of the site
              "defaultSyntax": "the native kernel-3 checker for every .lm2, .lm3 and .lmx source of the repository; "
                               "outside a fresh pin this route answers no syntax",
              # what the pin records, read without starting anything: the state of the binary in the VM is asked by a check
              "nativeSyntax": native_syntax.pin_status(runner.root),
              "coverage": "The forms the kernel's Reader and tool write today; no execution, and a pass is not runtime admission."}
    try:
        config = settings(runner)
        answer.update(lock=config.get("lock"), pipelineBusy=bool(config.get("lock")) and Path(config["lock"]).exists(),
                      slots=slots.status(slots.settings(config)))
    except Exception as error:
        answer.update(configured=False, reason=str(error))
    return answer
