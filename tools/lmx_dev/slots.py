"""The slots of the machine: several runs at once, each admitted by memory.

A run of the source-check routes (a bootstrap translation, a graph tool, an acceptance run) does not wait for the one
machine lock. It asks for a slot: one of at most `limit` directories under one place of the machine, each holding the owner
file of lock_owner.py (the holder's pid and the time it was created) beside the operation's name, the peak it announced
and the pid of the worker it runs. A run starts only while a slot is free and when free physical memory, minus what the
running slots have announced and not yet taken, is at least its own expected peak plus a reserve. Otherwise the answer is
«busy», naming the holders and the numbers.

The admission is atomic: it runs under one short mutex directory with the same owner file, so two runs asking at once are
decided one after the other. A holder that died is reclaimed per slot exactly as lock_owner.py does for the machine lock.
What a running slot has announced and not yet taken is read at the admission, never written by the holder: the working
set of its worker and of the worker's children (process.tree_working_set_mb); where that cannot be read, the whole
announced peak counts.

The slots of every root of the machine lie in one place, so runs started from different worktrees count one another: a
directory of the user and of the operating system side, unless the configuration or the environment names one.

The expected peak of a run is not one figure for its operation: the closure of lmx-dev/kernel-3 took 1384 MiB and a small
one 16. It is the greatest peak the receipts of the same work measured (new_sources.work_key: the sources, the entry, what
else changes the memory), rounded up to 16 MiB; a work without a receipt announces the default of its operation
(DEFAULT_PEAKS_MB). The bootstrap writes its own measure, PeakWorkingSetSize, into every translate receipt; the service adds
the peak it read at the end of the worker.

What writes one shared result keeps its own exclusive lock, runner.machine_lock: the catalogue, the syntax pin, the
compiler permit, the legacy pipeline and application builds.
"""
from __future__ import annotations

from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import time

from .lock_owner import OWNER, describe, holder_report, read_owner, reclaim
from .lock_owner import release as lock_release
from .process import available_memory_mb, tree_working_set_mb

DEFAULT_LIMIT = 8
DEFAULT_RESERVE_MB = 512
MUTEX_NAME = "admission.lock.d"
MUTEX_WAIT_SECONDS = 10.0
WRITE_SECONDS = 1.0
ENVIRONMENT = "LMX_DEV_SLOTS_DIR"
# The expected peak of a work WITHOUT a receipt, in MiB, by the operation's name: what a first run announces. The bootstrap
# route's figure is the peak of the receipts of 18 December (503 MiB for a translation that writes no catalogue; one closure
# of the kernel took 621 to 657, measured on 19 December, which its receipts now say); the native checker needs under 20 MiB
# in the VM and its worker is small beside it. An operation that is not named here is counted with "default".
DEFAULT_PEAKS_MB = {"check:translate": 600, "check:static": 600, "check:syntax": 64, "check_doc_examples": 64, "default": 1024}
SLOT_NAME = re.compile(r"^(\d+)\.d$")
SAMPLE_SECONDS = 1.0


def default_directory() -> Path:
    """One directory of the user for the whole operating system side."""
    if os.name == "nt":
        base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    else:
        base = os.environ.get("XDG_RUNTIME_DIR") or str(Path.home() / ".cache")
    return Path(base) / "lmx-dev" / "slots"


def settings(config: dict) -> dict:
    """The slots of one service configuration: their directory, their number, the reserve and the expected peaks (MiB)."""
    data = config.get("slots")
    data = {} if data is None else data
    if not isinstance(data, dict):
        raise ValueError("slots must be an object")
    limit = data.get("limit", DEFAULT_LIMIT)
    reserve = data.get("reserveMb", DEFAULT_RESERVE_MB)
    for name, value, least in (("limit", limit, 1), ("reserveMb", reserve, 0)):
        if type(value) is not int or value < least:
            raise ValueError(f"slots.{name} must be an integer of at least {least}")
    given = data.get("peaksMb", {})
    if not isinstance(given, dict):
        raise ValueError("slots.peaksMb must be an object of expected peaks in MiB by operation")
    peaks = dict(DEFAULT_PEAKS_MB)
    for name, value in given.items():
        if type(value) is not int or value < 1:
            raise ValueError(f"slots.peaksMb.{name} must be a positive integer of MiB")
        peaks[name] = value
    directory = data.get("directory") or os.environ.get(ENVIRONMENT) or default_directory()
    return {"directory": Path(directory), "limit": limit, "reserveMb": reserve, "peaksMb": peaks}


