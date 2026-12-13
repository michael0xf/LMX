"""Source and C-emission probe; no C compilation or native execution."""

from pathlib import Path
import re
import sys
import unittest

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))

from compiler import Backend
from flow import validate_entry
from model import analyze, resolve
from numeric import NumericABI
from syntax import parse_source, written_head_fields


FIXTURE = TESTS / "fixtures" / "m1_record_reference_native.lm2"
ENTRY = "Probe\\Verify\\run"
ABI = NumericABI.for_model("lp64")


def source():
    return FIXTURE.read_text(encoding="utf-8")


def program():
    result = analyze([(str(FIXTURE), source())], abi=ABI,
                     target_os="linux", entry=ENTRY)
    return result, resolve(result.roots[0], ENTRY, result)


class M1RecordReferenceNative(unittest.TestCase):
    def test_original_source_contains_both_fields_under_one_type_head(self):
        root = parse_source(source(), str(FIXTURE))[0]
        structs = {child.tokens[0].text: child for child in root.children}
        head = structs["S"].children[0]
        self.assertEqual([token.text for token in head.tokens[:2]], ["int", ":"])
        fields = written_head_fields(head)
        self.assertEqual([[token.text for token in field.tokens] for field in fields],
                         [["item", ":=", "3"], ["other", ":=", "8"]])
        self.assertTrue(all(field.owner is head and field.statement is head for field in fields))

    def test_bare_self_and_reference_have_the_original_bound_targets(self):
        parsed, entry = program()
        root = parsed.roots[0]
        self_data, original, receiver = (root.children[name] for name in ("D", "S", "Referenced"))
        self.assertIs(self_data.fields["a"].type.target, self_data)
        self.assertIsNone(self_data.fields["a"].init)
        field = receiver.fields["a"]
        self.assertIs(field.type.target, original)
        self.assertEqual((field.init.kind, field.init.value), ("unary", "@"))
        self.assertIs(resolve(receiver, "Probe\\S", parsed), original)
        self.assertIs(resolve(receiver, "a\\item", parsed), original.fields["item"])
        self.assertIs(resolve(receiver, "a\\other", parsed), original.fields["other"])
        self.assertEqual([item.init.value for item in original.fields.values()], ["3", "8"])
        paths = {method.path for method in parsed.methods}
        self.assertTrue({("Probe", "D", "run"), ("Probe", "Referenced", "read"),
                         ("Probe", "Verify", "run")} <= paths)
        validate_entry(parsed, entry)

    @unittest.expectedFailure
    def test_both_real_methods_translate_to_c(self):
        # Current Backend refuses the callable self model at Requirements._plain:
        # "canonical record requirements ... need a plain field model".
        # This remains a failing real translation, never a stub or runtime PASS.
        parsed, entry = program()
        validate_entry(parsed, entry)
        backend = Backend(parsed, ABI)
        c_text = backend.compile(entry, [])
        self.assertIn("lm_build_graph", c_text)
        for path in ("Probe\\D\\run", "Probe\\Referenced\\read", ENTRY):
            target = resolve(parsed.roots[0], path, parsed)
            name = "body_" + backend.name(target)
            self.assertRegex(c_text, r"\b" + re.escape(name) + r"\([^;{}]*\)\s*\{")


if __name__ == "__main__":
    unittest.main()
