import json
import os
import tempfile
import unittest
from pathlib import Path

from tools.lmx_dev import native_syntax as ns

SHA_A = "a" * 64
SHA_B = "b" * 64


class Done:
    """What subprocess.run returns, for a stand-in runner."""

    def __init__(self, returncode=0, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


class Recorder:
    """A stand-in for subprocess.run: records each call and answers from the given list (then exit 0, no output)."""

    def __init__(self, *answers):
        self.calls = []
        self.answers = list(answers)

    def __call__(self, argv, **kwargs):
        self.calls.append((argv, kwargs))
        return self.answers.pop(0) if self.answers else Done()


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


class NativeSyntaxTest(unittest.TestCase):
    def setUp(self):
        ns._VERIFIED.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        write(self.root, "lmx-dev/bootstrap/translator.py", "print('translator')\n")
        write(self.root, "lmx-dev/kernel-3/tests/syntax_check.lm2", "entry\n")
        write(self.root, "lmx-dev/kernel-3/kernel/reader.lm2", "reader\n")
        write(self.root, "lmx-dev/kernel-3/tests/sample.lm2", "x: 1\n")
        write(self.root, "lmx-dev/kernel-3/bootstrap-check.json", json.dumps(
            {"format": "lmx-bootstrap-check-1", "inputs": ["kernel/reader.lm2", "tests/syntax_check.lm2", "tests/sample.lm2"],
             "entry": "tests/syntax_check.lm2", "data_model": "lp64", "targetOs": "linux"}))
        self.closure = ["lmx-dev/kernel-3/kernel/reader.lm2", "lmx-dev/kernel-3/tests/syntax_check.lm2"]

    def tearDown(self):
        self.tmp.cleanup()

    def make_pin(self, sha=SHA_A, closure=None):
        closure = self.closure if closure is None else closure
        inputs = ns.input_paths(self.root)
        translator = ns.translator_hash(self.root)
        pin = {"format": ns.PIN_FORMAT, "closure": closure, "inputs": inputs, "binarySha256": sha, "sourceCommit": "c0ffee",
               "runId": "r1", "built": "2026-12-18T07:00:00", "translator": translator,
               "fingerprint": ns.fingerprint(self.root, closure, translator, inputs)}
        (self.root / ns.BUILD_DIR).mkdir(parents=True, exist_ok=True)
        (self.root / ns.BUILD_DIR / ns.PIN).write_text(json.dumps(pin), encoding="utf-8")
        return pin

    def sha_line(self, sha):
        return Done(0, f"{sha}  {ns.BINARY}\n".encode())

    def test_applies_to_every_lmx_source_of_the_repository(self):
        for name in ("lmx-dev/kernel-3/kernel/reader.lm2", "src\\main.lm2", "./docs/x.lm2", "dev/k3-actors/fable/tool-draft.lm2",
                     "docs/a.lm3", "a.lmx", "docs/A.LM2"):
            with self.subTest(name=name):
                self.assertTrue(ns.applies(name), name)
        for name in ("lmx-dev/notes.txt", "docs/a.md", "C:/x.lm2", "/abs/x.lm2", "../x.lm2", "a/../x.lm2", "docs/", "x.lm2.bak"):
            with self.subTest(name=name):
                self.assertFalse(ns.applies(name), name)

    def test_a_source_elsewhere_in_the_repository_is_answered_by_the_native_checker(self):
        self.make_pin(SHA_A)
        write(self.root, "dev/fable/tool.lm2", "Tool:\n    return: int\n")
        write(self.root, "docs/example.lm3", "x :int 1\n")
        runner = Recorder(self.sha_line(SHA_A), Done(0, b"producer: kernel-3 reader\n"), Done(0, b"producer: kernel-3 reader\n"))
        for name in ("dev/fable/tool.lm2", "docs/example.lm3"):
            answer = ns.check(self.root, name, ns.status(self.root, runner), runner)
            self.assertEqual((answer["execution"], answer["result"], answer["producer"]), ("completed", "passed", "kernel-3 reader"), answer)
            self.assertEqual(answer["file"], name)
        # while the pin does not match, the same source is answered «unavailable» and nothing else answers in its place
        ns._VERIFIED.clear()  # the SHA of the binary is read once per pin for the process
        stale = ns.status(self.root, Recorder(self.sha_line(SHA_B)))
        answer = ns.check(self.root, "dev/fable/tool.lm2", stale, Recorder())
        self.assertEqual((answer["execution"], answer["result"], answer["producer"]), ("unavailable", "notRun", ns.NATIVE_UNAVAILABLE), answer)
        self.assertIn("stale", answer["reason"])

    def test_check_many_reads_a_list_in_one_call_and_keeps_the_order(self):
        files = []
        for number in range(3):
            path = self.root / ns.BUILD_DIR / "page" / f"f{number}.lm2"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("x :int 1\n", encoding="utf-8")
            files.append(path)
        text = ("### 1 0\nproducer: kernel-3 reader\n### 2 2\nproducer: kernel-3 reader\n3:5: unexpected dot\n"
                "### 3 1\nrefused: cannot read the file\n")
        runner = Recorder(Done(0, text.encode()))
        answer = ns.check_many(self.root, files, {"state": "fresh", "binarySha256": SHA_A}, runner)
        argv, _kwargs = runner.calls[0]
        self.assertEqual(argv[:6], ["wsl.exe", "-d", "Ubuntu", "--exec", "sh", ns.wsl_path(self.root / ns.WSL_MANY_SCRIPT)])
        self.assertEqual(argv[6:], [ns.wsl_path(files[0].parent / "files.txt"), SHA_A])
        listed = (files[0].parent / "files.txt").read_text(encoding="utf-8")
        self.assertEqual(listed.splitlines(), [ns.wsl_path(path) for path in files])
        self.assertEqual(answer["execution"], "completed")
        self.assertEqual([row["exitCode"] for row in answer["results"]], [0, 2, 1])
        self.assertEqual(answer["results"][1]["diagnostics"], [{"line": 3, "column": 5, "message": "unexpected dot"}])
        self.assertEqual(answer["results"][2]["diagnostics"], [{"text": "refused: cannot read the file"}])
        self.assertEqual([row["producer"] for row in answer["results"]], ["kernel-3 reader", "kernel-3 reader", ns.PRODUCER])

    def test_check_many_answers_unavailable_without_the_list_or_with_a_refusing_script(self):
        folder = self.root / ns.BUILD_DIR / "page"
        folder.mkdir(parents=True)
        files = [folder / "f1.lm2"]
        files[0].write_text("x :int 1\n", encoding="utf-8")
        runner = Recorder()
        answer = ns.check_many(self.root, files, {"state": "stale", "reason": "a file changed"}, runner)
        self.assertEqual((answer["execution"], answer["reason"]), ("unavailable", "native route unavailable (stale): a file changed"))
        self.assertEqual(runner.calls, [])
        for code, output in ((3, b"binary sha256 x differs from the pinned a; nothing run\n"), (4, b"no list of files\n"), (1, b"sh: not found\n")):
            runner = Recorder(Done(code, b"", output))
            answer = ns.check_many(self.root, files, {"state": "fresh", "binarySha256": SHA_A}, runner)
            self.assertEqual((answer["execution"], answer["results"]), ("unavailable", []))
            self.assertIn(output.decode().strip().split("\n")[0][:40], answer["reason"])
        runner = Recorder(Done(0, b"### 1 0\n### 3 0\n"))
        answer = ns.check_many(self.root, files + [folder / "f2.lm2"], {"state": "fresh", "binarySha256": SHA_A}, runner)
        self.assertEqual(answer["execution"], "unavailable")
        self.assertIn("2 of 2 files", answer["reason"])
        self.assertEqual(ns.check_many(self.root, [], {"state": "fresh", "binarySha256": SHA_A}, Recorder())["execution"], "completed")

    def test_pin_status_reads_the_pin_without_starting_anything(self):
        self.assertEqual(ns.pin_status(self.root), {"pin": "missing"})
        pin = self.make_pin(SHA_A)
        status = ns.pin_status(self.root)
        self.assertEqual((status["pin"], status["filesMatch"], status["binarySha256"], status["sourceCommit"]),
                         ("present", True, SHA_A, "c0ffee"))
        self.assertEqual((status["built"], "translator" in (self.root / ns.BUILD_DIR / ns.PIN).read_text(encoding="utf-8")),
                         ("2026-12-18T07:00:00", True))
        write(self.root, "lmx-dev/kernel-3/kernel/reader.lm2", "reader changed\n")
        self.assertFalse(ns.pin_status(self.root)["filesMatch"])
        (self.root / ns.BUILD_DIR / ns.PIN).write_text("{not json", encoding="utf-8")
        self.assertEqual(ns.pin_status(self.root), {"pin": "unreadable"})

    def test_the_native_check_holds_a_slot_while_it_runs_and_a_full_machine_refuses_it(self):
        """Through the runner the native check is a run of the machine (slots.py): it holds a slot while the checker runs
        and releases it; a machine whose slots are all taken starts the checker nowhere and is answered notRun."""
        from unittest import mock
        from tools.lmx_dev import runner as service
        from tools.lmx_dev.tests import slots_helper
        self.make_pin(SHA_A)
        service_runner = service.Runner(self.root, self.root / "config.json")  # no configuration file: the default slots
        fresh = dict(state="fresh", binarySha256=SHA_A)
        seen = []
        def fake_check(root, file, state, *args, **kwargs):
            seen.append(slots_helper.names())  # the slots that exist while the checker runs
            return {"operation": "check:syntax", "file": file, "result": "passed"}
        with mock.patch.object(ns, "route", lambda root, operation, file, runner=None: dict(fresh)), \
                mock.patch.object(ns, "check", fake_check):
            answer = service_runner.run("check:syntax", "lmx-dev/kernel-3/tests/sample.lm2")
            self.assertEqual(answer["result"], "passed")
            self.assertEqual(seen, [["1.d"]])
            self.assertEqual(slots_helper.names(), [])  # released
            taken = slots_helper.fill()
            try:
                answer = service_runner.run("check:syntax", "lmx-dev/kernel-3/tests/sample.lm2")
            finally:
                slots_helper.empty(taken)
        self.assertEqual({key: answer[key] for key in ("operation", "file", "execution", "result", "syntax", "exitCode", "executesProgram")},
                         {"operation": "check:syntax", "file": "lmx-dev/kernel-3/tests/sample.lm2", "execution": "unavailable",
                          "result": "notRun", "syntax": None, "exitCode": None, "executesProgram": False}, answer)
        self.assertIn("All 8 slots are taken", answer["message"])
        self.assertEqual(len(answer["holders"]), 8)
        self.assertEqual(answer["numbers"]["needsMiB"], 64 + 512)  # the peak of check:syntax beside the reserve
        self.assertEqual(answer["nativeSyntax"]["state"], "fresh")
        self.assertEqual(seen, [["1.d"]])  # the checker was not started again

    def test_parse_line_reads_the_three_fields_and_keeps_other_text(self):
        self.assertEqual(ns.parse_line("3:5: expected ':'"), {"line": 3, "column": 5, "message": "expected ':'"})
        self.assertEqual(ns.parse_line("usage"), {"text": "usage"})

    def test_fingerprint_follows_the_closure_inputs_and_the_translator(self):
        inputs = ns.input_paths(self.root)
        base = ns.fingerprint(self.root, self.closure, "t1", inputs)
        self.assertEqual(base, ns.fingerprint(self.root, self.closure, "t1", inputs))
        self.assertNotEqual(base, ns.fingerprint(self.root, self.closure, "t2", inputs))
        self.assertNotEqual(base, ns.fingerprint(self.root, self.closure, "t1", inputs[:-1]))
        write(self.root, "lmx-dev/kernel-3/kernel/reader.lm2", "changed\n")
        self.assertNotEqual(base, ns.fingerprint(self.root, self.closure, "t1", inputs))
    def test_status_is_missing_without_a_pin_and_names_the_route(self):
        state = ns.status(self.root, Recorder())
        self.assertEqual(state["state"], "missing")
        self.assertEqual(state["producer"], ns.NATIVE_UNAVAILABLE)

    def test_status_is_stale_when_a_closure_file_changes(self):
        self.make_pin()
        write(self.root, "lmx-dev/kernel-3/kernel/reader.lm2", "changed\n")
        self.assertEqual(ns.status(self.root, Recorder())["state"], "stale")

    def test_pin_stays_fresh_when_a_file_outside_the_reached_list_changes(self):
        # the pin lists only reader.lm2: sample.lm2 is not among the files the translation reached
        self.make_pin(SHA_A, closure=["lmx-dev/kernel-3/kernel/reader.lm2"])
        write(self.root, "lmx-dev/kernel-3/tests/sample.lm2", "x: 2\n")
        self.assertEqual(ns.status(self.root, Recorder(self.sha_line(SHA_A)))["state"], "fresh")

    def test_pin_goes_stale_when_a_file_inside_the_reached_list_changes(self):
        self.make_pin(SHA_A, closure=["lmx-dev/kernel-3/kernel/reader.lm2"])
        write(self.root, "lmx-dev/kernel-3/kernel/reader.lm2", "changed\n")
        self.assertEqual(ns.status(self.root, Recorder(self.sha_line(SHA_A)))["state"], "stale")

    def set_inputs(self, inputs):
        write(self.root, "lmx-dev/kernel-3/bootstrap-check.json", json.dumps(
            {"format": "lmx-bootstrap-check-1", "inputs": inputs, "entry": "tests/syntax_check.lm2",
             "data_model": "lp64", "targetOs": "linux"}))

    def test_pin_goes_stale_when_an_input_is_added(self):
        self.make_pin(SHA_A, closure=["lmx-dev/kernel-3/kernel/reader.lm2"])
        write(self.root, "lmx-dev/kernel-3/tests/extra.lm2", "extra\n")
        self.set_inputs(["kernel/reader.lm2", "tests/syntax_check.lm2", "tests/sample.lm2", "tests/extra.lm2"])
        state = ns.status(self.root, Recorder(self.sha_line(SHA_A)))
        self.assertEqual(state["state"], "stale")
        self.assertIn("input list", state["reason"])

    def test_pin_goes_stale_when_an_input_is_removed(self):
        self.make_pin(SHA_A, closure=["lmx-dev/kernel-3/kernel/reader.lm2"])
        self.set_inputs(["kernel/reader.lm2", "tests/syntax_check.lm2"])
        self.assertEqual(ns.status(self.root, Recorder(self.sha_line(SHA_A)))["state"], "stale")

    def test_pin_goes_stale_when_a_listed_input_is_missing(self):
        self.make_pin(SHA_A, closure=["lmx-dev/kernel-3/kernel/reader.lm2"])
        (self.root / "lmx-dev/kernel-3/tests/sample.lm2").unlink()
        self.assertEqual(ns.status(self.root, Recorder(self.sha_line(SHA_A)))["state"], "stale")

    def test_finish_refuses_inputs_changed_after_the_request(self):
        self.write_result(self.make_request())
        self.set_inputs(["kernel/reader.lm2", "tests/syntax_check.lm2"])
        with self.assertRaises(RuntimeError):
            ns.finish(self.root)

    def test_input_files_are_the_lm2_files_of_the_listed_directories(self):
        self.set_inputs(["kernel", "tests"])
        write(self.root, "lmx-dev/kernel-3/tests/a.lm2", "a\n")
        write(self.root, "lmx-dev/kernel-3/tests/nested/b.lm2", "b\n")
        write(self.root, "lmx-dev/kernel-3/tests/notes.txt", "not a source\n")
        self.assertEqual(ns.input_paths(self.root), sorted([
            "lmx-dev/kernel-3/kernel/reader.lm2", "lmx-dev/kernel-3/tests/a.lm2", "lmx-dev/kernel-3/tests/nested/b.lm2",
            "lmx-dev/kernel-3/tests/sample.lm2", "lmx-dev/kernel-3/tests/syntax_check.lm2"]))

    def test_pin_goes_stale_when_a_file_is_added_to_a_listed_directory(self):
        self.set_inputs(["tests"])
        self.make_pin(SHA_A, closure=["lmx-dev/kernel-3/tests/syntax_check.lm2"])
        write(self.root, "lmx-dev/kernel-3/tests/new_probe.lm2", "new\n")
        state = ns.status(self.root, Recorder(self.sha_line(SHA_A)))
        self.assertEqual(state["state"], "stale")
        self.assertIn("input list", state["reason"])

    def test_pin_stays_fresh_when_a_non_source_file_is_added_to_a_listed_directory(self):
        self.set_inputs(["tests"])
        self.make_pin(SHA_A, closure=["lmx-dev/kernel-3/tests/syntax_check.lm2"])
        write(self.root, "lmx-dev/kernel-3/tests/notes.txt", "not a source\n")
        self.assertEqual(ns.status(self.root, Recorder(self.sha_line(SHA_A)))["state"], "fresh")

    def test_pin_goes_stale_when_a_file_is_removed_from_a_listed_directory(self):
        self.set_inputs(["tests"])
        self.make_pin(SHA_A, closure=["lmx-dev/kernel-3/tests/syntax_check.lm2"])
        (self.root / "lmx-dev/kernel-3/tests/sample.lm2").unlink()
        self.assertEqual(ns.status(self.root, Recorder(self.sha_line(SHA_A)))["state"], "stale")

    def test_a_listed_input_that_does_not_exist_is_an_error(self):
        self.make_pin(SHA_A)
        self.set_inputs(["kernel/missing.lm2"])
        with self.assertRaises(ValueError):
            ns.input_paths(self.root)
        state = ns.status(self.root, Recorder(self.sha_line(SHA_A)))
        self.assertEqual(state["state"], "stale")
        self.assertIn("cannot be read", state["reason"])

    def test_translated_files_are_the_sources_of_the_run_mapped_to_the_repository(self):
        run = self.root / "run"
        run.mkdir()
        (run / "closure.json").write_text(json.dumps({"sources": [{"path": "b.lm2"}, {"path": "a.lm2"}]}), encoding="utf-8")
        (run / "request.json").write_text(json.dumps({"sourceMapping": {
            "a.lm2": "lmx-dev/kernel-3/kernel/reader.lm2", "b.lm2": "lmx-dev/kernel-3/tests/sample.lm2"}}), encoding="utf-8")
        self.assertEqual(ns.translated_files(run), ["lmx-dev/kernel-3/kernel/reader.lm2", "lmx-dev/kernel-3/tests/sample.lm2"])

    def test_check_names_the_reader_as_the_producer_of_an_accepted_answer(self):
        write(self.root, "lmx-dev/kernel-3/tests/probe_case.lm2", "x\n")
        state = {"state": "fresh"}
        answer = ns.check(self.root, "lmx-dev/kernel-3/tests/probe_case.lm2", state,
                          runner=Recorder(Done(0, b"producer: kernel-3 reader\n")))
        self.assertEqual(answer["producer"], "kernel-3 reader")
        self.assertEqual(answer["syntax"], "accepted")
        self.assertEqual(answer["diagnostics"], [])

    def test_check_names_the_p0_fallback_and_keeps_its_refusal(self):
        write(self.root, "lmx-dev/kernel-3/tests/probe_case.lm2", "x\n")
        state = {"state": "fresh"}
        answer = ns.check(self.root, "lmx-dev/kernel-3/tests/probe_case.lm2", state, runner=Recorder(Done(
            2, b"producer: kernel-3 P0 (the reader does not write this form yet)\n3:4: a message\n")))
        self.assertEqual(answer["producer"], "kernel-3 P0 (the reader does not write this form yet)")
        self.assertEqual(answer["syntax"], "rejected")
        self.assertEqual(answer["diagnostics"], [{"line": 3, "column": 4, "message": "a message"}])

    def test_status_is_stale_for_a_pin_of_an_older_format(self):
        pin = self.make_pin()
        pin["format"] = "lmx-syntax-pin-1"
        (self.root / ns.BUILD_DIR / ns.PIN).write_text(json.dumps(pin), encoding="utf-8")
        self.assertEqual(ns.status(self.root, Recorder())["state"], "stale")

    def test_status_is_fresh_when_the_binary_in_the_vm_has_the_pinned_sha(self):
        self.make_pin(SHA_A)
        runner = Recorder(self.sha_line(SHA_A))
        self.assertEqual(ns.status(self.root, runner)["state"], "fresh")
        self.assertEqual(runner.calls[0][0], ["wsl.exe", "-d", "Ubuntu", "--exec", "sha256sum", ns.BINARY])

    def test_status_is_stale_when_the_binary_in_the_vm_differs(self):
        self.make_pin(SHA_A)
        state = ns.status(self.root, Recorder(self.sha_line(SHA_B)))
        self.assertEqual(state["state"], "stale")
        self.assertIn("SHA-256", state["reason"])

    def test_route_answers_only_check_syntax_of_applicable_files(self):
        self.assertIsNone(ns.route(self.root, "check:translate", "lmx-dev/kernel-3/kernel/reader.lm2", Recorder()))
        self.assertIsNone(ns.route(self.root, "check:syntax", "docs/a.md", Recorder()))
        state = ns.route(self.root, "check:syntax", "lmx-dev/kernel-3/kernel/reader.lm2", Recorder())
        self.assertEqual(state["state"], "missing")

    def test_check_runs_the_binary_through_wsl_with_the_file_path_and_no_shell(self):
        self.make_pin(SHA_A)
        runner = Recorder(self.sha_line(SHA_A), Done(0, b""))
        state = ns.status(self.root, runner)
        result = ns.check(self.root, "lmx-dev/kernel-3/tests/sample.lm2", state, runner)
        argv, kwargs = runner.calls[1]
        path_in_vm = ns.wsl_path((self.root / "lmx-dev/kernel-3/tests/sample.lm2").resolve())
        self.assertEqual(argv, ["wsl.exe", "-d", "Ubuntu", "--exec", "env", f"LMX_SYNTAX_FILE={path_in_vm}", ns.BINARY])
        self.assertTrue(path_in_vm.startswith("/mnt/"))
        self.assertNotIn("input", kwargs)
        self.assertNotIn("sh", argv)
        self.assertEqual(result["result"], "passed")
        self.assertEqual(result["exitCode"], 0)

    def test_check_exit_2_is_a_refusal_with_its_diagnostics(self):
        self.make_pin(SHA_A)
        runner = Recorder(self.sha_line(SHA_A), Done(2, b"1:4: unclosed parenthesized form\n"))
        state = ns.status(self.root, runner)
        result = ns.check(self.root, "lmx-dev/kernel-3/tests/sample.lm2", state, runner)
        self.assertEqual(result["result"], "refused")
        self.assertEqual(result["diagnostics"], [{"line": 1, "column": 4, "message": "unclosed parenthesized form"}])

    def test_check_any_other_exit_is_unavailable(self):
        self.make_pin(SHA_A)
        runner = Recorder(self.sha_line(SHA_A), Done(1, b"", b"cannot read the source file"))
        state = ns.status(self.root, runner)
        result = ns.check(self.root, "lmx-dev/kernel-3/tests/sample.lm2", state, runner)
        self.assertEqual(result["execution"], "unavailable")
        self.assertEqual(result["result"], "notRun")

    def test_check_refuses_a_state_that_is_not_fresh_and_runs_nothing(self):
        runner = Recorder()
        state = ns.status(self.root, runner)
        result = ns.check(self.root, "lmx-dev/kernel-3/tests/sample.lm2", state, runner)
        self.assertEqual(result["producer"], ns.NATIVE_UNAVAILABLE)
        self.assertEqual(runner.calls, [])

    def test_unavailable_answer_is_labelled_and_runs_nothing(self):
        state = ns.status(self.root, Recorder())
        answer = ns.unavailable("lmx-dev/kernel-3/tests/sample.lm2", state)
        self.assertEqual(answer["execution"], "unavailable")
        self.assertEqual(answer["producer"], ns.NATIVE_UNAVAILABLE)
        self.assertIn("native route unavailable", answer["reason"])
        self.assertFalse(answer["executesProgram"])

    def test_no_gcc_and_no_stdin_remain_in_the_module(self):
        source = Path(ns.__file__).read_text(encoding="utf-8").lower()
        self.assertNotIn("gcc", source)
        self.assertNotIn("mingw", source)
        self.assertNotIn("/dev/stdin", source)
        self.assertFalse(hasattr(ns, "DEFAULT_CC"))

    def test_cflags_enable_the_libatomic_builtins_of_the_kernel_natives(self):
        flags = ns.CFLAGS.split()
        self.assertIn("-DLMX_USE_PTHREAD_TLS=1", flags)
        self.assertIn("-DLMX_USE_LIBATOMIC=1", flags)
        self.assertEqual(ns.LDFLAGS, "-pthread")

    def test_wsl_path_maps_a_drive_path_to_mnt(self):
        self.assertEqual(ns.wsl_path("C:/Nyasha_Planet/LMX"), "/mnt/c/Nyasha_Planet/LMX")
        self.assertEqual(ns.wsl_path("C:\\Nyasha_Planet\\LMX\\build"), "/mnt/c/Nyasha_Planet/LMX/build")
        with self.assertRaises(ValueError):
            ns.wsl_path("build/lmx_dev")

    def request_directory(self):
        return self.root / ns.BUILD_DIR / ns.REQUEST_DIR

    def test_request_then_finish_writes_the_pin_for_the_matching_result(self):
        c_file = self.root / "output.c"
        c_file.write_text("int main(void) { return 0; }\n", encoding="utf-8", newline="\n")
        request = ns.write_request(self.root, c_file, self.closure, "abc123")
        env = (self.request_directory() / "request.env").read_text(encoding="utf-8")
        self.assertIn(f"tcc_sha256={ns.TCC_SHA256}", env)
        self.assertIn(f"binary={ns.BINARY}", env)
        self.assertIn("cflags=-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1", env)
        self.assertEqual(request["wslCommand"][:5], ["wsl.exe", "-d", "Ubuntu", "--exec", "sh"])
        (self.request_directory() / "result.txt").write_text(
            f"request_id={request['requestId']}\nbinary_sha256={SHA_A}\ncompiler_sha256={ns.TCC_SHA256}\n"
            f"atomic_sha256={ns.LIBATOMIC_SHA256}\n", encoding="utf-8")
        out = ns.finish(self.root)
        self.assertEqual(out["binarySha256"], SHA_A)
        pin = json.loads((self.root / ns.BUILD_DIR / ns.PIN).read_text(encoding="utf-8"))
        self.assertEqual(pin["format"], ns.PIN_FORMAT)
        self.assertEqual(pin["compilerSha256"], ns.TCC_SHA256)
        self.assertEqual(pin["sourceCommit"], "abc123")
        self.assertEqual(ns.status(self.root, Recorder(self.sha_line(SHA_A)))["state"], "fresh")

    def make_request(self):
        c_file = self.root / "output.c"
        c_file.write_text("int main(void) { return 0; }\n", encoding="utf-8", newline="\n")
        return ns.write_request(self.root, c_file, self.closure, "abc123")["requestId"]

    def write_result(self, request_id, compiler=ns.TCC_SHA256):
        (self.request_directory() / "result.txt").write_text(
            f"request_id={request_id}\nbinary_sha256={SHA_A}\ncompiler_sha256={compiler}\n"
            f"atomic_sha256={ns.LIBATOMIC_SHA256}\n", encoding="utf-8")

    def test_finish_refuses_a_result_of_another_request(self):
        self.make_request()
        self.write_result("someone-else")
        with self.assertRaises(RuntimeError):
            ns.finish(self.root)
        self.assertFalse((self.root / ns.BUILD_DIR / ns.PIN).exists())

    def test_finish_refuses_a_compiler_other_than_the_pinned_one(self):
        self.write_result(self.make_request(), compiler="0" * 64)
        with self.assertRaises(RuntimeError):
            ns.finish(self.root)

    def test_finish_refuses_sources_that_changed_after_the_request(self):
        self.write_result(self.make_request())
        write(self.root, "lmx-dev/kernel-3/kernel/reader.lm2", "changed after the request\n")
        with self.assertRaises(RuntimeError):
            ns.finish(self.root)


def _answer(answer: dict) -> dict:
    """The part of a checker answer that is the checker's answer: its result, syntax, diagnostics and exit code."""
    return {key: answer.get(key) for key in ("result", "syntax", "diagnostics", "exitCode")}


@unittest.skipUnless(os.environ.get("LMX_PIN_INTEGRATION") == "1",
                     "a window with the pinned binary: set LMX_PIN_INTEGRATION=1 and LMX_PIN_ROOT=<repository root>")
class PinPromiseIntegration(unittest.TestCase):
    """The promise of a fresh pin against the real checker: an edit outside the reached files keeps the pin fresh, and the
    checker's answers on the test files stay equal. The positions in the binary's own traces are not compared."""

    def test_outside_edit_keeps_the_answers_equal(self):
        root = Path(os.environ["LMX_PIN_ROOT"])
        files = [name for name in os.environ.get(
            "LMX_PIN_FILES", "lmx-dev/kernel-3/tests/syntax_check.lm2,lmx-dev/kernel-3/tests/reader_check.lm2").split(",") if name]
        outside = root / os.environ.get("LMX_PIN_OUTSIDE", "lmx-dev/kernel-3/kernel/callback.lm2")
        state = ns.status(root)
        self.assertEqual(state["state"], "fresh", state)
        before = {name: _answer(ns.check(root, name, state)) for name in files}
        original = outside.read_bytes()
        try:
            outside.write_bytes(original + b"# probe: outside the reached files\n")
            state_after = ns.status(root)
            self.assertEqual(state_after["state"], "fresh", state_after)
            after = {name: _answer(ns.check(root, name, state_after)) for name in files}
        finally:
            outside.write_bytes(original)
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
