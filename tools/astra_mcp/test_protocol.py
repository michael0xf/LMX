"""Focused transport checks; never run bootstrap, a full docs audit or LMX code."""
import asyncio
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from tools.astra_mcp.backend import Backend, WorkerError
from tools.astra_mcp.server import Server, VERSIONS, decode, serve
from tools.astra_mcp.tool_registry import TOOLS, BY_NAME, arguments, route


ROOT = Path(__file__).resolve().parents[2]
ENTRY = ROOT / "tools/astra_mcp/entry.py"


def initialize(version="2025-11-25", request_id=1):
    return {"jsonrpc": "2.0", "id": request_id, "method": "initialize", "params": {
        "protocolVersion": version, "capabilities": {}, "clientInfo": {"name": "test", "version": "1"}}}


class FakeBackend:
    def __init__(self):
        self.calls = []
        self.started = asyncio.Event()
        self.stopped = asyncio.Event()
        self.slow = False
        self.error = None

    async def call(self, operation, values):
        self.calls.append((operation, values))
        if self.error:
            raise self.error
        if self.slow:
            self.started.set()
            try:
                await asyncio.sleep(30)
            finally:
                self.stopped.set()
        return {"operation": operation, "values": values, "text": "Строка\nвторая строка"}

    def status(self, tools, version):
        return {"implementation": "fixture", "stale": False, "protocolVersion": version}


class ProtocolTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.backend = FakeBackend()
        self.messages = []
        self.server = Server(self.backend, self.messages.append)

    async def asyncTearDown(self):
        await self.server.close()

    def ready(self, version="2025-11-25"):
        self.server.accept(initialize(version))
        self.server.accept({"jsonrpc": "2.0", "method": "notifications/initialized"})

    async def settle(self):
        await asyncio.gather(*list(self.server.pending.values()))

    def call(self, name, args=None, request_id=2):
        self.server.accept({"jsonrpc": "2.0", "id": request_id, "method": "tools/call",
                            "params": {"name": name, "arguments": args or {}}})

    async def test_supported_versions_echo_and_unknown_version_negotiates(self):
        for version in (*VERSIONS, "2026-07-28", "unknown"):
            with self.subTest(version=version):
                output = []
                server = Server(self.backend, output.append)
                server.accept(initialize(version))
                self.assertEqual(output[0]["result"]["protocolVersion"], version if version in VERSIONS else VERSIONS[0])
                self.assertEqual(output[0]["result"]["capabilities"], {"tools": {}})

    async def test_initialized_notification_and_unknown_notifications_have_no_reply(self):
        self.ready()
        self.assertEqual(len(self.messages), 1)
        for method in ("notifications/cancelled", "notifications/progress", "future/notification"):
            self.server.accept({"jsonrpc": "2.0", "method": method, "params": {}})
        self.assertEqual(len(self.messages), 1)

    async def test_tools_require_completed_initialization_but_ping_does_not(self):
        self.server.accept({"jsonrpc": "2.0", "id": "ping", "method": "ping"})
        self.assertEqual(self.messages[-1]["result"], {})
        self.call("service_status")
        self.assertEqual(self.messages[-1]["error"]["code"], -32002)
        self.server.accept(initialize())
        self.call("service_status", request_id=3)
        self.assertEqual(self.messages[-1]["error"]["code"], -32002)
        self.assertEqual(self.backend.calls, [])

    async def test_bad_initialize_and_reinitialization_are_errors(self):
        malformed = initialize(request_id=900)
        malformed["params"].pop("clientInfo")
        self.server.accept(malformed)
        self.assertEqual(self.messages[-1]["error"]["code"], -32602)
        self.ready()
        self.server.accept(initialize(request_id=7))
        self.assertEqual(self.messages[-1]["error"]["code"], -32600)

    async def test_invalid_id_envelope_batch_and_params(self):
        for message in ([initialize()], {}, {"jsonrpc": "1.0", "id": 2, "method": "ping"},
                        *[{"jsonrpc": "2.0", "id": value, "method": "ping"} for value in (None, True, 1.5)],
                        {"jsonrpc": "2.0", "id": 8, "method": "ping", "params": []}):
            with self.subTest(message=message):
                self.server.accept(message)
                self.assertIn("error", self.messages[-1])

    async def test_unknown_method_tool_and_bad_call_envelope_are_protocol_errors(self):
        self.ready()
        self.server.accept({"jsonrpc": "2.0", "id": 2, "method": "unknown"})
        self.assertEqual(self.messages[-1]["error"]["code"], -32601)
        self.call("not-a-tool", request_id=3)
        self.assertEqual(self.messages[-1]["error"]["code"], -32602)
        self.server.accept({"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "service_status", "arguments": []}})
        self.assertEqual(self.messages[-1]["error"]["code"], -32602)

    async def test_bad_arguments_and_worker_exception_are_tool_errors(self):
        self.ready()
        self.call("get_spec_rule", {"topic": "x", "max_chars": True})
        await self.settle()
        self.assertTrue(self.messages[-1]["result"]["isError"])
        self.assertEqual(self.backend.calls, [])
        self.backend.error = WorkerError("ValueError", "existing backend refusal")
        self.call("service_status", request_id=3)
        await self.settle()
        self.assertEqual(self.messages[-1]["result"]["structuredContent"]["message"], "existing backend refusal")
        self.assertTrue(self.messages[-1]["result"]["isError"])

    async def test_actual_tool_schema_defaults_and_all_eight_routes(self):
        self.ready()
        self.server.accept({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        tools = self.messages[-1]["result"]["tools"]
        self.assertEqual(len(tools), 8)
        self.assertEqual({item["name"] for item in tools}, set(BY_NAME))
        cases = {"get_spec_rule": {"topic": "types.admission"}, "service_status": {},
                 "check_file": {"file": "probe.lm2"}, "bootstrap": {}, "check_docs_edit": {},
                 "catalogue_build": {"scope": ["probe.lm2"]}, "query_catalogue": {},
                 "check_doc_examples": {"files": ["README.md"]}}
        for index, (name, supplied) in enumerate(cases.items(), 3):
            expected = route(name, arguments(name, supplied))
            self.call(name, supplied, index)
            await self.settle()
            self.assertEqual(self.backend.calls[-1], expected)
        self.assertEqual(self.backend.calls[2][1]["operation"], "check:syntax")
        self.assertEqual(self.backend.calls[3][1]["operation"], "bootstrap:smoke")

    async def test_unknown_argument_and_required_missing_are_rejected_before_backend(self):
        self.ready()
        self.call("get_spec_rule")
        await self.settle()
        self.assertTrue(self.messages[-1]["result"]["isError"])
        self.call("check_file", {"file": "x", "command": "do not execute"}, 3)
        await self.settle()
        self.assertTrue(self.messages[-1]["result"]["isError"])
        self.assertFalse(self.backend.calls)

    async def test_ping_during_slow_tool_and_cancellation_without_late_response(self):
        self.ready()
        self.backend.slow = True
        self.call("service_status", request_id="slow")
        await asyncio.wait_for(self.backend.started.wait(), 1)
        self.server.accept({"jsonrpc": "2.0", "id": 3, "method": "ping"})
        self.assertEqual(self.messages[-1], {"jsonrpc": "2.0", "id": 3, "result": {}})
        self.server.accept({"jsonrpc": "2.0", "method": "notifications/cancelled", "params": {"requestId": "slow"}})
        await asyncio.wait_for(self.backend.stopped.wait(), 1)
        await asyncio.sleep(0)
        self.assertFalse(any(message.get("id") == "slow" for message in self.messages))

    async def test_cancel_before_first_instruction_and_eof_cleanup(self):
        self.ready()
        self.call("service_status", request_id="early")
        self.server.accept({"jsonrpc": "2.0", "method": "notifications/cancelled", "params": {"requestId": "early"}})
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        self.assertNotIn("early", self.server.pending)
        self.backend.slow = True
        self.call("service_status", request_id="later")
        await self.backend.started.wait()
        await self.server.close()
        self.assertTrue(self.backend.stopped.is_set())
        self.assertFalse(any(message.get("id") == "later" for message in self.messages))

    async def test_duplicate_inflight_id_does_not_replace_work(self):
        self.ready()
        self.backend.slow = True
        self.call("service_status")
        await self.backend.started.wait()
        original = self.server.pending[2]
        self.call("service_status")
        self.assertEqual(self.messages[-1]["error"]["code"], -32600)
        self.assertIs(self.server.pending[2], original)

    async def test_completed_and_cancelled_ids_cannot_be_reused(self):
        self.ready()
        self.server.accept({"jsonrpc": "2.0", "id": 7, "method": "ping"})
        self.server.accept({"jsonrpc": "2.0", "id": 7, "method": "ping"})
        self.assertEqual(self.messages[-1]["error"]["code"], -32600)
        self.call("service_status", request_id=8)
        self.server.accept({"jsonrpc": "2.0", "method": "notifications/cancelled", "params": {"requestId": 8}})
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        self.call("service_status", request_id=8)
        self.assertEqual(self.messages[-1]["error"]["code"], -32600)

    async def test_unicode_text_and_linebreaks_remain_json_content(self):
        self.ready()
        self.call("get_spec_rule", {"topic": "имя"})
        await self.settle()
        result = self.messages[-1]["result"]
        self.assertEqual(json.loads(result["content"][0]["text"])["text"], "Строка\nвторая строка")
        encoded = json.dumps(self.messages[-1], ensure_ascii=False).encode("utf-8")
        self.assertNotIn(b"\n", encoded)

    async def test_json_rejects_nonfinite_duplicate_and_bad_unicode(self):
        for raw in (b'{"id":NaN}', b'{"id":1,"id":2}', b'\xff', b'{'):
            with self.subTest(raw=raw):
                with self.assertRaises((ValueError, UnicodeError)):
                    decode(raw)


class SubprocessTests(unittest.IsolatedAsyncioTestCase):
    async def launch(self, root=None):
        options = ["--root", str(root)] if root else []
        process = await asyncio.create_subprocess_exec(sys.executable, "-E", "-s", "-S", "-B", "-X", "utf8",
                    str(ENTRY), *options, cwd=tempfile.gettempdir(), stdin=asyncio.subprocess.PIPE,
                    stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE)
        self.processes.append(process)
        return process

    def setUp(self):
        self.processes = []

    async def asyncTearDown(self):
        for process in self.processes:
            if process.stdin and not process.stdin.is_closing():
                process.stdin.close()
            try:
                await asyncio.wait_for(process.wait(), 5)
            except asyncio.TimeoutError:
                process.kill()
                await process.wait()

    async def send(self, process, message):
        process.stdin.write(json.dumps(message, ensure_ascii=False).encode("utf-8") + b"\n")
        await process.stdin.drain()

    async def receive(self, process):
        raw = await asyncio.wait_for(process.stdout.readline(), 10)
        self.assertTrue(raw, "server exited without a protocol response")
        return json.loads(raw.decode("utf-8"))

    async def ready(self, process):
        await self.send(process, initialize())
        self.assertEqual((await self.receive(process))["result"]["protocolVersion"], VERSIONS[0])
        await self.send(process, {"jsonrpc": "2.0", "method": "notifications/initialized"})

    async def call(self, process, name, args, request_id):
        await self.send(process, {"jsonrpc": "2.0", "id": request_id, "method": "tools/call",
                                  "params": {"name": name, "arguments": args}})
        reply = await self.receive(process)
        self.assertEqual(reply["id"], request_id)
        return reply["result"]

    async def test_real_status_and_exact_rule_without_site_packages_from_foreign_cwd(self):
        process = await self.launch()
        await self.ready(process)
        result = await self.call(process, "service_status", {}, 2)
        self.assertFalse(result["isError"])
        payload = result["structuredContent"]
        self.assertEqual(payload["server"]["implementation"], "astra-mcp-stdlib")
        self.assertEqual(payload["server"]["backend"]["module"], "tools.lmx_dev.worker")
        self.assertIn("sourceChecks", payload)
        self.assertIn("codeSha256", payload["worker"])
        # Runner.status mirrors the source pipeline and capacity of this machine.
        source = payload["sourceChecks"]
        self.assertIs(payload["pipelineBusy"], source.get("pipelineBusy", False))
        self.assertEqual(payload["slots"], source.get("slots", {"unavailable": source.get("reason")}))
        self.assertFalse(source["executesProgram"])
        self.assertFalse(payload["server"]["stale"])
        found = await self.call(process, "get_spec_rule", {"topic": "types.admission", "max_chars": 80000}, 3)
        exact = found["structuredContent"]
        self.assertEqual(exact["status"], "found")
        self.assertEqual(hashlib.sha256(exact["text"].encode()).hexdigest(), exact["sectionHash"])
        examples = await self.call(process, "check_doc_examples", {"files": ["html/introduction.en.md"]}, 5)
        self.assertFalse(examples["isError"])
        current = examples["structuredContent"]
        self.assertEqual(current["parser"], "lmx-dev/js-parser")
        self.assertEqual(current["total"], 2)
        self.assertEqual(current["execution"], "completed")
        refusal = await self.call(process, "check_docs_edit", {"files": ["tools/astra_mcp/README.md"],
                                  "report_id": "not-a-valid-report-id"}, 4)
        self.assertTrue(refusal["isError"])
        self.assertEqual(refusal["structuredContent"]["message"], "Invalid documentation report ID")
        process.stdin.close()
        self.assertEqual(await asyncio.wait_for(process.wait(), 5), 0)

    async def test_parse_errors_do_not_kill_stdio_and_notifications_are_silent(self):
        process = await self.launch()
        process.stdin.write(b'{not-json}\n\xff\n')
        await process.stdin.drain()
        for _ in range(2):
            self.assertEqual((await self.receive(process))["error"]["code"], -32700)
        await self.ready(process)
        await self.send(process, {"jsonrpc": "2.0", "method": "notifications/progress", "params": {}})
        await self.send(process, {"jsonrpc": "2.0", "id": "проверка", "method": "ping"})
        self.assertEqual(await self.receive(process), {"jsonrpc": "2.0", "id": "проверка", "result": {}})

    async def test_actual_docs_backend_reads_fixture_report_without_running_validators(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            report_id = "20261208-000000-0123456789ab"
            path = root / "build/lmx_dev/docs-checks" / report_id / "report.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps({"reportId": report_id, "result": "rejected", "fixture": True,
                                        "items": [{"message": "fixture refusal — не PASS"}, {"message": "next"}]}), encoding="utf-8")
            process = await self.launch(root)
            await self.ready(process)
            result = await self.call(process, "check_docs_edit", {"report_id": report_id, "limit": 1}, 2)
            self.assertFalse(result["isError"])
            payload = result["structuredContent"]
            self.assertEqual(payload["result"], "rejected")
            self.assertTrue(payload["fixture"])
            self.assertTrue(payload["truncated"])
            self.assertEqual(payload["totalItems"], 2)

    async def test_owned_worker_stop_file_cancellation_and_stdout_isolation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            worker = root / "tools/lmx_dev/worker.py"
            worker.parent.mkdir(parents=True)
            marker = root / "worker-stopped"
            worker.write_text(
                'import json,sys,time\nfrom pathlib import Path\n'
                'r=json.loads(sys.stdin.buffer.read())\n'
                'print("fixture debug stdout",flush=True)\n'
                'Path(r["root"],"worker-started").write_text("yes")\n'
                'while not Path(r["stopFile"]).exists(): time.sleep(.02)\n'
                'Path(r["root"],"worker-stopped").write_text("yes")\n'
                'print(json.dumps({"ok":True,"payload":{"stopped":True}}))\n', encoding="utf-8")
            process = await self.launch(root)
            await self.ready(process)
            await self.send(process, {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "service_status"}})
            for _ in range(200):
                if (root / "worker-started").exists():
                    break
                await asyncio.sleep(.01)
            self.assertTrue((root / "worker-started").exists())
            await self.send(process, {"jsonrpc": "2.0", "id": 3, "method": "ping"})
            self.assertEqual((await self.receive(process))["id"], 3)
            await self.send(process, {"jsonrpc": "2.0", "method": "notifications/cancelled", "params": {"requestId": 2}})
            for _ in range(200):
                if marker.exists():
                    break
                await asyncio.sleep(.01)
            self.assertTrue(marker.exists(), "the owned worker did not receive stopFile cancellation")
            process.stdin.close()
            self.assertEqual(await asyncio.wait_for(process.wait(), 5), 0)
            self.assertEqual(await process.stdout.read(), b"", "cancelled worker/debug output escaped onto MCP stdout")


if __name__ == "__main__":
    unittest.main()