class Busy(Exception):
    """No run may start now: the slots, the memory or the admission itself is taken.

    `holders` lists the running slots; `numbers` gives the memory and the need of the run that asked.
    """
    def __init__(self, message: str, holders: list[dict], numbers: dict):
        super().__init__(message)
        self.holders = holders
        self.numbers = numbers


def _write(path: Path, record: dict) -> None:
    """Replace a record file atomically: a reader sees the one before or the one after.

    A reader of another program may hold the file for a moment without sharing its replacement (Windows); the
    replacement is tried again for a second before it is given up.
    """
    temporary = path.with_name(path.name + f".{os.getpid()}.tmp")
    temporary.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
    deadline = time.monotonic() + WRITE_SECONDS
    while True:
        try:
            os.replace(temporary, path)
            return
        except PermissionError:
            if time.monotonic() >= deadline:
                temporary.unlink(missing_ok=True)
                raise
            time.sleep(0.02)


@contextmanager
def _mutex(directory: Path):
    """The admission mutex of a slots directory: held for milliseconds, waited for by a contender, reclaimed from a
    holder that died (lock_owner.py)."""
    path = directory / MUTEX_NAME
    deadline = time.monotonic() + MUTEX_WAIT_SECONDS
    while True:
        try:
            path.mkdir()
        except FileExistsError:
            report = holder_report(path)
            if report["action"] == "reclaim" and reclaim(path):
                continue
            if time.monotonic() >= deadline:
                raise Busy("The admission of the slots is taken: " + describe(report), [], {}) from None
            time.sleep(0.02)
        else:
            break
    try:
        _write(path / OWNER, {"pid": os.getpid(), "created": time.time()})
        yield
    finally:
        lock_release(path)


def _entries(directory: Path, reclaim_dead: bool) -> list[tuple[int, Path, dict | str | None, dict]]:
    """Every slot directory of the slots directory that exists: its number, its path, its owner record (None where there
    is none, "unreadable" where it is not JSON) and the report of holder_report. A dead holder is reclaimed first where
    asked; a directory that vanishes while it is read is not listed."""
    found = []
    if not directory.is_dir():
        return found
    for path in directory.iterdir():
        match = SLOT_NAME.match(path.name)
        if match is None or not path.is_dir():
            continue
        report = holder_report(path)
        if report["action"] == "reclaim" and reclaim_dead and reclaim(path):
            continue
        if not path.exists():
            continue
        found.append((int(match.group(1)), path, read_owner(path), report))
    return sorted(found, key=lambda entry: entry[0])


def _peak_mb(record) -> int:
    """What a slot announced; the default peak for a record that says none."""
    peak = record.get("peakMiB") if isinstance(record, dict) else None
    return peak if type(peak) is int and peak > 0 else DEFAULT_PEAKS_MB["default"]


def _measure(number: int, _path: Path, record, report: dict) -> dict:
    """One slot for an answer or a status: who holds it, for what, and how much it has announced and not yet taken.

    The working set of its worker is read here (process.tree_working_set_mb); a worker that is gone or cannot be read
    leaves the whole announced peak to count."""
    record = record if isinstance(record, dict) else {}
    worker = record.get("worker")
    taken = tree_working_set_mb(worker) if type(worker) is int and worker > 0 else None
    peak = _peak_mb(record) if record else 0
    return {"slot": number, "pid": record.get("pid"), "operation": record.get("operation"),
            "detail": record.get("detail", ""), "root": record.get("root", ""),
            "peakMiB": peak or None, "worker": worker, "takenMiB": taken,
            "notYetTakenMiB": max(0, peak - (taken or 0)) if record else 0, "age": report.get("age"),
            "state": "running" if report["action"] == "busy" else "dead"}


