"""Stdlib process transport to the unchanged tools.lmx_dev.worker API.

Unlike worker_client.py, this module needs no anyio. The backend, not this
adapter, owns parser/analysis selection, permission gates and derived outputs.
"""
import asyncio
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile

from tools.lmx_dev.server_state import relative_paths
from .documentation_backend import check_examples, check_file, parser_status, read_rule


PACKAGE = Path(__file__).resolve().parent
CODE_ROOT = PACKAGE.parents[1]
STOP_GRACE_SECONDS = 30.0


class WorkerError(Exception):
    def __init__(self, kind, message):
        super().__init__(message)
        self.kind = kind


def snapshot(paths):
    return {str(path): hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
            for path in paths}


class Backend:
    def __init__(self, root, config=None, *, implementation="astra-mcp-stdlib"):
        self.implementation = implementation
        self.root = Path(root).resolve()
        self.config = Path(config).resolve() if config else self.root / "build/lmx_dev/config.json"
        self.code_root = self.root if (self.root / "tools/lmx_dev/worker.py").is_file() else CODE_ROOT
        self.started_at = datetime.now(timezone.utc).isoformat()
        self.loaded = [PACKAGE / name for name in ("__init__.py", "entry.py", "server.py", "tool_registry.py", "backend.py")]
        self.loaded.append(CODE_ROOT / "tools/lmx_dev/server_state.py")
        self.loaded.append(CODE_ROOT / "tools/lmx_dev/incidents.py")
        self.loaded.append(PACKAGE / "documentation_backend.py")
        self.loaded.append(self.root / "tools/lmx_dev/catalogue.json")
        if implementation == "lmx-dev-stdlib":
            self.loaded.extend(CODE_ROOT / "tools/lmx_dev" / name for name in ("entry.py", "__main__.py", "stdlib_server.py"))
        self.started = snapshot(self.loaded)

    def status(self, tools, protocol_version):
        current = snapshot(self.loaded)
        return relative_paths({
            "implementation": self.implementation, "role": "shared current-rule and syntax service; explicit bootstrap lowering",
            "transport": "stdio", "protocolVersion": protocol_version,
            "supportedProtocolVersions": ["2025-11-25", "2025-06-18"],
            "startedAt": self.started_at, "loadedModulesSha256AtStart": self.started,
            "loadedModulesSha256Now": current, "stale": current != self.started,
            "action": "Reconnect this adapter to load its changed source" if current != self.started else None,
            "backend": {"module": "tools.lmx_dev.worker", "codeRoot": str(self.code_root),
                        "servedRoot": str(self.root), "config": str(self.config),
                        "thirdPartyTransportDependencies": [], "freshWorkerPerCall": True,
                        "workerInterpreterFlags": ["-E", "-s", "-B", "-X", "utf8"],
                        "dependencies": "existing backend/platform dependencies are unchanged (e.g. pywin32 for Windows jobs)",
                        "permissionPolicy": "existing backend permits, locks and producer pins are unchanged"},
            "documentationParser": parser_status(self.root),
            "defaultTree": "lmx-dev/kernel-3",
            "capabilities": {"syntax": "current JS frontend", "translation": "explicit Python bootstrap subset", "runtime": "not supplied by this MCP transport"},
            "tools": [{"name": tool["name"],
                       "descriptionSha256": hashlib.sha256(tool["description"].encode()).hexdigest(),
                       "parameters": sorted(tool["inputSchema"]["properties"]),
                       "inputSchemaSha256": hashlib.sha256(json.dumps(tool["inputSchema"], sort_keys=True,
                                                                       separators=(",", ":")).encode()).hexdigest()}
                      for tool in tools]}, self.root)

    async def _stop(self, process, stop_file):
        if process.returncode is not None:
            return
        stop_file.write_text("stop\n", encoding="utf-8")
        try:
            await asyncio.wait_for(process.wait(), STOP_GRACE_SECONDS)
        except asyncio.TimeoutError:
            if os.name == "nt":
                await asyncio.to_thread(subprocess.run, ["taskkill", "/PID", str(process.pid), "/T", "/F"],
                                        capture_output=True)
            else:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            await process.wait()

    async def call(self, operation, arguments):
        if operation == "spec":
            return await asyncio.to_thread(read_rule, self.root, arguments)
        if operation == "graph" and arguments.get("name") == "check_doc_examples":
            return await asyncio.to_thread(check_examples, self.root, *arguments["arguments"])
        if (operation == "run" and arguments.get("operation") == "check:syntax"
                and not arguments.get("entry") and not arguments.get("closure")):
            return await asyncio.to_thread(check_file, self.root, arguments["file"])
        # A private temporary stop file uses the worker's existing cancellation
        # API. It is not a permit, configuration edit or source-tree mutation.
        with tempfile.TemporaryDirectory(prefix="astra-mcp-stop-") as directory:
            stop_file = Path(directory) / "cancel.stop"
            request = json.dumps({"tool": operation, "args": arguments, "root": str(self.root),
                                  "config": str(self.config), "stopFile": str(stop_file)},
                                 ensure_ascii=False, allow_nan=False).encode("utf-8")
            options = {"creationflags": 0x08000000} if os.name == "nt" else {"start_new_session": True}
            startup = asyncio.create_task(asyncio.create_subprocess_exec(
                sys.executable, "-E", "-s", "-B", "-X", "utf8", "-m", "tools.lmx_dev.worker",
                cwd=str(self.code_root), stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE, **options))
            process, communication = None, None
            try:
                process = await asyncio.shield(startup)
                communication = asyncio.create_task(process.communicate(request))
                out, err = await asyncio.shield(communication)
            except asyncio.CancelledError:
                process = process or await asyncio.shield(startup)
                # Keep draining pipes while the worker performs its own cleanup
                # and writes a receipt; the fallback kills the worker's owned
                # process group, not descendants that created other sessions.
                if communication is None:
                    communication = asyncio.create_task(process.communicate(request))
                await self._stop(process, stop_file)
                await communication
                raise
            if err:
                sys.stderr.write(err.decode("utf-8", "replace")[-8000:])
                sys.stderr.flush()
            lines = [line for line in out.splitlines() if line.strip()]
            if process.returncode != 0 or not lines:
                raise WorkerError("ServerError", f"Backend worker exited with code {process.returncode}")
            if len(lines) > 1:
                print("astra-mcp: backend stdout contained extra lines; isolated from MCP stdout", file=sys.stderr)
            try:
                reply = json.loads(lines[-1].decode("utf-8"))
                if not isinstance(reply, dict) or not isinstance(reply.get("ok"), bool):
                    raise ValueError("missing worker envelope")
            except (UnicodeError, ValueError) as error:
                raise WorkerError("ProtocolError", "Invalid backend reply: " + str(error)) from None
            if not reply["ok"]:
                raise WorkerError(reply.get("error", "Exception"), reply.get("message", "Backend error"))
            payload = reply.get("payload")
            if not isinstance(payload, dict):
                raise WorkerError("ProtocolError", "Backend payload is not an object")
            return relative_paths(payload, self.root)
