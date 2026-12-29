"""External acceptance client. Only product/lmx, product/lmx.lmx and build.sqlite are deployed."""
import argparse
import ast
import asyncio
from contextlib import asynccontextmanager
import json
from pathlib import Path
import secrets
import shutil
import sqlite3
from statistics import median
import tempfile
import time
from typing import NamedTuple

import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

READ = {"find", "graph", "state"}
WRITE = {"call", "replace", "post", "test"}
LMX = {"Content-Type": "application/lmx"}


class Case(NamedTuple):
    branch: str
    path: str
    replacement: str
    param: str
    exception: str
    rejected: int
    changed: int
    restored: int


CASES = {
    "calculator": Case("Display", "Calculator.change.add", "Calculator.change.multiply",
                       "x", "Limit", 1001, 21, 22),
    "stock": Case("Inventory", "BusinessModel.batch.receive", "BusinessModel.batch.pairs",
                  "units", "Rejected", 71, 6, 1),
    "relay": Case("Channel", "Relay.send.once", "Relay.send.twice", "x", "Rejected", -1, 13, 14),
}


def deploy(source, directory):
    (directory / "product").mkdir()
    for name in ("product/lmx", "product/lmx.lmx", "build.sqlite"):
        if (source / name).is_file():
            shutil.copy2(source / name, directory / name)


@asynccontextmanager
async def server(source, read, write):
    with tempfile.TemporaryDirectory() as name:
        cwd = Path(name)
        deploy(source, cwd)
        started = time.monotonic()
        app = await asyncio.create_subprocess_exec(
            "./product/lmx", cwd=cwd, stdout=asyncio.subprocess.PIPE,
            env={"PATH": "", "LMX_MCP_TOKEN": read, "LMX_MCP_WRITE_TOKEN": write})
        try:
            url = (await asyncio.wait_for(app.stdout.readline(), 60)).decode().strip()
            took = (time.monotonic() - started) * 1000
            assert url.startswith("http://127.0.0.1:") and url.endswith("/mcp"), url
            assert read not in url and write not in url
            yield url, cwd, took
            assert app.returncode is None
        finally:
            if app.returncode is None:
                app.terminate()
            await asyncio.wait_for(app.wait(), 10)


def literal(value):
    if isinstance(value, list):
        return "[" + " ".join(map(literal, value)) + "]"
    return json.dumps(value, ensure_ascii=False).replace("{", r"\173")


def fields(values, indent):
    for key, value in values.items():
        head = " " * indent + key + ":"
        if isinstance(value, dict):
            yield head + "\n"
            yield from fields(value, indent + 4)
        else:
            yield head + " " + literal(value) + "\n"


def document(op, args):
    message = ('message:\n    id: "one"\n    expression:\n        invoke:\n'
               '            method: "tools/call"\n            params:\n'
               f'                name: "{op}"\n')
    if args:
        message += '                arguments:\n' + "".join(fields(args, 20))
    return message


async def text_result(client, url, body, headers=LMX):
    r = await client.post(url, content=body, headers=headers)
    assert r.status_code == 200 and r.headers["content-type"] == "application/lmx", r.text
    lines = r.text.splitlines()
    assert lines[:3] == ["message:", '    correlation: "one"', "    expression:"], lines
    assert len(lines) == 5 and lines[4].startswith("            json: ")
    # The outer LMX literal uses octal escapes, including \173 for an opening brace.
    result = json.loads(ast.literal_eval(lines[4].split(": ", 1)[1]))
    assert lines[3].strip() == ("failure:" if "error" in result else "result:")
    return result


def has_type(value, kind):
    # Python compares 0/1 equal to False/True. Require the JSON type too,
    # including each element of a returned array.
    if kind == "[]char":
        return isinstance(value, str)
    if kind.startswith("[]"):
        return isinstance(value, list) and all(has_type(item, kind[2:]) for item in value)
    if kind in ("double", "float"):
        return type(value) in (float, int)
    return type(value) is {"bool": bool, "int": int, "uint": int}[kind]


