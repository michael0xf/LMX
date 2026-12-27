"""Run against the SDK or set LMX_TEST_LIBRARY to an absolute ABI 1 library path.

PYTHONPATH=lmx-dev/libraries/api/python LMX_TEST_LIBRARY=/path/to/liblmx.so \
    python3 -B -m unittest discover -s lmx-dev/libraries/api/python/tests
"""

import ctypes as C
import os
import unittest
from contextlib import ExitStack
from pathlib import Path

import lmx
from lmx import _abi

LIBRARY = os.environ.get("LMX_TEST_LIBRARY")
LONG_MAX = (1 << (8 * C.sizeof(C.c_long) - 1)) - 1


class BindingsTest(unittest.TestCase):
    def test_load(self):
        with self.assertRaises(ValueError):
            lmx.Context("liblmx.so")
        with self.assertRaises(FileNotFoundError):
            lmx.Context(Path(__file__).resolve().with_name("absent-library"))
        lib = _abi.load(LIBRARY)
        self.assertIs(lib, _abi.load(LIBRARY))
        self.assertEqual(lib.lmx_abi(), 1)
        self.assertFalse(lib.lmx_open(2))
        self.assertEqual(len(_abi._SIGNATURES), 31)
        for name, (result, *args) in _abi._SIGNATURES.items():
            self.assertIs(getattr(lib, name).restype, result)
            self.assertEqual(getattr(lib, name).argtypes, args)


