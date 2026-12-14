import contextlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import c99


class BuildTests(unittest.TestCase):
    def test_lowering_uses_selected_os_and_orders_modules(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            sources = [root / "app.lm2", root / "lib" / "types.lm2"]
            with patch.object(c99, "executable", return_value="/host/p5"), patch.object(c99.subprocess, "run") as run:
                run.return_value.returncode = 3
                status = c99.lower(r"Case\select", sources, "riscv64-linux", "/host/p5", root / "program.c")
            self.assertEqual(status, 3)
            env = run.call_args.kwargs["env"]
            self.assertEqual(env["LMX_KERNEL_TEST_ROOT"], str(root))
            self.assertEqual(env["LMX_KERNEL_TEST_MODULES"], "app.lm2;lib/types.lm2")
            self.assertEqual(env["LMX_LOWER_TARGET"], "linux")
            self.assertEqual(env["LMX_LOWER_ENTRY"], r"Case\select")

    def test_failed_link_preserves_previous_program(self):
        def fail_link(argv):
            Path(argv[argv.index("-o") + 1]).write_bytes(b"incomplete")
            return subprocess.CompletedProcess(argv, 1)

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, output = root / "sample.c", root / "sample"
            source.write_bytes(b"")
            output.write_bytes(b"previous")
            with patch.object(c99, "command", return_value=["cc"]), patch.object(c99.subprocess, "run", fail_link):
                with contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(c99.main([str(source), "-o", str(output)]), 1)
            self.assertEqual(output.read_bytes(), b"previous")


if __name__ == "__main__":
    unittest.main()
