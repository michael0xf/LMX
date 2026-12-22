import asyncio
from contextlib import closing, contextmanager
import json
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

from tools.lmx_dev.incidents import category, record
from tools.lmx_dev.graph_tools import GraphTools
from tools.lmx_dev.new_sources import MANIFEST, source_set
from tools.lmx_dev import new_sources
from tools.lmx_dev.runner import Runner, machine_lock, write_json
from tools.lmx_dev.sandbox import run as sandbox_run
from tools.lmx_dev.tests import slots_helper

ROOT = Path(__file__).resolve().parents[3]


class NewSourceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / "lmx-dev/bootstrap", self.root / "lmx-dev/bootstrap",
                        ignore=shutil.ignore_patterns("tests", "__pycache__"))
        self.area = self.root / "lmx-dev/kernel-3"
        self.area.mkdir()
        self.source = self.area / "check.lm2"
        self.source.write_text('include: "<stdio.h>"\nCheck:\n    return: int\n    run:\n'
                               '        stream :@ c.fopen("must-not-execute" "w")\n'
                               '        c.fclose(stream)\n        return: 0\n', encoding="utf-8")
        self.manifest = self.area / MANIFEST
        write_json(self.manifest, {"format": "lmx-bootstrap-check-1", "inputs": ["check.lm2"],
                                   "entry": r"Check\run", "data_model": "lp64", "targetOs": "linux"})
        self.config = self.root / "build/lmx_dev/config.json"
        self.runner = Runner(self.root, self.config)

    def check(self, phase, **kwargs):
        # these tests are of the temporary bootstrap: static and translate are answered by it only where it is named
        if phase != "syntax":
            kwargs.setdefault("closure", "python-bootstrap")
        return self.runner.run("check:" + phase, str(self.source), **kwargs)

    def test_three_phases_automatic_without_legacy_permit_and_no_execution(self):
        for phase in ("syntax", "static", "translate"):
            with self.subTest(phase=phase):
                answer = self.check(phase)
                self.assertEqual((answer["execution"], answer["result"]), ("completed", "passed"), answer)
                self.assertEqual(answer["closure"]["name"], "python-bootstrap")
                self.assertEqual(answer["closure"]["selection"], "automatic" if phase == "syntax" else "explicit")
                self.assertFalse(answer["executesProgram"])
                self.assertFalse(answer["stale"])
                run = Path(answer["runDirectory"])
                self.assertEqual((run / "output.c").exists(), phase == "translate")
                self.assertEqual((run / "closure.json").exists(), phase == "translate")
                self.assertEqual(json.loads(Path(answer["receipt"]).read_text()), answer)
                self.assertFalse((self.root / "must-not-execute").exists())
                self.assertNotIn("catalogue", answer)  # a check writes no catalogue unless it is asked for
                self.assertFalse((self.root / "build/lmx_dev/catalogue/catalogue.sqlite").exists())
        self.assertFalse(self.config.exists(), "source checks must not manufacture a legacy config or permit")
        # the catalogue of the closure, most of the memory of a run, is written by a check only when it is asked: the same
        # three phases then publish it
        for phase in ("syntax", "static", "translate"):
            with self.subTest(phase=phase, catalogue=True):
                answer = self.check(phase, catalogue=True)
                self.assertEqual(answer["result"], "passed", answer)
                self.assertEqual(answer["catalogue"]["filesUpdated"], 1)
                self.assertEqual(answer["catalogue"]["producer"], answer["bootstrapProducerSha256"])
                with closing(sqlite3.connect(self.root / answer["catalogue"]["path"])) as db:
                    self.assertEqual(db.execute('SELECT phase FROM file').fetchone()[0], phase)
                    self.assertGreater(db.execute('SELECT count(*) FROM node').fetchone()[0], 0)
                    if phase != "syntax":
                        self.assertGreater(db.execute('SELECT count(*) FROM decl').fetchone()[0], 0)
                    if phase == "translate":
                        self.assertGreater(db.execute('SELECT count(*) FROM csym').fetchone()[0], 0)

    def test_actual_bootstrap_diagnostics_and_unsupported_form_not_silently_passed(self):
        self.source.write_text("Check:\n    return: int\n    run:\n        return: unknown()\n")
        answer = self.check("static")
        self.assertEqual(answer["result"], "rejected", answer)
        self.assertEqual(answer["diagnosticCount"], 1)
        self.assertEqual(answer["diagnostics"][0]["file"], self.source.relative_to(self.root).as_posix())
        self.assertGreater(answer["diagnostics"][0]["line"], 1)
        self.source.write_text("Check:\n    run:\n        copy(@Check)\n")
        unsupported = self.check("static")
        self.assertEqual((unsupported["execution"], unsupported["result"]), ("unavailable", "notRun"))
        self.source.write_text('Check:\n    return: int\n    run:\n        return: "wrong result"\n')
        translated = self.check("translate")
        self.assertEqual(translated["result"], "rejected", translated)
        self.assertEqual(translated["diagnosticCount"], 1)
        self.assertFalse((Path(translated["runDirectory"]) / "output.c").exists())

    def test_no_entry_is_guessed_and_explicit_entry_works(self):
        self.manifest.unlink()
        self.assertEqual(self.check("syntax")["result"], "passed")
        self.assertEqual(self.check("translate")["result"], "notRun")
        self.assertEqual(self.check("translate", entry=r"Check\run")["result"], "passed")
        for phase in ("static", "translate"):
            for entry in (r"Check\missing", "-missing"):
                answer = self.check(phase, entry=entry)
                self.assertEqual((answer["execution"], answer["result"]), ("unavailable", "notRun"), answer)
        self.source.write_text("First:\n    return: int\n    run:\n        return: 0\n")
        (self.area / "second.lm2").write_text("Second:\n    return: int\n    run:\n        return: 0\n")
        write_json(self.manifest, {"format": "lmx-bootstrap-check-1", "inputs": ["."], "entry": "run",
                                   "data_model": "lp64", "targetOs": "linux"})
        for phase in ("static", "translate"):
            answer = self.check(phase, entry="run")
            self.assertEqual((answer["execution"], answer["result"]), ("unavailable", "notRun"), answer)

    def test_nested_single_declaration_is_bound_in_all_source_routes(self):
        # ed2786628 (Bind nested single declarations and addresses of indexed places) binds this form on
        # purpose: a single declaration inside if: is no longer refused by the emitter. The refusal
        # "physical TYPE-head field place is not bound" remains in graph.py for other forms (lines 1176,
        # 1243, 1304), so this test expects no diagnostic for this one.
        achieved = {"static": "Python bootstrap validation (C lowering in memory)",
                    "translate": "Python bootstrap C translation"}
        self.source.write_text("Check:\n    return: int\n    run:\n        if: 1\n"
                               "            value :int 3\n            return: value\n        return: 0\n")
        for phase in ("static", "translate"):
            with self.subTest(route="check_file", phase=phase):
                answer = self.check(phase)
                self.assertEqual((answer["execution"], answer["result"]), ("completed", "passed"), answer)
                self.assertEqual(answer["achievedPhase"], achieved[phase], answer)
                self.assertFalse(answer["stale"])
                self.assertFalse(answer["executesProgram"])
                self.assertEqual(answer["diagnostics"], [], answer)
                self.assertEqual((Path(answer["runDirectory"]) / "output.c").exists(), phase == "translate")
            with self.subTest(route="catalogue_build", phase=phase):
                tools = GraphTools(self.root)
                # This temporary source tree has no Git history; the actual
                # parser/lowering worker and catalogue ingestion remain real.
                with patch.object(tools, "_revision", return_value="fixture-without-git-history"):
                    answer = tools.catalogue_build("lmx-dev/kernel-3", phase=phase)
                self.assertEqual((answer["execution"], answer["result"]), ("completed", "passed"), answer)
                self.assertEqual(answer["items"][0]["phase"], phase)
                self.assertEqual(answer["producer"], self.check(phase)["bootstrapProducerSha256"], answer)
                self.assertEqual(answer["diagnostics"], [], answer)

    def test_manifest_is_complete_closure_and_cannot_escape_repository(self):
        lib = self.area / "lib.lm2"
        lib.write_text("Library:\n    input:\n        x :int\n        return: int\n        plus:\n            return: x + 1\n")
        self.source.write_text("Check:\n    return: int\n    run:\n        return: Library\\input\\plus(4)\n")
        write_json(self.manifest, {"format": "lmx-bootstrap-check-1", "inputs": ["."], "entry": r"Check\run",
                                   "data_model": "lp64", "targetOs": "linux"})
        answer = self.check("translate")
        self.assertEqual(answer["result"], "passed", answer)
        self.assertEqual(len(answer["sourceFiles"]), 2)
        bad = self.area / "unused.lm2"
        bad.write_text("Unused:\n    value: (\n")
        self.assertEqual(self.check("static")["result"], "rejected")
        write_json(self.manifest, {"format": "lmx-bootstrap-check-1", "inputs": ["../../../outside.lm2"]})
        with self.assertRaises(ValueError):
            source_set(self.root, self.source)

    def test_an_explicit_check_target_replaces_the_manifest_target_only_for_that_check(self):
        primary = source_set(self.root, self.source)
        self.assertEqual((primary["data_model"], primary["target_os"]), ("lp64", "linux"))
        other = source_set(self.root, self.source, target={"data_model": "llp64", "target_os": "win"})
        self.assertEqual((other["data_model"], other["target_os"]), ("llp64", "win"))
        self.assertEqual(other["sources"], primary["sources"])
        again = source_set(self.root, self.source)
        self.assertEqual((again["data_model"], again["target_os"]), ("lp64", "linux"))
        with self.assertRaises(ValueError):
            source_set(self.root, self.source, target={"target_os": "win"})
        with self.assertRaises(ValueError):
            source_set(self.root, self.source, target={"data_model": "llp64", "target_os": "plan9"})
        legacy = self.runner.run("check:translate", str(self.source), closure="accepted",
                                 target={"data_model": "lp64", "target_os": "linux"})
        self.assertEqual((legacy["execution"], legacy["result"]), ("protocolError", "indeterminate"), legacy)
        self.assertIn("target", legacy.get("message", ""))

    def test_a_check_with_an_explicit_target_is_not_reported_stale(self):
        answer = self.runner.run("check:translate", str(self.source), closure="",
                                 entry=r"Check\run", target={"data_model": "llp64", "target_os": "win"})
        self.assertEqual((answer["execution"], answer["result"]), ("completed", "passed"), answer)
        self.assertIs(answer["stale"], False)
        self.assertEqual((answer["dataModel"], answer["targetOs"]), ("llp64", "win"))

    def test_the_legacy_route_keeps_its_permit_and_lock_and_the_source_route_takes_a_slot(self):
        legacy = self.runner.run("check:syntax", str(self.source), closure="accepted")
        self.assertEqual(legacy["result"], "notRun", legacy)
        lock = self.root / "shared/machine.lock.d"
        write_json(self.config, {"version": 1, "lock": str(lock), "runs": str(self.root / "runs"),
                                 "permit": str(self.root / "permit.json"), "operations": {}})
        # The source route waits for no lock of the legacy pipeline: beside its lock it runs (slots.py). A machine whose
        # slots are all taken starts it nowhere, and the answer names the holders and the numbers.
        with machine_lock(lock, []):
            first = self.check("syntax")
            self.assertEqual(first["result"], "passed", first)
            taken = slots_helper.fill()
            try:
                answer = self.check("syntax")
            finally:
                slots_helper.empty(taken)
            self.assertEqual(answer["result"], "notRun", answer)
            self.assertIn("slots are taken", answer["message"])
            self.assertEqual([holder["slot"] for holder in answer["holders"]], list(range(1, 9)))
            # the run announces what the receipt of its own work measured (the first run), rounded up to 16 MiB, beside the reserve
            measured = -(-first["peakRssMiB"] // 16) * 16
            self.assertEqual((answer["numbers"]["needsMiB"], answer["numbers"]["peakMiB"], answer["numbers"]["reserveMb"]),
                             (measured + 512, measured, 512))
            self.assertNotIn("runDirectory", answer)
        self.assertEqual(self.check("syntax")["result"], "passed")
        self.assertFalse((self.root / "permit.json").exists())
        status = self.runner.status()
        self.assertEqual(status["compilerWindow"], "closed")
        self.assertTrue(status["sourceChecks"]["bootstrap"]["configured"])
        self.assertEqual((status["slots"]["freeSlots"], status["slots"]["limit"]), (8, 8))
        # the configuration is read again after the slot is taken: one edited meanwhile starts no run
        real = new_sources.run_slot
        @contextmanager
        def changed_before_start(*args, **kwargs):
            with real(*args, **kwargs):
                data = json.loads(self.config.read_bytes())
                data["description"] = "changed after configuration was loaded"
                write_json(self.config, data)
                yield
        with patch("tools.lmx_dev.new_sources.run_slot", changed_before_start):
            refused = self.check("syntax")
        self.assertEqual(refused["result"], "notRun")
        self.assertIn("configuration changed", refused["message"])
        self.assertNotIn("runDirectory", refused)
        self.assertEqual(slots_helper.names(), [])  # the slot of the refused run is released

    def test_keep_runs_cleanup_runs_after_a_completed_request(self):
        runs = self.root / "build/lmx_dev/runs"
        runs.mkdir(parents=True)
        old_names = []
        for index in range(1, 5):
            name = f"20200101-00000{index}-0000000000{index:02d}"
            folder = runs / name
            folder.mkdir()
            write_json(folder / "receipt.json", {"execution": "completed"})
            old_names.append(name)
        answer = self.check("syntax")
        remaining = sorted(path.name for path in runs.iterdir())
        self.assertEqual((answer["execution"], answer["result"]), ("completed", "passed"), answer)
        self.assertEqual(len(remaining), 3)
        self.assertIn(Path(answer["runDirectory"]).name, remaining)
        self.assertEqual(remaining, sorted(old_names[-2:] + [Path(answer["runDirectory"]).name]))

    def test_source_changes_are_not_a_successful_verdict(self):
        from tools.lmx_dev.process import execute
        def edit_after(*args, **kwargs):
            result = execute(*args, **kwargs)
            self.source.write_text(self.source.read_text() + "# changed during check\n")
            return result
        with patch("tools.lmx_dev.new_sources.execute", edit_after):
            answer = self.check("syntax")
        self.assertTrue(answer["stale"], answer)
        self.assertEqual(answer["result"], "indeterminate")

    def test_unsupported_extension_and_disabled_route_do_not_use_legacy_frontend(self):
        lm3 = self.area / "new.lm3"
        lm3.write_text("New:\n")
        answer = self.runner.run("check:syntax", str(lm3))
        self.assertEqual((answer["execution"], answer["result"]), ("unavailable", "notRun"))
        write_json(self.config, {"version": 1, "bootstrapSourceChecks": {"enabled": False}, "operations": {}})
        self.assertEqual(self.check("syntax")["result"], "notRun")


class ParityTests(unittest.TestCase):
    def test_incident_categories_persist_without_changing_source_rejection_to_server_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp) / "config.json"
            source = {"execution": "completed", "result": "rejected", "message": "bad source"}
            note = record(config, "check_file", 7, source)
            self.assertEqual(note["kind"], "sourceRejected")
            self.assertEqual(note["requestId"], 7)
            journal = json.loads((Path(tmp) / "lmx-dev-errors.jsonl").read_text())
            self.assertEqual(journal, note)
            for payload, kind in (({"status": "indexError"}, "serverError"),
                                  ({"execution": "crash"}, "producerError"),
                                  ({"execution": "cancelled"}, "cancelled"),
                                  ({"execution": "resourceLimit"}, "resourceLimit"),
                                  ({"execution": "unavailable"}, "notRun"),
                                  ({"stale": True}, "stale")):
                self.assertEqual(category(payload), kind)

    def test_sandbox_uses_second_slot_even_when_core_closed_or_busy(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            config = root / "config.json"
            core = root / "machine.lock.d"
            write_json(config, {"version": 1, "lock": str(core), "runs": str(root / "runs"), "operations": {}})
            runner = Runner(root, config)
            with machine_lock(core, []):
                answer = sandbox_run(runner, root, [sys.executable, "-c", "print('application')"])
                self.assertEqual((answer["execution"], answer["result"]), ("completed", "passed"), answer)
            with machine_lock(core.with_name("sandbox-build.lock.d"), []):
                self.assertEqual(sandbox_run(runner, root, [sys.executable, "-c", "pass"])["result"], "notRun")
            self.assertFalse((root / "permit.json").exists())


class BootstrapProtocolTests(unittest.IsolatedAsyncioTestCase):
    async def test_real_stdio_new_source_route_and_incident_metadata(self):
        from tools.lmx_dev.stdio_client import Client
        fixture = NewSourceTests()
        fixture.setUp()
        try:
            async with Client(fixture.root) as client:
                listed = {tool["name"]: tool for tool in await client.list_tools()}
                self.assertEqual(set(listed), {"get_spec_rule", "check_file", "bootstrap", "service_status", "check_docs_edit",
                                              "catalogue_build", "query_catalogue", "check_doc_examples", "graph_diff"})
                self.assertIn("entry", listed["check_file"]["inputSchema"]["properties"])
                answer = await client.call_tool("service_status", {})
                self.assertEqual((answer["sourceChecks"]["name"], answer["sourceChecks"]["bootstrap"]["name"]), ("kernel-tool", "python-bootstrap"))
                for phase in ("syntax", "static", "translate"):
                    answer = await client.call_tool("check_file", {"file": str(fixture.source), "phase": phase,
                                                                  "closure": "python-bootstrap"})
                    self.assertEqual(answer["result"], "passed", answer)
                    self.assertNotIn("catalogue", answer)  # a check through the service writes no catalogue
                    self.assertEqual(answer["slot"], 1)  # the run took the first slot of the machine and released it
                self.assertFalse((fixture.root / "build/lmx_dev/catalogue/catalogue.sqlite").exists())
                fixture.source.write_text("Check:\n    return: int\n    run:\n        return: missing()\n")
                reply = await client.call_tool("check_file", {"file": str(fixture.source), "phase": "static",
                                                        "closure": "python-bootstrap"}, raw=True)
                answer = reply["structuredContent"]
                self.assertFalse(reply["isError"])
                self.assertEqual(answer["result"], "rejected")
                self.assertEqual(answer["diagnostics"][0]["file"], fixture.source.relative_to(fixture.root).as_posix())
                incident = reply["_meta"]["lmx-dev/incident"]
                self.assertEqual(incident["kind"], "sourceRejected")
                journal = fixture.root / "build/lmx_dev/lmx-dev-errors.jsonl"
                self.assertEqual(json.loads(journal.read_text().splitlines()[-1]), incident)
                self.assertFalse((fixture.root / "must-not-execute").exists())
        finally:
            fixture.doCleanups()


if __name__ == "__main__":
    unittest.main()
