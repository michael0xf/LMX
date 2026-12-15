"""A run that holds the machine lock once may hand it to its own translations, and nothing else may pass."""
from __future__ import annotations

import json
import os
from pathlib import Path
import tempfile
import unittest

from tools.lmx_dev.runner import Unavailable, held_machine_lock, machine_lock


class HeldMachineLockTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.lock = Path(self.directory.name) / "machine.lock.d"

    def tearDown(self):
        self.directory.cleanup()

    def test_the_holder_process_passes_and_the_lock_is_still_taken_afterwards(self):
        with machine_lock(self.lock, []):
            with held_machine_lock(self.lock, []):
                self.assertTrue(self.lock.is_dir())
            self.assertTrue(self.lock.is_dir())
        self.assertFalse(self.lock.exists())

    def test_a_lock_not_held_by_this_process_is_refused(self):
        self.lock.mkdir()
        (self.lock / "lmx-dev-owner.json").write_text(json.dumps({"pid": os.getpid() + 1}), encoding="utf-8")
        with self.assertRaises(Unavailable):
            with held_machine_lock(self.lock, []):
                pass

    def test_a_lock_without_an_owner_file_is_refused(self):
        self.lock.mkdir()
        with self.assertRaises(Unavailable):
            with held_machine_lock(self.lock, []):
                pass

    def test_a_marker_still_refuses_a_held_lock(self):
        marker = Path(self.directory.name) / "marker"
        marker.write_text("x", encoding="utf-8")
        with machine_lock(self.lock, []):
            with self.assertRaises(Unavailable):
                with held_machine_lock(self.lock, [marker]):
                    pass


if __name__ == "__main__":
    unittest.main()
