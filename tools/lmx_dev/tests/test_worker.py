from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest

from tools.lmx_dev.lock_owner import process_state
from tools.lmx_dev.server_state import RECONNECT_ACTION, ServerState
from tools.lmx_dev.worker_client import call_worker


ROOT = Path(__file__).resolve().parents[3]


class WorkerTreeTests(unittest.IsolatedAsyncioTestCase):
    """A temporary copy of tools/lmx_dev: the worker and the shell both run on that copy, never on the checkout."""

    def setUp(self):
        area = ROOT / "build2/lmx_dev/test-trees"
        area.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="worker-", dir=area)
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
        self.config = self.root / "build2/lmx_dev/config.json"
        self.test_ops = os.environ.get("LMX_DEV_TEST_OPS")
        os.environ["LMX_DEV_TEST_OPS"] = "1"
        self.addCleanup(self.restore_env)

    def restore_env(self):
        if self.test_ops is None:
            os.environ.pop("LMX_DEV_TEST_OPS", None)
        else:
            os.environ["LMX_DEV_TEST_OPS"] = self.test_ops

    async def probe(self):
        return await call_worker(self.root, self.config, "_probe", {})

    async def test_edit_of_a_worker_module_is_seen_by_the_next_call_without_restart(self):
        runner = self.root / "tools/lmx_dev/runner.py"
        runner.write_text(runner.read_text(encoding="utf-8") + "\nPROBE_VALUE = 1\n", encoding="utf-8")
        first = await self.probe()
        runner.write_text(runner.read_text(encoding="utf-8") + "\nPROBE_VALUE = 2\n", encoding="utf-8")
        second = await self.probe()
        self.assertEqual(first["value"], 1)
        self.assertEqual(second["value"], 2)
        self.assertNotEqual(first["pid"], second["pid"])  # a fresh process per call

    async def test_cancelled_call_kills_its_worker(self):
        marker = self.root / "sleep-pid.txt"
        task = asyncio.create_task(call_worker(self.root, self.config, "_sleep",
                                               {"marker": str(marker), "seconds": 120}))
        for _ in range(400):
            if marker.is_file() and marker.read_text().strip():
                break
            await asyncio.sleep(0.05)
        self.assertTrue(marker.is_file(), "the worker did not start")
        pid = int(marker.read_text().strip())
        self.assertTrue(process_state(pid)[0], "the worker should be running before the cancel")
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        for _ in range(100):
            if not process_state(pid)[0]:
                break
            await asyncio.sleep(0.05)
        self.assertFalse(process_state(pid)[0], "the cancelled worker is still running")

    async def test_implementation_change_is_not_stale_and_shell_change_is_stale(self):
        state = ServerState(self.root, self.config)
        runner = self.root / "tools/lmx_dev/runner.py"
        runner.write_text(runner.read_text(encoding="utf-8") + "\n# implementation change\n", encoding="utf-8")
        status = state.status()
        self.assertFalse(status["stale"])
        self.assertIsNone(status["action"])
        self.assertFalse(status["loadedModulesChangedSinceStart"])
        server = self.root / "tools/lmx_dev/server.py"
        server.write_text(server.read_text(encoding="utf-8") + "\n# shell change\n", encoding="utf-8")
        status = state.status()
        self.assertTrue(status["stale"])
        self.assertTrue(status["loadedModulesChangedSinceStart"])
        self.assertEqual(status["action"], RECONNECT_ACTION)


if __name__ == "__main__":
    unittest.main()
