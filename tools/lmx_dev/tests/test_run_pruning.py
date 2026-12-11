"""Retention of service run folders: only the newest N are kept, and never a run in progress."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from tools.lmx_dev.new_sources import prune_runs


def make_run(runs: Path, index: int, execution: str | None) -> str:
    name = f"20261210-1200{index:02d}-0123456789{index:02d}"
    folder = runs / name
    folder.mkdir()
    if execution is not None:
        (folder / "receipt.json").write_text(json.dumps({"execution": execution}), encoding="utf-8")
    return name


class PruneRunsTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.runs = Path(self.directory.name)

    def tearDown(self):
        self.directory.cleanup()

    def remaining(self) -> list[str]:
        return sorted(path.name for path in self.runs.iterdir())

    def test_keeps_newest_and_skips_a_run_in_progress(self):
        names = [make_run(self.runs, 1, "running"), make_run(self.runs, 2, "completed"),
                 make_run(self.runs, 3, "completed"), make_run(self.runs, 4, "completed"),
                 make_run(self.runs, 5, "completed")]
        removed = prune_runs(self.runs, keep=2, current=names[4])
        self.assertEqual(removed, [names[1], names[2]])
        self.assertEqual(self.remaining(), sorted([names[0], names[3], names[4]]))

    def test_folder_without_a_readable_receipt_is_kept(self):
        names = [make_run(self.runs, 1, None), make_run(self.runs, 2, "completed"),
                 make_run(self.runs, 3, "completed")]
        self.assertEqual(prune_runs(self.runs, keep=1, current=names[2]), [names[1]])
        self.assertEqual(self.remaining(), sorted([names[0], names[2]]))

    def test_a_folder_of_another_name_is_never_touched(self):
        names = [make_run(self.runs, 1, "completed"), make_run(self.runs, 2, "completed")]
        (self.runs / "not-a-run").mkdir()
        self.assertEqual(prune_runs(self.runs, keep=1, current=names[1]), [names[0]])
        self.assertIn("not-a-run", self.remaining())

    def test_current_run_is_never_deleted(self):
        names = [make_run(self.runs, 1, "completed"), make_run(self.runs, 2, "completed"),
                 make_run(self.runs, 3, "completed"), make_run(self.runs, 4, "completed")]
        removed = prune_runs(self.runs, keep=1, current=names[1])
        self.assertEqual(removed, [names[0], names[2]])
        self.assertIn(names[1], self.remaining())

    def test_keep_at_least_the_count_deletes_nothing(self):
        names = [make_run(self.runs, 1, "completed"), make_run(self.runs, 2, "completed")]
        self.assertEqual(prune_runs(self.runs, keep=2, current=names[1]), [])
        self.assertEqual(self.remaining(), sorted(names))

    def test_parallel_retries_without_a_final_receipt_survive_pruning(self):
        names = [make_run(self.runs, 1, "completed"), make_run(self.runs, 2, "completed"),
                 make_run(self.runs, 3, "running"), make_run(self.runs, 4, None),
                 make_run(self.runs, 5, "completed")]
        removed = prune_runs(self.runs, keep=1, current=names[4])
        self.assertEqual(removed, [names[0], names[1]])
        self.assertEqual(self.remaining(), sorted(names[2:]))



if __name__ == "__main__":
    unittest.main()
