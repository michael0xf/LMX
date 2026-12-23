"""Owned process trees: Windows Job Objects, POSIX sessions. No shell."""
from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
from pathlib import Path
from threading import Event


def _asked(*argv: str) -> str | None:
    """The output of a program of macOS, which has no /proc; None where it did not answer."""
    try:
        done = subprocess.run(argv, capture_output=True, text=True, timeout=10, check=False, env=dict(os.environ, LC_ALL="C"))
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout if done.returncode == 0 else None


def _mac_available_mb() -> int | None:
    """The free, inactive and speculative pages of `vm_stat`: what a new process can be given without swapping."""
    text = _asked("/usr/bin/vm_stat") or ""
    page, counts = None, {}
    for line in text.splitlines():
        name, _, value = line.partition(":")
        if "page size of" in line:
            page = int(line.split("page size of")[1].split()[0])
        elif value.strip().rstrip(".").isdigit():
            counts[name.strip()] = int(value.strip().rstrip("."))
    wanted = ("Pages free", "Pages inactive", "Pages speculative")
    if not page or not all(name in counts for name in wanted):
        return None
    return page * sum(counts[name] for name in wanted) // (1024 * 1024)


def available_memory_mb() -> int | None:
    if sys.platform == "darwin":
        return _mac_available_mb()
    if os.name != "nt":
        try:
            for line in Path("/proc/meminfo").read_text(encoding="ascii").splitlines():
                fields = line.split()
                if len(fields) == 3 and fields[0] == "MemAvailable:" and fields[2] == "kB":
                    return int(fields[1]) // 1024
        except (OSError, ValueError):
            return None
        return None
    import ctypes
    class Status(ctypes.Structure):
        _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
            (name, ctypes.c_ulonglong) for name in
            ("physical", "available", "commit", "free_commit", "virtual", "free_virtual", "extended")]
    status = Status()
    status.length = ctypes.sizeof(status)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
        raise OSError("GlobalMemoryStatusEx failed")
    return min(status.available, status.free_commit) // (1024 * 1024)


def tree_working_set_mb(pid: int) -> int | None:
    """The working set of a process and of every process under it, in MiB.

    None where the process is gone or one of them cannot be read: a caller that must not guess then counts the whole
    memory the process announced. Process checks never call os.kill on Windows.
    """
    if type(pid) is not int or pid <= 0:
        return None
    if os.name == "nt":
        return _windows_tree_mb(pid)
    return _mac_tree_mb(pid) if sys.platform == "darwin" else _posix_tree_mb(pid)


def _windows_tree_mb(pid: int) -> int | None:
    import ctypes
    from ctypes import wintypes

    class Entry(ctypes.Structure):
        _fields_ = [("size", wintypes.DWORD), ("usage", wintypes.DWORD), ("pid", wintypes.DWORD),
                    ("heap", ctypes.c_size_t), ("module", wintypes.DWORD), ("threads", wintypes.DWORD),
                    ("parent", wintypes.DWORD), ("priority", wintypes.LONG), ("flags", wintypes.DWORD),
                    ("exe", wintypes.WCHAR * 260)]

    class Counters(ctypes.Structure):
        _fields_ = [("size", wintypes.DWORD), ("faults", wintypes.DWORD)] + [
            (name, ctypes.c_size_t) for name in ("peak", "working", "paged_peak", "paged", "nonpaged_peak", "nonpaged",
                                                 "pagefile", "pagefile_peak", "private")]

    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    psapi = ctypes.WinDLL("psapi", use_last_error=True)
    kernel32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
    kernel32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
    kernel32.Process32FirstW.argtypes = [wintypes.HANDLE, ctypes.POINTER(Entry)]
    kernel32.Process32NextW.argtypes = [wintypes.HANDLE, ctypes.POINTER(Entry)]
    kernel32.OpenProcess.restype = wintypes.HANDLE
    kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
    psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(Counters), wintypes.DWORD]

    snapshot_flags_process = 0x2  # TH32CS_SNAPPROCESS
    process_query_limited = 0x1000
    error_invalid_parameter = 87  # ERROR_INVALID_PARAMETER: no process has this pid any more
    invalid_handle = wintypes.HANDLE(-1).value
    snapshot = kernel32.CreateToolhelp32Snapshot(snapshot_flags_process, 0)
    if snapshot == invalid_handle:
        return None
    parents: dict[int, int] = {}
    try:
        entry = Entry()
        entry.size = ctypes.sizeof(Entry)
        more = kernel32.Process32FirstW(snapshot, ctypes.byref(entry))
        while more:
            parents[entry.pid] = entry.parent
            more = kernel32.Process32NextW(snapshot, ctypes.byref(entry))
    finally:
        kernel32.CloseHandle(snapshot)
    children: dict[int, list[int]] = {}
    for child, parent in parents.items():
        children.setdefault(parent, []).append(child)
    total, waiting, seen = 0, [pid], set()
    while waiting:
        current = waiting.pop()
        if current in seen:
            continue
        seen.add(current)
        handle = kernel32.OpenProcess(process_query_limited, False, current)
        if not handle:
            if current != pid and ctypes.get_last_error() == error_invalid_parameter:
                continue  # a child that ended between the snapshot and this read
            return None
        try:
            counters = Counters()
            counters.size = ctypes.sizeof(Counters)
            if not psapi.GetProcessMemoryInfo(handle, ctypes.byref(counters), counters.size):
                return None
        finally:
            kernel32.CloseHandle(handle)
        total += counters.working
        waiting.extend(children.get(current, ()))
    return total // (1024 * 1024)


