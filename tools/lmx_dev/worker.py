"""One tool call of the lmx-dev service, run in a fresh process on the code of the current checkout (H10).

The shell (server.py) starts this module for every call, in the repository root:
    python -E -s -B -m tools.lmx_dev.worker
It writes one JSON request to stdin and reads one JSON reply line from stdout, then the process exits.
Implementation modules are imported here, not in the shell, so a change to them takes effect on the next
call without a reconnect. The shell keeps the tool declarations, the middleware and the start snapshot.
The shell starts the worker with `-s`, which keeps the site packages of the user out: the worker imports nothing
that needs one.

Reply: {"ok": true, "payload": {...}} or {"ok": false, "error": "ValueError", "message": "..."}.
Test-only operations (_probe, _sleep) exist only when LMX_DEV_TEST_OPS=1 is set in the environment.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path
from threading import Event

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = Path(__file__).resolve().parent
SHELL = ("server.py", "server_state.py", "incidents.py", "worker_client.py", "entry.py", "__main__.py")
TEST_OPERATIONS = os.environ.get("LMX_DEV_TEST_OPS") == "1"
STOP = Event()  # set when the shell asks this call to stop; runner cancellation writes the receipt and kills children


def watch_stop(stop_file: Path) -> None:
    """Set STOP when the shell creates the stop file, so the call ends with its own receipt (MCP cancellation)."""
    def loop():
        while not stop_file.exists():
            time.sleep(0.1)
        STOP.set()
    import threading
    threading.Thread(target=loop, daemon=True).start()


def code_sha256() -> str:
    """Digest of the implementation modules this process runs (everything in the package except the shell)."""
    digest = hashlib.sha256()
    for path in sorted(PACKAGE.glob("*.py")):
        if path.name in SHELL or path.name.startswith("test_"):
            continue
        digest.update(path.name.encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def _run(root: Path, config: Path, args: dict) -> dict:
    # Every check, check:syntax included, goes through the runner: the native kernel-3 parser, or its labelled unavailable answer.
    # The JavaScript parser is not a syntax route (the author's rule: JS never).
    from .runner import Runner, public_result
    runner = Runner(root, config)
    return public_result(runner.run(args["operation"], args.get("file"), STOP, args.get("closure", ""),
                                    args.get("entry", "")))


def _docs_check(root: Path, config: Path, args: dict) -> dict:
    from .docs_audit import DocsAudit
    catalogue = PACKAGE / "catalogue.json"
    return DocsAudit(root, catalogue).run(args.get("files"), args.get("budget", 2600), args.get("offset", 0),
                                          args.get("limit", 100), args.get("report_id", ""), STOP)


def _graph(root: Path, config: Path, args: dict) -> dict:
    if args["name"] == "check_doc_examples":
        # The fences of the documents go through the native kernel-3 checker, a page in one call; the JavaScript parser of
        # lmx-dev/js-parser is the highlighter of the site and answers nothing here.
        from .doc_examples import check
        return check(root, *args.get("arguments", []), config=config)
    from .graph_tools import GraphTools
    method = getattr(GraphTools(root, config, cancel=STOP), args["name"])
    return method(*args.get("arguments", []))


def _query(root: Path, config: Path, args: dict) -> dict:
    from .graph_tools import GraphTools
    return GraphTools(root, config).query_catalogue(args.get("query", ""), args.get("parameters"), args.get("sql", ""),
                                                    args.get("offset", 0), args.get("limit", 100),
                                                    args.get("timeout_ms", 1000),
                                                    args.get("tree_root", "lmx-dev/kernel-3"))


def _spec(root: Path, config: Path, args: dict) -> dict:
    from .spec import SpecIndex
    index = SpecIndex(root, PACKAGE / "catalogue.json")
    return index.search(args["topic"], args.get("max_chars", 2600), args.get("include_history", False))


def _status(root: Path, config: Path, args: dict) -> dict:
    from .runner import Runner
    return Runner(root, config).status()


def _probe(root: Path, config: Path, args: dict) -> dict:
    from . import runner
    return {"value": getattr(runner, "PROBE_VALUE", None), "pid": os.getpid()}


def _sleep(root: Path, config: Path, args: dict) -> dict:
    marker = Path(args["marker"])
    marker.write_text(str(os.getpid()), encoding="utf-8")
    deadline = time.monotonic() + float(args.get("seconds", 60))
    while time.monotonic() < deadline and not STOP.is_set():
        time.sleep(0.05)
    return {"slept": True, "stopped": STOP.is_set()}


OPERATIONS = {"run": _run, "docs_check": _docs_check, "graph": _graph, "query": _query, "spec": _spec,
              "status": _status}
if TEST_OPERATIONS:
    OPERATIONS.update({"_probe": _probe, "_sleep": _sleep})


def handle(request: dict) -> dict:
    root = Path(request.get("root") or ROOT).resolve()
    config = Path(request["config"]) if request.get("config") else root / "build/lmx_dev/config.json"
    operation = OPERATIONS[request["tool"]]
    payload = operation(root, config, request.get("args", {}))
    if isinstance(payload, dict) and request["tool"] == "status":
        payload = dict(payload, worker={"pid": os.getpid(), "codeSha256": code_sha256()})
    return payload


def main() -> int:
    raw = sys.stdin.buffer.read().decode("utf-8")
    try:
        request = json.loads(raw)
        if request.get("stopFile"):
            watch_stop(Path(request["stopFile"]))
        if request.get("tool") not in OPERATIONS:
            raise ValueError(f"Unknown service operation: {request.get('tool')}")
        reply = {"ok": True, "payload": handle(request)}
    except Exception as error:  # reported to the shell, which maps it to the same request or server error
        reply = {"ok": False, "error": type(error).__name__, "message": str(error)}
    sys.stdout.write(json.dumps(reply, ensure_ascii=False, default=str) + "\n")
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
