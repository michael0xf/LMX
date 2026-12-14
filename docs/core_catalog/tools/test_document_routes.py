"""Documentation captions retain a checked method identity, not runtime aliases."""
import unittest

from build_adapter_drafts import binding_routes, public_aliases


def record(identity, library):
    root = "math\\filter\\" + library
    return {
        "id": identity, "package": "math\\filter", "library": library,
        "symbol": "run", "mode": "direct_scalar", "body_path": root + "\\case\\int\\x\\run",
        "alias_path": root + "\\run", "signature_path": root + "\\Sig",
        "public_path": root + "\\run", "old_routes": [],
    }


class DocumentRouteTests(unittest.TestCase):
    def test_caption_names_one_recorded_route(self):
        row = record("first", "one")
        row["document_routes"] = {"math.filter.one\\run": row["alias_path"]}
        routes, owners = binding_routes({"first": row}, {})
        self.assertEqual(owners["math.filter.one\\run"], "first")
        self.assertEqual(routes["math.filter.one\\run"], row["body_path"])
        self.assertNotEqual(row["alias_path"], "math.filter.one\\run")

    def test_unknown_target_or_ambiguous_caption_is_rejected(self):
        first, second = record("first", "one"), record("second", "two")
        first["document_routes"] = {"math.filter.one\\run": second["alias_path"]}
        with self.assertRaisesRegex(ValueError, "not owned"):
            binding_routes({"first": first}, {})
        first["document_routes"] = {"math.filter\\run": first["alias_path"]}
        second["document_routes"] = {"math.filter\\run": second["alias_path"]}
        with self.assertRaisesRegex(ValueError, "route collision"):
            binding_routes({"first": first, "second": second}, {})

    def test_documented_default_follows_explicit_choice_only(self):
        first, second = record("first", "one"), record("second", "two")
        canonical, caption = "math\\filter\\run", "math.filter\\run"
        first.update(default_path=canonical, public_path=canonical,
                     old_routes=[canonical, caption], document_routes={caption: canonical})
        second["document_routes"] = {"math.filter.two\\run": second["alias_path"]}
        rows = {"first": first, "second": second}
        public_aliases(rows, {}, {canonical: second["alias_path"]}, {})
        _, owners = binding_routes(rows, {})
        self.assertEqual(owners[caption], "second")
        self.assertEqual(owners["math.filter.two\\run"], "second")
        self.assertEqual(owners[first["alias_path"]], "first")
        self.assertNotIn(caption, first["document_routes"])


if __name__ == "__main__":
    unittest.main()
