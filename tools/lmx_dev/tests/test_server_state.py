from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from tools.lmx_dev.server_state import RECONNECT_ACTION, RESTART_ACTION, ServerState, loaded_modules


ROOT = Path(__file__).resolve().parents[3]


def package_closure() -> set[str]:
    """Modules of tools/lmx_dev reachable from server.py by any import statement, function bodies included."""
    package = ROOT / "tools/lmx_dev"
    names, pending = set(), ["server"]
    while pending:
        name = pending.pop()
        if name in names:
            continue
        names.add(name)
        for node in ast.walk(ast.parse((package / f"{name}.py").read_text(encoding="utf-8"))):
            if isinstance(node, ast.ImportFrom) and node.level == 1:
                if node.module:
                    pending.append(node.module.split(".")[0])
                else:
                    pending.extend(alias.name for alias in node.names)
    return names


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
        self.runtime = self.root / "build2/lmx_dev/config.json"
        (self.root / "rule.md").write_text('<a id="rule"></a>\n# Rule\n\nExact rule.\n')
        (target / "catalogue.json").write_text(json.dumps({"documents": {"rule.md": "normative"},
                 "rules": [{"id": "rule", "source": "rule.md#rule"}]}))

    def load_module(self, relative: str, name: str) -> Path:
        """Write a fixture module under the temp tree and import it, as the server process imports its code."""
        path = self.root / relative
        path.write_text("VALUE = 1\n")
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        self.addCleanup(sys.modules.pop, name, None)
        spec.loader.exec_module(module)
        return path

    def test_runtime_config_and_bootstrap_are_information_only(self):
        self.runtime.parent.mkdir(parents=True)
        self.runtime.write_text('{"bootstrapSourceChecks": {"timeout": 60}}\n')
        state = ServerState(self.root, self.runtime)
        self.assertFalse(state.status()["stale"])
        self.runtime.write_text('{"bootstrapSourceChecks": {"timeout": 120}}\n')
        (self.root / "lmx-dev/bootstrap/bootstrap.py").write_text('# changed producer\n')
        status = state.status()
        self.assertFalse(status["stale"])
        self.assertIsNone(status["action"])
        self.assertTrue(status["runtimeConfigChangedSinceStart"])
        self.assertNotEqual(status["runtimeConfigSha256AtStart"], status["runtimeConfigSha256Now"])
        self.assertTrue(status["bootstrapChangedSinceStart"])
        self.assertNotEqual(status["bootstrapSha256AtStart"], status["bootstrapSha256Now"])
        self.assertIn("no reconnect needed", status["note"])

    def test_changed_shell_module_is_stale_and_says_reconnect(self):
        path = self.root / "tools/lmx_dev/server.py"
        state = ServerState(self.root)
        self.assertIn("tools/lmx_dev/server.py", state.status()["loadedModules"])
        self.assertFalse(state.status()["stale"])
        path.write_text(path.read_text() + "\n# shell change\n")
        status = state.status()
        self.assertTrue(status["stale"])
        self.assertTrue(status["loadedModulesChangedSinceStart"])
        self.assertEqual(status["action"], RECONNECT_ACTION)
        self.assertIn("/mcp → lmx-dev → Reconnect", status["action"])

    def test_changed_worker_module_is_not_stale(self):
        path = self.load_module("tools/lmx_dev/fixture_worker.py", "lmx_fixture_worker")
        self.assertIn("lmx_fixture_worker", sys.modules)
        state = ServerState(self.root)
        self.assertNotIn("tools/lmx_dev/fixture_worker.py", state.status()["loadedModules"])
        path.write_text(path.read_text() + "VALUE = 2\n")
        status = state.status()
        self.assertFalse(status["stale"])
        self.assertIsNone(status["action"])

    def test_shell_snapshot_covers_every_module_the_server_can_import(self):
        import tools.lmx_dev.server  # noqa: F401  (imports the shell modules at start)
        closure = package_closure()
        # The walk must reach the shell modules, or the check below proves nothing.
        self.assertTrue({"incidents", "server_state", "worker_client"} <= closure, closure)
        for name in sorted(closure):
            self.assertIn(f"tools.lmx_dev.{name}", sys.modules, name)
        self.assertTrue({f"tools/lmx_dev/{name}.py" for name in closure} <= set(loaded_modules(ROOT)))
        # Implementation modules run in the worker: the shell must not import them (H10).
        self.assertFalse({"runner", "graph_tools", "new_sources", "source_catalogue", "spec", "docs_audit"} & closure)

    def test_changed_mcp_json_says_restart_the_session(self):
        state = ServerState(self.root)
        (self.root / "tools/lmx_dev/mcp.json").write_text('{"changed":true}\n')
        status = state.status()
        self.assertTrue(status["stale"])
        self.assertTrue(status["configChangedSinceStart"])
        self.assertFalse(status["loadedModulesChangedSinceStart"])
        self.assertEqual(status["action"], RESTART_ACTION)
        self.assertIn("restart the session", status["action"])
        self.assertNotIn("/mcp → lmx-dev → Reconnect", status["action"])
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
            stale = (await client.call_tool("service_status", {})).data
            self.assertTrue(stale["server"]["stale"])
            self.assertEqual(stale["server"]["action"], RECONNECT_ACTION)
            reply = await client.call_tool("get_spec_rule", {"topic": "rule"})
            self.assertTrue(reply.meta["serverStale"])
            self.assertEqual(reply.meta["action"], RECONNECT_ACTION)
        async with Client(transport()) as client:
            current = (await client.call_tool("service_status", {})).data
            self.assertFalse(current["server"]["stale"])


if __name__ == "__main__":
    unittest.main()
