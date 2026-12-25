"""TEMPORARY — loopback HTTP to the real Astra MCP stdio server. Read only."""
from http.client import HTTPConnection
import json
import re
from threading import Thread
import unittest

from commander_dev_endpoint import CommanderInvoke, Endpoint, MAX_BODY
from commander_invoke import decode


class DevelopmentEndpoint(unittest.TestCase):
    def setUp(self):
        client = self.enterContext(CommanderInvoke())
        self.server = self.enterContext(Endpoint(client))
        thread = Thread(target=self.server.serve_forever, args=(0.05,))
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.server.shutdown)

    def request(self, method, status, body=b"", path=None, headers=(), skip_host=False):
        conn = HTTPConnection(*self.server.server_address, timeout=10)
        try:
            conn.putrequest(method, path or self.server.path, skip_host=skip_host)
            for name, value in headers:
                conn.putheader(name, str(value))
            conn.endheaders(body)
            res = conn.getresponse()
            text = res.read().decode()
            self.assertEqual(res.status, status, text[:80])
            self.assertEqual(res.getheader("Cache-Control"), "no-store")
            if method == "POST" and status == 200:
                self.assertEqual(res.getheader("Content-Type"), "application/lmx")
            return text
        finally:
            conn.close()

    def post(self, message):
        body = message.encode()
        headers = [("Content-Type", "application/lmx"), ("Content-Length", len(body))]
        reply = decode(self.request("POST", 200, body, headers=headers))["message"]
        self.assertEqual(reply["correlation"], decode(message)["message"]["id"])
        return json.loads(reply["expression"]["result"]["json"])

    def test_discover_then_read_rule(self):
        desc = self.request("GET", 200)
        example = re.search(r'^```lmx\n(.*?)^```$', desc, re.M | re.S)[1]
        listing = self.post(example)
        self.assertIn("get_spec_rule", [x["name"] for x in listing["tools"]])
        rule = self.post('''message:
    id: "rule-http"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "get_spec_rule"
                arguments:
                    topic: "runtime.agent_api"
                    max_chars: 8000
''')
        self.assertFalse(rule["isError"])
        self.assertEqual(rule["structuredContent"]["status"], "found")
        self.assertTrue(rule["structuredContent"]["text"])

    def test_route_and_framing(self):
        before = self.server.client.serial
        self.request("GET", 404, path="/agent")
        self.request("GET", 403, headers=[("Host", "other")], skip_host=True)
        for name in ("Origin", "Host", "Sec-Fetch-Site"):
            self.request("GET", 403, headers=[(name, "other")])
        media = [("Content-Type", "application/lmx")]
        length = ("Content-Length", 1)
        self.request("POST", 411, headers=media)
        self.request("POST", 415, headers=[length])
        self.request("POST", 413, headers=media + [("Content-Length", MAX_BODY + 1)])
        self.request("POST", 400, headers=media + [length, length])
        self.request("POST", 400, headers=media + [length, ("Transfer-Encoding", "chunked")])
        self.request("POST", 400, b"\xff", headers=media + [length])
        self.assertEqual(self.server.client.serial, before)


if __name__ == "__main__":
    unittest.main()
