import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools.lmx_dev import __main__ as cli
from tools.lmx_dev import native_syntax as ns
from tools.lmx_dev import worker

SOURCE = "lmx-dev/kernel-3/kernel/reader.lm2"
JS_REACHED = AssertionError("the JavaScript parser must not answer check:syntax")


class CheckRoutesTest(unittest.TestCase):
    """check:syntax reaches the runner from the CLI and from the service worker, and never the JavaScript parser."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        source = self.root / SOURCE
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text("x: 1\n", encoding="utf-8", newline="\n")
        self.config = self.root / "config.json"
        self.config.write_text("{}", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_worker_check_syntax_never_reaches_the_javascript_parser(self):
        with mock.patch("tools.astra_mcp.documentation_backend.check_file", side_effect=JS_REACHED) as js:
            result = worker._run(self.root, self.config, {"operation": "check:syntax", "file": SOURCE})
        js.assert_not_called()
        self.assertEqual(result["producer"], ns.NATIVE_UNAVAILABLE)

    def test_cli_check_syntax_goes_through_the_runner(self):
        argv = ["lmx_dev", "--root", str(self.root), "--config", str(self.config), "check", SOURCE, "--phase", "syntax"]
        out = io.StringIO()
        with mock.patch.object(sys, "argv", argv), \
                mock.patch("tools.astra_mcp.documentation_backend.check_file", side_effect=JS_REACHED) as js, \
                contextlib.redirect_stdout(out):
            code = cli.main()
        js.assert_not_called()
        answer = json.loads(out.getvalue())
        self.assertEqual(answer["producer"], ns.NATIVE_UNAVAILABLE)
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