def _tree_sum(pid: int, parents: dict[int, int], resident: dict[int, int]) -> int | None:
    """The resident bytes of a process and of every process under it, in MiB; None where the process is not listed."""
    if pid not in resident:
        return None
    children: dict[int, list[int]] = {}
    for child, parent in parents.items():
        children.setdefault(parent, []).append(child)
    total, waiting, seen = 0, [pid], set()
    while waiting:
        current = waiting.pop()
        if current in seen or current not in resident:
            continue
        seen.add(current)
        total += resident[current]
        waiting.extend(children.get(current, ()))
    return total // (1024 * 1024)


def _mac_tree_mb(pid: int) -> int | None:
    text = _asked("/bin/ps", "-axo", "pid=,ppid=,rss=")
    if text is None:
        return None
    parents, resident = {}, {}
    for line in text.splitlines():
        fields = line.split()
        if len(fields) == 3 and all(field.isdigit() for field in fields):
            parents[int(fields[0])] = int(fields[1])
            resident[int(fields[0])] = int(fields[2]) * 1024  # ps says KiB
    return _tree_sum(pid, parents, resident)


def _posix_tree_mb(pid: int) -> int | None:
    page = os.sysconf("SC_PAGE_SIZE")
    parents: dict[int, int] = {}
    resident: dict[int, int] = {}
    try:
        names = os.listdir("/proc")
    except OSError:
        return None
    for name in names:
        if not name.isdigit():
            continue
        try:
            with open(f"/proc/{name}/stat", encoding="ascii") as source:
                text = source.read()
            # after the name in parentheses: state, parent pid, …; the resident size is the 22nd field from there
            fields = text[text.rindex(")") + 2:].split()
            parents[int(name)] = int(fields[1])
            resident[int(name)] = int(fields[21]) * page
        except (OSError, ValueError, IndexError):
            continue  # ended or not readable while listed; a process of the tree that stays unreadable is missed
    return _tree_sum(pid, parents, resident)


def ended_peak_mb(process) -> int | None:
    """The greatest working set the process itself had while it ran, read once it has ended, in MiB.

    The system keeps that figure for a process whose handle is still held (Windows: PeakWorkingSetSize) and for the
    children a process has waited for (POSIX: RUSAGE_CHILDREN, the greatest of them). None where it cannot be read. A
    sampling that runs about once a second can miss the top of a short run; this figure cannot.
    """
    try:
        if os.name == "nt":
            import win32process
            return int(win32process.GetProcessMemoryInfo(process)["PeakWorkingSetSize"]) // (1024 * 1024)
        import resource
        # Linux says KiB, macOS says bytes
        unit = 1024 * 1024 if sys.platform == "darwin" else 1024
        return int(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss) // unit
    except (OSError, KeyError, ValueError, TypeError, ImportError, AttributeError):
        return None


