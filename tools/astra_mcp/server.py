"""JSON-RPC/MCP legacy stdio transport using only the Python standard library.

Supports the pinned initialize-based 2025-11-25 and 2025-06-18 protocols.
It does not claim the newer 2026 protocol's discovery/per-request semantics.
"""
import argparse
import asyncio
from copy import deepcopy
import json
from pathlib import Path
import sys
import threading

from .backend import Backend, WorkerError
from .tool_registry import TOOLS, BY_NAME, arguments, route
from tools.lmx_dev.incidents import record


VERSIONS = ("2025-11-25", "2025-06-18")
MAX_MESSAGE_BYTES = 8 * 1024 * 1024
MAX_PENDING = 16


class RpcError(Exception):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def valid_id(value):
    return isinstance(value, str) or (isinstance(value, int) and not isinstance(value, bool))


def decode(raw):
    def reject_constant(value):
        raise ValueError("Non-finite JSON number: " + value)
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate JSON member: " + key)
            result[key] = value
        return result
    return json.loads(raw.decode("utf-8"), parse_constant=reject_constant, object_pairs_hook=unique_object)


def tool_result(payload, error=False):
    return {"content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, allow_nan=False)}],
            "structuredContent": payload, "isError": error}


class Server:
    def __init__(self, backend, send):
        self.backend, self.send = backend, send
        self.state = "new"
        self.version = None
        self.pending = {}
        self.seen_ids = set()

    def respond(self, request_id, *, result=None, error=None):
        message = {"jsonrpc": "2.0", "id": request_id}
        message["error" if error else "result"] = ({"code": error.code, "message": str(error)} if error else result)
        self.send(message)

    def result(self, request_id, name, payload, failed=False, kind=None):
        """Keep the native service's incident evidence on the stdlib transport."""
        config = getattr(self.backend, "config", None)
        note = record(config, name, request_id, payload, kind) if config is not None else None
        if note and note["kind"] == "serverError":
            payload = {**payload, "serverIssue": note}
            failed = True
        result = tool_result(payload, failed)
        metadata = {}
        if note:
            metadata["lmx-dev/incident"] = note
            result["content"].append({"type": "text", "text": note["message"]})
        stale = self.backend.status(TOOLS, self.version)
        if name != "service_status" and stale["stale"]:
            metadata.update(serverStale=True, action=stale["action"])
        if metadata:
            result["_meta"] = metadata
        return result

    async def execute_tool(self, request_id, name, supplied):
        try:
            values = arguments(name, supplied)
            operation, values = route(name, values)
            payload = await self.backend.call(operation, values)
            if name == "service_status":
                payload = {**payload, "server": self.backend.status(TOOLS, self.version)}
            failed = (payload.get("execution") in {"protocolError", "crash", "unavailable", "timeout", "resourceLimit"}
                      or payload.get("status") in {"invalidRequest", "indexError"})
            self.respond(request_id, result=self.result(request_id, name, payload, failed))
        except asyncio.CancelledError:
            # MCP cancellation is a notification; do not send a late response.
            raise
        except (ValueError, WorkerError) as error:
            payload = {"execution": "protocolError", "result": "indeterminate",
                       "errorType": getattr(error, "kind", type(error).__name__), "message": str(error)}
            kind = "requestError" if isinstance(error, ValueError) or getattr(error, "kind", None) == "ValueError" else "serverError"
            self.respond(request_id, result=self.result(request_id, name, payload, True, kind))
        except Exception as error:
            print(f"astra-mcp tool failure: {type(error).__name__}: {error}", file=sys.stderr)
            self.respond(request_id, result=self.result(request_id, name,
                         {"execution": "protocolError", "result": "indeterminate",
                          "errorType": type(error).__name__, "message": str(error)}, True, "serverError"))
        finally:
            self.pending.pop(request_id, None)

    def accept(self, message):
        request_id = None
        notification = isinstance(message, dict) and "id" not in message and isinstance(message.get("method"), str)
        try:
            if not isinstance(message, dict) or message.get("jsonrpc") != "2.0":
                raise RpcError(-32600, "Expected one JSON-RPC 2.0 object; batches are not supported")
            if "id" in message:
                if not valid_id(message["id"]):
                    raise RpcError(-32600, "Request id must be a string or integer, not null/boolean")
                request_id = message["id"]
            method = message.get("method")
            # The server issues no client requests. Ignore unsolicited replies
            # instead of creating an error-response loop.
            if method is None and "id" in message and ("result" in message or "error" in message):
                return
            if not isinstance(method, str) or "result" in message or "error" in message:
                raise RpcError(-32600, "Invalid request envelope")
            params = message.get("params", {})
            if not isinstance(params, dict):
                raise RpcError(-32602, "Request params must be an object")
            if notification:
                if method == "notifications/initialized" and self.state == "initializing":
                    self.state = "ready"
                elif method == "notifications/cancelled":
                    target = params.get("requestId")
                    if valid_id(target) and target in self.pending:
                        # Repeated cancellation must not interrupt worker cleanup.
                        task = self.pending[target]
                        if not task.cancelling():
                            task.cancel()
                return
            if request_id in self.seen_ids:
                raise RpcError(-32600, "Request ids must not be reused within this connection")
            self.seen_ids.add(request_id)
            if method == "ping":
                self.respond(request_id, result={})
                return
            if method == "initialize":
                if self.state != "new":
                    raise RpcError(-32600, "This connection is already initialized")
                info = params.get("clientInfo")
                if (not isinstance(params.get("protocolVersion"), str)
                        or not isinstance(params.get("capabilities"), dict)
                        or not isinstance(info, dict) or not isinstance(info.get("name"), str)
                        or not isinstance(info.get("version"), str)):
                    raise RpcError(-32602, "initialize requires protocolVersion, capabilities and clientInfo name/version")
                self.version = params["protocolVersion"] if params["protocolVersion"] in VERSIONS else VERSIONS[0]
                self.state = "initializing"
                self.respond(request_id, result={"protocolVersion": self.version, "capabilities": {"tools": {}},
                    "serverInfo": {"name": getattr(self.backend, "implementation", "astra-mcp-stdlib"), "version": "1.2.0"},
                    "instructions": "Current LMX document rules and native kernel-3 syntax checks (the JS parser only highlights the site). "
                                    "Unsupported syntax is reported separately; parsing is not semantic admission. "
                                    "Other backend gates remain unchanged."})
                return
            if self.state != "ready":
                raise RpcError(-32002, "Complete initialize and notifications/initialized before using tools")
            if method == "tools/list":
                if params.get("cursor") is not None:
                    raise RpcError(-32602, "This fixed tool list has no pagination cursor")
                self.respond(request_id, result={"tools": deepcopy(TOOLS)})
                return
            if method != "tools/call":
                raise RpcError(-32601, "Method not found: " + method)
            name = params.get("name")
            supplied = params.get("arguments", {})
            if not isinstance(name, str) or not isinstance(supplied, dict):
                raise RpcError(-32602, "tools/call requires a string name and object arguments")
            if name not in BY_NAME:
                raise RpcError(-32602, "Unknown tool: " + name)
            if len(self.pending) >= MAX_PENDING:
                raise RpcError(-32000, "Too many pending calls; wait or cancel an existing request")
            task = asyncio.create_task(self.execute_tool(request_id, name, supplied))
            self.pending[request_id] = task
            # Cancellation before the coroutine's first instruction does not
            # enter its finally block. Also release those pending IDs.
            def finished(done):
                if self.pending.get(request_id) is done:
                    self.pending.pop(request_id, None)
            task.add_done_callback(finished)
        except RpcError as error:
            if not notification:
                self.respond(request_id, error=error)

    async def close(self):
        tasks = list(self.pending.values())
        for task in tasks:
            if not task.cancelling():
                task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)


