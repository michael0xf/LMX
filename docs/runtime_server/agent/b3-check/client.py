"""Linux acceptance client for an agent-enabled calculator build.

python3 -B docs/runtime_server/agent/b3-check/client.py OUT/calculator
"""
import argparse
import asyncio
from itertools import count
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import time

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check import CASES, document, server, text_result

CASE = CASES["calculator"]
LOOP = """n :int x
while: 1
    n := n + 1
return: n"""
FACTORIAL = """fact:
    if: x < 2
        return: 1
    return: x * fact(x - 1)
run:
    return: fact(x)"""


def server_threads(directory):
    # Only inspect the server deployed by this client. A count of open
    # HTTP requests alone cannot distinguish running jobs from a queue.
    children = subprocess.check_output(
        ["ps", "--ppid", str(os.getpid()), "-o", "pid="], text=True)
    proc, = (Path("/proc", pid) for pid in children.split()
             if Path("/proc", pid, "cwd").resolve() == directory.resolve())
    return proc / "task"


def refusal(reply):
    assert isinstance(reply.get("error"), str) and reply["error"], reply
    return reply["error"]


def resident_kib(tasks):
    # Whole listener process, including pages retained by libc.
    status = (tasks.parent / "status").read_text().splitlines()
    return int(next(line.split()[1] for line in status if line.startswith("VmRSS:")))


async def exercise(send, tasks, wire):
    async def expect(op, args, expected):
        got = await send(op, args)
        assert got == expected, (op, args, expected, got)
        if "result" in expected:
            assert type(got["result"]) is int, got

    async def display(value):
        await expect("state", {"path": CASE.branch}, {"value": value})

    async def integer(path, args, expected):
        await expect("call", {"path": path, "args": args}, {"type": "int", "result": expected})

    async def install(source, path=CASE.path):
        await expect("replace", {"path": path, "text": source}, {"handler": "text"})

    async def invoke(x):
        return await send("call", {"path": CASE.path, "args": [x]})

    def threads():
        return len(list(tasks.iterdir()))

    async def wait_for_threads(expected, calls=()):
        until = time.monotonic() + 3
        while threads() != expected:
            for request in calls:
                if request.done():
                    raise AssertionError(("early reply", await request, threads(), expected))
            assert time.monotonic() < until, ("thread count", threads(), expected)
            await asyncio.sleep(0.002)

    await integer(CASE.path, [7], 7)
    await display(7)
    baseline = threads()
    await install(FACTORIAL)
    await integer(CASE.path, [5], 120)
    for invalid in ("n :int x\nreturn: c.abs(n)", "n :int x\nreturn: sys.fromLmx(n)",
                    "n :int x\nreturn: Display\\value", "x := 42\nreturn: x",
                    "n :int x\nreturn: @n", "a :[134217728]int\nreturn: 0",
                    "while: 1\nreturn: x", "return: AgentSlots.store.open(x)",
                    "return: Calculator.change.add(x)", "return: Calculator.series.sum(x)",
                    "if: x < 0\n    return: 1\nreturn: Calculator.change.multiply(x)"):
        refusal(await send("replace", {"path": CASE.path, "text": invalid}))
    # Rejected replacements must leave the previously accepted one intact.
    await integer(CASE.path, [4], 24)
    await display(7)

    total = "Calculator.series.sum"
    await install("return: length(items)", total)
    await integer(total, [[0] * 1024], 1024)
    refusal(await send("call", {"path": total, "args": [[0] * 1025]}))
    await expect("replace", {"path": total, "reset": True}, {"handler": total})
    await integer(total, [[3, 4]], 7)

    await install(LOOP)
    # Compare one live lane with the same process before and after the
    # deadline. Repeating also exercises slot reuse after a cancellation.
    samples = []
    for _ in range(3):
        before = resident_kib(tasks)
        running = asyncio.create_task(invoke(0))
        await wait_for_threads(baseline + 1, [running])
        await asyncio.sleep(0.025)
        active = resident_kib(tasks)
        assert "deadline" in refusal(await running).lower()
        await wait_for_threads(baseline)
        await display(7)
        samples.append((before, active, resident_kib(tasks)))
    print(wire, "listener RSS KiB (before, active, after)", samples, flush=True)
    start = time.monotonic()
    calls = [asyncio.create_task(invoke(i)) for i in range(10)]
    try:
        await wait_for_threads(baseline + 10, calls)
        launched = time.monotonic()
        await asyncio.gather(display(7), integer("Calculator.screen.current", [], 7))
        owner = time.monotonic()
        assert not any(call.done() for call in calls), "Owner did not reply before the deadlines"
        replies = await asyncio.gather(*calls)
        for reply in replies:
            assert "deadline" in refusal(reply).lower(), reply
    finally:
        for call in calls:
            call.cancel()
        await asyncio.gather(*calls, return_exceptions=True)
    await wait_for_threads(baseline)
    print(wire, "ms from launch to ten live workers, owner replies, ten deadlines",
          *(round(1000 * (t - start)) for t in (launched, owner, time.monotonic())), flush=True)

    # Disconnect after the child starts, while the response is still pending.
    abandoned = asyncio.create_task(invoke(42))
    try:
        await wait_for_threads(baseline + 1, [abandoned])
        assert not abandoned.done()
    finally:
        abandoned.cancel()
        await asyncio.gather(abandoned, return_exceptions=True)
    assert abandoned.cancelled()
    await wait_for_threads(baseline)
    await display(7)

    # Exercise a missing return after a loop, then take the successful
    # branch of that same method. Neither path may update the owner.
    await install("n :int x\nwhile: n < 8\n    n := n + 1\nif: n > 8\n    return: n")
    failure = refusal(await invoke(3))
    assert "deadline" not in failure.lower(), failure
    await integer(CASE.path, [9], 9)
    await install("run:\n    return: 1 + run(x)")
    recursion = refusal(await invoke(1))
    await wait_for_threads(baseline)
    await display(7)

    # A failed or stopped computation cannot submit its tail call.
    await install("n :int x\nwhile: 1\n    n := n + 1\nreturn: Calculator.change.multiply(n)")
    assert "deadline" in refusal(await invoke(1)).lower()
    await display(7)
    await install("return: Calculator.change.multiply(x + 2)")
    await display(7)
    # The argument is evaluated by the guest. The owner can still reject
    # the resulting call, including a live slot that has since changed.
    await expect("call", {"path": CASE.path, "args": [999]}, {"error": "Limit", "data": [1001]})
    await install("return: x + 1", CASE.replacement)
    refusal(await invoke(1))
    await expect("replace", {"path": CASE.replacement, "reset": True}, {"handler": CASE.replacement})
    await display(7)
    await integer(CASE.path, [1], 21)
    await display(21)
    await expect("replace", {"path": CASE.path, "reset": True}, {"handler": CASE.path})
    await integer(CASE.path, [1], 22)
    await wait_for_threads(baseline)
    print(wire, "PASS", {"missing return": failure, "recursion": recursion}, flush=True)