async def calculator_checks(step, invoke, refused, target):
    address = "Calculator.caption.name"
    blocked = (await step("find", {"name": address}))["signature"]
    assert blocked["type"] == "@char" and not blocked["callable"] and "[]char" in blocked["reason"]
    await refused("call", {"path": address, "args": ["abc"]}, "@char", "[]char")
    await refused("replace", {"path": address, "text": "return: 1"}, "@char")
    scale = "Calculator.scale.by"
    flip = "Calculator.logic.flip"
    total = "Calculator.series.sum"
    size = "Calculator.word.bytes"
    await step("call", {"path": "Calculator.screen.current"}, {"type": "int", "result": 0})
    await invoke("Calculator.natural.half", [4294967295], "uint", 2147483647)
    for n in (-1, 4294967296, True):
        await refused("call", {"path": "Calculator.natural.half", "args": [n]}, "uint")
    await invoke("Calculator.bits.all", [[True, False]], "bool", False)
    await invoke("Calculator.bits.all", [[True, True]], "bool", True)
    await refused("call", {"path": "Calculator.bits.all", "args": [[True, 1]]}, "[]bool")
    await invoke(scale, [1.25], "double", 2.5)
    await invoke(scale, {"factor": 1.5, "x": -2.5}, "double", -3.75)
    await invoke(flip, {"flag": True}, "bool", False)
    await invoke(flip, [False], "bool", True)
    await invoke(total, [[2, -1, 3]], "int", 4)
    await invoke(total, {"items": []}, "int", 0)
    await invoke(total, [[1] * 1024], "int", 1024)
    await step("call", {"path": total, "args": [[2, 1000001]]}, {"error": "Limit", "data": [1000001]})
    text = 'Привет {1}\n"LMX"'
    await invoke(size, [text], "int", len(text.encode()))
    await invoke(size, ["я" * 2048], "int", 4096)

    echo = "Calculator.label.echo"
    reverse = "Calculator.order.reverse"
    positive = "Calculator.samples.positive"
    same = "Calculator.copying.same"
    await invoke(echo, {"text": text}, "[]char", text)
    await invoke(echo, [""], "[]char", "")
    await invoke(reverse, [[2, -1, 3]], "[]int", [3, -1, 2])
    await invoke(reverse, [[]], "[]int", [])
    samples = [-1.5, 0, 1.25, 3]
    await invoke(positive, [samples], "[]bool", [False, False, True, True])
    await invoke(same, {"items": samples}, "[]double", samples)
    await invoke(same, [[]], "[]double", [])

    for path, args, kind in ((flip, [1], "bool"), (scale, [True], "double"),
                             (scale, [2, "2"], "float"), (total, [[1, False]], "[]int"),
                             (total, [[1, 1.5]], "[]int"), (total, [[1] * 1025], "[]int"),
                             (positive, [[True]], "[]double"), (same, [[[]]], "[]double"),
                             (size, [7], "[]char"), (size, ["я" * 2049], "[]char")):
        await refused("call", {"path": path, "args": args}, kind)
    await refused("replace", {**target, "with": flip})
    await refused("call", {"path": scale, "args": [1.79e308, 2]}, "Non-finite")
    await refused("call", {"path": scale, "args": [3.5, 3.5e38]}, "float")

    # The text route must own its inputs for the interpreter's whole turn.
    for path, expression, args, kind, changed, restored in (
        (scale, "x * factor", [1.5, 2.5], "double", 3.75, 3.75),
        (flip, "flag", [True], "bool", True, False),
        (total, "length(items)", [[2, -1, 3]], "int", 3, 4),
        (size, "length(text) + 1", [text], "int", len(text.encode()) + 1, len(text.encode())),
    ):
        await step("replace", {"path": path, "text": "return: " + expression}, {"handler": "text"})
        await invoke(path, args, kind, changed)
        await step("replace", {"path": path, "reset": True}, {"handler": path})
        await invoke(path, args, kind, restored)
    await invoke(scale, [1.5], "double", 3.0)


