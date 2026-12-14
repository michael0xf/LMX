"""A public TYPE refresh must not merge distinct retained C DATA contracts."""
from copy import deepcopy
import unittest
from unittest.mock import patch

import native_type_table as names
import refresh_readable_types as refresh


def retained_array_record(symbol, size):
    data_path = "api\\demo\\int_array_" + str(size) + "_parameter\\value"
    native_type = "c.array_" + str(size)
    return {
        "id": symbol, "component": "fixture:demo", "symbol": symbol, "native_symbol": symbol,
        "library_path": "api\\demo", "library": "demo", "package": "api", "mode": "direct_scalar",
        "alias_path": "api\\demo\\" + symbol, "public_path": "api\\demo\\" + symbol,
        "adapter_file": "bindings/api.lm2", "body_path": data_path + "\\" + symbol,
        "data_path": data_path, "signature_path": "api\\demo\\Sig_" + symbol,
        "prepared_binding_path": data_path + "\\" + symbol, "body_line": 1,
        "native_gate": "c." + symbol, "native_header": "fixture.h",
        "source": {"path": "vendor/fixture.h", "line": 1}, "targets": ["LMX::demo"],
        "data": [{"name": "value", "type": native_type}], "return": None,
        "native_aliases": [{"name": native_type[2:], "source": "int [" + str(size) + "]", "role": "parameter"}],
        "requirements": [], "conditions": [], "native_status": "fixture", "availability": "fixture",
    }


class ReadableTypeRefreshTests(unittest.TestCase):
    def test_equal_public_forms_keep_distinct_data_routes_and_native_registrations(self):
        originals = {symbol: retained_array_record(symbol, size) for symbol, size in (("small", 4), ("large", 8))}
        projection = {"entries": {eid: names.readable_record(row) for eid, row in originals.items()},
                      "unavailable": {}, "counts": {}}
        with patch.object(refresh.method_help, "source_comment_lines", return_value=[]):
            outputs, _ = refresh.render_retained(projection, {"small": {}, "large": {}}, {}, {})
        self.assertEqual(projection["counts"]["data_groups"], 2)
        text = outputs["bindings/api.lm2"].decode()
        self.assertEqual(text.count("value :@[]int"), 2)
        self.assertIn("c.small(sys\\storage(value))", text)
        self.assertIn("c.large(sys\\storage(value))", text)
        lowered, count = names.lower_native_type_declarations(text, projection["entries"])
        self.assertEqual(count, 4)
        self.assertIn("value :c.array_4", lowered)
        self.assertIn("value :c.array_8", lowered)
        self.assertIn("c.small(value)", lowered)
        self.assertIn("c.large(value)", lowered)
        self.assertNotIn("sys\\storage", lowered)
        self.assertEqual(names.lower_native_type_declarations(lowered, projection["entries"]), (lowered, 0))
        with self.assertRaisesRegex(names.TypeTableError, "Array-storage call differs"):
            names.lower_native_type_declarations(text.replace("c.small(sys\\storage(value))", "c.foreign(value)"),
                                                 projection["entries"])
        for eid, row in projection["entries"].items():
            self.assertEqual(row["data"][0]["type"], "@[]int")
            for key in ("body_path", "data_path", "signature_path", "prepared_binding_path"):
                self.assertEqual(row[key], originals[eid][key])
            self.assertEqual(refresh.native_projection(row), refresh.native_projection(originals[eid]))

    def test_inconsistent_retained_data_route_is_rejected(self):
        original = retained_array_record("small", 4)
        row = names.readable_record(original)
        row["data_path"] = "api\\demo\\Different"
        projection = {"entries": {"small": row}, "unavailable": {}, "counts": {}}
        before = deepcopy(projection)
        with self.assertRaisesRegex(ValueError, "Retained DATA/body route"):
            refresh.render_retained(projection, {"small": {}}, {}, {})
        self.assertEqual(projection, before)

    def test_refresh_rejects_merged_native_contracts_even_when_public_data_agrees(self):
        small, large = (names.readable_record(retained_array_record(symbol, size))
                        for symbol, size in (("small", 4), ("large", 8)))
        large["data_path"] = small["data_path"]
        large["body_path"] = small["data_path"] + "\\large"
        projection = {"entries": {"small": small, "large": large}, "unavailable": {}, "counts": {}}
        with patch.object(refresh.method_help, "source_comment_lines", return_value=[]):
            with self.assertRaisesRegex(ValueError, "Readable DATA groups collide"):
                refresh.render_retained(projection, {"small": {}, "large": {}}, {}, {})

    def test_full_builder_retains_existing_routes_and_separates_new_native_contracts(self):
        previous = retained_array_record("small", 4)
        current = names.readable_record(previous)
        entry, placement = {"component": "fixture:demo", "name": "small"}, {"package": "api"}
        route = refresh.adapters.native_grouped_route(entry, placement, current, previous)
        self.assertEqual(route, previous["body_path"].replace("api\\demo\\", "api\\demo\\case\\", 1))
        array4 = refresh.adapters.native_grouped_route(entry, placement, current)
        array8 = refresh.adapters.native_grouped_route(entry, placement,
                    names.readable_record(retained_array_record("small", 8)))
        self.assertNotEqual(array4.rsplit("\\", 1)[0], array8.rsplit("\\", 1)[0])
        changed = deepcopy(current)
        changed["native_aliases"][0]["source"] = "int [8]"
        self.assertNotEqual(refresh.adapters.native_grouped_route(entry, placement, changed, previous), route)
        other_operation = refresh.adapters.native_grouped_route(
            {"component": "fixture:demo", "name": "another"}, placement, current)
        self.assertEqual(array4.rsplit("\\", 1)[0], other_operation.rsplit("\\", 1)[0])


if __name__ == "__main__":
    unittest.main()
