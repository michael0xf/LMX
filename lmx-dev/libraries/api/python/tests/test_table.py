"""LMX table operations against the same ABI 1 module used for document tests."""

import os
import unittest

import lmx


REPORT = """\
table:
    columns: (serial "id") region           crop    (real "tons") (decimal "moisture")
    rows:
             1             "north field"    wheat   12.50         0.14
             2             "south field"    corn    8.75          0.19
             3             "east ridge"     barley  10.00         0.16
             4             "river lowland"  rice    21.30         0.22
"""


def kinds(sequence):
    result = []
    for index in range(len(sequence)):
        with sequence.at(index) as item:
            result.append(item.kind)
    return result


class TableTest(unittest.TestCase):
    def check_report(self, context, doc):
        with doc.field("table") as source:
            with source.field("columns") as columns, source.field("rows") as rows:
                self.assertEqual(len(columns), 5)
                self.assertEqual(len(rows), 20)
                with rows.at(6) as cell:
                    self.assertEqual(cell.view(), b"south field")
                types = kinds(columns), kinds(rows)

            with context.table(source) as table:
                self.assertIsInstance(table, lmx.Table)
                self.assertEqual(table.cell(1, "region"), "south field")
                self.assertEqual(table.find(2), [1])
                self.assertAlmostEqual(table.cell(1, "tons"), 8.75, delta=1e-10)
                self.assertAlmostEqual(table.sum("tons"), 52.55, delta=1e-10)
                self.assertEqual(table.order("tons"), [1, 2, 0, 3])
                indices = table.where("tons", "ge", 10.00)
                self.assertEqual(indices, [0, 2, 3])
                with table.select(rows=indices) as projection:
                    self.assertAlmostEqual(projection.sum("tons"), 43.80, delta=1e-10)
        return types

    def test_incomplete_row(self):
        with lmx.Context(os.environ.get("LMX_TEST_LIBRARY")) as context:
            with context.read("columns: id tons\nrows: 1 2 3\n") as source:
                with self.assertRaises(lmx.LMXError) as error:
                    context.table(source)
                self.assertEqual(error.exception.code, lmx.Status.FORMAT)

    def test_round_trip(self):
        with lmx.Context(os.environ.get("LMX_TEST_LIBRARY")) as context:
            with context.read(REPORT) as doc:
                original = doc.dump_bytes()
                types = self.check_report(context, doc)
                output = doc.dump_bytes()
                self.assertEqual(output, original)
            with context.read(output) as again:
                self.assertEqual(self.check_report(context, again), types)
                self.assertEqual(again.dump_bytes(), original)


if __name__ == "__main__":
    unittest.main()
