"""Source-only checks for root requirements under written TYPE heads.

These use the real parser, binding model and requirement inventory.  They do
not construct an activation or execute native code.  Expected failures mark
specific gaps in the current subset, rather than stand-in implementations.
"""

from pathlib import Path
import sys
import unittest

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))

from model import Type, analyze, method_parameters, resolve
from numeric import NumericABI
from requirements import Requirements, validate_construction
from syntax import BootstrapError, parse_source, written_head_fields


ABI = NumericABI.for_model("lp64")
SOURCE = "m1-root-requirements.lm2"
LAYOUT = TESTS.parents[1] / "kernel-2" / "kernel" / "layout.lm2"


INLINE_INT = ("P:\n    D:\n        int: a b\n"
              "        return: int\n        C:\n            return: 0\n")
VERTICAL_INT = ("P:\n    D:\n        int:\n            a\n            b\n"
                "        return: int\n        C:\n            return: 0\n")
STRUCT_PREFIX = ("P:\n    Struct:\n        int: member\n"
                 "    Struct2:\n        int: member\n    D:\n")
STRUCT_TAIL = "        int: left right\n        return: int\n        C:\n            return: 0\n"
INLINE_STRUCT = STRUCT_PREFIX + "        Struct: a := @Struct2\n" + STRUCT_TAIL
VERTICAL_STRUCT = STRUCT_PREFIX + "        Struct:\n            a := @Struct2\n" + STRUCT_TAIL
SELF_STRUCT = ("P:\n    Struct2:\n        int: member\n    D:\n"
               "        D: a := @Struct2\n" + STRUCT_TAIL)
CALLABLE_STRUCT = ("P:\n    return: int\n    Struct:\n        return: 0\n"
                   "    Struct2:\n        int: member\n    D:\n"
                   "        Struct: a := @Struct2\n" + STRUCT_TAIL)
LINK_TYPE = ("P:\n    D:\n        lmx: T\n        T: a\n"
             "        return: int\n        C:\n            return: 0\n")
KNOWN_PLACE = ("P:\n    Struct:\n        int: member\n    D:\n"
               "        int: a := 1\n        Struct: a := 3\n"
               "        return: int\n        C:\n            return: 0\n")


def read(source, *, layout=False):
    units = [(SOURCE, source)]
    if layout:
        # The existing C-layout registry supplies the source's `lmx` TYPE.
        units.insert(0, (str(LAYOUT), LAYOUT.read_text(encoding="utf-8")))
    return analyze(units, abi=ABI, target_os="linux", entry="P\\D\\C")


def owners(program):
    root = next(scope for scope in program.roots if scope.name == "P")
    data = root.children["D"]
    code = data.children["C"]
    return root, data, code


def parameter_names(code):
    return [field.name for field in method_parameters(code)]


