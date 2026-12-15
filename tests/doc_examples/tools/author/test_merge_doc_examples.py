"""Cross-platform ordering for generated documentation sources."""
import unittest
from pathlib import PureWindowsPath

from merge_doc_examples import relative_posix_path


class RelativePosixPathTests(unittest.TestCase):
    def test_windows_casefolding_does_not_change_linux_source_order(self):
        root = PureWindowsPath(r"C:\repo")
        paths = [root / "docs/spec/z.lm3", root / "docs/Spec/a.lm3"]

        ordered = sorted(paths, key=lambda path: relative_posix_path(path, root))

        self.assertEqual([path.relative_to(root).as_posix() for path in ordered],
                         ["docs/Spec/a.lm3", "docs/spec/z.lm3"])


if __name__ == "__main__":
    unittest.main()