def execute(argv: list[str], cwd: Path, env: dict, log: Path, timeout: float,
            cancel: Event, memory_floor_mb: int = 0, observe=None) -> tuple[str, int | None]:
    """Run one owned process tree to its end: (how it ended, its exit code).

    `observe`, when given, is told the pid of the process once it runs, is asked to poll about ten times a second while
    it runs, and is told that it ended, with the greatest working set the process itself had (ended_peak_mb). It observes
    and writes nothing of the process itself.
    """
    start = time.monotonic()
    with log.open("wb", buffering=0) as output, open(os.devnull, "rb") as stdin:
        if cancel.is_set():
            return "cancelled", None
        if os.name == "nt":
            import msvcrt
            import win32api
            import win32con
            import win32event
            import win32job
            import win32process
            job = win32job.CreateJobObject(None, "")
            limits = win32job.QueryInformationJobObject(job, win32job.JobObjectExtendedLimitInformation)
            limits["BasicLimitInformation"]["LimitFlags"] |= win32job.JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
            win32job.SetInformationJobObject(job, win32job.JobObjectExtendedLimitInformation, limits)
            process = thread = None
            assigned = False
            try:
                startup = win32process.STARTUPINFO()
                startup.dwFlags = win32process.STARTF_USESTDHANDLES
                startup.hStdInput = msvcrt.get_osfhandle(stdin.fileno())
                startup.hStdOutput = startup.hStdError = msvcrt.get_osfhandle(output.fileno())
                handles = [startup.hStdInput, startup.hStdOutput]
                for handle in handles:
                    os.set_handle_inheritable(handle, True)
                try:
                    process, thread, _, _ = win32process.CreateProcess(
                        argv[0], subprocess.list2cmdline(argv), None, None, True,
                        win32con.CREATE_SUSPENDED | win32con.CREATE_NO_WINDOW,
                        env, str(cwd), startup)
                finally:
                    for handle in handles:
                        os.set_handle_inheritable(handle, False)
                # Child cannot create descendants before it belongs to our kill-on-close job.
                win32job.AssignProcessToJobObject(job, process)
                assigned = True
                win32process.ResumeThread(thread)
                if observe is not None:
                    observe.started(win32process.GetProcessId(process))
                def poll():
                    if win32event.WaitForSingleObject(process, 0) == win32event.WAIT_OBJECT_0:
                        return win32process.GetExitCodeProcess(process)
                    return None
                try:
                    return monitor(poll, start, timeout, cancel, memory_floor_mb, observe)
                finally:
                    if observe is not None:
                        observe.finished(ended_peak_mb(process))  # the handle is still held here
            finally:
                if process:
                    # Also terminates descendants left behind by a normally exited parent.
                    if assigned:
                        win32job.TerminateJobObject(job, 1)
                    elif win32event.WaitForSingleObject(process, 0) != win32event.WAIT_OBJECT_0:
                        win32api.TerminateProcess(process, 1)  # assignment failure while suspended
                    win32event.WaitForSingleObject(process, 10000)
                    if assigned:
                        deadline = time.monotonic() + 10
                        while win32job.QueryInformationJobObject(job, win32job.JobObjectBasicAccountingInformation)["ActiveProcesses"]:
                            if time.monotonic() >= deadline:
                                raise RuntimeError("Timed out waiting for the terminated process tree")
                            time.sleep(.01)
                    process.Close()
                if thread:
                    thread.Close()
                job.Close()
        else:
            process = subprocess.Popen(argv, cwd=cwd, env=env, stdin=stdin, stdout=output,
                                       stderr=subprocess.STDOUT, shell=False, start_new_session=True)
            try:
                if observe is not None:
                    observe.started(process.pid)
                try:
                    return monitor(process.poll, start, timeout, cancel, memory_floor_mb, observe)
                finally:
                    if observe is not None:
                        observe.finished(ended_peak_mb(process))  # poll has waited for the child that ended
            finally:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.wait()


def monitor(poll, start: float, timeout: float, cancel: Event, floor: int, observe=None) -> tuple[str, int | None]:
    while True:
        code = poll()
        if code is not None:
            return "completed", code
        if cancel.is_set():
            return "cancelled", None
        if time.monotonic() - start >= timeout:
            return "timeout", None
        if floor:
            available = available_memory_mb()
            if available is not None and available < floor:
                return "resourceLimit", None
        if observe is not None:
            observe.poll()
        cancel.wait(0.1)