async def exercise(call, directory, app):
    log = []
    case = CASES[app]
    target = {"path": case.path}
    branch = {"path": case.branch}
    hidden = "AgentArguments.bind.read"

    async def step(op, args, expected=None):
        result = await call(op, args)
        if expected is not None:
            assert result == expected, (op, args, result, expected)
        log.append(result)
        return result

    async def refused(op, args, *words):
        reply = await step(op, args)
        assert set(reply) == {"error"} and isinstance(reply["error"], str) and reply["error"], (
            op, args, reply)
        for word in words:
            assert word in reply["error"], (word, reply)

    async def invoke(path, args, kind, result):
        reply = await step("call", {"path": path, "args": args}, {"type": kind, "result": result})
        assert has_type(reply["result"], kind), reply

    async def current(value, handler):
        await step("state", branch, {"value": value})
        found = await step("find", {"name": case.path})
        assert found["handler"] == handler, found
        return found

    found = await current(0, case.path)
    assert found["count"] == 1
    method, = found["methods"]
    assert method["path"] == case.path and method["file"] == "src/modules/model.lm2", method
    callers = [case.replacement] if app == "stock" else []
    assert method["callers"] == callers and method["callerCount"] == len(callers), method
    source = directory.joinpath(method["file"]).read_text().splitlines()
    assert source[method["line"] - 1].strip() == case.path.split(".")[-1] + ":"
    signature = found["signature"]
    assert signature["name"] == case.path and signature["type"] == "int", signature
    inputs = [{"name": case.param, "type": "int", "required": True}]
    if app == "calculator":
        inputs[0]["default"] = 0  # An explicit required declaration still wins.
    if app == "stock":
        inputs.append({"name": "aisle", "type": "int", "required": False, "default": 2})
    assert signature["inputs"] == inputs and case.exception in signature["throws"], signature
    await step("graph", branch, {"graph": "value :int 0\n"})
    success = {"count": 2, "passed": True, "failed": []}
    await step("test", branch, success)

    # Neither the build catalogue nor a replacement can grant access to a private path.
    for name in (hidden, "' OR 1=1 --"):
        await refused("find", {"name": name})
    for op in ("graph", "state", "test", "call"):
        await refused(op, {"path": hidden})
    await refused("replace", {"path": hidden, "with": case.path})
    await refused("replace", {**target, "with": hidden})
    await refused("replace", {**target, "reset": True, "with": case.replacement})
    await refused("replace", dict(target, reset=False))
    await refused("call", dict(target, args=[7], other=0))
    await refused("call", target, case.param, "required")
    await refused("call", dict(target, args={case.param: 7, "other": 1}), "other")
    await refused("call", dict(target, args=[7, 2, 3]))
    for invalid in (True, "7", 1.0, 1.25, 2147483648, -2147483649, [7]):
        await refused("call", dict(target, args=[invalid]), case.param, "int")
    data = [case.rejected, 2] if app == "stock" else [case.rejected]
    assert signature["payloads"] == [["int"] * len(data)]
    await step("call", dict(target, args=[case.rejected]), {"error": case.exception, "data": data})
    if app == "stock":
        await step("call", dict(target, args={"aisle": 10, "units": 5}),
                   {"error": case.exception, "data": [5, 10]})
    await current(0, case.path)

    if app == "calculator":
        await calculator_checks(step, invoke, refused, target)
        # A genuine -1 is a successful value. Only one of the two branch tests fails.
        await invoke(case.path, [-1], "int", -1)
        await step("test", branch, {"count": 2, "passed": False, "failed": ["value#1"]})
        await invoke(case.path, [101], "int", 100)
        await step("test", branch, {"count": 2, "passed": False, "failed": ["value#2"]})
        await invoke(case.path, [-100], "int", 0)
        await step("test", branch, success)

    await invoke(case.path, [7], "int", 7)
    for _ in range(2):
        await step("replace", {**target, "with": case.replacement}, {"handler": case.replacement})
    args = {case.param: 3}
    if app == "stock":
        args = {"aisle": 3, "units": 3}
    await invoke(case.path, args, "int", case.changed)
    for value, total in ((3, 3), (4, 7)):
        await step("post", {"name": "apply", "value": value}, {"type": "int", "result": total})
        if app == "calculator" and value == 3:
            # Leave the listener idle past the default silence limit. The second post must
            # reach the same child, with its counter intact, on both transports.
            await asyncio.sleep(1.6)
    await current(case.changed, case.replacement)

    for text in ("return: c.abs(-2)", "return: sys.fromLmx(0)", "return: 1 +"):
        await refused("replace", dict(target, text=text))
    await current(case.changed, case.replacement)
    await step("replace", dict(target, text=f"return: {case.param} * 3 + 1"), {"handler": "text"})
    await invoke(case.path, [3], "int", 10)
    await current(case.changed, "text")
    await step("replace", dict(target, reset=True), {"handler": case.path})
    await invoke(case.path, [1], "int", case.restored)
    await step("graph", branch, {"graph": f"value :int {case.restored}\n"})
    await current(case.restored, case.path)
    await step("test", branch, success)
    return log


