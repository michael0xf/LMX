"""Canonical record admission for bound K2 TYPE heads."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import Type, analyze
from numeric import NumericABI
from requirements import Requirements
from syntax import BootstrapError


def model(source):
    return analyze([("record_requirements.lm2", source)], abi=NumericABI.for_model("lp64"))


def record(scope):
    return Type("record", "\\".join(scope.path), scope)


class BoundRecordRequirements(unittest.TestCase):
    def test_grouped_callback_fields_share_the_same_named_requirement(self):
        program = model(r"""P:
    Parameters:
        int: x
        return: int
        add:
            return: x
        remove:
            return: x
    Callback :: @Parameters
    Grouped:
        @Callback: add := @Parameters\add, remove := @Parameters\remove
    Separate:
        @Callback: remove := @Parameters\remove
        @Callback: add := @Parameters\add
""")
        groups = program.roots[0].children
        grouped = groups["Grouped"]
        separate = groups["Separate"]
        source_fields = tuple(grouped.fields.values())
        self.assertEqual(len(grouped.statements), 1)
        self.assertEqual([field.occurrence.ordinal for field in source_fields], [0, 1])

        requirements = Requirements(program)
        self.assertEqual(requirements.index(record(grouped)), requirements.index(record(separate)))
        self.assertEqual(tuple(grouped.fields.values()), source_fields)
        self.assertTrue(all(field.scope is grouped for field in source_fields))

    def test_mixed_write_is_not_a_plain_field_model(self):
        program = model("""P:
    Mixed:
        int: x := 1
        int: x := 3, y := 2
""")
        scope = program.roots[0].children["Mixed"]
        self.assertEqual(set(scope.fields), {"x", "y"})
        self.assertEqual(len(scope.statements), len(scope.fields))
        self.assertEqual(len(program.data_head_writes), 1)
        requirements = Requirements(program)
        with self.assertRaisesRegex(BootstrapError, "plain field model"):
            requirements.index(record(scope))


if __name__ == "__main__":
    unittest.main()
