"""Linux and macOS memory readings feed the process resource limit."""

import time
import unittest
from threading import Event
from unittest.mock import patch

from tools.lmx_dev import process


class ProcessMemoryTest(unittest.TestCase):
    def setUp(self):
        linux = patch.object(process.sys, "platform", "linux")
        linux.start()
        self.addCleanup(linux.stop)

    def test_linux_available_memory_uses_memavailable(self):
        with patch.object(process.os, "name", "posix"), patch.object(process, "Path") as path:
            path.return_value.read_text.return_value = (
                "MemTotal:       8000000 kB\n"
                "MemFree:          10000 kB\n"
                "MemAvailable:   2098176 kB\n"
            )
            self.assertEqual(process.available_memory_mb(), 2049)
            path.assert_called_once_with("/proc/meminfo")

    def test_unreadable_or_invalid_meminfo_is_unavailable(self):
        with patch.object(process.os, "name", "posix"), patch.object(process, "Path") as path:
            path.return_value.read_text.side_effect = OSError("unavailable")
            self.assertIsNone(process.available_memory_mb())
            path.return_value.read_text.side_effect = None
            path.return_value.read_text.return_value = "MemAvailable: invalid kB\n"
            self.assertIsNone(process.available_memory_mb())

    def test_monitor_stops_at_the_configured_floor(self):
        with patch.object(process, "available_memory_mb", return_value=511):
            self.assertEqual(process.monitor(lambda: None, time.monotonic(), 10, Event(), 512),
                             ("resourceLimit", None))


if __name__ == "__main__":
    unittest.main()
