"""The rows the tool writes in one file, lmx.rows, read and stored beside their product: the reader takes the compiler's own sample
(catalogue_rows_fixtures, made by the verified compiler), the database beside the product holds the tables the two producers
fill, the same queries answer over either, and a rows file that is not whole is refused. The producers are the stand-ins of
test_catalogue.py; no VM, no kernel."""
import json
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile
import types
import unittest
from unittest import mock

import tools.lmx_dev as checkout

PACKAGE = types.ModuleType("lmx_dev_under_test")
PACKAGE.__path__ = [str(Path(__file__).resolve().parents[1]), str(Path(checkout.__file__).resolve().parent)]
sys.modules[PACKAGE.__name__] = PACKAGE
from lmx_dev_under_test import catalogue, host, native_syntax  # noqa: E402

from .test_catalogue import SHA, WALK, Producer, crc32_by_table  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "catalogue_rows_fixtures"


def sample():
    return (FIXTURES / "small.rows").read_text(encoding="utf-8")


def source_hash():
    return crc32_by_table((FIXTURES / "small.lm2").read_bytes())


class ReadRows(unittest.TestCase):
    def test_the_compilers_sample_reads_and_its_file_rows_are_the_producers_rows(self):
        rows = catalogue.read_rows(sample())
        self.assertEqual(rows["paths"], ["small.lm2"])
        producer = (FIXTURES / "small.producer-rows.txt").read_text(encoding="utf-8")
        self.assertEqual(rows["files"], catalogue.parse(producer, 1))
        self.assertEqual((rows["files"][0]["code"], len(rows["files"][0]["nodes"]), rows["files"][0]["diag"]), (0, 80, []))
        # the row S of the sample is the CRC-32 and the length of the bytes of its file, as the fixture's file has them now
        source = (FIXTURES / "small.lm2").read_bytes()
        self.assertEqual((rows["files"][0]["hash"], rows["files"][0]["length"], rows["files"][0]["path"]),
                         (crc32_by_table(source), len(source), "small.lm2"))

    def test_the_walk_and_the_kernel_calls_of_the_sample(self):
        rows = catalogue.read_rows(sample())
        self.assertEqual(rows["walk"]["methods"], [(1, "Thread\\work_to_int\\again"), (2, "Total\\of")])
        self.assertEqual((rows["walk"]["calls"], rows["walk"]["end"], len(rows["walk"]["names"])), ([], [0, 0, 0, 2, 0], 4))
        self.assertEqual(rows["kernel"], [(1, "Thread\\item_to_ref_ThreadFields\\fields"), (1, "Thread\\ref_lmx\\current"),
                                          (1, "Memory\\os\\default\\flag\\load"), (1, "Thread\\turn_to_int\\end")])

    def test_a_rows_file_that_is_not_whole_is_refused(self):
        whole = sample()
        cases = {
            "a file without its S row": "\n".join(line for line in whole.split("\n") if not line.startswith("S\t")),
            "a walk without its R row": "\n".join(line for line in whole.split("\n") if not line.startswith("R\t")),
            "a row T without its path": whole + "T\t1\n",
            "a row S twice": whole + "S\t1\tother.lm2\n",
            "a row S twice, in the new form": whole + "S\t1\t" + "0" * 8 + "\t0\tother.lm2\n",
            "a row S whose hash is not lowercase hex": whole.replace(source_hash(), source_hash().upper()),
            "a row N of a file with no S row": whole + "N\t2\t1\t0\t0\tatom\t1\t0\tx\t\t\n",
        }
        for name, text in cases.items():
            with self.subTest(name), self.assertRaises(ValueError):
                catalogue.read_rows(text)


