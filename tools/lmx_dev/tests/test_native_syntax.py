import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.lmx_dev import native_syntax as ns


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


class NativeSyntaxTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        write(self.root, "lmx-dev/bootstrap/translate.py", "print('translator')\n")
        write(self.root, "lmx-dev/kernel-3/kernel/parser.lm2", "Parser:\n    return: int\n")
        write(self.root, "lmx-dev/kernel-3/tests/syntax_check.lm2", "SyntaxCheck:\n    return: int\n")

    def tearDown(self):
        self.tmp.cleanup()

    def pin(self, closure, translator=None, fingerprint=None) -> None:
        translator = translator or ns.translator_hash(self.root)
        value = fingerprint or ns.fingerprint(self.root, closure, translator)
        build = self.root / ns.BUILD_DIR
        build.mkdir(parents=True, exist_ok=True)
        (build / ns.EXE).write_bytes(b"MZ")
        (build / ns.PIN).write_text(json.dumps({"closure": closure, "translator": translator, "fingerprint": value,
                                                "built": "2026-12-16T00:00:00", "runId": "run-1"}), encoding="utf-8")

    def test_applies_to_lm2_under_lmx_dev_and_src_only(self):
        self.assertTrue(ns.applies("lmx-dev/kernel-3/kernel/parser.lm2"))
        self.assertTrue(ns.applies("src/app/main.lm2"))
        self.assertTrue(ns.applies("./lmx-dev/x.lm2"))
        self.assertTrue(ns.applies("lmx-dev\\x.lm2"))
        self.assertFalse(ns.applies("docs/x.lm2"))
        self.assertFalse(ns.applies("lmx-dev/x.md"))

    def test_parse_line_reads_the_three_fields_and_keeps_other_text(self):
        self.assertEqual(ns.parse_line("3:14: expected )"), {"line": 3, "column": 14, "message": "expected )"})
        self.assertEqual(ns.parse_line("usage: set LMX_SYNTAX_FILE"), {"text": "usage: set LMX_SYNTAX_FILE"})

    def test_fingerprint_follows_the_closure_and_the_translator(self):
        closure = ["lmx-dev/kernel-3/kernel/parser.lm2", "lmx-dev/kernel-3/tests/syntax_check.lm2"]
        base = ns.fingerprint(self.root, closure, ns.translator_hash(self.root))
        self.assertEqual(base, ns.fingerprint(self.root, list(reversed(closure)), ns.translator_hash(self.root)))
        write(self.root, "lmx-dev/kernel-3/kernel/parser.lm2", "Parser:\n    return: int\n    changed: 1\n")
        self.assertNotEqual(base, ns.fingerprint(self.root, closure, ns.translator_hash(self.root)))
        write(self.root, "lmx-dev/bootstrap/translate.py", "print('other')\n")
        self.assertNotEqual(ns.fingerprint(self.root, closure, ns.translator_hash(self.root)),
                            ns.fingerprint(self.root, closure, "x"))

    def test_status_is_missing_stale_or_fresh(self):
        closure = ["lmx-dev/kernel-3/kernel/parser.lm2", "lmx-dev/kernel-3/tests/syntax_check.lm2"]
        self.assertEqual(ns.status(self.root)["state"], "missing")
        self.pin(closure)
        self.assertEqual(ns.status(self.root)["state"], "fresh")
        write(self.root, "lmx-dev/kernel-3/kernel/parser.lm2", "Parser:\n    return: 2\n")
        stale = ns.status(self.root)
        self.assertEqual(stale["state"], "stale")
        self.assertEqual(stale["producer"], ns.FALLBACK_PRODUCER)
        self.assertIn("changed", stale["reason"])

    def test_status_names_a_missing_closure_file_as_stale(self):
        self.pin(["lmx-dev/kernel-3/kernel/parser.lm2", "lmx-dev/kernel-3/tests/syntax_check.lm2"])
        (self.root / "lmx-dev/kernel-3/kernel/parser.lm2").unlink()
        self.assertEqual(ns.status(self.root)["state"], "stale")

    def test_route_answers_only_check_syntax_of_applicable_files(self):
        self.assertIsNone(ns.route(self.root, "check:static", "lmx-dev/kernel-3/kernel/parser.lm2"))
        self.assertIsNone(ns.route(self.root, "check:syntax", "docs/x.lm2"))
        self.assertEqual(ns.route(self.root, "check:syntax", "lmx-dev/kernel-3/kernel/parser.lm2")["state"], "missing")

    def test_check_maps_exit_codes_and_passes_the_file_in_the_environment(self):
        self.pin(["lmx-dev/kernel-3/kernel/parser.lm2", "lmx-dev/kernel-3/tests/syntax_check.lm2"])
        state = ns.status(self.root)
        source = "lmx-dev/kernel-3/kernel/parser.lm2"
        seen = {}

        def fake(argv, env, capture_output, text, timeout, check):
            seen["argv"], seen["file"] = argv, env["LMX_SYNTAX_FILE"]
            return subprocess.CompletedProcess(argv, self.code, self.out, "")

        self.code, self.out = 0, ""
        accepted = ns.check(self.root, source, state, runner=fake)
        self.assertEqual((accepted["syntax"], accepted["result"], accepted["exitCode"]), ("accepted", "passed", 0))
        self.assertEqual(seen["file"], str((self.root / source).resolve()))
        self.assertEqual(accepted["producer"], ns.PRODUCER)
        self.assertFalse(accepted["executesProgram"])

        self.code, self.out = 2, "3:14: expected )\n"
        refused = ns.check(self.root, source, state, runner=fake)
        self.assertEqual((refused["syntax"], refused["result"]), ("rejected", "refused"))
        self.assertEqual(refused["diagnostics"], [{"line": 3, "column": 14, "message": "expected )"}])

        self.code, self.out = 1, "usage: LMX_SYNTAX_FILE must name one source file\n"
        unusable = ns.check(self.root, source, state, runner=fake)
        self.assertEqual(unusable["execution"], "unavailable")
        self.assertIn("usage", unusable["reason"])

    def test_check_reports_a_missing_file_without_running_the_binary(self):
        self.pin(["lmx-dev/kernel-3/kernel/parser.lm2", "lmx-dev/kernel-3/tests/syntax_check.lm2"])

        def never(*args, **kwargs):
            raise AssertionError("the binary must not run for a missing file")

        answer = ns.check(self.root, "lmx-dev/absent.lm2", ns.status(self.root), runner=never)
        self.assertEqual(answer["execution"], "unavailable")


if __name__ == "__main__":
    unittest.main()
