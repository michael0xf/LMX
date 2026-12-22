"""check:static and check:translate by the kernel's tool: the route and the verdict of each exit of the tool. The script in WSL is
replaced by a stand-in that writes what the script writes; nothing is compiled and no VM is used."""
from __future__ import annotations

from pathlib import Path
import tempfile
import unittest
from unittest import mock

from tools.lmx_dev import incidents, slots, tool_checks
from tools.lmx_dev.runner import Runner
from tools.lmx_dev.tests.test_native_syntax import write

SHA = "a" * 64


class ToolCase(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        write(self.root, "lmx-dev/kernel-3/kernel/reader.lm2", "reader\n")
        write(self.root, "lmx-dev/kernel-3/tests/sample.lm2", "Sample:\n    return: int\n")
        for name in tool_checks.SCRIPTS:
            write(self.root, name, "script\n")
        self.runner = Runner(self.root, self.root / "no-config.json")
        self.calls = []
        # the slot of a run asks the machine for its free memory: the test hands it a memory of its own, or a busy
        # machine would fail it with nothing said of the code
        admit = slots.admit
        patch = mock.patch.object(slots, "admit", lambda *args, **named: admit(*args, **{**named, "memory": lambda: 64000}))
        patch.start()
        self.addCleanup(patch.stop)

    def answer(self, tool_exit, said="", script_exit=0, written=True, operation="check:static", log=""):
        def execute(argv, cwd, env, output, timeout, cancel, floor=0, observe=None):
            run = output.parent
            self.calls.append(argv)
            output.write_text(log, encoding="utf-8")
            if written:
                (run / "tool.out").write_text(said, encoding="utf-8")
                (run / "result.txt").write_text(f"tool_exit={tool_exit}\ntool_sha256={SHA}\n"
                                                + (f"c_sha256={SHA}\n" if tool_exit == 0 else ""), encoding="utf-8")
                if operation == "check:translate" and tool_exit == 0:
                    for name in ("output.c", "output.lmx", "closure.txt"):
                        (run / name).write_text(name, encoding="utf-8")
            return "completed", script_exit

        with mock.patch.object(tool_checks, "execute", execute):
            return self.runner.run(operation, "lmx-dev/kernel-3/tests/sample.lm2", entry="Sample\\run")

    def test_the_route_of_static_and_translate(self):
        file = "lmx-dev/kernel-3/tests/sample.lm2"
        self.assertTrue(tool_checks.selected(self.root, "check:static", file, ""))
        self.assertTrue(tool_checks.selected(self.root, "check:translate", "elsewhere/x.lm2", tool_checks.NAME))
        self.assertFalse(tool_checks.selected(self.root, "check:static", file, "python-bootstrap"))
        self.assertFalse(tool_checks.selected(self.root, "check:syntax", file, ""))
        self.assertFalse(tool_checks.selected(self.root, "check:static", "elsewhere/x.lm2", ""))

    def test_the_verdict_is_the_exit_of_the_tool(self):
        passed = self.answer(0)
        self.assertEqual((passed["execution"], passed["result"], passed["exitCode"], passed["toolSha256"]), ("completed", "passed", 0, SHA))
        self.assertEqual(self.calls[-1][-2:], ["static", "Sample\\run"])
        self.assertNotIn("artifacts", passed)
        translated = self.answer(0, operation="check:translate")
        self.assertEqual(sorted(Path(name).name for name in translated["artifacts"]), ["closure.txt", "output.c", "output.lmx"])
        refused = self.answer(9, "kernel/reader.lm2:3: unclosed parenthesized form\ntool: exit 9\n")
        self.assertEqual((refused["result"], refused["diagnostics"]), ("refused", [
            {"file": "lmx-dev/kernel-3/kernel/reader.lm2", "line": 3, "message": "unclosed parenthesized form"}]))
        waiting = self.answer(9, "test/sample.lm2:2: form not written yet: a sign of no width\ntool: exit 9\n")
        self.assertEqual((waiting["execution"], waiting["result"], waiting["diagnostics"][0]["file"]),
                         ("unavailable", "notRun", "lmx-dev/kernel-3/tests/sample.lm2"))
        walk = self.answer(15, "a form is not written yet: return_local_address return\nin Sample\\run\nthe unit is refused\ntool: exit 11\n")
        self.assertEqual((walk["execution"], walk["result"], walk["message"]), ("completed", "notTranslated", tool_checks.NOT_TRANSLATED))
        self.assertEqual(walk["diagnostics"], [
            {"note": "return_local_address return", "place": "in Sample\\run",
             "message": "a form is not written yet: return_local_address return"}, {"message": "the unit is refused"}])
        self.assertEqual(incidents.category(walk), "notTranslated")
        for tool_exit, line in ((7, "the recipe names an executed check"), (13, "tool: the graph of the program has no spelling"),
                               (14, "tool: the imprint: the part of the graph or its class is not made")):
            other = self.answer(tool_exit, f"{line}\ntool: exit {tool_exit}\n")
            self.assertEqual((other["result"], other["execution"]), ("notRun", "completed"), other)
            self.assertIn(line, other["message"])

    def test_what_did_not_run_is_said(self):
        nothing = self.answer(0, written=False, script_exit=20, log="no entry and no root code: there is nothing to translate\n")
        self.assertEqual((nothing["execution"], nothing["result"]), ("unavailable", "notRun"))
        self.assertIn("nothing to translate", nothing["message"])
        silent = self.answer(0, written=False, script_exit=2)
        self.assertEqual((silent["execution"], silent["result"]), ("protocolError", "indeterminate"))


if __name__ == "__main__":
    unittest.main()
