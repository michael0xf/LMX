"""The graph tables are `.long` data in __asm__, and their bytes in the object are exactly the words written in the C text."""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import tempfile
import unittest

TESTS = Path(__file__).resolve().parent
import sys  # noqa: E402
sys.path.insert(0, str(TESTS.parent))
sys.path.insert(0, str(TESTS))

import graph  # noqa: E402
import check_graph_data  # noqa: E402

SAMPLE = [("segment", 0), ("slot", 0), ("structure", 0, 1), ("word", 3), ("value", 1, 0), ("absent", 2),
          ("name", 4), ("array", 0, 5), ("string_pointer", 1, 2, 3), ("comment", 0), ("document_comment", 1),
          ("scope", 2)]
COMPILER = shutil.which("gcc") or shutil.which("cc")
BINUTILS = shutil.which("objdump") and shutil.which("objcopy")


def c_file(*tables: str) -> str:
    return "\n".join(tables) + "\n"


class TableTextTests(unittest.TestCase):
    def test_the_text_holds_exactly_the_words_in_order(self):
        text = graph._words("lm_sample_code", SAMPLE)
        tables = check_graph_data.tables_in(c_file(text))
        self.assertEqual(tables, {"lm_sample_code": (graph._encoded(SAMPLE), len(graph._encoded(SAMPLE)))})

    def test_an_empty_table_is_one_zero_with_count_zero(self):
        text = graph._words("lm_empty_code", [])
        tables = check_graph_data.tables_in(c_file(text))
        self.assertEqual(tables, {"lm_empty_code": ([0], 0)})

    def test_the_declaration_and_the_block_are_both_present_once(self):
        text = graph._words("lm_sample_code", SAMPLE)
        self.assertEqual(text.count("__asm__("), 1)
        self.assertIn("extern const uint32_t lm_sample_code[];", text)
        self.assertIn(f"static const size_t lm_sample_code_count = {len(graph._encoded(SAMPLE))};", text)


@unittest.skipUnless(COMPILER and BINUTILS, "C compiler and binutils unavailable")
class ObjectBytesTests(unittest.TestCase):
    def write(self, directory: Path, text: str) -> Path:
        path = directory / "tables.c"
        path.write_text(c_file("#include <stddef.h>", "#include <stdint.h>", text, "int main(void) { return 0; }"),
                        encoding="utf-8",
                        newline="\n")
        return path

    def test_the_object_bytes_equal_the_words(self):
        with tempfile.TemporaryDirectory(prefix="lmx-graph-data-") as directory:
            path = self.write(Path(directory), graph._words("lm_sample_code", SAMPLE))
            report = check_graph_data.check(path, COMPILER)
        self.assertEqual(report["result"], "passed", report)
        self.assertTrue(report["tables"]["lm_sample_code"]["equal"])

    def test_a_word_that_does_not_fit_32_bits_is_refused(self):
        # .long keeps the low 32 bits: the object would not hold the word the text states
        text = graph._words("lm_sample_code", SAMPLE).replace(".long 0, ", ".long 4294967296, ", 1)
        with tempfile.TemporaryDirectory(prefix="lmx-graph-data-") as directory:
            path = self.write(Path(directory), text)
            report = check_graph_data.check(path, COMPILER)
        self.assertEqual(report["result"], "failed", report)
        self.assertFalse(report["tables"]["lm_sample_code"]["equal"])

    def test_a_count_that_disagrees_with_the_table_is_an_error(self):
        text = graph._words("lm_sample_code", SAMPLE).replace(f"_count = {len(graph._encoded(SAMPLE))};", "_count = 3;")
        with tempfile.TemporaryDirectory(prefix="lmx-graph-data-") as directory:
            path = self.write(Path(directory), text)
            with self.assertRaises(ValueError):
                check_graph_data.check(path, COMPILER)


if __name__ == "__main__":
    unittest.main()
