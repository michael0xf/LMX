"""Comparative-source format audits must accept current indentation boundaries."""
import importlib.util
from pathlib import Path
import tempfile
import unittest


PATTERNS = Path(__file__).resolve().parents[3]


def load(name, relative):
    spec = importlib.util.spec_from_file_location(name, PATTERNS / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SourceBoundaryChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = load("comparison_level_audit", "LMX_Fn_Receivers/tools/audit_new_sources.py")
        cls.receivers = load("comparison_receiver_check", "LMX_Fn_Receivers/tools/check_static.py")
        cls.julia = load("comparison_julia_check", "../comparision/julia_comparison/tools/check.py")
        cls.perl = load("comparison_perl_check", "../comparision/perl_comparison/tools/validate.py")

    def findings(self, text):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.lm2"
            path.write_text(text, encoding="utf-8")
            return {
                "level_audit": self.audit.audit(path)["observations"],
                "receivers": self.receivers.check_source(text)[0],
                "julia": self.julia.check_lmx(path),
                "perl": self.perl.lmx_checks(text),
            }

    def assertAccepted(self, source):
        for checker, findings in self.findings(source).items():
            with self.subTest(checker=checker):
                self.assertEqual(findings, [])

    def test_data_deep_dedent_and_ordinary_return_end_names(self):
        self.assertAccepted(
            "Document:\n    section:\n        nested:\n            leaf: 1\n"
            "end: absent_target\nreturn: caption\n"
            "end:\n    return:\n        label: value\n"
            "Next: 2\n"
        )

    def test_code_deep_dedent_and_method_boundary_need_no_fence(self):
        self.assertAccepted(
            "SquareData:\n    int: x\n    return: int\n    square:\n"
            "        if: x > 0\n            if: x > 1\n"
            "                observe(x)\n        return: x * x\n"
            "Next:\n    return: int\n    run:\n        return: 7\n"
        )

    def test_return_after_else_is_accepted_without_inserted_cut(self):
        self.assertAccepted(
            "Probe:\n    read:\n"
            '        @size_t: place reserve_query\\find(arena item)\n'
            "        if: place = 0\n            \\result := item.length\n"
            "        else:\n            \\result := \\place\n"
            "        return: 0\n"
        )

    def test_fix_compatibility_options_never_rewrite_valid_dedents(self):
        source = (
            "Probe:\n    first:\n        second:\n            payload: 1\n"
            "    return: int\nend: Probe\n"
        )
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.lmx"
            path.write_text(source, encoding="utf-8")
            before = path.read_bytes()
            for fix, terminals in ((False, False), (True, False), (True, True)):
                with self.subTest(fix=fix, body_terminals=terminals):
                    result = self.audit.audit(path, fix=fix, body_terminals=terminals)
                    self.assertEqual(result["observations"], [])
                    self.assertEqual(result["inserted_cuts"], 0)
                    self.assertEqual(path.read_bytes(), before)

    def test_fences_literals_and_bracket_controls_remain(self):
        self.assertAccepted(
            'Data:\n    label: "return: end: ] )"\n'
            "    body:\n        value: 1\n---\nNext: 2\n"
        )
        for source in ("Data: (1]\n", "Data: [1\n"):
            for checker, findings in self.findings(source).items():
                with self.subTest(checker=checker, source=source):
                    self.assertTrue(findings)

    def test_established_columns_and_canonical_level_increases_remain_checked(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.lmx"
            for source, expected in (
                ("Data:\n    part:\n        leaf: 1\n  orphan: 2\n", "unknown_indent_column"),
                ("Data:\n. . leaf: 1\n", "level_increase_jump"),
            ):
                with self.subTest(expected=expected):
                    path.write_text(source, encoding="utf-8")
                    kinds = {item["kind"] for item in self.audit.audit(path)["observations"]}
                    self.assertIn(expected, kinds)


if __name__ == "__main__":
    unittest.main()
