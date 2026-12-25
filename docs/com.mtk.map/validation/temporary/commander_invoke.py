"""TEMPORARY — local LMX Message client of the project's stdio MCP server.

Use one CommanderInvoke context for a sequence of requests. Calling description()
is the equivalent of the first GET. send(text) accepts one complete message per
call. No listener, shell, evaluation of source or additional tool registry.
"""
from collections import deque
from concurrent.futures import Future
import json
from pathlib import Path
import re
import subprocess
import sys
from threading import RLock, Thread

ROOT = Path(__file__).resolve().parents[4]
VERSION = "2025-11-25"
EXAMPLE = '''message:
    id: "q1"
    expression:
        invoke:
            method: "tools/list"
'''


def _json(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def _literal(text):
    # Match the kernel printer: escape opening braces to suppress inline Mix.
    return _json(text).replace("{", r"\173")


def _scalar(token):
    raw = token["text"]
    if token["kind"] == "string" and raw.startswith('"'):
        # Preserve escaped backslashes, including a literal backslash before 173.
        raw = re.sub(r"\\\\|\\173", lambda match: "{" if match[0] == r"\173" else match[0], raw)
        return json.loads(raw)
    if raw in ("true", "false", "null") or token["kind"] == "number":
        return json.loads(raw)
    raise ValueError("Expected a string, number, true, false or null")


def _fields(nodes):
    result = {}
    for node in nodes:
        fields = node["tokens"]
        if (len(fields) < 2 or fields[0]["kind"] != "name" or fields[1]["text"] != ":"
                or node.get("trailers")):
            raise ValueError("Expected a named data field")
        name = fields[0]["text"]
        if name in result:
            raise ValueError("Duplicate field: " + name)
        data = fields[2:]
        if not data:
            value = _fields(node["children"])
        elif node["children"]:
            raise ValueError("Scalar field with children")
        elif len(data) == 1:
            value = _scalar(data[0])
        elif data[0]["text"] == "[" and data[-1]["text"] == "]":
            value = [_scalar(t) for t in data[1:-1]]
        elif len(data) == 2 and data[0]["text"] == "-" and data[1]["kind"] == "number":
            value = -_scalar(data[1])
        else:
            raise ValueError("Expected literal data, not an expression")
        result[name] = value
    return result


def _parse(text):
    """Read the data profile through LMX's source parser. No code path executes it."""
    parser = ROOT / "lmx-dev/js-parser/cli.mjs"
    parsed = subprocess.run(["node", str(parser), "--compact", "-"], input=text,
                            encoding="utf-8", capture_output=True, timeout=15)
    if parsed.returncode:
        raise ValueError(parsed.stderr.strip())
    return json.loads(parsed.stdout)


def decode(text):
    return _fields(_parse(text))


def _reply(identifier, payload, phase=None):
    reply = f"message:\n    correlation: {_literal(identifier)}\n    expression:\n"
    if phase:
        reason = payload.get("message", "Request refused")
        reply += f"        failure:\n            phase: {_literal(phase)}\n            reason: {_literal(reason)}\n"
    else:
        reply += "        result:\n"
    return reply + f"            json: {_literal(_json(payload))}\n"


def _unique(entries):
    fields = dict(entries)
    if len(fields) != len(entries):
        raise ValueError("Duplicate key in paramsJson")
    return fields


class CommanderInvoke:
    """One local client, one negotiated session, no retries on uncertain results."""

    def __init__(self, config=None):
        self.config = config
        self.lock = RLock()
        self.serial = 0
        self.seen = {}
        self.pending = {}
        self.cancelled = {}
        self.events = deque(maxlen=256)
        self.cursor = 0
        self.closed = None
        self.server = None

    def _command(self):
        cmd = [sys.executable, "-E", "-s", "-S", "-B", "-X", "utf8", str(ROOT / "tools/astra_mcp/entry.py")]
        if self.config is not None:
            cmd.extend(["--config", str(self.config)])
        return cmd

    def __enter__(self):
        if self.server is not None:
            raise RuntimeError("Use a new client per session")
        self.server = subprocess.Popen(self._command(), cwd=ROOT, stdin=subprocess.PIPE,
                                       stdout=subprocess.PIPE, encoding="utf-8")
        self.reader = Thread(target=self._read, daemon=True)
        self.reader.start()
        try:
            self.hello = self._rpc("initialize", {
                "protocolVersion": VERSION, "clientInfo": {"name": "CommanderInvoke", "version": "1"},
                "capabilities": {}})["result"]
            if self.hello.get("protocolVersion") != VERSION:
                raise RuntimeError("Unexpected protocol version")
            self._rpc("notifications/initialized", {}, notify=True)
            caps = self.hello["capabilities"]
            self.methods = {"ping", "events/read", "receipt/read", "notifications/cancelled"}
            self.tools = {}
            if "tools" in caps:
                self.methods.update(("tools/list", "tools/call"))
                self._discover()
            if "resources" in caps:
                self.methods.update(("resources/list", "resources/templates/list", "resources/read"))
            if "prompts" in caps:
                self.methods.update(("prompts/list", "prompts/get"))
            return self
        except BaseException:
            self.close()
            raise

    def _event(self, **fields):
        self.cursor += 1
        self.events.append({"number": self.cursor, **fields})

    def _read(self):
        """One stdout reader. Notifications never consume a request's reply."""
        problem = "MCP stream closed before the reply"
        try:
            for line in self.server.stdout:
                packet = json.loads(line)
                if not isinstance(packet, dict) or packet.get("jsonrpc") != "2.0":
                    raise ValueError("Invalid MCP packet")
                with self.lock:
                    if "id" not in packet and isinstance(packet.get("method"), str):
                        self._event(notification=packet)
                        continue
                    rid = packet.get("id")
                    if type(rid) is not int or ("result" in packet) == ("error" in packet):
                        raise ValueError("Invalid MCP response")
                    if rid in self.cancelled:
                        self._event(requestId=self.cancelled.pop(rid), lateReply=packet)
                    elif rid in self.pending:
                        self.pending.pop(rid)[1].set_result(packet)
                    else:
                        raise ValueError("Unexpected MCP response id")
        except (ValueError, OSError, RecursionError) as exc:
            problem = str(exc)
        finally:
            with self.lock:
                self.closed = problem
                for _, future in self.pending.values():
                    future.set_exception(RuntimeError(problem))
                self.pending.clear()

    def _rpc(self, method, params, notify=False, token=None):
        packet = {"jsonrpc": "2.0", "method": method, "params": params}
        with self.lock:
            if self.closed is not None:
                raise RuntimeError(self.closed)
            if not notify:
                self.serial += 1
                packet["id"] = self.serial
            self.server.stdin.write(_json(packet) + "\n")
            self.server.stdin.flush()
            if notify:
                return
            future = Future()
            self.pending[self.serial] = token, future
        # The initial negotiation is synchronous. Application calls may overlap.
        return future.result() if token is None else future

    def _discover(self):
        params = {}
        while True:
            page = self._rpc("tools/list", params)["result"]
            for tool in page["tools"]:
                self.tools[tool["name"]] = tool
            if "nextCursor" not in page:
                return
            params = {"cursor": page["nextCursor"]}

    def description(self):
        instructions = ("Send one LMX message. Use a fresh id (1..32 ASCII letters, digits, - or _). "
                        "Use expression.invoke.method and optional params. "
                        "tools/call takes params.name and params.arguments. "
                        "Write one named field per line and literal values, e.g. strings, integers, "
                        'true, false, null or ["first" "second"]. For arbitrary JSON use paramsJson '
                        "as a string instead of params. Read expression.result.json or "
                        "expression.failure.json. Keep isError in tool results. The response correlation "
                        "matches the id. Repeat an identical message in this session to read its receipt. "
                        "For tools/call set invoke.background to true to return immediately. In this same "
                        "session use receipt/read or notifications/cancelled with params.requestId equal "
                        "to the original message id. Cancellation accepts an optional reason. A sent "
                        "notification does not confirm the operation stopped. Use events/read with "
                        "params.cursor (initially 0, then nextCursor) for notifications and late replies. "
                        "Only the last 256 events are retained. Use a new message id for each poll.")
        return ("endpoint:\n"
                f"    instructions: {_literal(instructions)}\n"
                f"    methods: [{' '.join(map(_literal, sorted(self.methods)))}]\n"
                f"    initialize: {_literal(_json(self.hello))}\n"
                f"    tools: {_literal(_json(list(self.tools.values())))}\n"
                f"    example: {_literal(EXAMPLE)}\n")

    def _invoke(self, message):
        if set(message) != {"id", "expression"} or not isinstance(message["expression"], dict):
            raise ValueError("Expected id and expression")
        if set(message["expression"]) != {"invoke"}:
            raise ValueError("Expected one invoke")
        call = message["expression"]["invoke"]
        if not isinstance(call, dict) or set(call) - {"background"} not in (
                {"method"}, {"method", "params"}, {"method", "paramsJson"}):
            raise ValueError("Expected method and optional params or paramsJson")
        method = call["method"]
        if not isinstance(method, str) or method not in self.methods:
            raise ValueError("Method unavailable in this session")
        if "background" in call and (type(call["background"]) is not bool or method != "tools/call"):
            raise ValueError("Only tools/call accepts a boolean background flag")
        params = call.get("params", {})
        if "paramsJson" in call:
            params = json.loads(call["paramsJson"], object_pairs_hook=_unique)
        if not isinstance(params, dict):
            raise ValueError("Expected object parameters")
        if method == "events/read":
            cursor = params.get("cursor", 0)
            if set(params) - {"cursor"} or type(cursor) is not int or not 0 <= cursor <= self.cursor:
                raise ValueError("Expected a valid cursor in this session")
            return {"result": {"events": [e for e in self.events if e["number"] > cursor],
                               "nextCursor": self.cursor, "lost": cursor < self.cursor - len(self.events)}}
        if method in ("receipt/read", "notifications/cancelled"):
            target = params.get("requestId")
            if not isinstance(target, str) or target not in self.seen:
                raise ValueError("Unknown requestId in this session")
            if method == "receipt/read":
                if len(params) != 1:
                    raise ValueError("Expected requestId only")
                return self._outcome(target, self.seen[target][1])
            if set(params) - {"requestId", "reason"} or not isinstance(params.get("reason", ""), str):
                raise ValueError("Expected requestId and optional reason")
            rid = next((i for i, (name, _) in self.pending.items() if name == target), None)
            if rid is None:
                raise ValueError("Request is not active")
            self._rpc(method, {**params, "requestId": rid}, notify=True)
            # Astra suppresses replies for cancelled tasks. Release the waiter
            # now and preserve a racing late reply as a separate observation.
            self.cancelled[rid] = target
            self.pending.pop(rid)[1].set_result({"phase": "cancellation", "error": {
                "message": "Cancellation sent, operation outcome unknown", "requestId": target}})
            return {"result": {"requestId": target, "sent": True}}
        if method == "tools/call":
            if set(params) - {"name", "arguments", "_meta"} or params.get("name") not in self.tools:
                raise ValueError("Expected an advertised tool and its arguments")
            if not isinstance(params.get("arguments", {}), dict):
                raise ValueError("Expected a named argument object")
        # The real server authoritatively checks its schema and permissions.
        return self._rpc(method, params, token=message["id"])

    @staticmethod
    def _outcome(token, entry, wait=False):
        if not isinstance(entry, Future):
            return entry
        if not wait and not entry.done():
            return {"result": {"requestId": token, "pending": True}}
        try:
            return entry.result()
        except RuntimeError as exc:
            return {"error": {"message": str(exc)}, "phase": "transport"}

    def send(self, text):
        token = ""
        try:
            tree = _parse(text)
            if len(tree) != 1 or [t["text"] for t in tree[0]["tokens"]] != ["message", ":"]:
                raise ValueError("Expected a single message")
            # Keep an unambiguous correlation even on a malformed inner field.
            ids = [node for node in tree[0]["children"] if node["tokens"] and node["tokens"][0]["text"] == "id"]
            if len(ids) != 1:
                raise ValueError("Expected one id")
            name = _fields(ids)["id"]
            if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,32}", name):
                raise ValueError("Invalid id")
            token = name
            msg = _fields(tree)["message"]
            key = _json(msg)
        except (ValueError, TypeError, RecursionError, subprocess.TimeoutExpired) as exc:
            return _reply(token, {"message": str(exc)}, "decode")

        wait = False
        with self.lock:
            if token in self.seen:
                previous, entry = self.seen[token]
                if key != previous:
                    return _reply(token, {"message": "The message id belongs to another request"}, "decode")
            else:
                try:
                    entry = self._invoke(msg)
                    wait = not msg["expression"]["invoke"].get("background")
                except (ValueError, TypeError, RecursionError) as exc:
                    entry = {"error": {"message": str(exc)}, "phase": "admission"}
                except (OSError, RuntimeError) as exc:
                    entry = {"error": {"message": str(exc)}, "phase": "transport"}
                self.seen[token] = key, entry
        response = self._outcome(token, entry, wait)
        if "error" in response:
            return _reply(token, response["error"], response.get("phase", "rpc"))
        # An isError result is still the actual outcome of the tool.
        return _reply(token, response["result"])

    def close(self):
        try:
            self.server.stdin.close()
        except BrokenPipeError:
            pass
        try:
            self.server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.server.kill()
            self.server.wait()
        finally:
            self.reader.join(timeout=5)
            self.server.stdout.close()

    def __exit__(self, *args):
        self.close()


if __name__ == "__main__":
    with CommanderInvoke() as agent:
        print(agent.description() if sys.argv[1:] == ["--describe"] else agent.send(sys.stdin.read()), end="")
