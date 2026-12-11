"""Check generated-output boundaries without writing files or starting a compiler."""

from pathlib import Path
import unittest
from unittest.mock import patch

import check_native_bindings
import native_bindings


ROOT = Path(__file__).resolve().parents[3]


class NativeOutputPathsTest(unittest.TestCase):
    def test_root_build_and_descendants_are_allowed(self):
        for output in (ROOT / "build", ROOT / "build/native-profile/header.h"):
            with self.subTest(output=output):
                self.assertEqual(native_bindings.require_build_output(output), output.resolve())

    def test_other_build_directories_and_traversal_are_refused(self):
        outputs = (
            ROOT / "build2/native-profile",
            ROOT / "lm1/build/native-profile",
            ROOT.parent / "another-clone/build/native-profile",
            ROOT / "build-other/native-profile",
            ROOT / "build/../lm1/build/native-profile",
        )
        for output in outputs:
            with self.subTest(output=output):
                with self.assertRaises(ValueError):
                    native_bindings.require_build_output(output)
                with self.assertRaises(ValueError):
                    native_bindings.emit_profile(ROOT / "docs/core_catalog", ["missing"], output)
                with self.assertRaises(ValueError):
                    check_native_bindings.run(ROOT / "docs/core_catalog", output, "unused")

    def test_a_redirected_root_build_is_refused(self):
        original_resolve = Path.resolve
        root_build = ROOT / "build"

        def resolve(path, *args, **kwargs):
            if path == root_build:
                return ROOT / "lm1/build"
            return original_resolve(path, *args, **kwargs)

        with patch.object(Path, "resolve", resolve):
            with self.assertRaises(ValueError):
                native_bindings.require_build_output(root_build / "native-profile")


if __name__ == "__main__":
    unittest.main()
