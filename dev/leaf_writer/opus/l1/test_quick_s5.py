"""Regression checks for selecting and pinning s5 producers without running a compiler."""
import hashlib
import io
import os
import shutil
import subprocess
import tempfile
import threading
import unittest
from contextlib import redirect_stderr
from pathlib import Path

from quick_s5 import prepare


def digest(data):
    return hashlib.sha256(data).hexdigest()


class QuickBuildTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.base = self.root / "stage-base"
        self.base.mkdir()
        (self.root / "base-build.out").write_text("LW-BUILT 12:00:00\n")
        compiler = self.root / "gcc.exe"
        compiler.write_bytes(b"compiler")
        self.sources = {}
        self.kernel = "src/l2src/lmx_graph_run.lm2"
        self.shared = "src/l2src/l2_graph_build.lm2"
        self.graph = "src/l2src/l2_graph_tool.lm2"
        self.tool = "tools/docs_check.lm2"
        self.shared_tool = "tools/suite.lm2"
        self.header = "headers/driver.h"

        def record(component, inputs, outputs, name="record.txt"):
            directory = self.base / f"opus-base-{component}"
            receipt = directory / name
            receipt.parent.mkdir(parents=True, exist_ok=True)
            lines = [f"$ {compiler.as_posix()} -c", "  exe " + digest(b"compiler")]
            for rel in inputs:
                self.sources[rel] = digest(rel.encode())
                lines.append(f"  in {self.sources[rel]} {(self.base / rel).as_posix()}")
            for filename in outputs:
                path = directory / filename
                path.write_bytes(filename.encode())
                lines.append(f"{digest(path.read_bytes())}  {path.as_posix()}")
            receipt.write_text("\n".join(lines), encoding="utf-8")

        record("tool01", ["tools/build.lm2", self.tool, self.shared_tool], ["lmxtool-tool.exe"])
        for runtime in ("rt01", "rt02"):
            record(runtime, [self.kernel, "src/l2src/l2_driver.lm2"], ["driver.o", "driver-observe.o"])
        record("feh01", [self.shared], ["l1trans.exe", "l2_libc.o"])
        record("feh01", ["tools/l2trans.lm2"], ["l2trans.exe", "launch.txt"], "link-record.txt")
        record("graph02", [self.shared, self.graph, self.header, "tools/graph_trans.lm2"], ["graph_trans-prod.exe"])
        record("graph02", [], [], "headers/record.txt")
        self.write_manifest(self.base, self.sources)

    @staticmethod
    def write_manifest(stage, sources):
        (stage / "inputs.sha256").write_text("".join(f"{value}  {path}\n" for path, value in sources.items()))

    def plan(self, stage, *changes):
        stage.mkdir()
        self.write_manifest(stage, self.sources | dict.fromkeys(changes, digest(b"changed")))
        with redirect_stderr(io.StringIO()):
            return prepare(self.base, stage)

    def test_producer_dependencies(self):
        for i, (changed, expected) in enumerate((
            (self.kernel, "quick reuse build build"),
            (self.graph, "quick reuse reuse build"),
            (self.tool, "quick build reuse reuse"),
            ("tests/graph/example.lm3", "quick reuse reuse reuse"),
            (self.shared, "full build build build"),
            (self.shared_tool, "full build build build"),
            (self.header, "full build build build"),
            ("tools/build.lm2", "full build build build"),
            ("src/new-module.lm2", "full build build build"),
        )):
            with self.subTest(changed=changed):
                self.assertEqual(self.plan(self.root / f"stage-{i}", changed), expected)

    def test_rejects_changed_backend_companion(self):
        (self.base / "opus-base-feh01/l1trans.exe").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "frontend bundle"):
            self.plan(self.root / "stage-bad", self.kernel)

    def test_direct_full_build_requires_every_successful_guard(self):
        (self.root / "base-build.out").unlink()
        receipts = self.root / "base"
        receipts.mkdir()
        for phase in ("self", "rt01", "feh01", "rt02"):
            (receipts / f"build-{phase}.log.guard").write_text("exit 0 at 12:00:00; minutes 1.0\n")
        final = receipts / "build-graph02.log.guard"
        for i, incomplete in enumerate((None, "start 12:00:00\n", "exit 1 at 12:01:00; minutes 1.0\n")):
            if incomplete is not None:
                final.write_text(incomplete)
            with self.assertRaisesRegex(ValueError, "completed full build"):
                self.plan(self.root / f"stage-incomplete-{i}", self.kernel)
        final.write_text("start 12:00:00\nexit 0 at 12:01:00; minutes 1.0\n")
        self.assertEqual(self.plan(self.root / "stage-direct", self.kernel), "quick reuse build build")
        (self.root / "base-build.out").write_text("LW-QUICK-BUILT 12:01:00\n")
        with self.assertRaisesRegex(ValueError, "completed full build"):
            self.plan(self.root / "stage-partial", self.kernel)

    def stop_at_graph(self):
        (self.root / "base-build.out").write_text("LW-STOPPED at build-graph 12:01:00\n")
        receipts = self.root / "base"
        receipts.mkdir()
        for phase in ("self", "rt01", "feh01", "rt02", "graph02"):
            rc = int(phase == "graph02")
            (receipts / f"build-{phase}.log.guard").write_text(f"exit {rc} at 12:01:00; minutes 1\n")
        return receipts

    def resume(self, name, changed):
        stage = self.root / name
        stage.mkdir()
        self.write_manifest(stage, self.sources | {changed: digest(b"changed")})
        with redirect_stderr(io.StringIO()):
            return prepare(self.base, stage, resume_graph=True)

    def test_resume_rebuilds_graph_with_only_the_four_completed_phases(self):
        self.stop_at_graph()
        failed = self.base / "opus-base-graph02"
        (failed / "graph_trans-prod.exe").write_bytes(b"partial")
        (failed / "headers" / "record.txt").unlink()
        self.assertEqual(self.resume("stage-retry", self.graph), "quick reuse reuse build")
        stage = self.root / "stage-retry"
        self.assertFalse((stage / "opus-retry-graph02").exists())
        self.assertEqual((stage / "opus-retry-rt02" / "driver.o").read_bytes(),
                         (self.base / "opus-base-rt02" / "driver.o").read_bytes())

    def test_resume_restores_only_independently_pinned_generated_variants(self):
        self.stop_at_graph()
        profile = self.base / "src/l2src/profile.lm1"
        profile.parent.mkdir(parents=True)
        frontend_profile, runtime_profile = b"frontend profile", b"runtime profile"
        profile.write_bytes(frontend_profile)
        for role, data in (("feh01", frontend_profile), ("rt02", runtime_profile), ("graph02", frontend_profile)):
            with (self.base / f"opus-base-{role}/record.txt").open("a") as receipt:
                receipt.write(f"\n  out {digest(data)} {profile.as_posix()}\n")
        self.assertEqual(self.resume("stage-profile", self.graph), "quick reuse reuse build")
        self.assertEqual((self.root / "stage-profile/src/l2src/profile.lm1").read_bytes(), frontend_profile)
        profile.write_bytes(b"unverified")
        with (self.base / "opus-base-graph02/record.txt").open("a") as receipt:
            receipt.write(f"\n  out {digest(profile.read_bytes())} {profile.as_posix()}\n")
        with self.assertRaisesRegex(ValueError, "differs from its build record"):
            self.resume("stage-unverified", self.graph)

    def test_resume_checks_upstream_guards_inputs_and_runtime_bytes(self):
        receipts = self.stop_at_graph()
        self.assertEqual(self.resume("stage-upstream", self.kernel), "full build build build")
        (self.base / "opus-base-rt02" / "driver.o").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "differs from its build record"):
            self.resume("stage-bad-object", self.graph)
        (receipts / "build-rt02.log.guard").write_text("exit 1 at 12:01:00\n")
        with self.assertRaisesRegex(ValueError, "four successful phases"):
            self.resume("stage-bad-guard", self.graph)

    def test_host_compiler_change_invalidates_reuse(self):
        (self.root / "gcc.exe").write_bytes(b"changed")
        self.assertEqual(self.plan(self.root / "stage-new-compiler", self.kernel), "full build build build")


