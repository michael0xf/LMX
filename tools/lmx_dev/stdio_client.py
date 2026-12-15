"""Small stdlib MCP client used by repository smoke checks, not a second backend."""
from __future__ import annotations

import asyncio
import json
from pathlib import Path
import sys


class Client:
    def __init__(self, root, config=None):
        self.root = Path(root).resolve()
        self.config = Path(config).resolve() if config is not None else None
        self.sequence = 0
        self.process = None

    async def __aenter__(self):
        entry = self.root / "tools/lmx_dev/entry.py"
        if not entry.is_file():
            entry = Path(__file__).with_name("entry.py")
        arguments = [sys.executable, "-B", str(entry), "--root", str(self.root)]
        if self.config is not None:
            arguments.extend(["--config", str(self.config)])
        self.process = await asyncio.create_subprocess_exec(
            *arguments, "serve", cwd=self.root,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE)
        self.error_drain = asyncio.create_task(self.process.stderr.read())
        await self.request("initialize", {
            "protocolVersion": "2025-11-25", "capabilities": {},
            "clientInfo": {"name": "lmx-dev-smoke", "version": "1"}})
        await self.notify("notifications/initialized", {})
        return self

    async def __aexit__(self, *_):
        self.process.stdin.close()
        try:
            await asyncio.wait_for(self.process.wait(), 5)
        except asyncio.TimeoutError:
            self.process.kill()
            await self.process.wait()
        self.stderr = (await self.error_drain).decode("utf-8", "replace")

    async def notify(self, method, params):
        self.process.stdin.write((json.dumps({"jsonrpc": "2.0", "method": method, "params": params}) + "\n").encode())
        await self.process.stdin.drain()

    async def request(self, method, params):
        self.sequence += 1
        request_id = self.sequence
        self.process.stdin.write((json.dumps({"jsonrpc": "2.0", "id": request_id,
                                             "method": method, "params": params}) + "\n").encode())
        await self.process.stdin.drain()
        while True:
            raw = await asyncio.wait_for(self.process.stdout.readline(), 50)
            if not raw:
                raise RuntimeError("MCP exited before its reply")
            response = json.loads(raw)
            if response.get("id") != request_id:
                continue
            if "error" in response:
                raise RuntimeError(response["error"])
            return response["result"]

    async def list_tools(self):
        return (await self.request("tools/list", {}))["tools"]

    async def call_tool(self, name, arguments, *, raw=False):
        reply = await self.request("tools/call", {"name": name, "arguments": arguments})
        if raw:
            return reply
        if reply.get("isError"):
            raise RuntimeError(reply.get("content"))
        return reply["structuredContent"]
