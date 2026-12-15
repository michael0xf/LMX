#!/usr/bin/env python3
"""Small fail-closed invariants for the recovery recipe; no compiler is run."""
import hashlib
from pathlib import Path
import unittest

from seed_runtime_recipe import MODULES, project_build, project_cli


ROOT = Path(__file__).resolve().parents[3]


def call(module, names, count):
    return f'bld_machine_module_from(rec, fe, 1, src, base, out, res, "{module}", {names}, {count}, 0)'


BUILD = "fn: bld_kernel_l2 () int\n" + "".join(
    "    if: " + call(*module) + " != 0\n        return: 1\n" for module in MODULES
) + "    return: 0\nend: bld_kernel_l2\n"
CLI = '''fn: tool_main () int
    if: n >= 7 && c.strcmp(args[1], "build-runtime") = 0
        return: bld_runtime(args[2], args[3], args[4], args[5], args[6])
    return: 0
end: tool_main
'''


class RecipeInvariants(unittest.TestCase):
    def check_receipt(self, source, projected, receipt, patch):
        self.assertEqual(receipt["status"], "RECOVERY_P0_RUNTIME_RECIPE")
        self.assertEqual(receipt["source_sha256"], hashlib.sha256(source.encode()).hexdigest())
        self.assertEqual(receipt["projected_sha256"], hashlib.sha256(projected.encode()).hexdigest())
        self.assertEqual(receipt["patch"], patch)
        self.assertTrue(receipt["all_other_bytes_unchanged"])
        self.assertEqual(source.count("\n"), projected.count("\n"))

    def test_current_build_has_only_three_selected_byte_changes(self):
        path = ROOT / "selfbuild/tools/build.lm2"
        original = path.read_bytes()
        source = original.decode()
        projected, receipt, patch = project_build(source)
        self.check_receipt(source, projected, receipt, patch)
        observed = [i for i, (a, b) in enumerate(zip(original, projected.encode())) if a != b]
        self.assertEqual(len(original), len(projected.encode()))
        self.assertEqual(observed, [item["offset"] for item in receipt["changes"]])
        self.assertEqual(len(observed), 3)
        self.assertTrue(all(original[i:i + 1] == b"1" and projected.encode()[i:i + 1] == b"0" for i in observed))
        self.assertEqual(path.read_bytes(), original)

    def test_current_cli_changes_only_one_literal(self):
        path = ROOT / "selfbuild/tools/lmxtool_methods.lm2"
        original = path.read_bytes()
        source = original.decode()
        projected, receipt, patch = project_cli(source)
        self.check_receipt(source, projected, receipt, patch)
        self.assertEqual(len(receipt["changes"]), 1)
        edit = receipt["changes"][0]
        expected = original[:edit["offset"]] + b'"seed-runtime"' + original[edit["offset"] + edit["length"]:]
        self.assertEqual(projected.encode(), expected)
        self.assertEqual(path.read_bytes(), original)

    def test_already_projected_sources_are_refused(self):
        for projector, source in ((project_build, BUILD), (project_cli, CLI)):
            projected, _, _ = projector(source)
            with self.assertRaises(ValueError):
                projector(projected)

    def test_changed_export_count_or_route_is_refused(self):
        for old, new in (("clock_names, 7", "clock_names, 8"), ("rec, fe, 1", "rec, fe, 0")):
            with self.assertRaises(ValueError):
                project_build(BUILD.replace(old, new, 1))

    def test_missing_or_extra_actual_call_is_refused(self):
        extra = "    if: " + call("lmx_extra", "extra_names", 2) + " != 0\n        return: 1\n"
        with self.assertRaises(ValueError):
            project_build(BUILD.replace("end: bld_kernel_l2", extra + "end: bld_kernel_l2"))
        with self.assertRaises(ValueError):
            project_build(BUILD.replace(call(*MODULES[0]), "another_call()"))

    def test_comments_strings_and_other_function_are_preserved(self):
        decoy = '# Не менять: ' + call(*MODULES[0]) + '\nfn: other () int\n    c.fputs("build-runtime", 0)\n    if: ' + call(*MODULES[0]) + ' != 0\n        return: 1\n    return: 0\nend: other\n'
        source = decoy + BUILD
        projected, receipt, patch = project_build(source)
        self.check_receipt(source, projected, receipt, patch)
        self.assertTrue(projected.startswith(decoy))
        self.assertEqual(len(receipt["changes"]), 3)
        prefix = '# c.strcmp(args[1], "build-runtime") = 0\nfn: message () int\n    return: """c.strcmp(args[1], "build-runtime") = 0"""\nend: message\n'
        result, _, _ = project_cli(prefix + CLI)
        self.assertTrue(result.startswith(prefix))

    def test_duplicate_dispatch_and_wrong_function_are_refused(self):
        with self.assertRaises(ValueError):
            project_cli(CLI.replace("    return: 0", '    if: c.strcmp(args[1], "build-runtime") = 0\n        return: 1\n    return: 0'))
        with self.assertRaises(ValueError):
            project_cli(CLI.replace("tool_main", "other"))


if __name__ == "__main__":
    unittest.main()
