"""The catalogue: what the producer prints is stored and queried. The producer is a stand-in that prints rows; no VM, no kernel."""
import hashlib
import json
from pathlib import Path
import random
import sqlite3
import sys
import tempfile
import types
import unittest
import zlib
from unittest import mock

import tools.lmx_dev as checkout

# The code under test is catalogue.py, graph_tools.py and server.py beside this test's folder; the helpers (native_syntax, host,
# new_sources, runner, slots) are the checkout's own. One package name holds both folders: `from . import host` in catalogue.py
# finds the checkout's host.py, and the code under test is found first.
PACKAGE = types.ModuleType("lmx_dev_under_test")
PACKAGE.__path__ = [str(Path(__file__).resolve().parents[1]), str(Path(checkout.__file__).resolve().parent)]
sys.modules[PACKAGE.__name__] = PACKAGE
from lmx_dev_under_test import catalogue, host, native_syntax  # noqa: E402
from lmx_dev_under_test.graph_tools import GraphTools  # noqa: E402

SHA = "p" * 64
# parent, index, kind, number, ref, name, type, value of the cells of one small file: a Structure A with a place x and an atom x
CELLS = [(1, 0, 0, "frame", 1, 0, "A", "", ""), (2, 1, 0, "record", 2, 0, "x", "int", "7"),
         (3, 1, 1, "frame", 3, 0, "return", "", ""), (4, 3, 0, "atom", 4, 0, "x", "", ""), (5, 1, 2, "atom", 5, 0, "tab\\tin", "", "")]
# The rows of a small program: A\ready calls A\go twice and B\step once, B\ready calls A\go, and A\go calls B\step. Between the
# rows the walk prints lines of its own that are not rows.
WALK_ROWS = ["the walk of the program from its entries", "Q\t1\tA\\ready", "Q\t2\tA\\go", "a line of progress, not a row",
             "trace\t3\tcells", "Q\t3\tB\\ready", "Q\t4\tB\\step", "C\t1\t2", "C\t1\t2", "C\t1\t4", "C\t3\t2", "C\t2\t4"]
R_LINE = "R\t0\t0\t0\t4\t5"  # outcome, errors, unwritten, methods, calls
S_ROW = f"S\t1\t{'0' * 8}\t0\tsrc/a.lm2"  # a row S of an empty file: for the parser, where a text of rows has none
WALK = "\n".join([*WALK_ROWS, R_LINE, ""])


FIXTURES = Path(__file__).resolve().parent / "catalogue_rows_fixtures"


def _crc_table() -> list[int]:
    """The table of CRC-32: for each byte, the value after eight shifts by the reflected polynomial 0xEDB88320."""
    table = []
    for index in range(256):
        value = index
        for _ in range(8):
            value = ((value >> 1) ^ 0xEDB88320) if (value & 1) else (value >> 1)
        table.append(value)
    return table


CRC_TABLE = _crc_table()


def crc32_by_table(data: bytes) -> str:
    """CRC-32 by the table, the reference of these tests: reflected polynomial 0xEDB88320, initial value and final XOR 0xFFFFFFFF.
    Written apart from the importer's crc_text (zlib), so that a test is not its own proof; the first test checks it against zlib."""
    value = 0xFFFFFFFF
    for byte in data:
        value = CRC_TABLE[(value ^ byte) & 0xFF] ^ (value >> 8)
    return f"{value ^ 0xFFFFFFFF:08x}"


def seeded_blob() -> bytes:
    """100 KB from a fixed seed: the same bytes in every run and on every Python."""
    return random.Random(20261224).getrandbits(8 * 102400).to_bytes(102400, "little")


def tree_sources(top: Path) -> list[str]:
    """The sources a walk of a tree reads: those of the tree but the ones under its tests/ folder, in the order of their paths."""
    return [str(path) for path in sorted(top.rglob("*"))
            if path.is_file() and path.suffix.lower() in catalogue.SUFFIXES and not path.relative_to(top).as_posix().startswith("tests/")]