@unittest.skipUnless(shutil.which("bash"), "Git Bash is required for the wide runner")
class WideRunnerTests(unittest.TestCase):
    def test_four_parts_keep_the_dispatched_script(self):
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary).resolve()
            scripts = repo / "dev/leaf_writer/opus/l1"
            scripts.mkdir(parents=True)
            accepted = repo / "build2/opus-lw/candidate"
            accepted.mkdir(parents=True)
            chain = scripts / "run_lw_parts.sh"
            shutil.copyfile(Path(__file__).with_name(chain.name), chain)
            live = scripts / "lw_graph_part.sh"
            original = b'echo "$2" >> "$PART_CALLS"\nprintf "exit 99\\n" > "$LIVE_PART"\n'
            live.write_bytes(original)
            powershell = scripts / "powershell"
            powershell.write_bytes(b"#!/bin/sh\necho 10000\n")
            powershell.chmod(0o755)
            calls = repo / "calls"
            env = dict(os.environ, PART_CALLS=calls.as_posix(), LIVE_PART=live.as_posix())
            env["PATH"] = str(scripts) + os.pathsep + env["PATH"]

            result = subprocess.run([shutil.which("bash"), chain.as_posix(), "candidate"],
                                    cwd=repo, env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(calls.read_text().splitlines(), ["1", "2", "3", "4"])
            snapshot, = accepted.glob("lw_graph_part.sh.*")
            self.assertEqual(snapshot.read_bytes(), original)
            self.assertIn(digest(original), result.stdout)
            self.assertNotEqual(live.read_bytes(), original)


@unittest.skipUnless(shutil.which("bash"), "Git Bash is required for the build queue")
class BuildQueueTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name).resolve()
        self.scripts = self.root / "dev/leaf_writer/opus/l1"
        self.scripts.mkdir(parents=True)
        self.out = self.root / "build2/opus-lw"
        self.head = self.out / "head-prev"
        self.head.mkdir(parents=True)
        self.calls = self.root / "calls"
        self.env = dict(os.environ, LMX_QUEUE_TEST_ROOT=self.root.as_posix())
        self.copy_script("queue_pf_s5.sh")
        (self.scripts / "start_pf_s5.sh").write_bytes(b'printf "%s\\n" "$@" > "$LMX_QUEUE_TEST_ROOT/calls"\n')

    def copy_script(self, name):
        source = Path(__file__).with_name(name).read_bytes()
        path = self.scripts / name
        path.write_bytes(source.replace(b"C:/Nyasha_Planet/LMX", self.root.as_posix().encode()))
        return path

    def shell(self, script, *args):
        command = [shutil.which("bash"), (self.scripts / script).as_posix(), *args]
        with subprocess.Popen(command, cwd=self.root, env=self.env, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE) as child:
            try:
                stdout, stderr = child.communicate(timeout=10)
            except subprocess.TimeoutExpired:
                # On Windows Git Bash can start a second shell. Release that waiter through its fixture.
                (self.head / "full.status").write_bytes(b"3\n")
                (self.head / "quick.exit").write_bytes(b"3\n")
                (self.out / "chain-prev-parts.out").write_bytes(b"prev chain done 12:00:00\n")
                child.communicate(timeout=6)
                raise
            return subprocess.CompletedProcess(command, child.returncode, stdout, stderr)

    def queued(self):
        return self.shell("queue_pf_s5.sh", "prev", "next", "--quick", "base")

    def finish_while_waiting(self, receipt, result):
        def publish():
            temporary = receipt.with_suffix(".tmp")
            temporary.write_bytes(result.encode())
            temporary.replace(receipt)

        completion = threading.Timer(0.8, publish)
        completion.start()
        try:
            return self.queued()
        finally:
            completion.join()

    def test_full_failure_before_producers_leaves_terminal_status(self):
        self.copy_script("start_pf_s5.sh")
        subprocess.run(["git", "init", "-q", self.root], check=True)
        self.assertEqual(self.shell("start_pf_s5.sh", "full").returncode, 4)
        self.assertEqual((self.out / "head-full/full.status").read_text().strip(), "4")
        seed = self.out / "stage-base/opus-base-feh01/l2trans.exe"
        seed.parent.mkdir(parents=True)
        seed.touch()
        self.assertEqual(self.shell("start_pf_s5.sh", "short", "--quick", "base").returncode, 4)
        self.assertEqual((self.out / "head-short/quick.exit").read_text().strip(), "4")

    def test_full_run_waits_for_final_status_after_parts(self):
        (self.head / "full.status").write_text("running\n")
        (self.out / "chain-prev-parts.out").write_text("prev chain done 12:00:00\n")
        result = self.finish_while_waiting(self.head / "full.status", "3\n")
        self.assertEqual(result.returncode, 3, result.stderr)
        self.assertIn("previous full build prev exited 3", result.stderr)
        self.assertFalse(self.calls.exists())
        (self.head / "full.status").write_text("0\n")
        self.assertEqual(self.queued().returncode, 0)
        self.assertEqual(self.calls.read_text().splitlines(), ["next", "--quick", "base"])

    def test_old_graph_failure_and_failed_quick_with_parts(self):
        build = self.out / "prev-build.out"
        build.write_text("LW-STOPPED at build-graph 12:00:00\n")
        result = self.queued()
        self.assertEqual(result.returncode, 3)
        self.assertIn("LW-STOPPED at build-graph", result.stderr)
        self.assertIn("prev-build.out", result.stderr)
        build.unlink()
        (self.out / "chain-prev-parts.out").touch()
        (self.head / "quick.exit").write_text("4\n")
        result = self.queued()
        self.assertEqual(result.returncode, 3)
        self.assertIn("previous quick build prev exited 4", result.stderr)
        self.assertFalse(self.calls.exists())

    def test_separately_started_wide_set_controls_queue(self):
        (self.head / "quick.exit").write_text("0\n")
        parts = self.out / "chain-prev-parts.out"
        parts.write_text("prev-part1 start 11:59:00\n")
        result = self.finish_while_waiting(parts, "prev-part1 rc 1 12:00:00\n")
        self.assertEqual(result.returncode, 3)
        self.assertFalse(self.calls.exists())
        parts.write_text("prev chain done 12:02:00\n")
        self.assertEqual(self.queued().returncode, 0)
        self.assertEqual(self.calls.read_text().splitlines(), ["next", "--quick", "base"])


if __name__ == "__main__":
    unittest.main()
