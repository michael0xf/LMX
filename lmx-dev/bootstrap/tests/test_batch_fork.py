"""The fork pool deals whole families of cases to its workers (batch_fork.families and deal)."""
from __future__ import annotations

from pathlib import Path
import sys
import unittest

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))

import batch_fork  # noqa: E402

NAMES = ["array", "array_commit", "array_snapshot", "array_snapshot_reason", "binding", "binding_draft", "expression", "parser_output",
         "parser_stream", "l1_unit", "l1_text", "base"]
ITEMS = [{"case": name, "entry": name + "\\run"} for name in NAMES]


class FamiliesTests(unittest.TestCase):
    def test_a_family_is_the_part_of_the_case_name_before_the_first_underscore(self):
        groups = batch_fork.families(ITEMS)
        self.assertEqual(groups, [[0, 1, 2, 3], [4, 5], [6], [7, 8], [9, 10], [11]])

    def test_the_families_keep_the_order_of_their_first_item(self):
        reordered = [ITEMS[7], ITEMS[0], ITEMS[9], ITEMS[1]]
        self.assertEqual(batch_fork.families(reordered), [[0], [1, 3], [2]])


class DealTests(unittest.TestCase):
    def check(self, workers: int):
        groups = batch_fork.families(ITEMS)
        shares = batch_fork.deal(groups, workers)
        self.assertEqual(sorted(number for share in shares for number in share), list(range(len(ITEMS))))
        for group in groups:
            holders = [index for index, share in enumerate(shares) if set(group) & set(share)]
            self.assertEqual(len(holders), 1, f"the family {group} is split over workers {holders}")
            share = shares[holders[0]]
            self.assertTrue(set(group) <= set(share))
        for share in shares:
            # within a worker: one family after another, in the order of the families' first items
            firsts = []
            for number in share:
                family = next(group for group in groups if number in group)
                if not firsts or firsts[-1] != family[0]:
                    self.assertNotIn(family[0], firsts, f"the family of item {number} is not one run")
                    firsts.append(family[0])
        return shares

    def test_two_workers_take_whole_families_and_the_largest_goes_first(self):
        # array (4) to worker 0; binding (2) and parser (2) to worker 1; l1 (2) to worker 0 (equal load, lower index);
        # expression (1) and base (1) to worker 1, the least loaded
        shares = self.check(2)
        self.assertEqual(shares, [[0, 1, 2, 3, 9, 10], [4, 5, 6, 7, 8, 11]])

    def test_three_workers_take_whole_families(self):
        self.check(3)

    def test_more_workers_than_families_leave_some_idle(self):
        shares = batch_fork.deal(batch_fork.families(ITEMS), 8)
        self.assertEqual(sum(1 for share in shares if share), len(batch_fork.families(ITEMS)))


if __name__ == "__main__":
    unittest.main()
