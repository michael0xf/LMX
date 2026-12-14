"""Written TYPE-head grouping in the existing C layout receiver."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import analyze
from numeric import NumericABI
from syntax import BootstrapError

ABI = NumericABI.for_model("lp64")


def read(source, path="layout-probe.lm2"):
    return analyze([(path, source)], abi=ABI, target_os="linux")


class M1CLayout(unittest.TestCase):
    def test_real_registry_preserves_grouped_fields_and_written_owners(self):
        path = Path(__file__).resolve().parents[2] / "kernel-3" / "kernel" / "layout.lm2"
        program = read(path.read_text(encoding="utf-8"), str(path))
        fields = program.c_layouts["KernelTypeFields"].fields
        self.assertEqual([field.name for field in fields[:7]],
                         ["family", "bytes", "alignment", "target", "axes", "requirements", "numeric"])
        byte_count, alignment = fields[1:3]
        self.assertIs(byte_count.occurrence.owner, alignment.occurrence.owner)
        self.assertEqual((byte_count.occurrence.ordinal, alignment.occurrence.ordinal), (0, 1))
        self.assertEqual((byte_count.type.kind, alignment.type.kind), ("pointer", "pointer"))
        self.assertEqual((byte_count.type.target.name, alignment.type.target.name), ("size_t", "size_t"))
        self.assertIs(program.fields_by_occurrence[(id(byte_count.occurrence.owner), 0)], byte_count)
        self.assertIs(program.fields_by_occurrence[(id(byte_count.occurrence.owner), 1)], alignment)
        roots = program.c_layouts["KernelRootFields"].fields
        self.assertEqual([field.name for field in roots[:4]], ["meta", "size", "pointer", "structure"])
        self.assertIs(roots[0].occurrence.owner, roots[1].occurrence.owner)
        self.assertIsNot(roots[0].node, roots[1].node)

    def test_c_layout_rejects_duplicate_and_initializer(self):
        duplicate = "layout:\n    R:\n        int: a b\n        int: a\nend: layout\nsys\\c\\layout:\n"
        initialized = "layout:\n    R:\n        int: a b := 1\nend: layout\nsys\\c\\layout:\n"
        with self.assertRaisesRegex(BootstrapError, "duplicate C field"):
            read(duplicate)
        with self.assertRaisesRegex(BootstrapError, "without an initializer"):
            read(initialized)


if __name__ == "__main__":
    unittest.main()