def check_catalogue(directory):
    with sqlite3.connect((directory / "build.sqlite").as_uri() + "?mode=ro", uri=True) as db:
        assert db.execute("pragma user_version").fetchone() == (7,)
        assert not db.execute("pragma foreign_key_check").fetchall()
        rows = db.execute("""
            SELECT m.path,f.path,s.line,l.text
            FROM method m LEFT JOIN method_source s ON m.number=s.method
            LEFT JOIN file f ON f.id=s.file
            LEFT JOIN source_line l ON l.file=s.file AND l.line=s.line
        """).fetchall()
        assert rows
        for method, path, line, text in rows:
            assert path and line and text, (method, path, line)
            assert (directory / path).read_text().splitlines()[line - 1] == text
            assert method.rsplit("\\", 1)[-1] + ":" in text, (method, text)


async def run_pair(directory, name):
    check_catalogue(directory)
    key = secrets.token_hex(24)
    logs = []
    for protocol in ("mcp", "lmx"):
        async with server(directory, key, key) as (url, cwd, _):
            async with httpx.AsyncClient(trust_env=False, timeout=30,
                                         headers={"Authorization": "Bearer " + key}) as client:
                if protocol == "mcp":
                    async with streamable_http_client(url, http_client=client) as (r, w, _):
                        async with ClientSession(r, w) as session:
                            hello = await session.initialize()
                            assert hello.capabilities.tools is not None
                            await session.send_ping()
                            listing = [t.model_dump(exclude_none=True) for t in (await session.list_tools()).tools]
                            assert {t["name"] for t in listing} == READ | WRITE
                            enums = {t["name"]: t["inputSchema"]["properties"] for t in listing}
                            allowed = enums["call"]["path"]["enum"]
                            assert CASES[name].path in allowed and CASES[name].replacement in allowed
                            assert enums["replace"]["with"]["enum"] == allowed
                            blocked = ["Calculator.caption.name"] if name == "calculator" else []
                            assert enums["find"]["name"]["enum"] == allowed + blocked
                            schema = next(t["inputSchema"] for t in listing if t["name"] == "find")
                            assert [s["name"] for s in schema.get("x-unavailable", [])] == blocked
                            assert not set(allowed).intersection(blocked)
                            assert enums["test"]["path"]["enum"] == [CASES[name].branch]
                            assert "AgentArguments" not in json.dumps(enums) and "AgentKeys" not in json.dumps(enums)

                            async def rpc(op, args):
                                reply = await session.call_tool(op, args)
                                data = json.loads(reply.content[0].text)
                                assert reply.structuredContent == data and reply.isError == ("error" in data)
                                return data

                            logs.append(await exercise(rpc, directory, name))
                else:
                    body = document("state", {}).split('method:')[0] + 'method: "tools/list"\n'
                    assert (await text_result(client, url, body))["tools"] == listing

                    async def text(op, args):
                        return await text_result(client, url, document(op, args))

                    logs.append(await exercise(text, directory, name))
                if name == "stock":
                    with sqlite3.connect(cwd / "stock.db") as db:
                        rows = db.execute("SELECT units,lot,depot,aisle FROM stock ORDER BY rowid").fetchall()
                        assert rows == [(7, "A0001", "AC", 2), (6, "A0002", "AC", 3), (1, "A0003", "AC", 2)], rows
                assert not (cwd / "build.sqlite-journal").exists()
                assert (directory / "build.sqlite").read_bytes() == (cwd / "build.sqlite").read_bytes()
    assert logs[0] == logs[1], [pair for pair in zip(*logs) if pair[0] != pair[1]]
    print(f"{name}: SDK and LMX, {len(logs[0])} matching replies, PASS", flush=True)


