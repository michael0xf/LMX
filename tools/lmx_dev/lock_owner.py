"""Reclaim of the machine lock whose holder no longer exists (H9).

A lock directory holds the owner file `lmx-dev-owner.json` with the holder's `pid` and `created` time.
The lock is reclaimed only when the recorded holder is gone or the pid was reused (its process started
after the lock was created). A lock directory without an owner file is reclaimed only when it is older
than OWNERLESS_SECONDS (a writer died between mkdir and the owner write). Nothing else is removed, and
the directory is never removed recursively: reclaiming removes the owner file and then calls rmdir.
Known limit: two reclaimers that look at the same stale lock within a few milliseconds can both reclaim it; the
first mkdir then wins and the second one reports busy, so no two holders run at once.

Process checks never call os.kill on Windows: any signal other than the console events terminates the
target process.
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

OWNER = "lmx-dev-owner.json"
OWNERLESS_SECONDS = 60.0
START_SLACK_SECONDS = 2.0  # process start times have coarse granularity (boot time in whole seconds on Linux)

_WINDOWS = os.name == "nt"


def _windows_state(pid: int):
    """Return (alive, start_epoch) for a pid on Windows; alive is None when it cannot be decided."""
    import ctypes
    from ctypes import wintypes

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    process_query_limited = 0x1000
    still_active = 259
    error_access_denied = 5
    kernel32.OpenProcess.restype = wintypes.HANDLE
    handle = kernel32.OpenProcess(process_query_limited, False, pid)
    if not handle:
        code = ctypes.get_last_error()
        if code == error_access_denied:
            return True, None  # exists, owned by another account
        return False, None  # no such process
    try:
        exit_code = wintypes.DWORD()
        if not kernel32.GetExitCodeProcess(handle, ctypes.byref(exit_code)):
            return None, None
        alive = exit_code.value == still_active
        start = None
        creation, exited, kernel, user = (wintypes.FILETIME() for _ in range(4))
        if kernel32.GetProcessTimes(handle, ctypes.byref(creation), ctypes.byref(exited),
                                    ctypes.byref(kernel), ctypes.byref(user)):
            ticks = (creation.dwHighDateTime << 32) | creation.dwLowDateTime  # 100 ns since 1601-01-01 UTC
            start = ticks / 10_000_000 - 11_644_473_600
        return alive, start
    finally:
        kernel32.CloseHandle(handle)


def _posix_state(pid: int):
    """Return (alive, start_epoch) for a pid on Linux; alive is None when it cannot be decided."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False, None
    except PermissionError:
        return True, None
    except OSError:
        return None, None
    try:
        stat = Path(f"/proc/{pid}/stat").read_text(encoding="utf-8")
        fields = stat[stat.rindex(")") + 2:].split()
        if fields and fields[0] == "Z":
            return False, None  # zombie: finished, waiting for its parent
        ticks_since_boot = int(fields[19])
        boot = None
        for line in Path("/proc/stat").read_text(encoding="utf-8").splitlines():
            if line.startswith("btime "):
                boot = int(line.split()[1])
        if boot is None:
            return True, None
        return True, boot + ticks_since_boot / os.sysconf("SC_CLK_TCK")
    except (OSError, ValueError, IndexError):
        return True, None


def process_state(pid: int):
    """Return (alive, start_epoch): alive is True, False, or None when undecided."""
    if not isinstance(pid, int) or pid <= 0:
        return None, None
    return _windows_state(pid) if _WINDOWS else _posix_state(pid)


def _read_owner(path: Path):
    owner = path / OWNER
    try:
        value = json.loads(owner.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        return "unreadable"
    if not isinstance(value, dict):
        return "unreadable"
    return value


def holder_report(path: Path, now: float | None = None) -> dict:
    """Decide what to do with an existing lock directory.

    Returns {"action": "reclaim" | "busy", "reason": str, "pid": int | None, "age": float | None}.
    """
    now = time.time() if now is None else now
    owner = _read_owner(path)
    try:
        dir_age = now - path.stat().st_mtime
    except OSError:
        return {"action": "busy", "reason": "lock directory vanished", "pid": None, "age": None}
    if owner is None or owner == "unreadable":
        if dir_age > OWNERLESS_SECONDS:
            return {"action": "reclaim", "reason": "no owner record, directory older than 60 s", "pid": None, "age": dir_age}
        return {"action": "busy", "reason": "no owner record yet", "pid": None, "age": dir_age}
    pid = owner.get("pid")
    created = owner.get("created")
    if not isinstance(created, (int, float)):
        created = None
    age = (now - created) if created is not None else dir_age
    alive, start = process_state(pid) if isinstance(pid, int) else (None, None)
    if alive is False:
        return {"action": "reclaim", "reason": "holder pid is not running", "pid": pid, "age": age}
    if alive is True:
        if start is not None and created is not None and start > created + START_SLACK_SECONDS:
            return {"action": "reclaim", "reason": "pid was reused: its process started after the lock was created",
                    "pid": pid, "age": age}
        return {"action": "busy", "reason": "holder is running", "pid": pid, "age": age}
    return {"action": "busy", "reason": "holder state is undecided", "pid": pid, "age": age}


def reclaim(path: Path) -> bool:
    """Remove the owner file, then the directory. Return False when anything else is in the directory."""
    try:
        (path / OWNER).unlink(missing_ok=True)
        path.rmdir()
    except OSError:
        return False
    return True


def describe(report: dict) -> str:
    parts = [report["reason"]]
    if report.get("pid") is not None:
        parts.append(f"holder pid {report['pid']}")
    if report.get("age") is not None:
        parts.append(f"age {int(report['age'])} s")
    return "; ".join(parts)
