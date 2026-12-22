"""check:static and check:translate by the kernel's tool: the route and the verdict of each exit of the tool. The script in WSL is
replaced by a stand-in that writes what the script writes; nothing is compiled and no VM is used."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

from tools.lmx_dev import incidents, sandbox, slots, tool_checks
from tools.lmx_dev.runner import Runner, machine_lock, write_json
from tools.lmx_dev.sandbox import run as sandbox_run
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
        self.assertFalse(tool_checks.selected(self.root, "check:static", file, "accepted"))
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

    def test_what_is_not_a_check_of_the_tool_runs_nothing(self):
        write(self.root, "lmx-dev/kernel-3/tests/notes.txt", "text\n")
        other = self.runner.run("check:static", "lmx-dev/kernel-3/tests/notes.txt", entry="Sample\\run")
        self.assertEqual((other["execution"], other["result"]), ("unavailable", "notRun"), other)
        write(self.root, "config.json", json.dumps({"version": 1, "lock": str(self.root / "machine.lock.d"), "runs": str(self.root / "runs"),
                                                    "sourceChecks": {"enabled": False}}))
        disabled = Runner(self.root, self.root / "config.json").run("check:static", "lmx-dev/kernel-3/tests/sample.lm2", entry="Sample\\run")
        self.assertEqual((disabled["execution"], disabled["result"]), ("unavailable", "notRun"), disabled)
        self.assertEqual(self.calls, [])

    def test_a_source_changed_during_the_check_is_no_verdict(self):
        source = self.root / "lmx-dev/kernel-3/tests/sample.lm2"

        def execute(argv, cwd, env, output, *rest):
            output.write_text("", encoding="utf-8")
            (output.parent / "tool.out").write_text("", encoding="utf-8")
            (output.parent / "result.txt").write_text(f"tool_exit=0\ntool_sha256={SHA}\nc_sha256={SHA}\n", encoding="utf-8")
            source.write_text("Sample:\n    return: int\n    run:\n        return: 0\n", encoding="utf-8")
            return "completed", 0

        with mock.patch.object(tool_checks, "execute", execute):
            answer = self.runner.run("check:static", "lmx-dev/kernel-3/tests/sample.lm2", entry="Sample\\run")
        self.assertEqual((answer["stale"], answer["result"]), (True, "indeterminate"), answer)

    def test_old_run_folders_are_removed_after_a_completed_request(self):
        self.answer(0)
        for _ in range(4):
            last = self.answer(0)
        runs = Path(last["runDirectory"]).parent
        # three stay by default, and the run of the request itself where its name sorts before them
        self.assertLess(len([path for path in runs.iterdir() if path.is_dir()]), 5)


class SandboxBesideTheChecks(unittest.TestCase):
    def test_an_application_build_runs_with_no_settings_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            runner = Runner(root, root / "no-config.json")
            with mock.patch.object(sandbox, "available_memory_mb", lambda: sandbox.START_MB):
                answer = sandbox_run(runner, root, [sys.executable, "-c", "print('application')"])
            self.assertEqual((answer["execution"], answer["result"]), ("completed", "passed"), answer)
            self.assertEqual(Path(answer["lock"]), root.resolve() / "build/lmx_dev/sandbox-build.lock.d")
            self.assertTrue(Path(answer["receipt"]).is_relative_to(root.resolve() / "build/lmx_dev/runs/sandbox-builds"))
            with mock.patch.object(sandbox, "available_memory_mb", lambda: sandbox.START_MB - 1):
                self.assertEqual(sandbox_run(runner, root, [sys.executable, "-c", "pass"])["result"], "notRun")

    def test_sandbox_uses_its_own_slot_while_the_core_lock_is_held(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            config = root / "config.json"
            core = root / "machine.lock.d"
            write_json(config, {"version": 1, "lock": str(core), "runs": str(root / "runs")})
            runner = Runner(root, config)
            with machine_lock(core, []):
                answer = sandbox_run(runner, root, [sys.executable, "-c", "print('application')"])
                self.assertEqual((answer["execution"], answer["result"]), ("completed", "passed"), answer)
            with machine_lock(core.with_name("sandbox-build.lock.d"), []):
                self.assertEqual(sandbox_run(runner, root, [sys.executable, "-c", "pass"])["result"], "notRun")


if __name__ == "__main__":
    unittest.main()
