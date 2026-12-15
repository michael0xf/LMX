from copy import deepcopy
import unittest

import native_bindings as native
import refresh_argument_types as refresh


def record(identity, symbol, alias=None):
    return {"id": identity, "native_symbol": symbol, "native_header": "fixture.h",
            "source_signature": "int " + symbol + " ( void )", "source": {"path": "fixture.h", "line": 1},
            "availability": "source", "native_status": "SOURCE_REQUIREMENTS", "native_aliases": [alias] if alias else [],
            "conditions": [], "targets": [], "requirements": ["source only"], "native_build_requirements": []}


class RetainedTypeMigrationTests(unittest.TestCase):
    def test_native_fact_update_preserves_unrelated_entries_and_aliases(self):
        old = record("old", "old_name")
        kept = record("keep", "keep_name", {"name": "Existing", "source": "const char *", "role": "parameter"})
        text = native.facts_text("fixture", [old, kept])
        fixed = record("new", "new_name", {"name": "Added", "source": "int ( * ) [ 32 ]", "role": "result"})
        updated = refresh.update_facts(text, "fixture", {"new": fixed}, {"old": "new"})
        before, after = refresh._blocks(text), refresh._blocks(updated)
        self.assertEqual(after["keep"], before["keep"])
        self.assertEqual(after["Existing"], before["Existing"])
        self.assertNotIn("old", after)
        self.assertIn("Added", after)
        self.assertEqual(refresh.update_facts(updated, "fixture", {"new": fixed}, {"old": "new"}), updated)

    def test_native_typedef_collision_is_rejected(self):
        old = record("old", "old_name", {"name": "Shared", "source": "int *", "role": "parameter"})
        fixed = deepcopy(old)
        fixed["native_aliases"][0]["source"] = "double *"
        with self.assertRaisesRegex(ValueError, "Existing native typedef changed"):
            refresh.update_facts(native.facts_text("fixture", [old]), "fixture", {"old": fixed}, {})


if __name__ == "__main__":
    unittest.main()
