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

import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

READ = {"find", "graph", "state"}
WRITE = {"call", "replace", "post", "test"}
CASES = {"calculator": (21, 22), "stock": (6, 1), "relay": (13, 14)}
APPLY = {"name": "apply", "value": 7}
LMX = {"Content-Type": "application/lmx"}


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


def document(op, args):
    message = ('message:\n    id: "one"\n    expression:\n        invoke:\n'
               '            method: "tools/call"\n            params:\n'
               f'                name: "{op}"\n')
    if args:
        message += '                arguments:\n'
        for key, value in args.items():
            message += f'                    {key}: {json.dumps(value)}\n'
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


async def exercise(call, directory, app):
    log = []

    async def step(op, args=None, expected=None):
        result = await call(op, args or {})
        if expected is not None:
            assert result == expected, (op, args, result, expected)
        log.append(result)
        return result

    after, restored = CASES[app]
    found = await step("find", {"name": r"AgentApp.action\apply"})
    assert found["count"] == 1
    method, = found["methods"]
    assert method["path"] == r"AgentApp\action\apply"
    assert r"AgentRoute\action\apply" in method["callers"]
    assert method["file"] == "src/modules/model.lm2"
    source = directory.joinpath(method["file"]).read_text().splitlines()
    assert source[method["line"] - 1].strip() == "apply:"
    await step("find", {"name": "' OR 1=1 --"}, {"methods": [], "count": 0})
    await step("state", expected={"handler": "apply", "value": 0})
    first = await step("graph")
    assert "value :int 0" in first["graph"] and r"AgentApp.action\apply" in first["route"]
    await step("test", {"name": "check", "value": -1}, {"result": 0})
    await step("test", {"name": "check", "value": 7}, {"result": 1})
    await step("call", {"name": "apply", "value": -1}, {"error": "refused"})
    for invalid in ({"name": "private", "value": 1}, {"name": "apply"},
                    dict(APPLY, other=0), dict(APPLY, value=1.25), dict(APPLY, value=True)):
        assert "error" in await step("call", invalid)
    assert "error" in await step("replace", {"name": "private"})
    await step("state", expected={"handler": "apply", "value": 0})
    await step("call", APPLY, {"result": 7})
    await step("replace", {"name": "alternate"}, {"result": 1})
    await step("replace", {"name": "alternate"}, {"result": 1})
    changed = await step("graph")
    assert r"AgentApp.action\alternate" in changed["route"]
    await step("call", dict(APPLY, value=3), {"result": after})
    for value, total in ((3, 3), (4, 7)):
        await step("post", dict(APPLY, value=value), {"result": total})
    await step("state", expected={"handler": "alternate", "value": after})
    await step("replace", {"name": "apply"}, {"result": 0})
    await step("call", dict(APPLY, value=1), {"result": restored})
    last = await step("graph")
    assert last["route"] == first["route"] and f"value :int {restored}\n" in last["graph"]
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
    read, write = secrets.token_hex(24), secrets.token_hex(24)
    auth = lambda k: {"Authorization": "Bearer " + k}
    async with server(directory, read, write) as (url, _, _):
        async with httpx.AsyncClient(trust_env=False, timeout=30) as h:
            cmd = {"jsonrpc": "2.0", "id": "r1", "method": "tools/call",
                   "params": {"name": "call", "arguments": APPLY}}
            for headers in ({}, auth(read + "x"), {**auth(write), "Origin": "https://example.org"},
                            [("Authorization", "Bearer " + write)] * 2):
                assert (await h.post(url, json=cmd, headers=headers)).status_code == 403
            for key, expected in ((read, READ), (write, WRITE)):
                packet = dict(cmd, method="tools/list", params={})
                result = (await h.post(url, json=packet, headers=auth(key))).json()
                assert result["id"] == "r1" and {t["name"] for t in result["result"]["tools"]} == expected
            for key, op, args in ((read, "call", APPLY), (write, "state", {})):
                packet = dict(cmd, params={"name": op, "arguments": args})
                result = (await h.post(url, json=packet, headers=auth(key))).json()
                assert result["result"]["isError"]
                assert "error" in await text_result(h, url, document(op, args), {**LMX, **auth(key)})
            raw = json.dumps(cmd)
            for body in (raw[:-1], raw + raw, raw.replace('"apply"', '"apply\\u0000x"'),
                         raw.replace('"value": 7', '"value": 1, "value": 7')):
                assert (await h.post(url, content=body, headers={
                    **auth(write), "Content-Type": "application/json"})).status_code == 400
            body = document("call", APPLY)
            for invalid in (body + body, body + '    id: "two"\n', body + "\x00", body + '    tail: "'):
                assert (await h.post(url, content=invalid, headers={**auth(write), **LMX})).status_code == 400
            del cmd["id"]
            assert (await h.post(url, json=cmd, headers=auth(write))).status_code == 202
            assert await text_result(h, url, document("state", {}), {**auth(read), **LMX}) == {
                "handler": "apply", "value": 0}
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
