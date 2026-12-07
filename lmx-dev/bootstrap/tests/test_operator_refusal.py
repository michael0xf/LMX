"""H17: a documented operator the bootstrap does not implement is refused by its path, like copy.

The refusal is "<path> is outside the bootstrap subset"; the message must not blame an unknown name. One test per row
of the H15 operator inventory (lmx-dev/redesign/haiku/operators-inventory/REPORT.md, rows 10, 11 and 13-32).
"""

import re
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import analyze  # noqa: E402
from syntax import BootstrapError  # noqa: E402
from numeric import NumericABI

ABI = NumericABI.for_model("lp64")


TEMPLATE = "probe:\n    run:\n        {form}\n"

ROWS = (
    ("parent", r"@: p parent(probe)"),
    ("moveField", r"moveField(@probe probe)"),
    ("sys\\priority", r'int: n sys\priority("+")'),
    ("sys\\name", r"[]char: name sys\name(probe)"),
    ("sys\\typeof", r"@: t sys\typeof(probe)"),
    ("sys\\descriptor", r"@: d sys\descriptor(probe)"),
    ("sys\\storage", r"@: s sys\storage(probe)"),
    ("sys\\native", r"@: n sys\native(probe)"),
    ("sys\\capacity", r"size_t: c sys\capacity(probe)"),
    ("sys\\reserve", r"sys\reserve(probe 4)"),
    ("sys\\resize", r"sys\resize(probe 4)"),
    ("sys\\indexof", r"size_t: i sys\indexof(probe probe)"),
    ("sys\\changeParent", r"sys\changeParent(@probe @probe)"),
    ("sys\\assert", r"sys\assert(1)"),
    ("sys\\eval", r"sys\eval(probe)"),
    ("sys\\toLmx", r"[]char: text sys\toLmx(@probe)"),
    ("sys\\fromLmx", r'@: g sys\fromLmx("int: x 1")'),
    ("sys\\check", r"sys\check(@probe)"),
    ("sys\\checkL3", r"sys\checkL3(@probe)"),
    ("sys\\translate", r"@: t sys\translate(@probe)"),
    ("sys\\compile", r"sys\compile(@probe)"),
    ("sys\\endturn", r"sys\endturn()"),
)


class OperatorRefusals(unittest.TestCase):
    """Each generated test below is one row: the same probe shape, one operator per test."""


def _refusal_test(path: str, form: str):
    def test(self):
        with self.assertRaises(BootstrapError) as caught:
            analyze([("probe.lm2", TEMPLATE.format(form=form))], abi=ABI, entry="probe\\run", target_os="linux")
        self.assertEqual(caught.exception.message, path + " is outside the bootstrap subset")
        self.assertNotIn("unknown name", caught.exception.message)
    return test


for _path, _form in ROWS:
    setattr(OperatorRefusals, "test_" + re.sub(r"\W", "_", _path), _refusal_test(_path, _form))


if __name__ == "__main__":
    unittest.main()
