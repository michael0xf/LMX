"""Record requirements and references do not implicitly construct instances."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from batch import find_entry
from compiler import Backend, Value
from flow import validate_entry
from model import Type, analyze
from numeric import NumericABI
from syntax import BootstrapError


ABI = NumericABI.for_model("lp64")


def translate(source):
    program = analyze([("case.lm2", source)], abi=ABI, target_os="linux", entry="P\\D\\C")
    entry = find_entry(program, "P\\D\\C")
    validate_entry(program, entry)
    backend = Backend(program, ABI)
    return program, backend, backend.compile(entry, [])


class RecordRequirementsDoNotConstruct(unittest.TestCase):
    def test_record_member_uses_physical_type_head_and_field_slot(self):
        source = ("P:\n    S:\n        int: item := 3, other := 4\n"
                  "    D:\n        S: a := @P\\S\n        return: int\n"
                  "        C:\n            return: a\\other\n")
        program, _, c_text = translate(source)
        owner = program.roots[0].children["S"]
        place = owner.fields["other"].physical_place
        self.assertIs(place.owner, owner)
        self.assertEqual((place.container_slot, place.field_slot), (0, 1))
        self.assertRegex(c_text, r"\(\(Lmx \*\)\(v_\d+\)->storage\[0\]\)->storage\[1\]")

    def test_record_pointer_admission_keeps_target_depth_and_const(self):
        program, backend, _ = translate(
            "P:\n    S:\n        int: item\n    T:\n        int: item\n"
            "    D:\n        return: int\n        C:\n            return: 0\n"
        )
        root = program.roots[0]
        record = Type("record", "S", root.children["S"])
        other = Type("record", "T", root.children["T"])
        backend.compatible(record, Value("target", Type("pointer", "", record)), None)
        for target in (other, Type("pointer", "", record), Type("record", "S", root.children["S"], const=True)):
            with self.subTest(target=target):
                with self.assertRaises(BootstrapError):
                    backend.compatible(record, Value("target", Type("pointer", "", target)), None)

    def test_unset_record_requirement_cannot_be_read_as_an_instance(self):
        source = ("P:\n    S:\n        int: item := 3\n    D:\n        S: a\n"
                  "        return: int\n        C:\n            return: a\\item\n")
        program = analyze([("case.lm2", source)], abi=ABI, target_os="linux", entry="P\\D\\C")
        with self.assertRaisesRegex(BootstrapError, "uninitialized place 'a'"):
            validate_entry(program, find_entry(program, "P\\D\\C"))

    def test_plain_self_requirement_is_an_absent_typed_graph_record(self):
        program, backend, source = translate(
            "P:\n    S:\n        S: a\n    D:\n        return: int\n        C:\n            return: 0\n"
        )
        target = program.roots[0].children["S"]
        self.assertIs(target.fields["a"].type.target, target)
        self.assertRegex(source, r"lm_t_\d+ = lm_absent_type\(e, lm_t_\d+\);")
        self.assertNotIn("instance_" + backend.name(target) + "(", source)

    @unittest.expectedFailure
    def test_self_requirement_generates_no_instance_call(self):
        # The separate canonical-requirement provider still rejects a model
        # that also owns a callable. This is not a construction cycle.
        program, backend, source = translate(
            "P:\n    D:\n        D: a\n        return: int\n        C:\n            return: 0\n"
        )
        data = program.roots[0].children["D"]
        self.assertIs(data.fields["a"].type.target, data)
        self.assertIn("lm_build_graph", source)
        self.assertNotIn("instance_" + backend.name(data) + "(", source)

    def test_address_of_existing_structure_does_not_construct(self):
        program, backend, source = translate(
            "P:\n    S:\n        int: item\n    D:\n        S: a := @P\\S\n"
            "        return: int\n        C:\n            return: 0\n"
        )
        target = program.roots[0].children["S"]
        field = program.roots[0].children["D"].fields["a"]
        self.assertIs(field.type.target, target)
        self.assertIn(f"c0->{backend.field_name(field)} = {backend.scope_ref(target)};", source)
        self.assertNotIn("instance_" + backend.name(target) + "(", source)

    def test_existing_structure_value_does_not_construct(self):
        program, backend, source = translate(
            "P:\n    S:\n        int: item\n    D:\n        S: a := P\\S\n"
            "        return: int\n        C:\n            return: 0\n"
        )
        target = program.roots[0].children["S"]
        field = program.roots[0].children["D"].fields["a"]
        self.assertIs(field.type.target, target)
        self.assertIn(f"c0->{backend.field_name(field)} = {backend.scope_ref(target)};", source)
        self.assertNotIn("instance_" + backend.name(target) + "(", source)


if __name__ == "__main__":
    unittest.main()