def _measure_safely(number: int, path: Path, record, report: dict) -> dict:
    """_measure for the status: a working set that cannot be read now is reported as none, never raised."""
    try:
        return _measure(number, path, record, report)
    except (OSError, ValueError) as error:
        holder = _measure(number, path, None, report)
        holder.update(peakMiB=None, takenMiB=None, notYetTakenMiB=0, readError=str(error))
        return holder


def _say(holder: dict) -> str:
    taken = "unreadable" if holder["takenMiB"] is None and holder["worker"] else f"taken {holder['takenMiB']} MiB"
    age = f", age {int(holder['age'])} s" if holder.get("age") is not None else ""
    where = f" [{holder['state']}]" if holder["state"] != "running" else ""
    return (f"#{holder['slot']} pid {holder['pid']} {holder['operation'] or 'an unknown operation'}"
            f" peak {holder['peakMiB']} MiB, {taken}{age}{where}")


def _refuse(holders: list[dict], reason: str, free, need: int, peak: int, reserve: int, limit: int) -> Busy:
    pending = sum(holder["notYetTakenMiB"] for holder in holders)
    known = "unknown" if free is None else f"{free} MiB"
    text = (f"{reason} Slots: " + "; ".join(_say(holder) for holder in holders) +
            f". Free memory {known}; announced and not yet taken {pending} MiB; "
            f"this run needs {need} MiB (peak {peak} + reserve {reserve}).")
    numbers = {"freeMiB": free, "notYetTakenMiB": pending, "needsMiB": need, "peakMiB": peak,
               "reserveMb": reserve, "limit": limit,
               "freeSlots": sum(1 for number in range(1, limit + 1) if number not in {h["slot"] for h in holders})}
    return Busy(text, holders, numbers)


def admit(slot_settings: dict, operation: str, peak_mb: int | None = None, detail: str = "",
          root: Path | None = None, memory=available_memory_mb) -> "Slot":
    """Take a slot for one run of `operation`, or answer why none may start now.

    `peak_mb` is the peak the run announces; without it the configuration's peak of the operation, else the default.
    Decided under the admission mutex: dead holders are reclaimed, then the slot and the memory are judged together.
    """
    directory, limit, reserve = slot_settings["directory"], slot_settings["limit"], slot_settings["reserveMb"]
    peak = slot_settings["peaksMb"].get(operation, slot_settings["peaksMb"]["default"]) if peak_mb is None else peak_mb
    if type(peak) is not int or peak < 1:
        raise ValueError("The expected peak of a run must be a positive integer of MiB")
    directory.mkdir(parents=True, exist_ok=True)
    with _mutex(directory):
        holders = [_measure(*entry) for entry in _entries(directory, reclaim_dead=True)]
        taken = {holder["slot"] for holder in holders}
        free_number = next((number for number in range(1, limit + 1) if number not in taken), None)
        try:
            free = memory()
        except OSError:
            free = None
        if free_number is None:
            raise _refuse(holders, f"All {limit} slot{'s' if limit != 1 else ''} {'are' if limit != 1 else 'is'} taken.",
                          free, peak + reserve, peak, reserve, limit)
        pending = sum(holder["notYetTakenMiB"] for holder in holders)
        if free is not None and free - pending < peak + reserve:
            raise _refuse(holders, "Not enough free memory for this run beside the running ones.", free,
                          peak + reserve, peak, reserve, limit)
        path = directory / f"{free_number}.d"
        path.mkdir()
        record = {"pid": os.getpid(), "created": time.time(), "operation": operation, "detail": detail,
                  "peakMiB": peak, "root": str(root) if root is not None else "", "worker": None}
        _write(path / OWNER, record)
    return Slot(path, free_number, record)


