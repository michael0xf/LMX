"""Regression checks for selecting and pinning s5 producers without running a compiler."""
import hashlib
import io
import tempfile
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

    def test_host_compiler_change_invalidates_reuse(self):
        (self.root / "gcc.exe").write_bytes(b"changed")
        self.assertEqual(self.plan(self.root / "stage-new-compiler", self.kernel), "full build build build")


if __name__ == "__main__":
    unittest.main()
