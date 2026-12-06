from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from tools.lmx_dev.server_state import ACTION, ServerState


ROOT = Path(__file__).resolve().parents[3]


class ServerIdentity(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        area = ROOT / "build2/lmx_dev/test-trees"
        area.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="identity-", dir=area)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        target = self.root / "tools/lmx_dev"
        target.mkdir(parents=True)
        for path in (ROOT / "tools/lmx_dev").glob("*.py"):
            shutil.copyfile(path, target / path.name)
        (target / "mcp.json").write_text('{}\n')
        (self.root / "lmx-dev/bootstrap").mkdir(parents=True)
        (self.root / "lmx-dev/bootstrap/bootstrap.py").write_text('# fixture producer\n')
        (self.root / "rule.md").write_text('<a id="rule"></a>\n# Rule\n\nExact rule.\n')
        (target / "catalogue.json").write_text(json.dumps({"documents": {"rule.md": "normative"},
                 "rules": [{"id": "rule", "source": "rule.md#rule"}]}))

    def test_changed_config_service_and_bootstrap_are_visible(self):
        state = ServerState(self.root)
        self.assertFalse(state.status()["stale"])
        for relative, field in (("tools/lmx_dev/server.py", "service"),
                                ("lmx-dev/bootstrap/bootstrap.py", "bootstrap"),
                                ("tools/lmx_dev/mcp.json", "config")):
            state = ServerState(self.root)
            path = self.root / relative
            path.write_text(path.read_text() + "\n")
            status = state.status()
            self.assertTrue(status["stale"])
            self.assertNotEqual(status[field + "Sha256AtStart"], status[field + "Sha256Now"])
            self.assertEqual(status["action"], ACTION)
            self.assertFalse(ServerState(self.root).status()["stale"])

    async def test_real_stdio_declared_tools_and_stale_metadata_then_restart(self):
        from fastmcp import Client
        from fastmcp.client.transports import PythonStdioTransport

        def transport():
            return PythonStdioTransport(script_path=str(self.root / "tools/lmx_dev/entry.py"),
                                         python_cmd=sys.executable, args=["--root", str(self.root), "serve"])

        async with Client(transport()) as client:
            tools = await client.list_tools()
            before = (await client.call_tool("service_status", {})).data
            self.assertFalse(before["server"]["stale"])
            self.assertEqual(len(before["server"]["tools"]), 9)
            declared = {row["name"]: row for row in before["server"]["tools"]}
            for tool in tools:
                self.assertEqual(declared[tool.name]["descriptionSha256"],
                                 hashlib.sha256((tool.description or "").encode()).hexdigest())
                self.assertEqual(declared[tool.name]["parameters"], sorted(tool.inputSchema.get("properties", {})))
            self.assertIn("entry", declared["check_file"]["parameters"])
            path = self.root / "tools/lmx_dev/server.py"
            path.write_text(path.read_text() + "\n# changed after startup\n")
            path = self.root / "tools/lmx_dev/mcp.json"
            path.write_text('{"changed":true}\n')
            stale = (await client.call_tool("service_status", {})).data
            self.assertTrue(stale["server"]["stale"])
            reply = await client.call_tool("get_spec_rule", {"topic": "rule"})
            self.assertTrue(reply.meta["serverStale"])
            self.assertEqual(reply.meta["action"], ACTION)
        async with Client(transport()) as client:
            current = (await client.call_tool("service_status", {})).data
            self.assertFalse(current["server"]["stale"])


if __name__ == "__main__":
    unittest.main()
