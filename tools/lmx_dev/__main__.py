import argparse
import asyncio
import json
import sys
import time
from pathlib import Path

from .closures import DEFAULT_CLOSURE, select
from .runner import Runner, public_result, sha, write_json
from .spec import SpecIndex


def grant(runner: Runner, seconds: int, reason: str, closures: list[str]) -> dict:
    """Lead only, CLI only: the window is never opened by MCP.

    The permit names the closures it admits and, for each registered one, the hash of its effective configuration.
    With names it admits exactly those (the accepted bundle only when it is named: ``--closure accepted``).
    Without names it admits the accepted bundle only and keeps the former shape.
    """
    data = runner.load()
    if Path(data["lock"]).exists() or any(Path(p).exists() for p in data.get("busy_markers", [])):
        raise ValueError("The shared pipeline is busy")
    admitted, hashes = [], {}
    for name in dict.fromkeys(closures):
        effective = select(data, name)
        admitted.append(name)
        if name != DEFAULT_CLOSURE:
            hashes[name] = effective["effectiveHash"]
    # A scoped permit carries no configHash: a runner older than closures then reads no binding at all and keeps
    # the window closed, instead of running the accepted producer under a permit granted for a candidate.
    permit = {"expires": time.time() + seconds, "reason": reason}
    if closures:
        permit.update(scopedConfigHash=sha(runner.config), closures=admitted, effectiveHashes=hashes)
    else:
        permit["configHash"] = sha(runner.config)
    write_json(Path(data["permit"]), permit)
    return permit


