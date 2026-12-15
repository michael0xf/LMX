"""Confirm short, full and checked selection without starting a compiler."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import wsl_acceptance as acceptance

sys.path.insert(0, str(acceptance.ROOT / "lmx-dev/bootstrap"))
from check_kernel_draft import CASES, selected_case_names


class AcceptanceTest(unittest.TestCase):
    def setUp(self):
        root = Path.cwd()
        self.settings = {
            "wsl_tinycc": {
                "compiler": str(root / "some installed toolchain" / "tcc"),
                "compiler_sha256": "a" * 64,
                "tcc_library_dir": str(root / "some installed toolchain" / "lib"),
                "atomic_library": str(root / "libatomic.so.1"),
                "atomic_library_sha256": "b" * 64,
            },
        }

    def test_full_and_short_use_one_pin(self):
        with patch.object(acceptance, "tool_settings", return_value=self.settings):
            short = acceptance.acceptance_options("tinycc", ["--case", "base"])
            full = acceptance.acceptance_options("tinycc", [])
        self.assertEqual(short[:-2], full[:-5])
        self.assertEqual(full[-5:], ["--all-cases", "--lowered", "base", "--lowered", "c_call_one_actual"])
        self.assertEqual(short[-2:], ["--case", "base"])
        self.assertIn(self.settings["wsl_tinycc"]["compiler"], short)

    def test_full_selection_keeps_all_ordinary_cases_when_lowering(self):
        names = selected_case_names(None, True, ["base", "c_call_one_actual"])
        self.assertEqual(names[0], "lower_case")
        self.assertEqual(len(names), len(CASES))
        self.assertEqual(set(names), set(CASES))
        self.assertEqual(selected_case_names(None, False, ["base"]), ["lower_case"])
        self.assertEqual(selected_case_names(["base"], False, ["c_call_one_actual"]), ["lower_case", "base"])

    def test_explicit_toolchain_refuses_an_incomplete_pin(self):
        with self.assertRaisesRegex(ValueError, "both --cc and --compiler-sha256"):
            acceptance.acceptance_options("tinycc", ["--cc=/usr/bin/tcc"])
        with self.assertRaisesRegex(ValueError, "wrapper-sha256"):
            acceptance.acceptance_options("tinycc", ["--cc=/usr/bin/tcc", "--compiler-sha256=x",
                                                     "--compiler-wrapper=/usr/bin/env"])

    def test_missing_machine_profile_stops_before_compilation(self):
        with patch.object(acceptance, "tool_settings", return_value={}):
            with self.assertRaisesRegex(ValueError, "Configure wsl_tinycc"):
                acceptance.acceptance_options("tinycc", [])
        self.settings["wsl_tinycc"]["atomic_library_sha256"] = "short"
        with self.assertRaisesRegex(ValueError, "atomic_library_sha256"):
            acceptance.pinned_options(self.settings)

    def test_checked_remains_an_explicit_profile(self):
        options = acceptance.acceptance_options("checked", ["--case", "base"])
        self.assertEqual(options[:6], ["--profile", "checked", "--cc", "gcc", "--require-compiler-family", "gcc"])
        self.assertNotIn("--lowered", options)
        with self.assertRaisesRegex(ValueError, "Use --toolchain"):
            acceptance.acceptance_options("checked", ["--profile=fast"])

    def test_tree_root_is_forwarded_to_the_shared_checker(self):
        args = ["--tree-root", "lmx-dev/kernel-2", "--case", "base"]
        with patch.object(acceptance, "tool_settings", return_value=self.settings), \
                patch.object(acceptance.os, "execv") as execv:
            acceptance.main("/machine/config.json", "tinycc", args)
        argv = execv.call_args.args[1]
        self.assertIn("--config", argv)
        at = argv.index("--tree-root")
        self.assertEqual(argv[at:at + 2], args[:2])
        self.assertEqual(argv[-2:], args[-2:])


if __name__ == "__main__":
    unittest.main()
