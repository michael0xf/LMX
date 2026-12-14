"""Executable checks of the explicitly repaired bootstrap subset, not kernel-3 acceptance."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from compiler import Backend
from flow import validate_entry
from model import analyze, resolve, _path_parts, _reject_receiver
from numeric import NumericABI
from syntax import BootstrapError, lex, parse_expression, parse_source, single_declaration


class RepairSyntax(unittest.TestCase):
    def test_single_place_and_two_separate_declarations_keep_original_tokens(self):
        source = "Demo:\n    a :int 5, b :double 2.0\n"
        declarations = parse_source(source)[0].children
        self.assertEqual([single_declaration(item.tokens)[0].text for item in declarations], ["a", "b"])
        self.assertEqual([item.tokens[1].text for item in declarations], [":", ":"])
        self.assertEqual(declarations[1].tokens[0].column, source.splitlines()[1].index("b :") + 1)

    def test_address_dereference_order_and_spacing(self):
        expression = parse_expression(lex("@ptr@"))
        self.assertEqual((expression.kind, expression.value), ("postfix", "@"))
        self.assertEqual((expression.args[0].kind, expression.args[0].value), ("unary", "@"))
        for source in ("a-b", "a- b", "@ ptr", "p @"):
            with self.subTest(source=source), self.assertRaises(BootstrapError):
                parse_expression(lex(source))

    def test_ordinary_structure_does_not_declare_unknown_atoms(self):
        source = "Demo:\n    Model:\n        a := 5\n    return: int\n    run:\n        return: 0\n"
        program = analyze([("scope.lm2", source)], abi=NumericABI.for_model("lp64"),
                          entry="Demo\\run", target_os="linux")
        model = resolve(program.roots[0], "Demo\\Model", program)
        self.assertEqual(model.fields, {})

    def test_unreached_code_resolves_single_and_grouped_lexical_places(self):
        for declaration in ("state :uint 5U", "uint: ignored := 0U, state := 5U"):
            with self.subTest(declaration=declaration):
                source = ("Demo:\n    " + declaration + "\n    return: int\n"
                          "    run:\n        return: 0\n"
                          "    answer:\n        answer :uint\n        fold:\n"
                          "            state := state + answer\n"
                          "    unused:\n        answer\\fold(2U)\n")
                program = analyze([("roles-current.lm2", source)], abi=NumericABI.for_model("lp64"),
                                  entry="Demo\\run", target_os="linux")
                folded = resolve(program.roots[0], "Demo\\answer\\fold", program)
                self.assertTrue(folded.is_method)
                self.assertIn(folded, program.code_only)
                self.assertNotIn(folded, program.methods)

    def test_standard_namespace_dot_is_not_native_field_syntax(self):
        for source in ("sys.changeParent(a b)", "math.sqrt(x)"):
            with self.subTest(source=source):
                expression = parse_expression(lex(source))
                self.assertEqual(expression.kind, "call")
                self.assertEqual(expression.args[0].kind, "path")
        with self.assertRaises(BootstrapError):
            lex("native.field")

    def test_signature_address_uses_the_whole_path(self):
        self.assertEqual(_path_parts(lex("@(Area\\data)")), ["Area", "data"])

    def test_single_variable_name_is_not_an_old_operator_receiver(self):
        declaration = parse_source("Demo:\n    prefix :@@ p\n")[0].children[0]
        _reject_receiver(declaration)

    def test_spaced_initializer_is_not_part_of_pointer_type(self):
        for source, expected_type, first_value in (
            ("prefix :@@ (cast: (@@) p)", "@@", "("),
            ("pointer :@ source", "@", "source"),
            ("typed :@int source", "@int", "source"),
        ):
            with self.subTest(source=source):
                _, type_tokens, value_tokens = single_declaration(lex(source))
                self.assertEqual("".join(t.text for t in type_tokens), expected_type)
                self.assertEqual(value_tokens[0].text, first_value)


@unittest.skipUnless(shutil.which("cc") and sys.platform.startswith("linux"), "requires native Linux C99 compiler")
class RepairNative(unittest.TestCase):
    def native_result(self, source):
        program = analyze([("repair.lm2", source)], abi=NumericABI.for_model("lp64"),
                          entry="Demo\\run", target_os="linux")
        entry = resolve(program.roots[0], "Demo\\run", program)
        validate_entry(program, entry)
        generated = Backend(program, program.abi).compile(entry, [])
        self.assertNotIn("structure_names", generated)
        self.assertNotIn("LmNameSlot", generated)
        with tempfile.TemporaryDirectory(prefix="lmx-bootstrap-repair-") as temporary:
            path = Path(temporary)
            (path / "program.c").write_text(generated)
            compiled = subprocess.run(["cc", "-std=c99", str(path / "program.c"), "-lm", "-o", str(path / "program")],
                                      capture_output=True, text=True, timeout=30)
            self.assertEqual(compiled.returncode, 0, compiled.stderr)
            return subprocess.run([str(path / "program")], capture_output=True, text=True, timeout=10).returncode

    def test_single_data_field_and_local_are_added(self):
        self.assertEqual(self.native_result("Demo:\n    x :int 5\n    return: int\n    run:\n        y :int 7\n        return: x + y\n"), 12)

    def test_postfix_dereference_writes_the_addressed_local(self):
        self.assertEqual(self.native_result("Demo:\n    return: int\n    run:\n        x :int 8\n        p :@int @x\n        p@ := 9\n        return: @x@\n"), 9)

    def test_leading_path_writes_the_graph_value(self):
        self.assertEqual(self.native_result("Demo:\n    x :int 5\n    return: int\n    run:\n        \\x := 11\n        return: \\x\n"), 11)

    def test_ordinary_node_name_does_not_capture_lexical_path(self):
        self.assertEqual(self.native_result("Demo:\n    x :int 5\n    return: int\n    run:\n        node :int 7\n        \\x := 11\n        return: node + \\x\n"), 18)

    def test_single_variable_named_end_is_not_a_completion_frame(self):
        self.assertEqual(self.native_result("Demo:\n    return: int\n    run:\n        end :int 7\n        return: end\n"), 7)


if __name__ == "__main__":
    unittest.main()
