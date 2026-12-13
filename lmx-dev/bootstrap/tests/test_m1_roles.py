"""CODE role around a written vertical TYPE head, without compiler execution."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model import analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError

ABI = NumericABI.for_model("lp64")


class M1Roles(unittest.TestCase):
    def test_unreached_method_with_vertical_type_head_is_still_code(self):
        source = ("P:\n    return: int\n    run:\n        return: 0\n"
                  "    arrays:\n        return: int\n        create:\n"
                  "            if: 1\n                return: 1\n"
                  "            int:\n                a := 1\n                b := 2\n"
                  "            return: a + b\n"
                  "    caller:\n        return: arrays\\create()\n")
        program = analyze([("role.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        target = resolve(program.roots[0], "P\\arrays\\create", program)
        self.assertTrue(target.is_method)
        self.assertIn(target, program.code_only)
        head = target.node.children[1]
        self.assertEqual([field.name for field in program.code_fields(head)], ["a", "b"])

    def test_unreached_code_cannot_call_a_data_only_structure(self):
        source = ("P:\n    return: int\n    run:\n        return: 0\n"
                  "    data:\n        int: x := 1\n"
                  "    caller:\n        return: data()\n")
        with self.assertRaisesRegex(BootstrapError, "unreached CODE block names a block that is not a method"):
            analyze([("role.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")

    def test_code_with_bare_vertical_fields_and_return_stays_code(self):
        source = ("P:\n    return: int\n    run:\n        return: 0\n"
                  "    owner:\n        return: int\n        create:\n"
                  "            int:\n                a\n                b\n"
                  "            a := 1\n            b := 2\n            return: a + b\n"
                  "    caller:\n        return: owner\\create()\n")
        program = analyze([("role.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        target = resolve(program.roots[0], "P\\owner\\create", program)
        self.assertTrue(target.is_method)
        self.assertEqual([field.name for field in program.code_fields(target.node.children[0])], ["a", "b"])
        self.assertEqual([field.init for field in program.code_fields(target.node.children[0])], [None, None])

    def test_namespace_with_child_method_remains_data(self):
        source = ("P:\n    return: int\n    run:\n        return: 0\n"
                  "    namespace:\n        return: int\n        child:\n            return: 7\n")
        program = analyze([("role.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        namespace = resolve(program.roots[0], "P\\namespace", program)
        self.assertFalse(namespace.is_method)
        self.assertTrue(resolve(program.roots[0], "P\\namespace\\child", program).is_method)


if __name__ == "__main__":
    unittest.main()
