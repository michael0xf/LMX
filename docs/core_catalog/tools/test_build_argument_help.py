from copy import deepcopy
import unittest

from argument_help import FORMAT
from build_argument_help import merge_supplements


class ArgumentHelpMergeTests(unittest.TestCase):
    def document(self, arguments):
        return {"format": FORMAT, "source_revision": "pinned",
                "sources": {"source": {"path": "header.h"}},
                "entries": {"method": {"component": "example:library", "symbol": "call",
                                       "signature": "void call(int a, int b)", "arguments": arguments}}}

    def test_additions_keep_unmentioned_reviewed_meanings_and_evidence(self):
        old = self.document({"a": {"c_type": "int", "description": "First value.", "description_ru": "Первое значение."}})
        new = self.document({"b": {"c_type": "int", "description": "Second value.", "description_ru": "Второе значение."}})
        snapshot = deepcopy(old)
        merged, counts = merge_supplements(old, new)
        self.assertEqual(old, snapshot)
        self.assertEqual(merged["entries"]["method"]["arguments"]["a"], old["entries"]["method"]["arguments"]["a"])
        self.assertEqual(set(merged["entries"]["method"]["arguments"]), {"a", "b"})
        self.assertEqual((counts["added"], counts["preserved"]), (1, 1))

    def test_merge_rejects_a_changed_method_or_argument_contract(self):
        old = self.document({"a": {"c_type": "int"}})
        new = self.document({"a": {"c_type": "int *"}})
        with self.assertRaisesRegex(ValueError, "C type changed"):
            merge_supplements(old, new)
        new = deepcopy(old)
        new["entries"]["method"]["signature"] = "void other(int a, int b)"
        with self.assertRaisesRegex(ValueError, "contract changed"):
            merge_supplements(old, new)


if __name__ == "__main__":
    unittest.main()
