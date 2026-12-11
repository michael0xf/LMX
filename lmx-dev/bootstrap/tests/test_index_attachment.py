"""Source adjacency belongs to the expression being read, not to formal arity."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


BOOTSTRAP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BOOTSTRAP))

import graph
import semantic
import syntax


def expression(source):
    return syntax.parse_expression(syntax.lex(source, "attachment.lm2"))


class IndexAttachmentTests(unittest.TestCase):
    def test_index_touches_a_name_a_call_and_a_previous_index(self):
        examples = (
            ("a[i]", "a [i]", 3),
            ("f()[i]", "f() [i]", 5),
            ("a[i][j]", "a[i] [j]", 6),
        )
        for attached, separate, column in examples:
            with self.subTest(attached=attached):
                self.assertEqual(expression(attached).kind, "index")
                with self.assertRaises(syntax.BootstrapError) as raised:
                    expression(separate)
                self.assertEqual((raised.exception.source, raised.exception.line, raised.exception.column),
                                 ("attachment.lm2", 1, column))
                self.assertIn("unexpected token '['", raised.exception.message)

    def test_space_preserves_a_separate_actual_without_consulting_formals(self):
        examples = (
            ("f(a[i])", ["index"]),
            ("f(a [i])", ["name", "array"]),
            ("f(g()[i])", ["index"]),
            ("f(g() [i])", ["call", "array"]),
            ("f(a[i][j])", ["index"]),
            ("f(a[i] [j])", ["index", "array"]),
        )
        for source, expected in examples:
            with self.subTest(source=source):
                call = expression(source)
                self.assertEqual(call.kind, "call")
                self.assertEqual([actual.kind for actual in call.args[1:]], expected)

    def test_literals_and_square_operations_remain_separate_p0_forms(self):
        self.assertEqual(expression("[1, 2]").kind, "array")
        tokens = syntax.lex("a [*] b", "square.lm2")
        fields = graph._items(tokens)
        self.assertEqual([field.kind for field in fields], ["atom", "Square", "atom"])
        self.assertEqual([child.value.text for child in fields[1].children], ["*"])
        # The temporary expression compiler does not yet implement square operations.
        with self.assertRaises(syntax.BootstrapError):
            syntax.parse_expression(tokens)

    def test_token_end_coordinates_and_source_identity_determine_attachment(self):
        # An escaped physical newline belongs to the first token. Its end, not its
        # starting line, is where the following bracket attaches.
        self.assertEqual(expression('"a\\\nb"[0]').kind, "index")
        tokens = [syntax.Token("name", "a", 1, 1, "first.lm2"),
                  syntax.Token("op", "[", 1, 2, "second.lm2"),
                  syntax.Token("number", "0", 1, 3, "second.lm2"),
                  syntax.Token("op", "]", 1, 4, "second.lm2")]
        with self.assertRaisesRegex(syntax.BootstrapError, "unexpected token"):
            syntax.parse_expression(tokens)

    def test_occurrence_path_preserves_index_and_requires_attached_field(self):
        path = expression(r"struct\[i + 1]field")
        self.assertEqual((path.kind, path.value), ("occurrence", "field"))
        self.assertEqual(path.args[0].value, "struct")
        self.assertEqual((path.args[1].kind, path.args[1].value), ("binary", "+"))
        self.assertTrue(syntax.is_destination(path))
        self.assertEqual(syntax.destination_root(path).value, "struct")
        self.assertIsNone(syntax.expr_path(path))  # never flatten occurrence to an ordinary name
        self.assertEqual(expression(r"struct\[i]field()").args[0].kind, "occurrence")
        # No left-adjacency rule is imposed on the backslash and the square.
        self.assertEqual(expression(r"struct\ [i]field").kind, "occurrence")
        for source in (r"struct\[i] field", "struct\\[i]\tfield"):
            with self.subTest(source=source), self.assertRaises(syntax.BootstrapError) as raised:
                expression(source)
            self.assertIn("must touch the closing bracket", raised.exception.message)
            self.assertEqual(raised.exception.column, source.index("field") + 1)

    def test_occurrence_is_explicitly_refused_by_semantics_and_translation(self):
        path = expression(r"struct\[i]field")
        result = semantic.analyse(object(), path)
        self.assertIn("occurrence-indexed paths are outside the bootstrap subset", result.refusal.message)
        self.assertEqual((result.refusal.source, result.refusal.line, result.refusal.column),
                         ("attachment.lm2", 1, 7))
        # No C product is emitted for the unimplemented semantic operation.
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "occurrence.lm2"
            output = Path(directory) / "occurrence.c"
            for statement in (r"return: S\[0]field", r"return: S\[0]field\member",
                              r"return: S\[0]field()", "S\\[0]field := 1\n        return: 0"):
                with self.subTest(statement=statement):
                    source.write_text("P:\n    S:\n        int: field 7\n    return: int\n    run:\n        " + statement + "\n", encoding="utf-8")
                    result = subprocess.run([sys.executable, "-B", str(BOOTSTRAP / "bootstrap.py"),
                                             "--data-model", "llp64", "--target-os", "win", "--entry", r"P\run",
                                             "-o", str(output), str(source)], capture_output=True, text=True, check=False)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("occurrence-indexed paths are outside the bootstrap subset", result.stderr)
                    self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
