"""Compare the MCP tool inventory, rule lookup and status over stdio."""

import argparse
import asyncio
from contextlib import asynccontextmanager
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[3]
CATALOGUE = ROOT / "tools/lmx_dev/catalogue.json"
CONFIG = ROOT / "build2/lmx_dev/config.json"
TOOLS = {"get_spec_rule", "service_status", "check_file", "bootstrap"}


@asynccontextmanager
async def session(argv, config, request_timeout=30):
    process = await asyncio.create_subprocess_exec(
        *argv, "--root", str(ROOT), "--config", str(config), "serve",
        cwd=config.parent, stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.DEVNULL,
        limit=2 * 1024 * 1024,
    )
    serial = 0

    async def send(method, params=None, notify=False):
        nonlocal serial
        serial += 1
        request_id = serial
        msg = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            msg["params"] = params
        if not notify:
            msg["id"] = request_id
            send.last_id = request_id
        process.stdin.write(json.dumps(msg, ensure_ascii=False).encode() + b"\n")
        await process.stdin.drain()
        if notify:
            return None
        line = await asyncio.wait_for(process.stdout.readline(), timeout=request_timeout)
        if not line:
            raise AssertionError(f"{argv[0]} ended before replying to {method}")
        reply = json.loads(line)
        assert reply["jsonrpc"] == "2.0" and reply["id"] == request_id, reply
        assert "error" not in reply, reply
        return reply["result"]

    try:
        hello = await send("initialize", {
            "protocolVersion": "2025-11-25", "capabilities": {},
            "clientInfo": {"name": "lmx-dev-parity", "version": "1"},
        })
        assert hello["protocolVersion"] == "2025-11-25" and "tools" in hello["capabilities"]
        await send("notifications/initialized", notify=True)
        assert await send("ping") == {}
        yield send
    finally:
        if process.stdin and not process.stdin.is_closing():
            process.stdin.close()
        try:
            await asyncio.wait_for(process.wait(), timeout=10)
        except TimeoutError:
            process.kill()
            await process.wait()


async def compare(left, right, name, arguments=None):
    params = {"name": name, "arguments": arguments or {}}
    expected = await left("tools/call", params)
    observed = native_payload(await right("tools/call", params))
    if observed != expected:
        out_path = ROOT / "build2/lmx_dev/previous-lmx-implementation/last-parity-mismatch.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps({
            "tool": name, "arguments": arguments, "python": expected, "l2": observed,
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        raise AssertionError(f"{name} differs for {arguments!r}: {out_path}")
    return observed["structuredContent"]


def native_payload(envelope):
    envelope = dict(envelope)
    extra = envelope.pop("_meta", None)
    if extra:
        incident = extra["lmx-dev/incident"]
        assert incident["server"] == "lmx-dev-l2" and incident["incidentId"]
        outcome = envelope["content"]
        assert outcome[-1] == {"type": "text", "text": incident["message"]}
        if incident["kind"] == "serverError":
            assert incident["message"].startswith("LMX-DEV L2 SERVER ERROR")
            assert "Fix the L2 server" in incident["message"]
            assert envelope["isError"] is True
            envelope["isError"] = False  # Python has no separate flag for a server fault.
            payload = dict(envelope["structuredContent"])
            assert payload.pop("serverIssue") == incident
            envelope["structuredContent"] = payload
        envelope["content"] = outcome[:-1]
    return envelope


def definition(tool):
    return {k: tool[k] for k in ("name", "description", "inputSchema", "outputSchema", "annotations")}


def verify_rule_source(rule_id, location, reply):
    if reply.get("status") != "found" or reply["truncated"] or reply["ruleId"] != rule_id:
        raise AssertionError(f"{rule_id}: expected the complete catalogue rule at {location}")
    path, anchor = location.rsplit("#", 1)
    source = reply["source"]
    if (source["file"], source["anchor"]) != (path, anchor):
        raise AssertionError(f"{rule_id}: returned source differs from {location}")
    lines = (ROOT / path).read_bytes().decode("utf-8-sig").splitlines(keepends=True)
    first, last = source["lineStart"], source["lineEnd"]
    if not 1 <= first <= last <= len(lines):
        raise AssertionError(f"{rule_id}: invalid source lines {first}..{last} in {path}")
    body = "".join(lines[first - 1:last])
    if reply["text"] != body or reply["sectionHash"] != hashlib.sha256(body.encode()).hexdigest():
        raise AssertionError(f"{rule_id}: text or SHA-256 differs from {path}, lines {first}..{last}")


