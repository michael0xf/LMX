import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from compare_part1_six import REPO_ROOT, compare, lower_run_reference


HERE = Path(__file__).parent


class ComparePart1SixTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.baseline = json.loads((HERE / "d1-part1-baseline.json").read_text(encoding="utf-8"))
        self.head = "a" * 40
        state = lambda: {"head": {"exitCode": 0, "stdout": self.head},
                         "changes": {"exitCode": 0, "stdout": ""}}
        self.report = {"stale": False, "cancelled": False, "runId": "synthetic", "cases": [],
                       "gitBefore": state(), "gitAfter": state()}
        for name, expected in self.baseline["cases"].items():
            if name == "lower_run":
                names, _ = lower_run_reference(REPO_ROOT / self.baseline["lowerRunReference"]["path"])
                text = "".join(f"=== run\n{item}\n" + ("not lowered\n" if item in expected["failures"] else "expected 0\n")
                               for item in names) + "=== end\n"
            elif name == "lower":
                text = expected["failures"][0] + "\n"
            else:
                text = "".join(f"failed case:\n{item}\n" for item in expected["failures"])
            log = Path(self.tmp.name) / f"{name}.log"
            log.write_bytes(text.encode())
            self.report["cases"].append({"case": name, "stale": False,
                "compilation": {"execution": "completed", "exitCode": 0},
                "execution": {"execution": "completed", "exitCode": expected["exit"],
                              "log": str(log), "logSha256": hashlib.sha256(log.read_bytes()).hexdigest()}})

    def test_equal_baseline(self):
        self.assertTrue(compare(self.report, self.baseline, self.head)["same"])

    def test_added_and_disappeared_names_are_visible(self):
        self.baseline["cases"]["typing"]["failures"][0] = "different_baseline_name"
        result = compare(self.report, self.baseline, self.head)
        self.assertFalse(result["same"])
        self.assertEqual(result["cases"]["typing"]["added"], ["word_generic_infix"])
        self.assertEqual(result["cases"]["typing"]["disappeared"], ["different_baseline_name"])

    def test_stale_or_incomplete_report_is_rejected(self):
        self.report["stale"] = True
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)
        self.report["stale"] = False
        self.report["cases"].pop()
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)

    def test_changed_log_is_rejected(self):
        Path(self.report["cases"][0]["execution"]["log"]).write_text("changed")
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)

    def test_wrong_pin_and_tracked_changes_are_rejected(self):
        self.report["gitBefore"]["head"]["stdout"] = "b" * 40
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)
        self.report["gitBefore"]["head"]["stdout"] = self.head
        self.report["gitAfter"]["changes"]["stdout"] = "M\tkernel.lm2"
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)

    def set_log(self, name, text):
        case = next(item for item in self.report["cases"] if item["case"] == name)
        log = Path(case["execution"]["log"])
        log.write_text(text, encoding="utf-8")
        case["execution"]["logSha256"] = hashlib.sha256(log.read_bytes()).hexdigest()

    def lower_run_text(self):
        case = next(item for item in self.report["cases"] if item["case"] == "lower_run")
        return Path(case["execution"]["log"]).read_text(encoding="utf-8")

    def test_lower_run_without_end_marker_is_rejected(self):
        self.set_log("lower_run", self.lower_run_text().replace("=== end\n", ""))
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)

    def test_lower_run_missing_passing_section_is_rejected(self):
        self.set_log("lower_run", self.lower_run_text().replace("=== run\nchar_literals\nexpected 0\n", ""))
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)

    def test_lower_run_reference_sha_change_is_rejected(self):
        self.baseline["lowerRunReference"]["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            compare(self.report, self.baseline, self.head)

    def test_lower_run_reference_is_tiled_to_its_57_cases(self):
        names, sha = lower_run_reference(REPO_ROOT / self.baseline["lowerRunReference"]["path"])
        self.assertEqual(len(names), 57)
        self.assertEqual(sha, self.baseline["lowerRunReference"]["sha256"])
        passing = sorted(set(names) - set(self.baseline["cases"]["lower_run"]["failures"]))
        self.assertEqual(passing, ["address_of_formal_to_callee", "address_of_indexed_formal", "address_of_indexed_group_item", "address_of_local_pointer_element_returned", "address_of_pointer_element_returned", "and_goes_on_at_a_true_left", "and_stops_at_a_false_left", "bump_leaves_the_caller_place", "bump_through_a_declaration", "char_literals", "declared_value_in_the_entry", "double_pointer_head_local_with_a_group", "fact_keeps_the_caller_place", "fact_through_a_declaration", "fill_shares_the_frame", "float_literal", "group_address_to_callee", "group_first_item_address", "group_item_address", "group_item_uses_the_earlier_one", "group_middle_item_address", "group_multiline", "group_names_then_assigned", "group_of_record_pointers", "group_pointer_walk", "group_single_item_address", "group_two_names_with_values", "group_with_a_call_value", "hex_and_octal", "indexed_input_pointer", "indexed_input_written_through", "lexical_place_with_the_frame", "lexical_place_without_a_frame", "named_actual_effect_order", "omitted_input_takes_the_active_value", "or_goes_on_at_a_false_left", "or_stops_at_a_true_left", "pointer_head_local", "pointer_head_local_of_a_record_result", "record_declared_after_its_use", "record_formal_in_the_shape", "record_result_through_a_call", "recursion_on_the_shared_place", "recursion_with_a_copy", "ref_default_in_the_entry", "reference_formal_omitted", "reference_formal_passed_along", "reference_formals_of_two_signatures", "string_literal", "sum_literals", "sum_nested_actual", "sum_through_doubled"])
        result = compare(self.report, self.baseline, self.head)
        self.assertEqual(result["lowerRunReference"], {"cases": 57, "sha256": sha})


if __name__ == "__main__":
    unittest.main()
