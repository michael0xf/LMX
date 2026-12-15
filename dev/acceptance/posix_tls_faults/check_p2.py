#!/usr/bin/env python3
"""Check POSIX TLS faults against an executable linked from the emitted P2 C."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import sys


CASES = {
    "none": (0, None, {
        "tls_allocs": "1", "attach_calls": "1", "release_calls": "1", "tls_block_frees": "1",
    }),
    "key": (70, "POSIX TLS key creation failed", {
        "key_calls": "1", "key_failures": "1", "tls_allocs": "0", "tls_block_frees": "0",
    }),
    "allocation": (70, "POSIX TLS allocation failed", {
        "tls_allocs": "1", "injected_alloc_failures": "1", "attach_calls": "0", "tls_block_frees": "0",
    }),
    "attach": (70, "POSIX TLS attachment failed", {
        "tls_allocs": "1", "attach_failures": "1", "tls_block_frees": "1",
    }),
    "release": (70, "POSIX TLS release failed", {
        "tls_allocs": "1", "attach_calls": "1", "release_failures": "1", "tls_block_frees": "0",
    }),
}
PROCESS_TIMEOUT_SECONDS = 30


def release_asan_options(value: str) -> str:
    """Disable leak detection only for the injected failed-release process."""
    options = [item for item in value.split(":") if item and not item.startswith("detect_leaks=")]
    options.append("detect_leaks=0")
    return ":".join(options)


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {Path(sys.argv[0]).name} EXECUTABLE", file=sys.stderr)
        return 2
    executable = Path(sys.argv[1]).resolve()
    if not executable.is_file():
        print(f"missing executable: {executable}", file=sys.stderr)
        return 2

    for mode, (expected_exit, expected_message, expected_counts) in CASES.items():
        environment = os.environ.copy()
        environment["LMX_TLS_FAULT_MODE"] = mode
        prefix = f"{mode}: "
        if mode == "release":
            environment["ASAN_OPTIONS"] = release_asan_options(environment.get("ASAN_OPTIONS", ""))
        try:
            result = subprocess.run([str(executable)], env=environment, capture_output=True, text=True,
                                    check=False, timeout=PROCESS_TIMEOUT_SECONDS)
        except subprocess.TimeoutExpired as error:
            raise AssertionError(f"{prefix}process timed out after {PROCESS_TIMEOUT_SECONDS}s") from error
        if result.returncode != expected_exit:
            raise AssertionError(f"{prefix}exit {result.returncode}, expected {expected_exit}; stderr={result.stderr!r}")
        if result.stdout:
            raise AssertionError(f"{prefix}unexpected stdout: {result.stdout!r}")

        lines = result.stderr.splitlines()
        expected_diagnostics = [] if expected_message is None else [expected_message]
        reports = [line for line in lines if line.startswith("TLS_FAULT ")]
        if len(reports) != 1:
            raise AssertionError(f"{prefix}expected one interposer report; stderr={result.stderr!r}")
        nonreport_lines = [line for line in lines if not line.startswith("TLS_FAULT ")]
        if nonreport_lines != expected_diagnostics:
            raise AssertionError(f"{prefix}diagnostics {nonreport_lines!r}, expected {expected_diagnostics!r}")
        counts = dict(token.split("=", 1) for token in reports[0].split()[1:])
        if counts.get("mode") != mode:
            raise AssertionError(f"{prefix}interposer reported mode {counts.get('mode')!r}")
        for name, expected in expected_counts.items():
            if counts.get(name) != expected:
                raise AssertionError(f"{prefix}{name}={counts.get(name)!r}, expected {expected!r}; report={reports[0]}")
        for calls, delegated in (("other_malloc_calls", "other_malloc_delegated"),
                                 ("other_free_calls", "other_free_delegated")):
            values = (counts.get(calls), counts.get(delegated))
            if any(value is None or not value.isdecimal() for value in values):
                raise AssertionError(f"{prefix}missing or nonnumeric {calls}/{delegated}: {values!r}")
            if values[0] != values[1]:
                raise AssertionError(f"{prefix}{calls}={values[0]}, {delegated}={values[1]}")
        print(f"P2_TLS_FAULT mode={mode} exit={result.returncode} diagnostics={len(expected_diagnostics)} "
              f"tls_block_frees={counts.get('tls_block_frees')}")

    print("P2 POSIX TLS fault injection: PASS (5 modes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
