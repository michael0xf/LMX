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


def translate(source, entry_path="P\\D\\C"):
    program = analyze([("case.lm2", source)], abi=ABI, target_os="linux", entry=entry_path)
    entry = find_entry(program, entry_path)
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
        self.assertIn(f"lm_absent_type(e, {backend.scope_ref(target)})", source)
        self.assertNotIn("instance_" + backend.name(target) + "(", source)

    def test_callable_self_requirement_generates_no_instance_call(self):
        program, backend, source = translate(
            "P:\n    D:\n        D: a\n        return: int\n        C:\n            return: 0\n"
        )
        data = program.roots[0].children["D"]
        self.assertIs(data.fields["a"].type.target, data)
        self.assertIn(f"lm_absent_type(e, {backend.scope_ref(data)})", source)
        self.assertIn("lm_owners_init(e);\n    lm_prepare_requirements(e);", source)
        self.assertNotIn("instance_" + backend.name(data) + "(", source)

    def test_exact_type_refs_keep_scope_identity_through_constructors(self):
        program, backend, source = translate(
            "P:\n    D:\n        int: item\n        return: int\n        make:\n            return: 0\n"
            "    E:\n        int: item\n        return: double\n        other:\n            return: 0.0\n"
            "    Holder:\n        @D: first := 0\n        @E: second := 0\n"
            "        return: int\n        run:\n            return: 0\n",
            entry_path="P\\Holder\\run",
        )
        root = program.roots[0]
        d, e = root.children["D"], root.children["E"]
        d_type, e_type = Type("record", "D", d), Type("record", "E", e)
        d_ref, e_ref = backend.scope_ref(d), backend.scope_ref(e)
        self.assertEqual(backend.type_ref(d_type), d_ref)
        self.assertEqual(backend.type_ref(Type("record", "another spelling", d)), d_ref)
        self.assertEqual(backend.type_ref(e_type), e_ref)
        self.assertNotEqual(d_ref, e_ref)
        for ref in (d_ref, e_ref):
            self.assertIn(f'lm_type_target(e, "pointer", sizeof(Lmx *), LM_ALIGN(Lmx *), {ref})', source)
        for typ, ref in ((d_type, d_ref), (e_type, e_ref)):
            array = Type("array", "", typ, extent=(2,))
            name = backend.type_ref(array)
            self.assertEqual(backend.type_ref(array), name)
            self.assertIn(f"{name} = lm_array_type(e, {ref}, 1, (const size_t[]){{2}});", backend.statics())

    def test_signature_descriptions_keep_nested_exact_model_types(self):
        program, backend, source = translate(
            "P:\n    D:\n        int: item\n        return: int\n        C:\n            return: 0\n"
            "    E:\n        int: item\n        return: double\n        other:\n            return: 0.0\n"
            "    FirstModel:\n        @D: value\n    SecondModel:\n        @E: value\n"
            "    First:\n        @FirstModel: x\n        return: int\n"
            "    Renamed:\n        @FirstModel: y\n        return: int\n"
            "    Second:\n        @SecondModel: x\n        return: int\n"
            "    FirstSignature :: @First\n    RenamedSignature :: @Renamed\n"
            "    SecondSignature :: @Second\n"
        )
        groups = program.roots[0].children
        first, renamed, second = (backend.requirements.index(Type("signature", "", groups[name]))
                                  for name in ("First", "Renamed", "Second"))
        self.assertEqual(first, renamed)
        self.assertNotEqual(first, second)
        self.assertTrue(all(kind == "signature" for kind, _ in backend.requirements.entries))
        self.assertIn(backend.scope_ref(groups["FirstModel"]), source)
        self.assertIn(backend.scope_ref(groups["SecondModel"]), source)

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