class Done:
    def __init__(self, returncode=0, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


class Producer:
    """Stands for the native programs. The syntax producer: for every file of the argv, its row S (the CRC-32 and the length of
    the bytes it read; with `old_rows`, the two-field row of an older producer), its F line and the rows of CELLS; a file that
    holds BROKEN is refused with one diagnostic. The calls producer, the program of a walk (argv[0] names it): prints a row S for
    each source the walk reads, then `walk_text`, for every run. The sources are `walk_reads` (paths) when that is set, else those
    of the tree but the ones under its tests/; `walk_rows`, when set, are the row S lines as they are printed. `walks` keeps the
    argv of each run."""

    def __init__(self):
        self.files, self.walks, self.walk_text, self.old_rows = [], [], WALK, False
        self.walk_reads, self.walk_rows = None, None

    def __call__(self, argv, **kwargs):
        if argv[0] == catalogue.calls_product().binary:
            self.walks.append(list(argv))
            if self.walk_rows is not None:
                rows = list(self.walk_rows)
            else:
                reads = self.walk_reads if self.walk_reads is not None else tree_sources(Path(argv[2]))
                rows = []
                for number, name in enumerate(reads, 1):
                    data = Path(name).read_bytes()
                    rows.append(f"S\t{number}\t{crc32_by_table(data)}\t{len(data)}\t{name}")
            return Done(0, "\n".join([*rows, self.walk_text]).encode("utf-8"))
        out = []
        for number, name in enumerate(argv[1:], 1):
            self.files.append(Path(name).name)
            data = Path(name).read_bytes()
            out.append(f"S\t{number}\t{name}" if self.old_rows else f"S\t{number}\t{crc32_by_table(data)}\t{len(data)}\t{name}")
            if b"BROKEN" in data:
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
        # GraphTools starts both builds with no runner of its own: the stand-in answers them, so no native program is started
        build, walk = catalogue.build, catalogue.build_calls
        for name, stand_in in (("build", lambda *args, **kwargs: build(*args, **{"runner": self.producer, **kwargs})),
                               ("build_calls", lambda *args, **kwargs: walk(*args, **{"runner": self.producer, **kwargs}))):
            patch = mock.patch.object(catalogue, name, stand_in)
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

    def write_tree(self, tree="tree"):
        """A tree of a program: its recipe and its program, and a file under tests/ that no walk of the tree reads."""
        self.write(f"{tree}/recipe.lm2", "recipe\n")
        self.write(f"{tree}/tool-program.lm2", "program\n")
        self.write(f"{tree}/tests/probe.lm2", "probe\n")

    def walk_pin(self, sha=SHA):
        """The pin of the calls producer, where ensure keeps it once that producer is built."""
        pin = self.root / native_syntax.BUILD_DIR / catalogue.calls_product().pin
        pin.parent.mkdir(parents=True, exist_ok=True)
        pin.write_text(json.dumps({"binarySha256": sha}), encoding="utf-8")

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

    def test_the_reference_of_these_tests_is_crc_32_as_zlib_computes_it(self):
        blob = seeded_blob()
        for data in (b"", b"a", b"foobar", blob, (FIXTURES / "small.lm2").read_bytes()):
            with self.subTest(length=len(data)):
                self.assertEqual(crc32_by_table(data), f"{zlib.crc32(data) & 0xFFFFFFFF:08x}")

    def test_crc_text_is_crc_32_over_the_bytes_and_matches_its_test_vectors(self):
        self.assertEqual(catalogue.crc_text(b""), "00000000")
        self.assertEqual(catalogue.crc_text(b"a"), "e8b7be43")
        self.assertEqual(catalogue.crc_text(b"foobar"), "9ef61f95")
        blob = seeded_blob()
        self.assertEqual(catalogue.crc_text(blob), "f2710e6d")
        self.assertEqual(catalogue.crc_text(blob), crc32_by_table(blob))
        small = (FIXTURES / "small.lm2").read_bytes()
        self.assertEqual(catalogue.crc_text(small), "a0e90def")
        self.assertEqual(catalogue.crc_text(small), crc32_by_table(small))

    def test_a_row_s_gives_the_hash_length_and_path_of_its_file_in_either_order(self):
        digest = crc32_by_table(b"A:\n")
        row = f"S\t1\t{digest}\t3\tsrc/my file.lm2"
        for text in (f"{row}\nF 1 0\n", f"F 1 0\n{row}\n"):
            with self.subTest(text):
                parsed = catalogue.parse(text, 1)[0]
                self.assertEqual((parsed["hash"], parsed["length"], parsed["path"], parsed["code"]), (digest, 3, "src/my file.lm2", 0))
        bare = catalogue.parse("F 1 0\n", 1)[0]  # an F row with no row S: no hash and no length, so it is never fresh
        self.assertEqual((bare["hash"], bare["length"], bare["path"]), (None, None, None))
        two_fields = catalogue.parse("S\t1\tsrc/a.lm2\nF 1 0\n", 1)[0]  # an old row: its path, and no hash and no length
        self.assertEqual((two_fields["hash"], two_fields["length"], two_fields["path"]), (None, None, "src/a.lm2"))
        self.assertRaises(ValueError, catalogue.parse, f"S\t1\t{digest.upper()}\t3\tsrc/a.lm2\nF 1 0\n", 1)  # the hex is lowercase
        self.assertRaises(ValueError, catalogue.parse, f"S\t1\t{digest * 2}\t3\tsrc/a.lm2\nF 1 0\n", 1)  # 16 digits: the older FNV-1a 64

    def test_an_old_row_s_of_two_fields_stores_no_hash_and_its_file_is_never_fresh(self):
        self.producer.old_rows = True
        self.assertEqual(self.build("src/a.lm2")["read"], 1)
        self.assertEqual(self.query(sql="SELECT path, hash, length FROM file")["items"],
                         [{"path": "src/a.lm2", "hash": None, "length": None}])
        self.assertEqual(self.query("definition", {"name": "A"})["staleFiles"], 1)  # unchanged on disk, and stale all the same
        self.assertEqual(self.build("src/a.lm2")["read"], 1)  # a NULL hash is never fresh: it is read again
        self.producer.old_rows = False
        self.assertEqual(self.build("src/a.lm2")["read"], 1)
        self.assertEqual(self.query("definition", {"name": "A"})["staleFiles"], 0)

    def test_a_file_whose_bytes_change_on_disk_is_stale_by_length_or_by_hash_and_an_unchanged_one_is_fresh(self):
        self.build()
        self.assertEqual(self.query("definition", {"name": "A"})["staleFiles"], 0)  # both as they were read: fresh
        self.write("src/a.lm2", "A: 1\n")  # the length changes
        self.assertEqual(self.query("definition", {"name": "A"})["staleFiles"], 1)
        self.write("src/b.lm2", "C:\n")  # the length stays three bytes: only the hash changes
        self.assertEqual(self.query("definition", {"name": "A"})["staleFiles"], 2)
        self.assertEqual(self.build()["read"], 2)  # both are read again, and then both are fresh
        self.assertEqual(self.query("definition", {"name": "A"})["staleFiles"], 0)
        (self.root / "src/b.lm2").unlink()  # a missing file is stale
        self.assertEqual(self.query("definition", {"name": "A"})["staleFiles"], 1)

    def test_the_digest_of_a_walk_is_sha256_over_its_sources_sorted_by_path_and_is_made_of_the_rows(self):
        pairs = [("tree/tool-program.lm2", "0f0e0d0c"), ("tree/recipe.lm2", None), ("tree/a b.lm2", "deadbeef")]
        text = "tree/a b.lm2\tdeadbeef\ntree/recipe.lm2\t\ntree/tool-program.lm2\t0f0e0d0c\n"  # the lines by hand, by path
        expected = hashlib.sha256(text.encode("utf-8")).hexdigest()
        self.assertEqual(catalogue.tree_digest_of(pairs), expected)
        self.assertEqual(catalogue.tree_digest_of(list(reversed(pairs))), expected)
        self.assertEqual(catalogue.tree_digest_of([]), hashlib.sha256(b"").hexdigest())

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

    def test_a_database_of_this_format_made_before_walk_source_gets_the_table_on_its_next_write(self):
        path = catalogue.database(self.root)
        path.parent.mkdir(parents=True)
        old = sqlite3.connect(path)
        old.executescript(catalogue.SCHEMA + f"DROP TABLE walk_source; PRAGMA user_version = {catalogue.FORMAT};")  # format 4, no walk_source
        old.close()
        self.assertEqual(self.build("src/a.lm2")["nodes"], 5)  # the write adds the table this format gained later
        self.assertEqual(self.query(sql="SELECT count(*) AS n FROM walk_source")["items"], [{"n": 0}])

    def test_what_is_not_there_says_so(self):
        tools = GraphTools(self.root)
        self.assertEqual(tools.query_catalogue("definition", {"name": "x"})["execution"], "unavailable")
        self.assertEqual(tools.catalogue_build("src", phase="translate")["message"], catalogue.NEEDS_WALK)
        self.build("src/a.lm2")
        self.assertIn("C names", tools.query_catalogue("symbol", {"cName": "x"})["message"])
        for wrong in (tools.query_catalogue("ledger"), tools.query_catalogue("definition"), tools.query_catalogue(),
                      tools.catalogue_build("no/such/file.lm2")):
            self.assertEqual((wrong["execution"], wrong["result"]), ("unavailable", "notRun"), wrong)

    def test_build_calls_reads_the_q_c_e_and_r_rows_and_skips_the_lines_between_them(self):
        found = catalogue.parse_walk("\n".join([f"S\t1\t{crc32_by_table(b'')}\t0\tsrc/a.lm2", WALK]))  # only the keys the rows give: the walk's B lines (names) are not part of this test
        self.assertEqual((found["methods"], found["calls"], found["unknown"], found["end"]),
                         ([(1, "A\\ready"), (2, "A\\go"), (3, "B\\ready"), (4, "B\\step")],
                          [(1, 2), (1, 2), (1, 4), (3, 2), (2, 4)], [], [0, 0, 0, 4, 5]), found)
        self.write_tree()
        self.producer.walk_text = "\n".join([*WALK_ROWS, "E\tNo\\such", R_LINE, ""])
        answer = catalogue.build_calls(self.root, "tree", "A\\ready No\\such", runner=self.producer)
        self.assertEqual((answer["walked"], answer["methods"], answer["calls"], answer["unknownEntries"], answer["entries"]),
                         (True, 4, 5, ["No\\such"], ["A\\ready", "No\\such"]), answer)

    def test_a_walk_without_its_end_row_or_with_other_counts_is_an_error_and_stores_nothing(self):
        broken = {"no end row": [*WALK_ROWS, ""],
                  "end row of five fields": [*WALK_ROWS, "R\t0\t0\t4\t5", ""],
                  "methods counted as 3": [*WALK_ROWS, "R\t0\t0\t0\t3\t5", ""],
                  "calls counted as 6": [*WALK_ROWS, "R\t0\t0\t0\t4\t6", ""]}
        for name, lines in broken.items():
            with self.subTest(name):
                self.assertRaises(ValueError, catalogue.parse_walk, "\n".join(lines))
        self.write_tree()
        self.walk_pin()
        self.producer.walk_text = "\n".join(broken["methods counted as 3"])
        self.assertRaises(ValueError, catalogue.build_calls, self.root, "tree", "A\\ready", runner=self.producer)
        stored = self.query(sql="SELECT (SELECT count(*) FROM walk) AS walks, (SELECT count(*) FROM method) AS methods, "
                                "(SELECT count(*) FROM call) AS calls")
        self.assertEqual(stored["items"], [{"walks": 0, "methods": 0, "calls": 0}])
        self.assertIn("phase=static", self.query("callers", {"name": "go"})["message"])

    def test_the_same_tree_and_entry_give_the_same_walk_and_an_edit_of_a_source_of_the_tree_stores_it_again(self):
        self.write_tree()
        first = catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)
        self.assertTrue(first["walked"])
        self.assertEqual([Path(name).name for name in self.producer.walks[0][1:4]], ["recipe.lm2", "tree", "tool-program.lm2"])
        self.assertEqual(self.producer.walks[0][4:], ["A\\ready"])
        self.assertFalse(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])  # the same files: not run
        self.assertEqual(len(self.producer.walks), 1)
        self.write("tree/tests/probe.lm2", "edited\n")  # under tests/: no walk reads it, and no row S of it is printed
        self.assertFalse(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])
        self.assertEqual(len(self.producer.walks), 1)  # the producer is not run for it either
        self.write("tree/tool-program.lm2", "edited\n")  # a source of the walk: its file changed, so the producer runs
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])
        self.assertEqual(len(self.producer.walks), 2)
        self.assertTrue(catalogue.build_calls(self.root, "tree", "B\\ready", runner=self.producer)["walked"])  # another entry
        self.assertEqual(len(self.producer.walks), 3)

    def test_a_second_build_calls_with_the_same_rows_does_not_rewrite_the_walk(self):
        self.write_tree()
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])
        printed = [("tree/recipe.lm2", crc32_by_table(b"recipe\n")), ("tree/tool-program.lm2", crc32_by_table(b"program\n"))]
        self.assertEqual(self.query(sql="SELECT path, hash, length FROM walk_source ORDER BY path")["items"],
                         [{"path": printed[0][0], "hash": printed[0][1], "length": 7}, {"path": printed[1][0], "hash": printed[1][1], "length": 8}])
        self.assertEqual(self.query(sql="SELECT hash FROM walk")["items"], [{"hash": catalogue.tree_digest_of(printed)}])
        self.assertFalse(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])  # the same files: not run, not stored
        self.assertEqual(len(self.producer.walks), 1)  # the producer did not run
        self.write("tree/tool-program.lm2", "edited\n")  # its file changed: the producer runs and the walk is stored again
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])
        self.assertEqual(len(self.producer.walks), 2)
        self.assertEqual(self.query(sql="SELECT path FROM walk_source ORDER BY path")["items"],
                         [{"path": "tree/recipe.lm2"}, {"path": "tree/tool-program.lm2"}])

    def test_build_calls_takes_its_digest_from_the_rows_its_producer_printed_and_not_from_the_disk(self):
        self.write_tree()
        other = crc32_by_table(b"other")
        self.producer.walk_rows = [f"S\t1\t{other}\t5\t{self.root / 'tree/recipe.lm2'}"]  # the walk printed another hash for the recipe
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])
        self.assertEqual(self.query(sql="SELECT path, hash, length FROM walk_source")["items"],
                         [{"path": "tree/recipe.lm2", "hash": other, "length": 5}])
        self.assertEqual(self.query(sql="SELECT hash FROM walk")["items"], [{"hash": catalogue.tree_digest_of([("tree/recipe.lm2", other)])}])
        self.walk_pin()
        self.assertTrue(self.query("callers", {"name": "go"})["stale"])  # the disk holds other bytes now: the walk is stale

    def test_parse_walk_reads_the_rows_s_in_number_order_and_an_old_row_of_two_fields_gives_no_hash(self):
        digest = crc32_by_table(b"A:\n")
        self.assertRaises(ValueError, catalogue.parse_walk, WALK)  # a walk with no row S says nothing of its sources: refused
        found = catalogue.parse_walk("\n".join([f"S\t2\t{digest}\t3\tb.lm2", "S\t1\tsrc/a.lm2", *WALK_ROWS, R_LINE, ""]))
        self.assertEqual(found["sources"], [(1, None, None, "src/a.lm2"), (2, digest, 3, "b.lm2")])
        twice = "\n".join([f"S\t1\t{digest}\t3\ta.lm2", f"S\t1\t{digest}\t3\tb.lm2", R_LINE, ""])
        self.assertRaises(ValueError, catalogue.parse_walk, twice)  # a number is given once

    def test_callers_and_callees_match_whole_names_count_sites_page_and_say_when_stale(self):
        self.write_tree()
        catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)
        self.walk_pin()
        callers = self.query("callers", {"name": "go"})
        self.assertEqual((callers["execution"], callers["result"], callers["matched"], callers["stale"]),
                         ("completed", "passed", ["A\\go"], False), callers)
        self.assertEqual(callers["items"], [{"method": "A\\go", "caller": "A\\ready", "sites": 2},
                                            {"method": "A\\go", "caller": "B\\ready", "sites": 1}])
        # a name is a whole path or the tail of one: `ready` finds A\ready and B\ready, `A\ready` only its own, `ady` nothing
        self.assertEqual(self.query("callees", {"name": "ready"})["matched"], ["A\\ready", "B\\ready"])
        self.assertEqual(self.query("callees", {"name": "A\\ready"})["matched"], ["A\\ready"])
        for partial in ("ady", "eady", "A\\read"):
            with self.subTest(partial):
                answer = self.query("callees", {"name": partial})
                self.assertEqual((answer["matched"], answer["items"]), ([], []))
        ready = self.query("callees", {"name": "ready"})
        self.assertEqual(ready["items"], [{"method": "A\\ready", "callee": "A\\go", "sites": 2},
                                          {"method": "A\\ready", "callee": "B\\step", "sites": 1},
                                          {"method": "B\\ready", "callee": "A\\go", "sites": 1}])
        self.assertEqual([(item["caller"], item["sites"]) for item in self.query("callers", {"name": "step"})["items"]],
                         [("A\\go", 1), ("A\\ready", 1)])
        for name, method in (("callees", "step"), ("callers", "A\\ready")):  # a method with no call either way: an empty answer
            with self.subTest(name, method=method):
                answer = self.query(name, {"name": method})
                self.assertEqual((answer["execution"], answer["items"]), ("completed", []))
        page = self.query("callees", {"name": "ready"}, limit=2)
        self.assertEqual((len(page["items"]), page["offset"], page["nextOffset"]), (2, 0, 2))
        last = self.query("callees", {"name": "ready"}, offset=2, limit=2)
        self.assertEqual((last["items"], last["nextOffset"]), ([{"method": "B\\ready", "callee": "A\\go", "sites": 1}], None))
        middle = self.query("callees", {"name": "ready"}, offset=1, limit=1)
        self.assertEqual((middle["items"][0]["callee"], middle["nextOffset"]), ("B\\step", 2))
        self.assertIsNone(self.query("callees", {"name": "ready"}, limit=3)["nextOffset"])  # three rows in three: no page after
        self.write("tree/tool-program.lm2", "edited\n")  # the tree changed after the walk: the answer stands, and says so
        stale = self.query("callers", {"name": "go"})
        self.assertEqual((stale["stale"], len(stale["items"])), (True, 2))

    def test_callers_and_callees_are_unavailable_without_a_walk_and_under_another_pinned_sha(self):
        self.walk_pin()
        self.assertEqual(self.query("callers", {"name": "go"})["execution"], "unavailable")  # no catalogue at all
        self.build("src/a.lm2")  # the rows of the files, and still no walk
        self.write_tree()
        for name in ("callers", "callees"):
            with self.subTest(name):
                answer = self.query(name, {"name": "go"})
                self.assertEqual((answer["execution"], answer["result"]), ("unavailable", "notRun"))
                self.assertIn("phase=static", answer["message"])
        catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)
        self.assertEqual(self.query("callers", {"name": "go"})["execution"], "completed")
        self.walk_pin("q" * 64)  # the calls producer pinned now is another one than the walk's
        for name in ("callers", "callees"):
            with self.subTest(name + " under another pin"):
                answer = self.query(name, {"name": "go"})
                self.assertEqual((answer["execution"], answer["result"]), ("unavailable", "notRun"))
                self.assertIn("phase=static", answer["message"])

    def test_the_static_phase_returns_the_walk_and_the_other_phases_refuse_an_entry(self):
        self.write_tree()
        tools = GraphTools(self.root)
        answer = tools.catalogue_build("src", phase="static", entry="A\\ready", tree_root="tree")
        self.assertEqual((answer["execution"], answer["result"]), ("completed", "passed"), answer)
        walk = answer["walk"]
        self.assertEqual((walk["tree"], walk["entries"], walk["walked"], walk["methods"], walk["calls"]),
                         ("tree", ["A\\ready"], True, 4, 5), walk)
        self.walk_pin()
        self.assertEqual([item["sites"] for item in tools.query_catalogue("callers", {"name": "go"})["items"]], [2, 1])
        runs = (len(self.producer.files), len(self.producer.walks))
        for phase, entry in (("syntax", "A\\ready"), ("translate", "A\\ready"), ("translate", "")):
            with self.subTest(phase, entry=entry):
                refused = tools.catalogue_build("src", phase=phase, entry=entry, tree_root="tree")
                self.assertEqual((refused["execution"], refused["result"], refused["message"]),
                                 ("unavailable", "notRun", catalogue.NEEDS_WALK), refused)
        self.assertEqual((len(self.producer.files), len(self.producer.walks)), runs)  # no producer ran for them

    def test_a_source_added_under_a_walked_folder_makes_the_walk_stale_and_the_producer_runs_again(self):
        self.write_tree()
        self.write("tree/kernel/a.lm2", "A\n")
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])
        self.assertFalse(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])  # the same files: not run
        self.assertEqual(len(self.producer.walks), 1)
        self.write("tree/kernel/b.lm2", "B\n")  # a new source of the walked folder
        self.walk_pin()
        self.assertTrue(self.query("callers", {"name": "go"})["stale"])  # the walk's inputs changed: stale, whatever the rows say
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])  # the producer runs again
        self.assertEqual(len(self.producer.walks), 2)

    def test_an_edited_recipe_makes_the_walk_stale_and_the_producer_runs_again(self):
        self.write_tree()
        self.producer.walk_reads = [str(self.root / "tree/tool-program.lm2")]  # the recipe is an input of the walk, no row S of it
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])
        self.write("tree/recipe.lm2", "recipe with another component\n")
        self.walk_pin()
        self.assertTrue(self.query("callers", {"name": "go"})["stale"])
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])
        self.assertEqual(len(self.producer.walks), 2)

    def test_a_walk_that_printed_no_row_s_is_refused_and_stores_nothing(self):
        self.write_tree()
        self.producer.walk_rows = []
        self.assertRaises(ValueError, catalogue.build_calls, self.root, "tree", "A\\ready", runner=self.producer)
        self.assertEqual(self.query(sql="SELECT count(*) AS n FROM walk")["items"], [{"n": 0}])

    def test_a_relative_path_in_a_row_s_is_refused(self):
        self.write_tree()
        self.producer.walk_rows = ["S\t1\t00000000\t0\ttree/tool-program.lm2"]
        self.assertRaises(ValueError, catalogue.build_calls, self.root, "tree", "A\\ready", runner=self.producer)
        self.assertEqual(self.query(sql="SELECT count(*) AS n FROM walk")["items"], [{"n": 0}])

    def test_the_rows_s_of_a_walk_are_numbered_from_one(self):
        self.assertRaises(ValueError, catalogue.parse_walk, "\n".join([f"S\t2\t{'0' * 8}\t0\tb.lm2", WALK]))

    def test_a_walk_the_producer_ran_again_is_stored_again_and_its_listing_follows_the_tree(self):
        self.write_tree()
        self.producer.walk_reads = [str(self.root / "tree/tool-program.lm2")]  # the walk reads the program here, and no other source
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])
        self.write("tree/kernel/new.lm2", "N\n")  # a file of the tree the walk does not read in this run
        self.assertTrue(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])  # the producer ran: stored again
        self.assertEqual(self.query(sql="SELECT path FROM walk_listing ORDER BY path")["items"],
                         [{"path": "tree/kernel/new.lm2"}, {"path": "tree/tool-program.lm2"}])
        self.assertFalse(catalogue.build_calls(self.root, "tree", "A\\ready", runner=self.producer)["walked"])  # the same files: not run
        self.assertEqual(len(self.producer.walks), 2)