class RowsBesideTheProduct(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.fixtures = self.root / "fixtures"
        self.fixtures.mkdir()
        for name in ("small.lm2", "recipe.lm2"):
            shutil.copy(FIXTURES / name, self.fixtures / name)
        (self.fixtures / "tool-program.lm2").write_text("program\n", encoding="utf-8")
        shutil.copy(FIXTURES / "small.rows", self.fixtures / "lmx.rows")
        self.product = self.fixtures / "lmx.c"
        self.product.write_text("", encoding="utf-8")

    def test_the_database_of_an_application_is_beside_its_product_and_holds_the_rows(self):
        summary = catalogue.build_application(self.root, self.product, "fixtures", producer=SHA, launched_in=self.fixtures)
        self.assertEqual((summary["files"], summary["nodes"], summary["methods"], summary["calls"], summary["kernelCalls"]),
                         (1, 80, 2, 0, 4))
        self.assertEqual(summary["database"], "fixtures/lmx.c.catalogue.sqlite")
        self.assertTrue(catalogue.beside_database(self.product).is_file())
        self.assertFalse(catalogue.database(self.root).exists(), "the producers' database is not touched")

    def test_the_same_queries_answer_over_it(self):
        catalogue.build_application(self.root, self.product, "fixtures", producer=SHA, launched_in=self.fixtures)
        declared = catalogue.query_beside(self.root, self.product, "definition", {"name": "Total"}, "", 0, 100, 1000)
        self.assertEqual([(item["path"], item["kind"]) for item in declared["items"]], [(["Total"], "frame")])
        counted = catalogue.query_beside(self.root, self.product, "", None, "SELECT count(*) AS n FROM node", 0, 10, 1000)
        self.assertEqual(counted["items"], [{"n": 80}])
        self.assertEqual(catalogue.query_beside(self.root, self.product, "callees", {"name": "Total\\of"}, "", 0, 100, 1000)["items"], [])

    def test_a_product_without_its_database_says_so(self):
        answer = catalogue.query_beside(self.root, self.product, "definition", {"name": "Total"}, "", 0, 100, 1000)
        self.assertEqual(answer["execution"], "unavailable")

    def test_the_hash_stored_is_the_one_the_row_gives_not_one_read_from_the_disk(self):
        lines = []
        for line in sample().split("\n"):
            if line.startswith("S\t"):
                fields = line.split("\t", 4)
                line = "\t".join([fields[0], fields[1], "0" * 8, fields[3], fields[4]])  # a hash the file on disk does not have
            lines.append(line)
        catalogue.build_rows(self.root, "\n".join(lines), catalogue.beside_database(self.product), "fixtures", producer=SHA,
                             launched_in=self.fixtures)
        length = len((FIXTURES / "small.lm2").read_bytes())
        self.assertEqual(catalogue.query_beside(self.root, self.product, "", None, "SELECT hash, length FROM file", 0, 10, 1000)["items"],
                         [{"hash": "0" * 8, "length": length}])
        self.assertEqual(catalogue.query_beside(self.root, self.product, "", None, "SELECT hash FROM walk", 0, 10, 1000)["items"],
                         [{"hash": catalogue.tree_digest_of([("fixtures/small.lm2", "0" * 8)])}])  # the walk's digest: of the rows, not the disk
        self.assertEqual(catalogue.query_beside(self.root, self.product, "definition", {"name": "Total"}, "", 0, 100, 1000)["staleFiles"], 1)

    def test_the_walk_digest_is_made_of_the_rows_and_a_source_changed_after_the_import_is_stale(self):
        catalogue.build_application(self.root, self.product, "fixtures", producer=SHA, launched_in=self.fixtures)
        source = (FIXTURES / "small.lm2").read_bytes()
        expected = catalogue.tree_digest_of([("fixtures/small.lm2", crc32_by_table(source))])

        def stored():
            return catalogue.query_beside(self.root, self.product, "", None, "SELECT hash FROM walk", 0, 10, 1000)["items"]

        self.assertEqual(stored(), [{"hash": expected}])  # the digest of the row S, as the import took it
        (self.fixtures / "small.lm2").write_bytes(source + b"\n")  # the source changes on disk after the import
        self.assertEqual(stored(), [{"hash": expected}])  # the import is not read again
        answer = catalogue.query_beside(self.root, self.product, "callers", {"name": "Total\\of"}, "", 0, 100, 1000)
        self.assertEqual((answer["execution"], answer["stale"]), ("completed", True))  # the query reads the disk now: stale

    def test_a_row_s_of_two_fields_stores_no_hash_and_its_file_is_stale(self):
        old = "\n".join("S\t1\tsmall.lm2" if line.startswith("S\t") else line for line in sample().split("\n"))
        catalogue.build_rows(self.root, old, catalogue.beside_database(self.product), "fixtures", producer=SHA, launched_in=self.fixtures)
        self.assertEqual(catalogue.query_beside(self.root, self.product, "", None, "SELECT hash, length FROM file", 0, 10, 1000)["items"],
                         [{"hash": None, "length": None}])
        self.assertEqual(catalogue.query_beside(self.root, self.product, "definition", {"name": "Total"}, "", 0, 100, 1000)["staleFiles"], 1)
        summary = catalogue.build_rows(self.root, sample(), catalogue.beside_database(self.product), "fixtures", producer=SHA,
                                       launched_in=self.fixtures)
        self.assertEqual(summary["files"], 1)
        self.assertEqual(catalogue.query_beside(self.root, self.product, "definition", {"name": "Total"}, "", 0, 100, 1000)["staleFiles"], 0)

    def test_the_file_tables_of_the_sample_are_the_producers_tables_row_by_row(self):
        producer_text = (FIXTURES / "small.producer-rows.txt").read_text(encoding="utf-8")

        def compiler(argv, **kwargs):  # the syntax producer's answer on the sample, as the compiler printed it
            return types.SimpleNamespace(returncode=0, stdout=producer_text.encode("utf-8"), stderr=b"")

        with mock.patch.object(host, "windows", lambda: False), \
                mock.patch.object(native_syntax, "ensure", lambda root, runner=None, product=None: {"state": "fresh", "binarySha256": SHA}):
            catalogue.build(self.root, "fixtures/small.lm2", "fixtures", runner=compiler)
        catalogue.build_application(self.root, self.product, "fixtures", producer=SHA, launched_in=self.fixtures)
        comparison = catalogue.compare(catalogue.database(self.root), catalogue.beside_database(self.product))
        for table in ("file", "node", "diag"):
            self.assertTrue(comparison[table]["same"], (table, comparison[table]["differences"][:1]))
        self.assertEqual((comparison["file"]["first"], comparison["node"]["first"]), (1, 80))

    def test_a_source_that_is_not_on_disk_is_refused_and_no_database_is_made(self):
        (self.fixtures / "small.lm2").unlink()
        with self.assertRaises(ValueError):
            catalogue.build_application(self.root, self.product, "fixtures", producer=SHA, launched_in=self.fixtures)
        self.assertFalse(catalogue.beside_database(self.product).exists())

    def test_the_names_of_the_rows_and_of_the_database_beside_a_product(self):
        product = Path("build/app/prog")
        self.assertEqual(catalogue.beside_database(product), Path("build/app/prog.catalogue.sqlite"))
        self.assertEqual(catalogue.rows_beside(product), Path("build/app/lmx.rows"))


class RowsEqualTheProducers(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.producer = Producer()
        self.write("src/a.lm2", "A:\n")
        self.write("src/b.lm2", "B:\n")
        self.write("tree/recipe.lm2", "recipe\n")
        self.write("tree/tool-program.lm2", "program\n")
        self.write("tree/tests/probe.lm2", "probe\n")
        for target, name, value in ((host, "windows", lambda: False),
                                    (native_syntax, "ensure", lambda root, runner=None, product=None: {"state": "fresh", "binarySha256": SHA})):
            patch = mock.patch.object(target, name, value)
            patch.start()
            self.addCleanup(patch.stop)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

    def write_pins(self):
        for product in (catalogue.product(), catalogue.calls_product()):
            pin = self.root / native_syntax.BUILD_DIR / product.pin
            pin.parent.mkdir(parents=True, exist_ok=True)
            pin.write_text(json.dumps({"binarySha256": SHA}), encoding="utf-8")

    def rows_text(self):
        """The rows the tool would write for the two sources and the walk: the producer's rows of the files, S rows included, and the walk."""
        names = ["src/a.lm2", "src/b.lm2"]
        syntax = Producer()(["lmx", *[str(self.root / name) for name in names]]).stdout.decode("utf-8")
        return syntax + WALK

    def build_both(self):
        catalogue.build(self.root, "src", "lmx-dev/kernel-3", runner=self.producer)
        # the walk reads the two sources that the rows file names, so that both imports take the same row S (the digest is of those)
        self.producer.walk_reads = [str(self.root / "src/a.lm2"), str(self.root / "src/b.lm2")]
        catalogue.build_calls(self.root, "tree", "", runner=self.producer)
        product = self.root / "tree" / "lmx.c"
        catalogue.build_rows(self.root, self.rows_text(), catalogue.beside_database(product), "tree", producer=SHA, entries="",
                             launched_in=self.root)
        return product

    def test_the_database_of_the_rows_is_the_producers_database_row_by_row(self):
        product = self.build_both()
        comparison = catalogue.compare(catalogue.database(self.root), catalogue.beside_database(product))
        for table in catalogue.COMPARED:
            self.assertTrue(comparison[table]["same"], (table, comparison[table]))
        self.assertEqual((comparison["file"]["first"], comparison["node"]["first"], comparison["method"]["first"],
                          comparison["call"]["first"]), (2, 10, 4, 5))

    def test_the_queries_answer_the_same_over_either_database(self):
        product = self.build_both()
        self.write_pins()
        for name, parameters, sql in (("definition", {"name": "x"}, ""), ("references", {"name": "x"}, ""),
                                      ("diagnostics", {}, ""), ("callers", {"name": "go"}, ""), ("callees", {"name": "ready"}, ""),
                                      ("", None, "SELECT f.path, count(*) AS n FROM node n JOIN file f ON f.id = n.file GROUP BY f.path")):
            with self.subTest(name or sql):
                by_producers = catalogue.query(self.root, name, parameters, sql, 0, 100, 1000)
                beside = catalogue.query_beside(self.root, product, name, parameters, sql, 0, 100, 1000)
                self.assertEqual(by_producers["execution"], "completed")
                self.assertEqual(by_producers, beside)

    def test_compare_names_the_row_that_differs(self):
        product = self.build_both()
        connection = sqlite3.connect(catalogue.beside_database(product))
        connection.execute("UPDATE node SET value = '8' WHERE name = 'x' AND kind = 'record' "
                           "AND file = (SELECT id FROM file WHERE path = 'src/a.lm2')")
        connection.commit()
        connection.close()
        comparison = catalogue.compare(catalogue.database(self.root), catalogue.beside_database(product))
        self.assertFalse(comparison["node"]["same"])
        self.assertEqual(len(comparison["node"]["differences"]), 1)
        self.assertTrue(comparison["file"]["same"])


if __name__ == "__main__":
    unittest.main()