class DocumentTest(unittest.TestCase):
    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        self.c = stack.enter_context(lmx.Context(LIBRARY))

    def test_counter(self):
        with self.c.read(b"count: 0\n") as doc:
            self.assertIsInstance(doc, lmx.Document)
            with doc.field("count") as field:
                self.assertEqual(field.kind, lmx.Kind.STRUCT)
                self.assertEqual(field.as_long(), 0)
                self.assertIsNone(field.key(0))
                self.assertEqual(field[0], 0)
            doc["count"] += 1
            data = doc.dump_bytes()
            self.assertEqual(data, doc.dumps().encode("utf-8"))
        with self.c.read(data) as again:
            self.assertEqual(again["count"], 1)

    def test_long_limits(self):
        with self.c.read(f"n: {LONG_MAX}\n") as doc:
            self.assertEqual(doc["n"], LONG_MAX)
            with self.assertRaises(OverflowError):
                doc["n"] += 1
            self.assertEqual(doc["n"], LONG_MAX)
            with self.assertRaises(OverflowError):
                self.c.value(-LONG_MAX - 2)
            for number in (-LONG_MAX - 1, LONG_MAX):
                doc["n"] = number
                self.assertEqual(doc["n"], number)
                with self.c.value(number) as value:
                    self.assertEqual(value.as_long(), number)
            if C.sizeof(C.c_long) == 8:
                with doc.field("n") as value, self.assertRaises(OverflowError):
                    value.as_double()

    def test_scalars(self):
        for data, kind in [
            (None, lmx.Kind.NULL), (False, lmx.Kind.BOOL), (True, lmx.Kind.BOOL),
            (0, lmx.Kind.INTEGER), (2.5, lmx.Kind.REAL),
            ("Север\0Юг", lmx.Kind.TEXT), ("", lmx.Kind.TEXT),
            (b"\xff\0ab\0", lmx.Kind.BYTES), (b"", lmx.Kind.BYTES),
        ]:
            with self.subTest(data=data):
                with self.c.value(data) as value:
                    self.assertEqual(value.kind, kind)
                    result = value.scalar()
                self.assertIs(type(result), type(data))
                self.assertEqual(result, data)

    def test_empty_text_structure_and_missing(self):
        with self.c.read('empty:\ntext: ""\ncity: "Москва"\n') as doc:
            with doc["empty"] as empty:
                self.assertEqual(empty.kind, lmx.Kind.STRUCT)
                self.assertEqual(len(empty), 0)
            self.assertEqual(doc["text"], "")
            self.assertEqual(doc["city"], "Москва")
            with self.assertRaises(KeyError) as caught:
                doc["absent"]
            self.assertEqual(caught.exception.code, lmx.Status.NOT_FOUND)
            with self.assertRaises(ValueError):
                doc.field("city\0other")
            with self.assertRaises(KeyError):
                doc.nth("city\0other", 0)
            doc["city"] = "Казань"
            with self.c.read(doc.dump_bytes()) as again:
                self.assertEqual(again["city"], "Казань")

    def test_duplicates(self):
        with self.c.read("tag: 1\ntag: 2\n") as doc:
            self.assertEqual(list(doc.items()), [("tag", 1), ("tag", 2)])
            self.assertEqual(doc.to_dict(duplicates="first"), {"tag": 1})
            self.assertEqual(doc.to_dict(duplicates="last"), {"tag": 2})
            with self.assertRaises(lmx.AmbiguousError):
                doc.to_dict()
            with self.assertRaises(lmx.AmbiguousError):
                doc["tag"]
            with self.assertRaises(lmx.AmbiguousError):
                doc["tag"] = 3
            with doc.nth("tag", 1) as second:
                self.assertEqual(second.as_long(), 2)
            with self.assertRaises(KeyError):
                doc.nth("tag", 2)
            with self.assertRaises(OverflowError):
                doc.at(2)

    def test_append_erase_and_exact_keys(self):
        with self.c.new() as doc:
            doc.append(1, "отдел.2")
            doc.append(2, "a\\b")
            doc.append(3, "отдел.2")
            self.assertEqual(doc["a\\b"], 2)
            with doc.nth("отдел.2", 1) as value:
                self.assertEqual(value.as_long(), 3)
            doc.erase(0)
            self.assertEqual(doc["отдел.2"], 3)
            self.assertEqual(len(doc), 2)

    def test_data_does_not_evaluate(self):
        with self.c.read('count: 0 1\nnumber: "42"\ncall: missing(17)\nexpression: x + y\n') as doc:
            for name in ("count", "number", "call", "expression"):
                with doc.field(name) as field, self.assertRaises(TypeError) as caught:
                    field.as_long()
                self.assertEqual(caught.exception.code, lmx.Status.TYPE)
            with doc["call"] as call, call.field("missing") as argument:
                self.assertEqual(argument.as_long(), 17)
            with doc["expression"] as expression, expression.at(0) as operator:
                self.assertEqual(len(operator), 2)
            self.assertEqual(doc["number"], "42")

    def test_diagnostic_outlives_error(self):
        with self.assertRaises(lmx.ParseError) as caught:
            self.c.read(b"count: (\n")
        with self.c.read("valid: 1\n") as parsed:
            self.assertEqual(parsed["valid"], 1)
        error = caught.exception
        self.assertEqual(error.code, lmx.Status.PARSE)
        self.assertEqual(error.diagnostic["code"], error.code)
        self.assertTrue(error.diagnostic["message"])
        self.assertTrue(error.diagnostic["operation"])
        self.assertGreaterEqual(error.diagnostic["line"], 1)
        self.assertGreaterEqual(error.diagnostic["column"], 1)
        self.assertGreaterEqual(error.diagnostic["offset"], 0)

    def test_ownership(self):
        with self.c.read("count: 7\n") as doc:
            field = doc.field("count")
        with self.assertRaises(lmx.BusyError):
            self.c.close()
        self.assertEqual(field.as_long(), 7)
        field.close()
        field.close()
        with self.assertRaises(ValueError):
            field.as_long()
        with self.assertRaises(TypeError):
            self.c.value({"a": 1, "bad": object()})
        self.c.close()
        self.c.close()
        with self.assertRaises(ValueError):
            self.c.read("count: 1\n")

    def test_cleanup_on_exception(self):
        with self.assertRaises(LookupError), self.c:
            doc = self.c.read("n: 2\n")
            field = doc.field("n")
            raise LookupError
        self.assertTrue(self.c.closed)
        self.assertTrue(doc.closed)
        self.assertTrue(field.closed)


if __name__ == "__main__":
    unittest.main()