async def policy(directory):
    for env in ({}, {"LMX_MCP_TOKEN": "too-short"}, {"LMX_MCP_WRITE_TOKEN": "!" * 32}):
        app = await asyncio.create_subprocess_exec("./product/lmx", cwd=directory, env=env,
                                                   stdout=asyncio.subprocess.PIPE)
        out, _ = await asyncio.wait_for(app.communicate(), 60)
        assert not out and app.returncode == 9
    case = CASES["calculator"]
    request = {"path": case.path, "args": {case.param: 7}}
    branch = {"path": case.branch}
    read, write = secrets.token_hex(24), secrets.token_hex(24)
    auth = lambda k: {"Authorization": "Bearer " + k}
    async with server(directory, read, write) as (url, _, _):
        async with httpx.AsyncClient(trust_env=False, timeout=30) as h:
            cmd = {"jsonrpc": "2.0", "id": "r1", "method": "tools/call",
                   "params": {"name": "call", "arguments": request}}
            for headers in ({}, auth(read + "x"), {**auth(write), "Origin": "https://example.org"},
                            [("Authorization", "Bearer " + write)] * 2):
                assert (await h.post(url, json=cmd, headers=headers)).status_code == 403
            for key, expected in ((read, READ), (write, WRITE)):
                packet = dict(cmd, method="tools/list", params={})
                result = (await h.post(url, json=packet, headers=auth(key))).json()
                assert result["id"] == "r1" and {t["name"] for t in result["result"]["tools"]} == expected
            for key, op, args in ((read, "call", request), (write, "state", branch)):
                packet = dict(cmd, params={"name": op, "arguments": args})
                result = (await h.post(url, json=packet, headers=auth(key))).json()
                assert result["result"]["isError"]
                assert "error" in await text_result(h, url, document(op, args), {**LMX, **auth(key)})
            raw = json.dumps(cmd)
            for body in (raw[:-1], raw + raw, raw.replace(case.path, case.path + r"\u0000x"),
                         raw.replace('"x": 7', '"x": 1, "x": 7')):
                assert (await h.post(url, content=body, headers={
                    **auth(write), "Content-Type": "application/json"})).status_code == 400
            body = document("call", request)
            for invalid in (body + body, body + '    id: "two"\n', body + "\x00", body + '    tail: "'):
                assert (await h.post(url, content=invalid, headers={**auth(write), **LMX})).status_code == 400
            del cmd["id"]
            assert (await h.post(url, json=cmd, headers=auth(write))).status_code == 202
            assert await text_result(h, url, document("state", branch), {**auth(read), **LMX}) == {"value": 0}
    print("Access, framing and notification checks PASS", flush=True)


async def measure(directory, runs):
    plain = directory.with_name(directory.name + "-plain")
    assert not (plain / "build.sqlite").exists()
    assert b"LMX_MCP_WRITE_TOKEN" not in (plain / "product/lmx").read_bytes()
    key = secrets.token_hex(24)
    a, b = [], []
    for _ in range(runs):
        with tempfile.TemporaryDirectory() as name:
            cwd = Path(name)
            deploy(plain, cwd)
            start = time.monotonic()
            p = await asyncio.create_subprocess_exec("./product/lmx", env={"PATH": ""}, cwd=cwd,
                                                     stdout=asyncio.subprocess.PIPE)
            assert await asyncio.wait_for(p.stdout.readline(), 60) == b"ready\n"
            a.append((time.monotonic() - start) * 1000)
            assert await asyncio.wait_for(p.wait(), 60) == 0 and not await p.stdout.read()
        async with server(directory, key, key) as (_, _, took):
            b.append(took)
    delta = [(directory / f).stat().st_size - (plain / f).stat().st_size
             for f in ("product/lmx", "product/lmx.lmx")]
    print(directory.name, "extra bytes (exe, graph, db)", *delta, (directory / "build.sqlite").stat().st_size,
          "median ms (plain, package)", round(median(a), 1), round(median(b), 1), flush=True)


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("build", type=Path)
    parser.add_argument("--measure", type=int, default=0, metavar="RUNS")
    options = parser.parse_args()
    for name in CASES:
        directory = options.build.resolve() / name
        if options.measure:
            await measure(directory, options.measure)
        else:
            await run_pair(directory, name)
    if not options.measure:
        await policy(options.build.resolve() / "calculator")


if __name__ == "__main__":
    asyncio.run(main())