class M1RootRequirements(unittest.TestCase):
    def test_inline_and_vertical_int_keep_original_owners_and_slots(self):
        for source, vertical in ((INLINE_INT, False), (VERTICAL_INT, True)):
            with self.subTest(vertical=vertical):
                program = read(source)
                _, data, code = owners(program)
                self.assertIs(code.parent, data)
                head = data.node.children[0]
                occurrences = program.head_fields(head)
                self.assertEqual([[token.text for token in item.tokens] for item in occurrences],
                                 [["a"], ["b"]])
                fields = [resolve(data, name, program) for name in ("a", "b")]
                self.assertIsNot(fields[0], fields[1])
                for index, (occurrence, field) in enumerate(zip(occurrences, fields)):
                    self.assertIs(field.occurrence, occurrence)
                    self.assertIs(program.fields_by_occurrence[(id(head), occurrence.ordinal)], field)
                    self.assertEqual(field.type, Type("scalar", "int"))
                    self.assertEqual(field.physical_place.field_slot, index)
                    if vertical:
                        physical = program.by_node[id(head)]
                        self.assertIs(physical.parent, data)
                        self.assertIs(field.node, head.children[index])
                        self.assertIs(field.physical_place.owner, physical)
                        self.assertIsNone(field.physical_place.container_slot)
                    else:
                        self.assertIs(field.node, head)
                        self.assertIs(field.physical_place.owner, data)
                        self.assertEqual(field.physical_place.container_slot, 0)
                if not vertical:
                    self.assertEqual(parameter_names(code), ["a", "b"])

    @unittest.expectedFailure
    def test_vertical_int_fields_are_inputs_of_sibling_code(self):
        # Gap: method_parameters currently reads DATA.fields but not its
        # lexically bound fields under a vertical primitive TYPE receiver.
        program = read(VERTICAL_INT)
        _, data, code = owners(program)
        self.assertIs(code.parent, data)
        self.assertEqual(parameter_names(code), ["a", "b"])

    def test_inline_struct_requirement_keeps_source_and_target_identity(self):
        program = read(INLINE_STRUCT)
        root, data, code = owners(program)
        model, original = root.children["Struct"], root.children["Struct2"]
        head = data.node.children[0]
        occurrence = program.head_fields(head)[0]
        field = data.fields["a"]
        self.assertIs(code.parent, data)
        self.assertEqual(parameter_names(code), ["a", "left", "right"])
        self.assertIs(field.node, head)
        self.assertIs(field.occurrence, occurrence)
        self.assertIs(program.fields_by_occurrence[(id(head), occurrence.ordinal)], field)
        self.assertEqual(field.type.kind, "record")
        self.assertIs(field.type.target, model)
        self.assertEqual((field.init.kind, field.init.value), ("unary", "@"))
        self.assertIs(resolve(data, field.init.args[0].value, program), original)
        self.assertIs(original.node, root.node.children[1])
        self.assertIs(field.physical_place.owner, data)
        self.assertEqual((field.physical_place.container_slot, field.physical_place.field_slot), (0, 0))
        requirements = Requirements(program)
        self.assertTrue(any(kind == "record" and representative is model
                            for kind, representative in requirements.entries))

    def test_vertical_struct_is_the_same_written_occurrence_before_binding(self):
        root = parse_source(VERTICAL_STRUCT, SOURCE)[0]
        data = next(node for node in root.children if node.tokens[0].text == "D")
        head = data.children[0]
        self.assertEqual([token.text for token in head.tokens], ["Struct", ":"])
        self.assertEqual([[token.text for token in item.tokens] for item in written_head_fields(head)],
                         [["a", ":=", "@", "Struct2"]])
        self.assertIs(written_head_fields(head)[0].statement, head.children[0])

    @unittest.expectedFailure
    def test_vertical_struct_is_a_root_requirement_of_sibling_code(self):
        # Gap: vertical_declaration refuses non-primitive TYPE receivers.
        program = read(VERTICAL_STRUCT)
        root, data, code = owners(program)
        head = data.node.children[0]
        field = resolve(data, "a", program)
        self.assertEqual(parameter_names(code), ["a", "left", "right"])
        self.assertIs(field.type.target, root.children["Struct"])
        self.assertIs(field.node, head.children[0])
        self.assertIs(field.physical_place.owner, program.by_node[id(head)])
        self.assertEqual(field.physical_place.field_slot, 0)

    def test_self_head_binds_the_original_data_structure(self):
        program = read(SELF_STRUCT)
        root, data, code = owners(program)
        field = data.fields["a"]
        self.assertIs(code.parent, data)
        self.assertEqual(parameter_names(code), ["a", "left", "right"])
        self.assertEqual(field.type.kind, "record")
        self.assertIs(field.type.target, data)
        self.assertIs(resolve(data, field.init.args[0].value, program), root.children["Struct2"])
        self.assertIs(field.occurrence.owner, data.node.children[0])

    def test_self_head_does_not_require_eager_instance_construction(self):
        program = read(SELF_STRUCT)
        _, data, _ = owners(program)
        self.assertIs(data.fields["a"].type.target, data)
        validate_construction([data])
        self.assertIs(resolve(data, "a\\a", program), data.fields["a"])

    def test_mutual_explicit_structure_references_do_not_construct_cycle(self):
        source = ("P:\n    A:\n        B: next := @P\\B\n        int: extra\n"
                  "    B:\n        A: back := @P\\A\n        int: other\n")
        program = analyze([(SOURCE, source)], abi=ABI, target_os="linux")
        root = program.roots[0]
        a, b = root.children["A"], root.children["B"]
        self.assertIs(a.fields["next"].type.target, b)
        self.assertIs(b.fields["back"].type.target, a)
        validate_construction([a, b])

    def test_reference_does_not_skip_a_later_eager_cycle(self):
        source = ("P:\n    A:\n        B: next := @P\\B\n        A: extra\n"
                  "    B:\n        A: back := @P\\A\n")
        program = analyze([(SOURCE, source)], abi=ABI, target_os="linux")
        with self.assertRaisesRegex(BootstrapError, "by-value record construction cycle"):
            validate_construction([program.roots[0].children["A"]])

    def test_actual_eager_self_construction_still_refuses(self):
        source = "P:\n    D:\n        D: a\n        return: int\n        C:\n            return: 0\n"
        program = read(source)
        _, data, _ = owners(program)
        with self.assertRaisesRegex(BootstrapError, "by-value record construction cycle"):
            validate_construction([data])

    def test_address_of_field_is_not_treated_as_structure_reference(self):
        source = ("P:\n    D:\n        @int: p := 0\n        D: a := @p\n"
                  "        return: int\n        C:\n            return: 0\n")
        program = read(source)
        _, data, _ = owners(program)
        with self.assertRaisesRegex(BootstrapError, "record reference initializer needs a bound Structure"):
            validate_construction([data])

    def test_unresolved_reference_does_not_hide_as_eager_cycle(self):
        program = read(SELF_STRUCT.replace("@Struct2", "@Missing"))
        _, data, _ = owners(program)
        with self.assertRaisesRegex(BootstrapError, "unknown name 'Missing'"):
            validate_construction([data])

    def test_callable_struct_still_binds_its_original_requirement(self):
        program = read(CALLABLE_STRUCT)
        root, data, code = owners(program)
        callable_struct = root.children["Struct"]
        self.assertTrue(callable_struct.is_method)
        self.assertIs(data.fields["a"].type.target, callable_struct)
        self.assertEqual(parameter_names(code), ["a", "left", "right"])
        self.assertIs(resolve(data, data.fields["a"].init.args[0].value, program), root.children["Struct2"])

    @unittest.expectedFailure
    def test_callable_struct_requirement_can_be_inventoried(self):
        # Gap: Requirements._plain rejects a Scope marked as a method.
        program = read(CALLABLE_STRUCT)
        root, _, _ = owners(program)
        model = root.children["Struct"]
        self.assertTrue(model.is_method)
        requirements = Requirements(program)
        self.assertTrue(any(kind == "record" and representative is model
                            for kind, representative in requirements.entries))

    def test_link_type_head_remains_in_written_source(self):
        root = parse_source(LINK_TYPE, SOURCE)[0]
        data = root.children[0]
        self.assertEqual([[token.text for token in child.tokens] for child in data.children[:2]],
                         [["lmx", ":", "T"], ["T", ":", "a"]])
        self.assertEqual([token.text for token in written_head_fields(data.children[1])[0].tokens], ["a"])

    @unittest.expectedFailure
    def test_link_type_and_dependent_field_are_both_root_inputs(self):
        # Gap: current static TYPE resolver treats T as a value and does not
        # bind the dependent `a` occurrence as a root field.
        program = read(LINK_TYPE, layout=True)
        _, data, code = owners(program)
        self.assertIs(code.parent, data)
        self.assertEqual(parameter_names(code), ["T", "a"])
        self.assertIs(data.fields["T"].node, data.node.children[0])
        self.assertIs(data.fields["a"].node, data.node.children[1])

    def test_known_place_is_a_write_not_a_second_root(self):
        program = read(KNOWN_PLACE)
        _, data, code = owners(program)
        first, second = data.node.children[:2]
        existing = data.fields["a"]
        occurrence = program.head_fields(second)[0]
        target, expression = program.data_head_writes[(id(second), occurrence.ordinal)]
        self.assertIs(existing.node, first)
        self.assertIs(target, existing)
        self.assertIs(expression, occurrence.expression)
        self.assertEqual((expression.value, expression.args[1].value), (":=", "3"))
        self.assertNotIn((id(second), occurrence.ordinal), program.fields_by_occurrence)
        self.assertEqual(parameter_names(code), ["a"])


if __name__ == "__main__":
    unittest.main()
