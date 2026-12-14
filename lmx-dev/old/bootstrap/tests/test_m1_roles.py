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
    def test_bare_fields_under_primitive_receiver_remain_data(self):
        source = ("P:\n    source:\n        int:\n            source\n"
                  "    values:\n        int:\n            x\n            y\n"
                  "    measure:\n        long:\n            count\n")
        program = analyze([("role.lm2", source)], abi=ABI, target_os="linux")
        scopes = {scope.path: scope for scope in program.scopes}
        source_scope = scopes[("P", "source", "int")]
        values_scope = scopes[("P", "values", "int")]
        self.assertFalse(scopes[("P", "source")].is_method)
        self.assertFalse(source_scope.is_method)
        self.assertFalse(values_scope.is_method)
        self.assertEqual(list(source_scope.fields), ["source"])
        self.assertEqual(list(values_scope.fields), ["x", "y"])
        self.assertEqual([field.init for field in values_scope.fields.values()], [None, None])
        self.assertFalse(scopes[("P", "measure", "long")].is_method)
        self.assertEqual(list(scopes[("P", "measure", "long")].fields), ["count"])

    def test_bare_statement_outside_primitive_head_keeps_code_role(self):
        source = ("P:\n    return: int\n    run:\n        return: 0\n"
                  "    touch:\n        return: 1\n    actor:\n        touch\n")
        program = analyze([("role.lm2", source)], abi=ABI, target_os="linux", entry="P\\run")
        actor = resolve(program.roots[0], "P\\actor", program)
        self.assertTrue(actor.is_method)
        self.assertIn(actor, program.code_only)

    def test_bare_control_inside_type_head_is_not_a_data_field(self):
        source = "P:\n    int:\n        return\n"
        program = analyze([("role.lm2", source)], abi=ABI, target_os="linux")
        target = next(scope for scope in program.scopes if scope.path == ("P", "int"))
        self.assertTrue(target.is_method)
        self.assertNotIn("return", target.fields)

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