def program_cells(body):
    """The cells of one file: the module M holds the Structure H, which holds the field e and the group G of the method m (its cells
    are `body`), and the field f of M itself."""
    return ("frame", "M", [("frame", "H", [("record", "e", []), ("frame", "G", [("record", "x", []), ("frame", "m", body)])]),
                           ("record", "f", [])])


def flatten(tree):
    """The rows of CELLS for one tree of cells (kind, name, children), numbered in the order of the source."""
    rows = []

    def add(cell, parent, index):
        number = len(rows) + 1
        rows.append((number, parent, index, cell[0], number, 0, cell[1], "", ""))
        for at, below in enumerate(cell[2]):
            add(below, number, at)

    add(tree, 0, 0)
    return rows


def walk_text(*rows):
    """The text of a walk of the method M\\H\\G\\m: the rows between its Q row and its R row, which counts one method and no call."""
    return "\n".join(["Q\t1\tM\\H\\G\\m", *rows, "R\t0\t0\t0\t1\t0", ""])


METHOD = ("M", "H", "G", "m")  # the path of the method; every reference below is its path plus the names of its cells
# The body of m: its local t; uses of x (the input of G), t, e (a field of H) and f (the field of M); the path x\t; the named argument
# x := t of a call put; and the assignment t := x among the statements.
BODY = [("record", "t", []), ("frame", "use", [("atom", "x", [])]), ("frame", "use", [("atom", "t", [])]),
        ("frame", "use", [("atom", "e", [])]), ("frame", "use", [("atom", "f", [])]),
        ("frame", "use", [("frame", "\\", [("atom", "x", []), ("atom", "t", [])])]),
        ("frame", "put", [("group", "", [("frame", ":=", [("atom", "x", []), ("atom", "t", [])])])]),
        ("frame", ":=", [("atom", "t", []), ("atom", "x", [])])]
