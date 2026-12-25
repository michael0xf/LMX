"""TEMPORARY — exercise a real local stdio session. Only read operations."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

from commander_invoke import CommanderInvoke, ROOT, decode


ASK = '''message:
    id: "rule-2"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "get_spec_rule"
                arguments:
                    topic: "runtime.agent_api"
                    max_chars: 8000
'''


class SlowClient(CommanderInvoke):
    def _command(self):
        return [sys.executable, "-B", str(Path(__file__).resolve()), "--slow-provider"]


def slow_provider():
    """Real Astra stdio server, deterministic test backend with progress."""
    import asyncio
    sys.path.insert(0, str(ROOT))
    from tools.astra_mcp.server import serve

    class Backend:
        async def call(self, operation, values):
            def progress(text):
                print(json.dumps({"jsonrpc": "2.0", "method": "notifications/progress",
                                  "params": {"progressToken": "p1", "progress": 1, "message": text}}), flush=True)
            progress("running")
            try:
                await asyncio.sleep(15)
            except asyncio.CancelledError:
                progress("stopping")
                raise
            raise RuntimeError("Test worker not cancelled")

    asyncio.run(serve(Backend()))


class Projection(unittest.TestCase):
    def test_notifications_and_active_cancellation(self):
        # All control messages use public textual ids, never the stdio serial.
        with SlowClient() as client:
            def invoke(tag, method, arguments=""):
                doc = f'message:\n    id: "{tag}"\n    expression:\n        invoke:\n            method: "{method}"\n'
                if arguments:
                    doc += '            params:\n                ' + arguments + '\n'
                ans = decode(client.send(doc))["message"]
                self.assertEqual(ans["correlation"], tag)
                return ans["expression"]

            def event(cursor, expected):
                for n in range(10):
                    response = invoke(f"read-{cursor}-{n}", "events/read", f"cursor: {cursor}")
                    page = json.loads(response["result"]["json"])
                    self.assertFalse(page["lost"])
                    if page["events"]:
                        packet = page["events"][0]["notification"]
                        self.assertEqual(packet["method"], "notifications/progress")
                        self.assertEqual(packet["params"]["message"], expected)
                        self.assertEqual(packet["params"]["progressToken"], "p1")
                        return page["nextCursor"]
                self.fail("Missing progress event")

            request = ASK.replace("            params:", "            background: true\n            params:\n"
                                  "                _meta:\n                    progressToken: \"p1\"")
            answer = decode(client.send(request))["message"]["expression"]["result"]
            self.assertEqual(json.loads(answer["json"]), {"requestId": "rule-2", "pending": True})
            cursor = event(0, "running")
            target = 'requestId: "rule-2"'
            self.assertIn("result", invoke("still-alive", "ping"))
            self.assertTrue(json.loads(invoke("poll", "receipt/read", target)["result"]["json"])["pending"])
            self.assertIn("failure", invoke("bad", "notifications/cancelled", "requestId: 3"))
            answer = invoke("stop", "notifications/cancelled", target + '\n                reason: "done"')
            self.assertTrue(json.loads(answer["result"]["json"])["sent"])
            self.assertEqual(event(cursor, "stopping"), 2)
            self.assertEqual(invoke("check", "receipt/read", target)["failure"]["phase"], "cancellation")
            self.assertIn("failure", invoke("repeat", "notifications/cancelled", target))
            self.assertEqual(decode(client.send(request))["message"]["expression"]["failure"]["phase"], "cancellation")
            self.assertIn("result", invoke("after", "ping"))

    def test_discovery_and_calls(self):
        with CommanderInvoke() as client:
            hello = decode(client.description())["endpoint"]
            self.assertEqual(json.loads(hello["initialize"])["protocolVersion"], "2025-11-25")
            self.assertIn("tools/call", hello["methods"])
            request = hello["example"]
            raw = client.send(request)
            listed = decode(raw)["message"]
            self.assertEqual(listed["correlation"], decode(request)["message"]["id"])
            tools = json.loads(listed["expression"]["result"]["json"])["tools"]
            self.assertEqual(tools, json.loads(hello["tools"]))
            self.assertIn("get_spec_rule", [item["name"] for item in tools])
            before = client.serial
            first = client.send(ASK)
            self.assertEqual(first, client.send(ASK))
            self.assertEqual(client.serial, before + 1)
            answer = decode(first)["message"]
            self.assertEqual(answer["correlation"], "rule-2")
            payload = json.loads(answer["expression"]["result"]["json"])
            self.assertFalse(payload["isError"])
            data = payload["structuredContent"]
            self.assertEqual(data["status"], "found")
            self.assertEqual(json.loads(payload["content"][0]["text"]), data)
            self.assertEqual(hashlib.sha256(data["text"].encode()).hexdigest(), data["sectionHash"])
            another = ASK.replace("8000", "8100")
            self.assertIn("failure", decode(client.send(another))["message"]["expression"])
            self.assertEqual(client.serial, before + 1)

    def test_array_arguments_and_tool_error(self):
        # The backend journals the intentional type error next to its config.
        with tempfile.TemporaryDirectory() as tmp, CommanderInvoke(Path(tmp) / "config.json") as client:
            check = ASK.split("                    topic:")[0].replace("get_spec_rule", "check_doc_examples")
            check += '                    files: ["html/commander-service.ru.md" "html/commander-service.en.md"]\n'
            response = decode(client.send(check))["message"]["expression"]
            received = json.loads(response["result"]["json"])
            self.assertFalse(received["isError"])
            self.assertGreater(received["structuredContent"]["total"], 0)
            wrong = ASK.replace("rule-2", "bad-type").replace("8000", '"eight"')
            response = decode(client.send(wrong))["message"]["expression"]
            received = json.loads(response["result"]["json"])
            self.assertTrue(received["isError"])
            self.assertEqual(received["structuredContent"]["execution"], "protocolError")

    def test_invalid_messages_do_not_reach_mcp(self):
        with CommanderInvoke() as client:
            before = client.serial
            for index, request in enumerate((ASK + ASK, ASK + '                    max_chars: 9999\n',
                            ASK.replace("8000", "run()"), ASK.replace("get_spec_rule", "absent"),
                            ASK.replace("tools/call", "resources/read"), ASK.replace("tools/call", "prompts/get"))):
                identifier = f"invalid-{index}"
                result = decode(client.send(request.replace("rule-2", identifier)))["message"]
                self.assertIn(result["expression"]["failure"]["phase"], ("decode", "admission"))
                if request != ASK + ASK:
                    self.assertEqual(result["correlation"], identifier)
            self.assertEqual(client.serial, before)

    def test_json_escape_hatch(self):
        with CommanderInvoke() as client:
            params = {"name": "get_spec_rule", "arguments": {"topic": "runtime.agent_api", "max_chars": 8000}}
            request = ASK.split("            params:")[0] + "            paramsJson: " + json.dumps(json.dumps(params))
            response = decode(client.send(request))["message"]["expression"]
            data = json.loads(response["result"]["json"])["structuredContent"]
            self.assertEqual(data["status"], "found")


if __name__ == "__main__":
    if sys.argv[1:] == ["--slow-provider"]:
        slow_provider()
    else:
        unittest.main()
