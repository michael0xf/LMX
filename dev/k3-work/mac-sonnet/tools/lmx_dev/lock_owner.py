"""Reclaim of a lock directory whose holder no longer exists (H9): the machine lock of the legacy pipeline, the exclusive
lock of a shared result, a slot of the machine (slots.py) and the admission mutex.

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
import subprocess
import sys
import time
from pathlib import Path

OWNER = "lmx-dev-owner.json"
OWNERLESS_SECONDS = 60.0
START_SLACK_SECONDS = 2.0  # process start times have coarse granularity (boot time in whole seconds on Linux)
RELEASE_SECONDS = 2.0  # how long the end of a hold waits for a reader that still holds the owner file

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
    """Return (alive, start_epoch) for a pid on Linux or macOS; alive is None when it cannot be decided."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False, None
    except PermissionError:
        return True, None
    except OSError:
        return None, None
    if sys.platform == "darwin":
        return _mac_state(pid)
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


def _mac_state(pid: int):
    """The state and the start of a living pid from `ps`: macOS has no /proc."""
    try:
        done = subprocess.run(["/bin/ps", "-o", "stat=,lstart=", "-p", str(pid)], capture_output=True, text=True, timeout=10,
                              check=False, env=dict(os.environ, LC_ALL="C"))
        fields = done.stdout.split()
        if fields and fields[0].startswith("Z"):
            return False, None  # zombie: finished, waiting for its parent
        # «Wed Dec 23 10:00:00 2026», in local time
        return True, time.mktime(time.strptime(" ".join(fields[1:6]), "%a %b %d %H:%M:%S %Y"))
    except (OSError, ValueError, OverflowError, subprocess.SubprocessError):
        return True, None


def process_state(pid: int):
    """Return (alive, start_epoch): alive is True, False, or None when undecided."""
    if not isinstance(pid, int) or pid <= 0:
        return None, None
    return _windows_state(pid) if _WINDOWS else _posix_state(pid)


def read_shared(path: Path) -> str:
    """The text of a file through a handle that lets another process delete or replace the file meanwhile.

    Windows refuses a deletion and a replacement while a reader holds the file without FILE_SHARE_DELETE, and the
    ordinary open of Python is such a reader: a holder that releases its lock while another process reads the owner
    record would leave the lock behind. Nowhere else is the difference visible.
    """
    if not _WINDOWS:
        return path.read_text(encoding="utf-8-sig")
    import ctypes
    import msvcrt
    from ctypes import wintypes

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.CreateFileW.restype = wintypes.HANDLE
    kernel32.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD,
                                     wintypes.DWORD, wintypes.HANDLE]
    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    generic_read = 0x80000000
    share_read_write_delete = 0x1 | 0x2 | 0x4
    open_existing = 3
    handle = kernel32.CreateFileW(str(path), generic_read, share_read_write_delete, None, open_existing, 0, None)
    if handle == wintypes.HANDLE(-1).value:
        code = ctypes.get_last_error()
        if code in (2, 3):  # ERROR_FILE_NOT_FOUND, ERROR_PATH_NOT_FOUND
            raise FileNotFoundError(code, os.strerror(code), str(path))
        raise OSError(code, os.strerror(code), str(path))
    try:
        descriptor = msvcrt.open_osfhandle(handle, os.O_RDONLY)
    except OSError:
        kernel32.CloseHandle(handle)
        raise
    with os.fdopen(descriptor, "r", encoding="utf-8-sig") as stream:  # closing the file closes the handle
        return stream.read()


def _read_owner(path: Path):
    owner = path / OWNER
    try:
        value = json.loads(read_shared(owner))
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        return "unreadable"
    if not isinstance(value, dict):
        return "unreadable"
    return value


def read_owner(path: Path):
    """The owner record of a lock directory: a dict, None where there is no owner file, "unreadable" where it is not one."""
    return _read_owner(path)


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


def release(path: Path) -> bool:
    """Remove the owner file, then the directory: the end of a hold, by the holder itself.

    Waits up to RELEASE_SECONDS for a reader that still holds the owner file without sharing its deletion — a reader
    of another program: an editor, a shell; the readers of this service share it. False when something else stays in
    the directory or the reader does not let go: what is left is reclaimed from a dead holder by the next taker.
    """
    deadline = time.monotonic() + RELEASE_SECONDS
    while True:
        try:
            (path / OWNER).unlink(missing_ok=True)
            path.rmdir()
            return True
        except PermissionError:
            if time.monotonic() >= deadline:
                return False
            time.sleep(0.02)
        except OSError:
            return False


def describe(report: dict) -> str:
    parts = [report["reason"]]
    if report.get("pid") is not None:
        parts.append(f"holder pid {report['pid']}")
    if report.get("age") is not None:
        parts.append(f"age {int(report['age'])} s")
    return "; ".join(parts)
