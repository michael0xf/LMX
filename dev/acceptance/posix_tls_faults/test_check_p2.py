#!/usr/bin/env python3
"""Pure mock-output tests for the P2 TLS fault report checker; no C compiler needed."""

from __future__ import annotations

from contextlib import redirect_stdout
import io
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

import check_p2


def fake_result(mode: str, *, omit: str | None = None,
                nonnumeric: str | None = None) -> subprocess.CompletedProcess:
    exit_code, message, expected = check_p2.CASES[mode]
    fields = {
        "mode": mode,
        "key_calls": "0", "key_failures": "0", "empty_gets": "0", "tls_allocs": "0",
        "injected_alloc_failures": "0", "tls_alloc_bytes": "0", "attach_calls": "0",
        "attach_failures": "0", "release_calls": "0", "release_failures": "0",
        "tls_block_frees": "0", "other_malloc_calls": "0", "other_malloc_delegated": "0",
        "other_free_calls": "0", "other_free_delegated": "0",
    }
    fields.update(expected)
    if omit is not None:
        fields.pop(omit, None)
    if nonnumeric is not None:
        fields[nonnumeric] = "NaN"
    report = "TLS_FAULT " + " ".join(f"{name}={value}" for name, value in fields.items())
    stderr = (message + "\n" if message is not None else "") + report + "\n"
    return subprocess.CompletedProcess(["mock-p2"], exit_code, stdout="", stderr=stderr)


class P2CheckerTests(unittest.TestCase):
    def invoke(self) -> int:
        with patch.object(sys, "argv", ["check_p2.py", sys.executable]):
            with redirect_stdout(io.StringIO()):
                return check_p2.main()

    def test_all_modes_accept_expected_mock_reports_and_release_asan_override(self) -> None:
        seen_environments: dict[str, dict[str, str]] = {}

        def mock_run(command, *, env, timeout, **kwargs):
            self.assertEqual(Path(command[0]), Path(sys.executable).resolve())
            self.assertEqual(timeout, check_p2.PROCESS_TIMEOUT_SECONDS)
            mode = env["LMX_TLS_FAULT_MODE"]
            seen_environments[mode] = env
            return fake_result(mode)

        with patch.dict(os.environ, {"ASAN_OPTIONS": "fast_unwind_on_malloc=0:detect_leaks=1"}):
            with patch.object(check_p2.subprocess, "run", side_effect=mock_run) as run:
                self.assertEqual(self.invoke(), 0)
                self.assertEqual(run.call_count, 5)
        self.assertEqual(seen_environments["none"]["ASAN_OPTIONS"], "fast_unwind_on_malloc=0:detect_leaks=1")
        self.assertEqual(seen_environments["attach"]["ASAN_OPTIONS"], "fast_unwind_on_malloc=0:detect_leaks=1")
        self.assertEqual(seen_environments["release"]["ASAN_OPTIONS"], "fast_unwind_on_malloc=0:detect_leaks=0")

    def test_missing_or_nonnumeric_delegation_counter_is_rejected(self) -> None:
        def missing_counter(command, *, env, **kwargs):
            return fake_result(env["LMX_TLS_FAULT_MODE"], omit="other_malloc_delegated")

        def nonnumeric_counter(command, *, env, **kwargs):
            return fake_result(env["LMX_TLS_FAULT_MODE"], nonnumeric="other_free_calls")

        for mock_run in (missing_counter, nonnumeric_counter):
            with self.subTest(mock=mock_run.__name__):
                with patch.object(sys, "argv", ["check_p2.py", sys.executable]):
                    with patch.object(check_p2.subprocess, "run", side_effect=mock_run):
                        with self.assertRaisesRegex(AssertionError, "missing or nonnumeric"):
                            check_p2.main()

    def test_hung_mode_is_bounded_and_reported(self) -> None:
        def mock_run(command, *, timeout, **kwargs):
            raise subprocess.TimeoutExpired(command, timeout)

        with patch.object(sys, "argv", ["check_p2.py", sys.executable]):
            with patch.object(check_p2.subprocess, "run", side_effect=mock_run):
                with self.assertRaisesRegex(AssertionError, "timed out after"):
                    check_p2.main()


if __name__ == "__main__":
    unittest.main()