async def run(directory, wire, reads=0):
    key = secrets.token_hex(24)
    async with server(directory, key, key) as (url, cwd, _):
        async with httpx.AsyncClient(trust_env=False, timeout=10,
                                     headers={"Authorization": "Bearer " + key}) as client:
            ids = count(1)

            async def send(op, args):
                if wire == "lmx":
                    return await text_result(client, url, document(op, args))
                ident = str(next(ids))
                packet = {"jsonrpc": "2.0", "id": ident, "method": "tools/call",
                          "params": {"name": op, "arguments": args}}
                response = await client.post(url, json=packet)
                assert response.status_code == 200, (op, response.status_code, response.text)
                message = response.json()
                assert message["jsonrpc"] == "2.0" and message["id"] == ident, message
                result = message["result"]
                data = json.loads(result["content"][0]["text"])
                assert result["structuredContent"] == data and result["isError"] == ("error" in data)
                return data

            tasks = server_threads(cwd)
            if not reads:
                await exercise(send, tasks, wire)
                return
            baseline = len(list(tasks.iterdir()))
            print("state only, requests and RSS KiB", 0, resident_kib(tasks), flush=True)
            for i in range(1, reads + 1):
                reply = await send("state", {"path": CASE.branch})
                assert reply == {"value": 0}, reply
                if i % 100 == 0 or i == reads:
                    assert len(list(tasks.iterdir())) == baseline
                    print("state only, requests and RSS KiB", i, resident_kib(tasks), flush=True)


async def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("calculator", type=Path)
    parser.add_argument("--state-only", type=int, default=0, metavar="READS",
                        help="Measure repeated state requests with no replacements or children")
    args = parser.parse_args()
    directory = args.calculator.resolve()
    if args.state_only > 0:
        await run(directory, "mcp", args.state_only)
        return
    for wire in ("mcp", "lmx"):
        await run(directory, wire)


if __name__ == "__main__":
    asyncio.run(main())
