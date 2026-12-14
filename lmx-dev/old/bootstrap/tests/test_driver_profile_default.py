"""The acceptance driver profile default is fast, the pinned TinyCC route."""

from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "lmx-dev/bootstrap"))
import check_kernel_draft as checker


class DriverProfileDefaultTest(unittest.TestCase):
    def test_the_profile_defaults_to_fast_without_a_profile_flag(self):
        args = checker.build_argument_parser().parse_args([])
        self.assertEqual(args.profile, "fast")

    def test_no_sanitizers_stays_the_fast_alias(self):
        args = checker.build_argument_parser().parse_args(["--no-sanitizers"])
        self.assertEqual(args.profile, "fast")

    def test_an_explicit_checked_profile_stays_available(self):
        args = checker.build_argument_parser().parse_args(["--profile", "checked"])
        self.assertEqual(args.profile, "checked")


if __name__ == "__main__":
    unittest.main()