class Slot:
    """A slot held by this process for one run: its directory, its number and its owner record."""
    lost = False

    def __init__(self, path: Path, number: int, record: dict):
        self.path, self.number, self.record = path, number, dict(record)

    def update(self, **fields) -> None:
        """Change fields of the owner record. Nothing is written once the slot directory is gone."""
        if self.lost or not self.path.is_dir():
            self.lost = True
            return
        self.record.update(fields)
        try:
            _write(self.path / OWNER, self.record)
        except OSError:
            self.lost = True

    def release(self) -> None:
        """Remove the owner file, then the directory (lock_owner.release). Nothing else in the directory is removed;
        what a reader of another program keeps for a moment is left for the next admission to reclaim."""
        if self.lost:
            return
        lock_release(self.path)

    def observer(self) -> "Observer":
        return Observer(self)

    def __enter__(self) -> "Slot":
        return self

    def __exit__(self, *_exception) -> None:
        self.release()


class _Held(Slot):
    """The slot this same process already holds for its whole run: it takes nothing and releases nothing."""
    def release(self) -> None:
        pass


class Observer:
    """What a run tells its slot while its worker runs (process.execute): the worker's pid, then its working set about
    once a second; the greatest working set seen is kept for the receipt of the run."""
    def __init__(self, slot: Slot):
        self.slot = slot
        self.peak_mb = 0
        self.next_sample = 0.0

    def started(self, pid: int) -> None:
        self.slot.update(worker=pid)

    def poll(self) -> None:
        now = time.monotonic()
        if now < self.next_sample:
            return
        self.next_sample = now + SAMPLE_SECONDS
        worker = self.slot.record.get("worker")
        if type(worker) is int and worker > 0 and not self.slot.lost:
            taken = tree_working_set_mb(worker)
            if taken is not None and taken > self.peak_mb:
                self.peak_mb = taken

    def finished(self, ended_peak: int | None = None) -> None:
        """The worker ended. `ended_peak` is the greatest working set it had, as the system kept it (process.ended_peak_mb):
        it is kept where it is above what the sampling saw."""
        if ended_peak is not None and ended_peak > self.peak_mb:
            self.peak_mb = ended_peak
        self.slot.update(worker=None, peakSeenMiB=self.peak_mb)


def held(slot_settings: dict) -> Slot:
    """The slot this same process already holds for its whole run. It takes nothing and releases nothing."""
    for number, path, record, report in _entries(slot_settings["directory"], reclaim_dead=True):
        if isinstance(record, dict) and record.get("pid") == os.getpid() and report["action"] == "busy":
            return _Held(path, number, record)
    raise Busy("No slot is held by this process; the run did not take one.", [], {})


@contextmanager
def take(slot_settings: dict, operation: str, held_run: bool = False, peak_mb: int | None = None,
         detail: str = "", root: Path | None = None):
    """The slot of one run: the one this process holds already (`held_run`), or a new one; released at the end."""
    slot = held(slot_settings) if held_run else admit(slot_settings, operation, peak_mb, detail, root)
    try:
        yield slot
    finally:
        slot.release()


def status(slot_settings: dict, memory=available_memory_mb) -> dict:
    """The slots as they stand, read only: a holder that died is named and left for the next admission to reclaim."""
    directory, limit, reserve = slot_settings["directory"], slot_settings["limit"], slot_settings["reserveMb"]
    held_now = _entries(directory, reclaim_dead=False)
    taken = {number for number, *_ in held_now}
    try:
        free = memory()
    except OSError:
        free = None
    holders = [_measure_safely(*entry) for entry in held_now]
    return {"directory": str(directory), "limit": limit, "reserveMb": reserve,
            "peaksMb": dict(slot_settings["peaksMb"]), "freeMiB": free,
            "freeSlots": sum(1 for number in range(1, limit + 1) if number not in taken),
            "announcedMiB": sum(holder["peakMiB"] or 0 for holder in holders),
            "notYetTakenMiB": sum(holder["notYetTakenMiB"] for holder in holders),
            "holders": holders}
