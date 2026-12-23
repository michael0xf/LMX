"""The catalogue: what the producer prints is stored and queried. The producer is a stand-in that prints rows; no VM, no kernel."""
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest import mock

from tools.lmx_dev import catalogue, host, native_syntax
from tools.lmx_dev.graph_tools import GraphTools

SHA = "p" * 64
# parent, index, kind, number, ref, name, type, value of the cells of one small file: a Structure A with a place x and an atom x
CELLS = [(1, 0, 0, "frame", 1, 0, "A", "", ""), (2, 1, 0, "record", 2, 0, "x", "int", "7"),
         (3, 1, 1, "frame", 3, 0, "return", "", ""), (4, 3, 0, "atom", 4, 0, "x", "", ""), (5, 1, 2, "atom", 5, 0, "tab\\tin", "", "")]


class Done:
    def __init__(self, returncode=0, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


class Producer:
    """Stands for the native program: for every file of the argv, its F line and the rows of CELLS; a file that holds BROKEN
    is refused with one diagnostic."""

    def __init__(self):
        self.files = []

    def __call__(self, argv, **kwargs):
        out = []
        for number, name in enumerate(argv[1:], 1):
            self.files.append(Path(name).name)
            if "BROKEN" in Path(name).read_text(encoding="utf-8"):
                out += [f"F {number} 2", f"D\t{number}\t3\t5\tunclosed parenthesized form"]
                continue
            out.append(f"F {number} 0")
            out += ["\t".join(["N", str(number), *map(str, cell)]) for cell in CELLS]
        return Done(0, ("\n".join(out) + "\n").encode("utf-8"))


class CatalogueCase(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.producer = Producer()
        self.write("src/a.lm2", "A:\n")
        self.write("src/b.lm2", "B:\n")
        for target, name, value in ((host, "windows", lambda: False),
                                    (native_syntax, "ensure", lambda root, runner=None, product=None: {"state": "fresh", "binarySha256": SHA})):
            patch = mock.patch.object(target, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        pin = self.root / native_syntax.BUILD_DIR / catalogue.product().pin
        pin.parent.mkdir(parents=True, exist_ok=True)
        pin.write_text(json.dumps({"binarySha256": SHA}), encoding="utf-8")

    def build(self, scope="src"):
        return catalogue.build(self.root, scope, "lmx-dev/kernel-3", runner=self.producer)

    def query(self, name="", parameters=None, sql="", **more):
        return catalogue.query(self.root, name, parameters, sql, more.get("offset", 0), more.get("limit", 100), 1000)

    def test_only_changed_files_are_read_again_and_a_removed_one_leaves(self):
        first = self.build()
        self.assertEqual((first["files"], first["read"], first["nodes"]), (2, 2, 10), first)
        self.assertEqual(self.build()["read"], 0)
        self.write("src/b.lm2", "B: 1\n")
        self.assertEqual((self.build()["read"], self.producer.files[-1]), (1, "b.lm2"))
        (self.root / "src/a.lm2").unlink()
        self.assertEqual(self.build()["files"], 1)
        self.assertEqual({item["file"] for item in self.query("definition", {"name": "A"})["items"]}, {"src/b.lm2"})

    def test_definition_and_references_are_by_spelling_and_say_so(self):
        self.build("src/a.lm2")
        declared = self.query("definition", {"name": "x"})
        self.assertEqual(declared["answers"], "declared under this name")
        self.assertEqual([(i["kind"], i["path"], i["places"], i["type"], i["value"], i["resolved"]) for i in declared["items"]],
                         [("record", ["A", "x"], [0, 0], "int", "7", False)])
        spelled = self.query("references", {"name": "x"})
        self.assertEqual(spelled["answers"], "atoms that spell this name")
        self.assertEqual([(i["path"], i["resolved"]) for i in spelled["items"]], [(["A", "return", "x"], False)])

    def test_definition_is_only_what_declares_the_name_in_the_order_of_the_source(self):
        # M: ( outcome \\ f: 1 ; f: 2 ; v :int (f: ; (f:)) ; f: (a :int) ; if: f: (f: (if:)) ; f: (return:) )
        tree = ("frame", "M", [("frame", "\\\\", [("atom", "outcome", []), ("frame", "f", [("literal", "1", [])])]),
                              ("frame", "f", [("literal", "2", [])]),
                              ("declaration", "v", [("frame", "f", []), ("group", "", [("frame", "f", [])])]),
                              ("frame", "f", [("record", "a", [])]),
                              ("frame", "if", [("frame", "f", []), ("group", "", [("frame", "f", [("frame", "if", [])])])]),
                              ("frame", "f", [("frame", "return", [])])])
        cells = []
        def walk(cell, parent, index):
            number = len(cells) + 1  # the order of the source
            cells.append((number, parent, index, cell[0], number, 0, cell[1], "", ""))
            for at, below in enumerate(cell[2]):
                walk(below, number, at)
        walk(tree, 0, 0)
        with mock.patch(f"{__name__}.CELLS", cells):
            self.build("src/a.lm2")
        declared = self.query("definition", {"name": "f"})["items"]
        self.assertEqual([(i["places"], "unsure" in i) for i in declared], [([0, 3], False), ([0, 4, 1, 0], False), ([0, 5], False), ([0, 1], True)])
        self.assertEqual([i["places"] for i in self.query("references", {"name": "f"})["items"]], [[0, 0, 1], [0, 2, 0], [0, 2, 1, 0], [0, 4, 0]])
        page = self.query("definition", {"name": "f"}, limit=2)
        self.assertEqual((len(page["items"]), page["nextOffset"]), (2, 2))
        self.assertIn("unsure", self.query("definition", {"name": "f"}, offset=3)["items"][0])

    def test_a_scope_is_a_path_from_the_root(self):
        self.write("tree/kernel/c.lm2", "C:\n")
        self.assertRaises(ValueError, catalogue.build, self.root, "kernel", "tree", runner=self.producer)
        self.assertEqual(self.build("tree/kernel")["files"], 1)

    def test_forms_by_the_heads_around_and_an_escaped_name(self):
        self.build("src/a.lm2")
        self.assertEqual(len(self.query("forms", {"head": "return", "parentHead": "A", "prevSiblingHead": "x"})["items"]), 1)
        self.assertEqual(self.query("forms", {"head": "return", "prevSiblingHead": "return"})["items"], [])
        self.assertEqual(len(self.query("references", {"name": "tab\tin"})["items"]), 1)

    def test_a_refused_file_has_its_diagnostic_with_line_and_column(self):
        self.write("src/c.lm2", "BROKEN (\n")
        self.assertEqual(self.build("src/c.lm2")["refused"], [{"file": "src/c.lm2", "code": 2}])
        self.assertEqual(self.query("diagnostics")["items"],
                         [{"file": "src/c.lm2", "line": 3, "column": 5, "message": "unclosed parenthesized form"}])

    def test_rows_of_another_producer_are_not_answered_and_a_changed_file_is_counted_stale(self):
        self.build("src/a.lm2")
        self.write("src/a.lm2", "A: 2\n")
        self.assertEqual(self.query("definition", {"name": "A"})["staleFiles"], 1)
        pin = self.root / native_syntax.BUILD_DIR / catalogue.product().pin
        pin.write_text(json.dumps({"binarySha256": "q" * 64}), encoding="utf-8")
        self.assertEqual(self.query("definition", {"name": "A"})["items"], [])

    def test_sql_reads_and_nothing_else(self):
        self.build("src/a.lm2")
        self.assertEqual(self.query(sql="SELECT count(*) AS c FROM node")["items"], [{"c": 5}])
        for statement in ("DELETE FROM node", "PRAGMA journal_mode", "ATTACH 'x' AS y", "CREATE TABLE t(a)"):
            with self.subTest(statement):
                self.assertEqual(self.query(sql=statement)["result"], "refused")
        page = self.query(sql="SELECT id FROM node ORDER BY id", limit=2)
        self.assertEqual((page["items"], page["nextOffset"]), ([{"id": 1}, {"id": 2}], 2))

    def test_a_database_of_another_format_is_made_anew(self):
        path = catalogue.database(self.root)
        path.parent.mkdir(parents=True)
        old = sqlite3.connect(path)
        old.executescript("CREATE TABLE node(id INTEGER, label TEXT); CREATE TABLE ledger(x); INSERT INTO node VALUES(1, 'old');")
        old.close()
        self.assertIn("another format", GraphTools(self.root).query_catalogue("definition", {"name": "x"})["message"])
        self.assertEqual(self.build("src/a.lm2")["nodes"], 5)
        self.assertEqual([i["name"] for i in self.query("definition", {"name": "x"})["items"]], ["x"])
        self.assertEqual(self.query(sql="SELECT name FROM sqlite_master WHERE name = 'ledger'")["items"], [])

    def test_what_is_not_there_says_so(self):
        tools = GraphTools(self.root)
        self.assertEqual(tools.query_catalogue("definition", {"name": "x"})["execution"], "unavailable")
        self.assertEqual(tools.catalogue_build("src", phase="static")["message"], catalogue.NEEDS_WALK)
        self.build("src/a.lm2")
        self.assertIn("C names", tools.query_catalogue("symbol", {"cName": "x"})["message"])
        for wrong in (tools.query_catalogue("ledger"), tools.query_catalogue("definition"), tools.query_catalogue(),
                      tools.catalogue_build("no/such/file.lm2")):
            self.assertEqual((wrong["execution"], wrong["result"]), ("unavailable", "notRun"), wrong)


if __name__ == "__main__":
    unittest.main()
