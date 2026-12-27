"""Exercise the local message endpoint and compatibility with older ABI 1 kits."""

import json
import os
import unittest

import lmx


LIST = """message:
    id: "list-1"
    expression:
        invoke:
            method: "tools/list"
"""


class MessageTest(unittest.TestCase):
    def test_exchange(self):
        with lmx.Context(os.environ.get("LMX_TEST_LIBRARY")) as ctx:
            if not hasattr(ctx._lib, "lmx_message"):
                with self.assertRaises(lmx.ModuleError) as caught:
                    ctx.message(LIST)
                self.assertEqual(caught.exception.code, lmx.Status.UNAVAILABLE)
                with ctx.read(LIST) as doc, doc["message"] as packet:
                    self.assertEqual(packet["id"], "list-1")
                return

            with self.assertRaises(TypeError):
                ctx.message({"method": "tools/list"})
            with self.assertRaises(lmx.ParseError) as caught:
                ctx.message(b'message:\n    id: "no-expression"\n')
            self.assertEqual(caught.exception.code, lmx.Status.PARSE)
            with ctx.message(LIST.encode()) as reply:
                self.assertIsInstance(reply, lmx.Document)
                packet = reply["message"]

            # The first answer remains valid across another call and after
            # dropping its root. A tool refusal is a correlated reply.
            request = """message:
    id: "call-2"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "нет-такой-команды"
"""
            with ctx.message(request) as reply, reply["message"] as second:
                self.assertEqual(second["correlation"], "call-2")
                with second["expression"] as expr, expr["failure"] as failure:
                    self.assertTrue(json.loads(failure["json"])["error"])
            with packet, packet["expression"] as expr, expr["result"] as result:
                self.assertEqual(packet["correlation"], "list-1")
                tools = json.loads(result["json"])["tools"]
                self.assertIn("catalogue", [tool["name"] for tool in tools])
            ctx.close()


if __name__ == "__main__":
    unittest.main()
