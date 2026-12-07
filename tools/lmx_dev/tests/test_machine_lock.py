from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

from tools.lmx_dev.lock_owner import OWNER, OWNERLESS_SECONDS, holder_report, process_state
from tools.lmx_dev.runner import Unavailable, machine_lock


def spawn_and_wait() -> int:
    """Pid of a process that has finished and was waited for: a dead holder."""
    child = subprocess.Popen([sys.executable, "-I", "-B", "-c", "pass"])
    child.wait()
    return child.pid


class MachineLockReclaimTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.lock = Path(self.tmp.name) / "machine.lock.d"

    def tearDown(self):
        self.tmp.cleanup()

    def write_owner(self, pid, created):
        self.lock.mkdir(parents=True, exist_ok=True)
        (self.lock / OWNER).write_text(json.dumps({"pid": pid, "created": created}), encoding="utf-8")

    def test_dead_holder_is_reclaimed(self):
        pid = spawn_and_wait()
        self.write_owner(pid, time.time())
        self.assertFalse(process_state(pid)[0])
        with machine_lock(self.lock, []):
            self.assertTrue((self.lock / OWNER).is_file())
            owner = json.loads((self.lock / OWNER).read_text(encoding="utf-8"))
            self.assertEqual(owner["pid"], os.getpid())
        self.assertFalse(self.lock.exists())

    def test_live_holder_is_not_reclaimed(self):
        self.write_owner(os.getpid(), time.time())
        with self.assertRaises(Unavailable) as caught:
            with machine_lock(self.lock, []):
                self.fail("lock must not be taken while the holder runs")
        message = str(caught.exception)
        self.assertIn("Pipeline busy", message)
        self.assertIn(f"holder pid {os.getpid()}", message)
        self.assertTrue((self.lock / OWNER).is_file())

    def test_reused_pid_is_reclaimed(self):
        # The recorded pid is alive (this test process), but the lock is older than the process: pid reuse.
        self.write_owner(os.getpid(), time.time() - 3 * 86400)
        with machine_lock(self.lock, []):
            pass
        self.assertFalse(self.lock.exists())

    def test_ownerless_young_directory_is_not_reclaimed(self):
        self.lock.mkdir(parents=True)
        report = holder_report(self.lock)
        self.assertEqual(report["action"], "busy")
        with self.assertRaises(Unavailable):
            with machine_lock(self.lock, []):
                self.fail("young owner-less lock must not be reclaimed")
        self.assertTrue(self.lock.is_dir())

    def test_ownerless_old_directory_is_reclaimed(self):
        self.lock.mkdir(parents=True)
        old = time.time() - (OWNERLESS_SECONDS + 60)
        os.utime(self.lock, (old, old))
        self.assertEqual(holder_report(self.lock)["action"], "reclaim")
        with machine_lock(self.lock, []):
            pass
        self.assertFalse(self.lock.exists())

    def test_foreign_file_blocks_reclaim_and_is_kept(self):
        pid = spawn_and_wait()
        self.write_owner(pid, time.time())
        extra = self.lock / "someone-elses-file.txt"
        extra.write_text("keep", encoding="utf-8")
        with self.assertRaises(Unavailable):
            with machine_lock(self.lock, []):
                self.fail("a directory with a foreign file must not be taken over")
        self.assertTrue(extra.is_file())
        self.assertTrue(self.lock.is_dir())


if __name__ == "__main__":
    unittest.main()
