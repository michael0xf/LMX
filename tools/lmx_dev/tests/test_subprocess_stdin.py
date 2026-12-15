"""Service git calls never inherit the MCP stdin pipe: each passes stdin=DEVNULL or input=."""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.lmx_dev import server_state
from tools.lmx_dev.docs_audit import DocsAudit
from tools.lmx_dev.graph_tools import GraphTools


def git_subcommand(argv: list[str]) -> str:
    return argv[3] if argv[1] == "-C" else argv[1]


class ChildStdinTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        git = ["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid"]
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / "README.md").write_text("# Probe\n", encoding="utf-8", newline="\n")
        subprocess.run(["git", "add", "README.md"], cwd=self.root, check=True)
        subprocess.run([*git, "commit", "-q", "-m", "probe"], cwd=self.root, check=True)

    def tearDown(self):
        self.tmp.cleanup()

    def assert_isolated(self, run, expected: set[str]):
        calls = [call for call in run.call_args_list if call.args and call.args[0][0] == "git"]
        self.assertTrue(calls, "no git call was recorded")
        self.assertTrue(expected <= {git_subcommand(call.args[0]) for call in calls},
                        [git_subcommand(call.args[0]) for call in calls])
        for call in calls:
            self.assertTrue(call.kwargs.get("stdin") is subprocess.DEVNULL or "input" in call.kwargs,
                            "git child may inherit the MCP stdin pipe: " + repr(call.args[0]))

    def test_docs_audit_git_calls_are_isolated(self):
        audit = DocsAudit(self.root)
        with patch("tools.lmx_dev.docs_audit.subprocess.run", wraps=subprocess.run) as run:
            audit.selected_files([])
            audit.snapshot([])
        self.assert_isolated(run, {"ls-files", "rev-parse", "check-attr", "diff"})

    def test_graph_tools_revision_call_is_isolated(self):
        tools = GraphTools(self.root)
        with patch("tools.lmx_dev.graph_tools.subprocess.run", wraps=subprocess.run) as run:
            self.assertEqual(len(tools._revision("HEAD")), 40)
        self.assert_isolated(run, {"rev-parse"})

    def test_server_state_revision_call_is_isolated(self):
        with patch("tools.lmx_dev.server_state.subprocess.run", wraps=subprocess.run) as run:
            self.assertEqual(len(server_state.revision(self.root) or ""), 40)
        self.assert_isolated(run, {"rev-parse"})


if __name__ == "__main__":
    unittest.main()
