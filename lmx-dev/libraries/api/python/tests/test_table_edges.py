"""The embedded reader supplies the table. No module is attached here."""

import os
import unittest

import lmx


class TableEdges(unittest.TestCase):
    def setUp(self):
        self.c = lmx.Context(os.environ["LMX_TEST_LIBRARY"])
        self.addCleanup(self.c.__exit__, None, None, None)

    def test_stable_duplicates_types_and_projection(self):
        with self.c.read('columns: id name amount\nrows: 2 "A" 4  "2" "B" 4  2 "C" 3\n') as doc:
            with self.c.table(doc) as table:
                self.assertEqual(table.find(2), [0, 2])
                self.assertEqual(table.find("2"), [1])
                self.assertEqual(table.order("amount"), [2, 0, 1])
                self.assertEqual(table.order("amount", True), [0, 1, 2])
                self.assertEqual(table.where("amount", "le", 3), [2])
                with table.select(rows=[2, 0], columns=["name", "amount"]) as view:
                    self.assertEqual(view.find("C"), [0])
                    self.assertEqual(view.sum("amount"), 7)
                    self.assertEqual(view.cell(1, "name"), "A")
                with self.c.do("table.column", table, {"column": "name"}) as names:
                    self.assertEqual([names[i] for i in range(len(names))], ["A", "B", "C"])
                with table.select(rows=[]) as empty:
                    self.assertEqual(empty.sum("amount"), 0)
                    self.assertEqual(empty.find(2), [])
                with self.assertRaises(lmx.LMXError):
                    table.sum("name")
                with self.assertRaises(lmx.LMXError):
                    table.cell(3, "name")
                with self.assertRaises(lmx.LMXError):
                    table.where("amount", "gt", "3")

    def test_stale_after_nested_edit(self):
        with self.c.read("columns: id amount\nrows: 1 5\n") as doc:
            with self.c.table(doc) as table, doc.field("rows") as rows:
                with table.select() as projected:
                    rows.append(2)
                    rows.append(8)
                    for old in table, projected:
                        with self.assertRaises(lmx.StaleError):
                            old.sum("amount")
                with self.c.table(doc) as current:
                    self.assertEqual(current.sum("amount"), 13)

    def test_refuse_duplicate_or_inconsistent_headers(self):
        for source in ("columns: id id\nrows: 1 2\n", 'columns: (serial "id")\nrows: "1"\n'):
            with self.c.read(source) as doc, self.assertRaises(lmx.LMXError):
                self.c.table(doc)

    def test_empty_table(self):
        with self.c.read("columns: id n\nrows:\n") as doc, self.c.table(doc) as table:
            self.assertEqual(table.sum("n"), 0)
            self.assertEqual(table.order("id"), [])
            self.assertEqual(table.find(0), [])


if __name__ == "__main__":
    unittest.main()