def main() -> int:
    parser = argparse.ArgumentParser(description="LMX local development services")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--config", type=Path)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("serve")
    sub.add_parser("status")
    sub.add_parser("mcp-config", help="Print a portable client configuration for this checkout and Python")
    sub.add_parser("configure-w3")
    spec = sub.add_parser("spec")
    spec.add_argument("topic")
    spec.add_argument("--max-chars", type=int, default=2600)
    spec.add_argument("--include-history", action="store_true")
    check = sub.add_parser("check")
    check.add_argument("file")
    check.add_argument("--phase", choices=["syntax", "static", "translate"], default="syntax")
    check.add_argument("--closure", default="",
                       help="Producer name; new sources automatically select python-bootstrap")
    check.add_argument("--entry", default="", help="Bootstrap method path; otherwise read bootstrap-check.json")
    bootstrap = sub.add_parser("bootstrap")
    bootstrap.add_argument("profile", choices=["smoke", "selfHost"], default="smoke", nargs="?")
    permit = sub.add_parser("permit", help="Lead only: admit compiler jobs after releasing the shared pipeline")
    permit.add_argument("--seconds", required=True, type=int)
    permit.add_argument("--reason", required=True)
    permit.add_argument("--closure", action="append", default=[],
                        help="Admit exactly the closures named here (repeatable; the accepted bundle is `accepted`); "
                             "without the flag the permit admits the accepted bundle only")
    sub.add_parser("close-window")
    rebuild_parser = sub.add_parser("rebuild-syntax", help="Build the native kernel-3 syntax checker: translate and write the "
                                    "request (takes the machine lock); with --finish, write its pin from the WSL result")
    rebuild_parser.add_argument("--finish", action="store_true", help="write the pin from build/lmx_dev/syntax-build/result.txt")
    sandbox = sub.add_parser("sandbox-build", help="Independent application build in the shared second slot")
    sandbox.add_argument("--cwd", type=Path, required=True)
    sandbox.add_argument("argv", nargs=argparse.REMAINDER, help="-- ABSOLUTE-EXE [ARGS...]")
    docs = sub.add_parser("check-docs-edit", aliases=["check_docs_edit"], help="Read-only document edit audit")
    docs.add_argument("files", nargs="*")
    docs.add_argument("--budget", type=int, default=2600)
    docs.add_argument("--report-id", default="")
    catalogue = sub.add_parser("catalogue-build", aliases=["catalogue_build"], help="Index source graphs")
    catalogue.add_argument("scope", nargs="+")
    catalogue.add_argument("--phase", choices=["syntax", "static", "translate"], default="syntax")
    catalogue.add_argument("--entry", default="")
    catalogue.add_argument("--tree-root", default="lmx-dev/kernel-3")
    query = sub.add_parser("query-catalogue", aliases=["query_catalogue"], help="Read source catalogue facts")
    query.add_argument("--query", default="")
    query.add_argument("--parameters", default="{}", help="JSON object of named query parameters")
    query.add_argument("--sql", default="")
    query.add_argument("--timeout-ms", type=int, default=1000)
    query.add_argument("--tree-root", default="lmx-dev/kernel-3")
    examples = sub.add_parser("check-doc-examples", aliases=["check_doc_examples"], help="Parse Markdown code fences")
    examples.add_argument("files", nargs="+")
    difference = sub.add_parser("graph-diff", aliases=["graph_diff"], help="Compare graphs from two Git revisions")
    difference.add_argument("revA")
    difference.add_argument("revB")
    difference.add_argument("files", nargs="+")
    for command in (docs, catalogue, query, examples, difference):
        command.add_argument("--offset", type=int, default=0)
        command.add_argument("--limit", type=int, default=100)
    args = parser.parse_args()
    args.command = args.command.replace("_", "-")
    root = args.root.resolve()
    config = (args.config or root / "build/lmx_dev/config.json").resolve()
    runner = Runner(root, config)
    index = SpecIndex(root, Path(__file__).with_name("catalogue.json"))
    try:
        if args.command == "serve":
            from .server import create_server
            create_server(runner).run(transport="stdio", show_banner=False)
            return 0
        if args.command == "mcp-config":
            result = {"mcpServers": {"lmx-dev": {"type": "stdio", "command": sys.executable,
                       "args": ["-B", str(root / "tools/lmx_dev/entry.py"), "--root", str(root), "serve"]}}}
        elif args.command == "spec":
            result = index.search(args.topic, args.max_chars, args.include_history)
        elif args.command == "configure-w3":
            from .configure import accepted_w3
            if config.exists():
                raise ValueError("Configuration already exists; review/edit it instead of overwriting producer pins")
            result = accepted_w3(root, config)
        elif args.command == "status":
            from .server import create_server
            result = asyncio.run(create_server(runner).call_tool("service_status", {})).structured_content
            result["server"]["session"] = "one-shot CLI process; query MCP for an already running server"
        elif args.command == "check-docs-edit":
            from .docs_audit import DocsAudit
            result = DocsAudit(root, index.catalogue).run(args.files, args.budget, args.offset,
                                                        args.limit, args.report_id)
        elif args.command == "check-doc-examples":
            # The fences of the documents by the native kernel-3 checker, as the service answers; the JavaScript parser
            # of lmx-dev/js-parser is the highlighter of the site and answers nothing here.
            from .doc_examples import check as check_examples
            result = check_examples(root, args.files, args.offset, args.limit)
        elif args.command in {"catalogue-build", "query-catalogue", "graph-diff"}:
            from .graph_tools import GraphTools
            graph = GraphTools(root, config)
            if args.command == "catalogue-build":
                result = graph.catalogue_build(args.scope, args.phase, args.entry, args.offset, args.limit, args.tree_root)
            elif args.command == "query-catalogue":
                parameters = json.loads(args.parameters)
                if not isinstance(parameters, dict):
                    raise ValueError("Named query parameters must be a JSON object")
                result = graph.query_catalogue(args.query, parameters, args.sql, args.offset,
                                               args.limit, args.timeout_ms, args.tree_root)
            else:
                result = graph.graph_diff(args.revA, args.revB, args.files, args.offset, args.limit)
        elif args.command == "permit":
            if not 1 <= args.seconds <= 86400 or not args.reason.strip():
                raise ValueError("Permit requires a reason and 1..86400 seconds")
            result = grant(runner, args.seconds, args.reason, args.closure)
        elif args.command == "rebuild-syntax":
            from .native_syntax import finish, rebuild
            result = finish(runner.root) if args.finish else rebuild(runner)
        elif args.command == "close-window":
            Path(runner.load()["permit"]).unlink(missing_ok=True)
            result = {"compilerWindow": "closed", "note": "Running jobs keep their lock until completion/cancellation."}
        elif args.command == "sandbox-build":
            from .sandbox import run as sandbox_run
            result = sandbox_run(runner, args.cwd, args.argv)
        else:
            result = (runner.run("check:" + args.phase, args.file, closure=args.closure, entry=args.entry) if args.command == "check"
                      else runner.run("bootstrap:" + args.profile))
            result = public_result(result)
    except Exception as error:
        if args.command == "serve":
            print(f"LMX MCP startup failed: {error}", file=sys.stderr)
            return 1
        result = {"execution": "protocolError", "result": "indeterminate", "message": str(error)}
    from .incidents import record
    note = record(config, args.command, None, result)
    if note and note["kind"] == "serverError":
        result["serverIssue"] = note
    from .server_state import relative_paths
    print(json.dumps(result if args.command == "mcp-config" else relative_paths(result, root), ensure_ascii=False, indent=2))
    if args.command == "sandbox-build" and result.get("execution") == "completed":
        code = result.get("exitCode", 1)
        return code if isinstance(code, int) and code > 0 else (0 if code == 0 else 1)
    return 1 if result.get("execution") in ("crash", "protocolError", "timeout", "unavailable") or result.get("result") in ("rejected", "indeterminate") or result.get("status") == "indexError" else 0


if __name__ == "__main__":
    sys.exit(main())
