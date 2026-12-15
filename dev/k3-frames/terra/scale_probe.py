"""One isolated Windows allocation measurement from a pinned bootstrap commit.

Run one process at a time only after checking the shared resource conditions.
The fixture's iteration count is the only input transformation.
"""
from __future__ import annotations

import argparse
import ctypes
from ctypes import wintypes
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import time


ROOT = Path(__file__).resolve().parents[3]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def checked(argv, **kwargs):
    return subprocess.run(argv, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)


class MemoryStatus(ctypes.Structure):
    _fields_ = [("length", wintypes.DWORD), ("load", wintypes.DWORD),
                ("total_physical", ctypes.c_ulonglong), ("available_physical", ctypes.c_ulonglong),
                ("total_page", ctypes.c_ulonglong), ("available_page", ctypes.c_ulonglong),
                ("total_virtual", ctypes.c_ulonglong), ("available_virtual", ctypes.c_ulonglong),
                ("extended_virtual", ctypes.c_ulonglong)]


class ProcessMemory(ctypes.Structure):
    _fields_ = [("size", wintypes.DWORD), ("page_faults", wintypes.DWORD),
                ("peak_working_set", ctypes.c_size_t), ("working_set", ctypes.c_size_t),
                ("peak_paged_pool", ctypes.c_size_t), ("paged_pool", ctypes.c_size_t),
                ("peak_nonpaged_pool", ctypes.c_size_t), ("nonpaged_pool", ctypes.c_size_t),
                ("pagefile", ctypes.c_size_t), ("peak_pagefile", ctypes.c_size_t)]


def free_memory() -> int:
    status = MemoryStatus()
    status.length = ctypes.sizeof(status)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
        raise ctypes.WinError()
    return status.available_physical


def peak_memory(handle) -> ProcessMemory:
    counters = ProcessMemory()
    counters.size = ctypes.sizeof(counters)
    fn = ctypes.windll.psapi.GetProcessMemoryInfo
    fn.argtypes = (wintypes.HANDLE, ctypes.POINTER(ProcessMemory), wintypes.DWORD)
    if not fn(wintypes.HANDLE(int(handle)), ctypes.byref(counters), counters.size):
        raise ctypes.WinError()
    return counters


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("revision", help="exact Git commit containing the bootstrap")
    parser.add_argument("fixture", type=Path)
    parser.add_argument("iterations", type=int)
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    if sys.platform != "win32" or args.iterations < 1:
        parser.error("requires Windows and a positive iteration count")
    if args.iterations >= 100000 and free_memory() < 4096 * 1024 * 1024:
        parser.error("less than 4096 MiB of physical memory is free")
    commit = checked(["git", "rev-parse", "--verify", args.revision + "^{commit}"], cwd=ROOT).stdout.decode().strip()
    fixture = args.fixture.resolve().read_bytes()
    if fixture.count(b"index < 100000") != 1:
        parser.error("fixture must contain exactly one iteration marker")
    source = fixture.replace(b"index < 100000", f"index < {args.iterations}".encode())
    archive = checked(["git", "archive", commit, "lmx-dev/bootstrap"], cwd=ROOT).stdout
    with tempfile.TemporaryDirectory(prefix="lmx-frame-scale-") as directory:
        work = Path(directory)
        with tarfile.open(fileobj=io.BytesIO(archive)) as contents:
            contents.extractall(work, filter="data")
        source_path, output, executable = work / "probe.lm2", work / "probe.c", work / "probe.exe"
        source_path.write_bytes(source)
        translator = work / "lmx-dev/bootstrap/bootstrap.py"
        checked([sys.executable, "-B", str(translator), str(source_path), "--entry", "probe\\run",
                 "--data-model", "llp64", "-o", str(output)], cwd=work)
        checked(["gcc", "-std=c99", str(output), "-o", str(executable)], cwd=work)
        available = free_memory()
        if args.iterations >= 100000 and available < 4096 * 1024 * 1024:
            parser.error("memory fell below 4096 MiB before the native run")
        started = time.perf_counter()
        process = subprocess.Popen([str(executable)], cwd=work, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            stdout, stderr = process.communicate(timeout=180)
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate()
            raise
        elapsed = time.perf_counter() - started
        peak = peak_memory(process._handle)
        report = {"revision": commit, "iterations": args.iterations, "fixture_sha256": sha(fixture),
                  "input_sha256": sha(source), "c_sha256": sha(output.read_bytes()),
                  "executable_sha256": sha(executable.read_bytes()), "free_before_bytes": available,
                  "peak_working_set_bytes": peak.peak_working_set, "peak_pagefile_bytes": peak.peak_pagefile,
                  "elapsed_seconds": elapsed, "exit": process.returncode,
                  "stdout": stdout.decode("utf-8"), "stderr": stderr.decode("utf-8", errors="replace")}
        encoded = json.dumps(report, ensure_ascii=False, sort_keys=True)
        if args.receipt:
            args.receipt.parent.mkdir(parents=True, exist_ok=True)
            args.receipt.write_text(encoded + "\n", encoding="utf-8")
        print(encoded)
        if process.returncode or stderr:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