# The entries of the B row after `B|M|G|m|`: name|1|level|place. Level 1 is the method's group G, 2 a Structure further out (H, the module M
# too: in the one graph a module has a parent, the root), 3 the root itself (a Structure with no parent, walk.lm2), 4 a local. The place is
# the number of the cell in its Structure.
BINDINGS = "x|1|1|0;t|1|4|0;e|1|2|0;f|1|2|1"

class ReferenceResolution(unittest.TestCase):
    """Which references of `references` the last walk resolves (class Walked), with the kind of the declaration they name. The fixture
    of CatalogueCase is shared, not its tests: a subclass would run those again."""

    setUp, write, build, query = CatalogueCase.setUp, CatalogueCase.write, CatalogueCase.build, CatalogueCase.query
    write_tree, walk_pin = CatalogueCase.write_tree, CatalogueCase.walk_pin

    def program(self, body=BODY, bindings=BINDINGS):
        """The cells of `body` in every file of the tree, and the walk of the method M\\H\\G\\m with the binding row `bindings`."""
        patch = mock.patch(f"{__name__}.CELLS", flatten(program_cells(body)))
        patch.start()
        self.addCleanup(patch.stop)
        self.write_tree()
        self.build("tree")
        self.producer.walk_text = walk_text(f"B|M|G|m|{bindings}")
        catalogue.build_calls(self.root, "tree", "M\\H\\G\\m", runner=self.producer)
        self.walk_pin()

    def references(self, name, file="tree/tool-program.lm2"):
        """The atoms that spell `name` in `file`, by their path: (resolved, kind of the declaration, path of the declaration)."""
        answer = self.query("references", {"name": name, "file": file})
        self.assertEqual(answer["result"], "passed", answer)
        found = {}
        for item in answer["items"]:
            declared = item.get("declaration", {})
            found[tuple(item["path"])] = (item["resolved"], declared.get("level"), tuple(declared.get("path", ())))
        return found

    # requirement (a): the kinds of the resolved references
    def test_a_reference_to_the_input_resolves_with_the_kind_level_input(self):
        self.program()
        self.assertEqual(self.references("x")[METHOD + ("use", "x")], (True, "input", ("M", "H", "G", "x")))

    def test_a_reference_to_the_local_resolves_with_the_kind_local(self):
        self.program()
        self.assertEqual(self.references("t")[METHOD + ("use", "t")], (True, "local", METHOD + ("t",)))

    def test_a_reference_to_the_module_field_resolves_with_the_kind_group(self):
        self.program()
        self.assertEqual(self.references("f")[METHOD + ("use", "f")], (True, "group", ("M", "f")))

    def test_a_place_of_the_root_is_not_resolved(self):
        # the root of the one graph is no cell of a file: a number in it says nothing about the file's cells
        self.program(bindings="x|1|1|0;f|1|3|1")
        self.assertEqual(self.references("f")[METHOD + ("use", "f")], (False, None, ()))
        self.assertTrue(self.references("x")[METHOD + ("use", "x")][0])

    def test_a_field_of_a_structure_between_the_module_and_the_group_resolves_with_the_kind_group(self):
        self.program()
        self.assertEqual(self.references("e")[METHOD + ("use", "e")], (True, "group", ("M", "H", "e")))

    # requirement (b): the references that are not resolved, each next to a control that is
    def test_a_later_step_of_a_path_is_not_resolved(self):
        self.program()
        self.assertEqual(self.references("t")[METHOD + ("use", "\\", "t")], (False, None, ()))  # the step t of x\t
        self.assertTrue(self.references("x")[METHOD + ("use", "\\", "x")][0])  # the first step x is a reference
        self.assertTrue(self.references("t")[METHOD + ("use", "t")][0])  # t outside a path

    def test_the_label_of_a_named_argument_is_not_resolved_but_an_assignment_among_the_statements_is(self):
        self.program()
        xs, ts = self.references("x"), self.references("t")
        self.assertEqual(xs[METHOD + ("put", "(group)", ":=", "x")], (False, None, ()))  # the label x of put (x := t)
        self.assertEqual(ts[METHOD + ("put", "(group)", ":=", "t")], (True, "local", METHOD + ("t",)))  # the value t of that argument
        self.assertEqual(ts[METHOD + (":=", "t")], (True, "local", METHOD + ("t",)))  # the target of t := x among the statements
        self.assertTrue(xs[METHOD + (":=", "x")][0])  # the value x of that assignment

    def test_a_name_with_two_answers_in_the_binding_table_is_not_resolved(self):
        self.program(bindings=BINDINGS + ";t|1|4|1")  # the walk gives t two places
        self.assertEqual(self.references("t")[METHOD + ("use", "t")], (False, None, ()))
        self.assertTrue(self.references("x")[METHOD + ("use", "x")][0])  # the other names of the walk still resolve

    def test_two_locals_of_one_name_in_different_blocks_are_not_resolved(self):
        blocks = [("frame", "if", [("group", "", [("record", "t", [])])]), ("frame", "if", [("group", "", [("record", "t", [])])]),
                  ("frame", "if", [("group", "", [("record", "s", [])])])]
        uses = [("frame", "use", [("atom", "t", [])]), ("frame", "use", [("atom", "s", [])])]
        self.program(blocks + uses, bindings="x|1|1|0;t|1|4|0;s|1|4|0;e|1|2|0;f|1|3|1")
        self.assertEqual(self.references("t")[METHOD + ("use", "t")], (False, None, ()))
        self.assertEqual(self.references("s")[METHOD + ("use", "s")], (True, "local", METHOD + ("if", "(group)", "s")))  # one local does

    def test_an_edit_of_a_file_of_the_tree_makes_its_references_unresolved(self):
        self.program()
        before = self.references("x")
        self.assertTrue(before[METHOD + ("use", "x")][0])  # resolved while the tree is as the walk read it
        self.write("tree/recipe.lm2", "recipe, edited\n")  # another file of the tree: tool-program.lm2 is as it was
        self.assertEqual(self.references("x"), {path: (False, None, ()) for path in before})

    def test_a_file_in_the_tree_tests_folder_is_not_resolved(self):
        self.program()
        paths = [METHOD + ("use", "t"), METHOD + ("use", "\\", "t"), METHOD + ("put", "(group)", ":=", "t"), METHOD + (":=", "t")]
        self.assertEqual(self.references("t", file="tree/tests/probe.lm2"), {path: (False, None, ()) for path in paths})
        self.assertTrue(self.references("t")[METHOD + ("use", "t")][0])  # the same cells in a file of the tree resolve

    # requirement (c): the rows of the B entries that parse_walk takes
    def test_parse_walk_takes_a_b_row_of_four_fields(self):
        self.assertEqual(catalogue.parse_walk(S_ROW + "\n" + walk_text("B|M|G|m|x|1|1|0"))["names"], {("M", "G", "m", "x", 1, 0)})

    def test_parse_walk_refuses_a_b_row_of_three_fields(self):
        # the walk writes three fields for a step of a path (walk.lm2:8411-8416, called with place 5 at :8626 and :8637)
        self.assertEqual(catalogue.parse_walk(S_ROW + "\n" + walk_text("B|M|G|m|t|1|5", "B|M|G|m|x|1|1"))["names"], set())

    def test_parse_walk_refuses_a_place_of_2_to_the_31_or_more(self):
        self.assertEqual(catalogue.parse_walk(S_ROW + "\n" + walk_text(f"B|M|G|m|x|1|1|{2 ** 31}"))["names"], set())
        self.assertEqual(catalogue.parse_walk(S_ROW + "\n" + walk_text(f"B|M|G|m|x|1|1|{2 ** 31 - 1}"))["names"], {("M", "G", "m", "x", 1, 2 ** 31 - 1)})


if __name__ == "__main__":
    unittest.main()