async def serve(backend, source=None, sink=None):
    source, sink = source or sys.stdin.buffer, sink or sys.stdout.buffer
    queue = asyncio.Queue(maxsize=64)
    loop = asyncio.get_running_loop()

    def send(message):
        sink.write(json.dumps(message, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode("utf-8") + b"\n")
        sink.flush()

    def read_input():
        try:
            while True:
                raw = source.readline(MAX_MESSAGE_BYTES + 1)
                too_large = len(raw) > MAX_MESSAGE_BYTES
                if too_large:
                    while raw and not raw.endswith(b"\n"):
                        raw = source.readline(MAX_MESSAGE_BYTES + 1)
                    item = ("error", "Message exceeds the 8 MiB transport limit")
                elif not raw:
                    item = ("eof", None)
                else:
                    item = ("line", raw)
                asyncio.run_coroutine_threadsafe(queue.put(item), loop).result()
                if item[0] == "eof":
                    break
        except Exception as error:
            if not loop.is_closed():
                asyncio.run_coroutine_threadsafe(queue.put(("io_error", str(error))), loop)

    threading.Thread(target=read_input, name="astra-mcp-stdin", daemon=True).start()
    server = Server(backend, send)
    try:
        while True:
            kind, value = await queue.get()
            if kind in {"eof", "io_error"}:
                if kind == "io_error":
                    print("astra-mcp input error: " + value, file=sys.stderr)
                break
            if kind == "error":
                server.respond(None, error=RpcError(-32700, value))
                continue
            try:
                server.accept(decode(value))
            except (ValueError, UnicodeError, RecursionError):
                server.respond(None, error=RpcError(-32700, "Invalid UTF-8 JSON"))
    finally:
        await server.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--config", type=Path)
    parser.add_argument("command", nargs="?", choices=["serve"], default="serve")
    options = parser.parse_args(argv)
    sys.dont_write_bytecode = True
    try:
        asyncio.run(serve(Backend(options.root, options.config)))
    except (KeyboardInterrupt, BrokenPipeError):
        return 0
    except Exception as error:
        print(f"astra-mcp startup/transport failure: {type(error).__name__}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