async def run(binary, config):
    python = [sys.executable, "-B", str(ROOT / "tools/lmx_dev/entry.py")]
    native = [str(binary)]
    catalogue = json.loads(CATALOGUE.read_bytes())
    sources = {rule["id"]: rule["source"] for rule in catalogue["rules"]}
    topics = [
        {"topic": topic}
        for rule in catalogue["rules"]
        for topic in [rule["id"], *rule.get("aliases", [])]
    ]
    topics.extend([
        {"topic": " ЗАПУСК КОРНЯ "}, {"topic": "Σ"}, {"topic": "table"},
        {"topic": "История", "include_history": True},
        {"topic": "no_such_lmx_rule_🙃"},
        {"topic": ""}, {"topic": "x" * 301}, {"topic": "R0", "max_chars": 499},
        {"topic": "sys\\fromLmx", "max_chars": 500},
        {"topic": catalogue["rules"][0]["source"]},
    ])
    async with session(python, config) as left, session(native, config) as right:
        expected = {tool["name"]: definition(tool) for tool in (await left("tools/list"))["tools"]
                    if tool["name"] in TOOLS}
        observed = {tool["name"]: definition(tool) for tool in (await right("tools/list"))["tools"]}
        assert expected == observed and set(observed) == TOOLS
        live = await compare(left, right, "service_status")
        lookups = len(topics)
        for arguments in topics:
            topic = arguments["topic"]
            reply = await compare(left, right, "get_spec_rule", arguments)
            if topic in sources:
                if reply["status"] == "sectionTooLarge":
                    reply = await compare(left, right, "get_spec_rule", dict(arguments, max_chars=80000))
                    lookups += 1
                verify_rule_source(topic, sources[topic], reply)
    print(f"Live config: {lookups} spec lookups, {len(sources)} catalogue rules matched Markdown; "
          f"status with {len(live['closures'])} closures.")

    with tempfile.TemporaryDirectory(prefix="lmx-status-parity-") as scratch:
        folder = Path(scratch)
        test_config = folder / "config.json"
        permit_path = folder / "permit.json"
        lock = folder / "machine.lock.d"
        config_data = json.loads(config.read_bytes())
        config_data.update(lock=str(lock), permit=str(permit_path))
        test_config.write_text(json.dumps(config_data, ensure_ascii=False), encoding="utf-8")
        config_hash = hashlib.sha256(test_config.read_bytes()).hexdigest()
        async with session(python, test_config) as left, session(native, test_config) as right:
            closed = await compare(left, right, "service_status")
            assert closed["compilerWindow"] == "closed"
            lock.mkdir()
            try:
                busy = await compare(left, right, "service_status")
                assert busy["pipelineBusy"]
            finally:
                lock.rmdir()
            permit = {"configHash": config_hash, "expires": time.time() + 600}
            permit_path.write_text(json.dumps(permit), encoding="utf-8")
            allowed = await compare(left, right, "service_status")
            assert allowed["compilerWindow"] == "permitted" and allowed["closures"]["accepted"]["admitted"]
            named = next(name for name in allowed["closures"] if name != "accepted")
            permit.update(scopedConfigHash=config_hash, closures=[named],
                          effectiveHashes={named: allowed["closures"][named]["effectiveHash"]})
            permit_path.write_text(json.dumps(permit), encoding="utf-8")
            scoped = await compare(left, right, "service_status")
            assert scoped["closures"][named]["admitted"] and not scoped["closures"]["accepted"]["admitted"]
            permit["effectiveHashes"][named] = "different"
            permit_path.write_text(json.dumps(permit), encoding="utf-8")
            changed = await compare(left, right, "service_status")
            assert not changed["closures"][named]["admitted"]
            permit["expires"] = 1
            permit_path.write_text(json.dumps(permit), encoding="utf-8")
            expired = await compare(left, right, "service_status")
            assert expired["compilerWindow"] == "closed"
            test_config.unlink()
            missing = await compare(left, right, "service_status")
            assert missing["compilerWindow"] == "closed"
    print("Isolated config: closed, busy, permitted, scoped, changed, expired and missing all match.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("--config", type=Path, default=CONFIG)
    args = parser.parse_args()
    asyncio.run(run(args.binary.resolve(), args.config.resolve()))
