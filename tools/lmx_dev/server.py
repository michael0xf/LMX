"""MCP facade for rule lookup, source-only bootstrap checks and legacy jobs."""
import asyncio
import anyio
import json
from threading import Event
from typing import Literal

from fastmcp import FastMCP
from fastmcp.exceptions import NotFoundError, ValidationError
from fastmcp.server.middleware import Middleware
from fastmcp.tools.base import ToolResult
from mcp.types import TextContent

from .incidents import record
from .runner import Runner, public_result
from .spec import SpecIndex
from .server_state import ServerState, declared_tools, relative_paths
from .docs_audit import DocsAudit
# Imported at start, not inside tool bodies: runner.py and graph_tools.py reach new_sources and
# source_catalogue lazily, and the start snapshot (server_state.loaded_modules) must cover them.
from . import new_sources, source_catalogue
from .graph_tools import GraphTools


def create_server(index: SpecIndex, runner: Runner) -> FastMCP:
    mcp = FastMCP("LMX local development (Python)")
    state = ServerState(runner.root, runner.config)

    class Incidents(Middleware):
        async def on_call_tool(self, context, call_next):
            ctx = context.fastmcp_context
            request_id = ctx.request_context.request_id if ctx and ctx.request_context else None
            kind = None
            try:
                result = await call_next(context)
                payload = result.structured_content
            except Exception as error:
                kind = "requestError" if isinstance(error, (NotFoundError, ValidationError, ValueError)) else "serverError"
                payload = {"execution": "protocolError", "result": "indeterminate", "message": str(error)}
                result = ToolResult(structured_content=payload, is_error=True)
            if not isinstance(payload, dict):
                return result
            note = record(runner.config, context.message.name, request_id, payload, kind)
            if note:
                payload = dict(payload)
                if note["kind"] == "serverError":
                    payload["serverIssue"] = note
                result = ToolResult(
                    content=[TextContent(type="text", text=json.dumps(payload, ensure_ascii=False)),
                             TextContent(type="text", text=note["message"])],
                    structured_content=payload, meta={"lmx-dev/incident": note},
                    is_error=result.is_error or note["kind"] == "serverError")
            meta = dict(result.meta or {})
            status = state.status()
            if context.message.name != "service_status" and status["stale"]:
                meta.update(serverStale=True, action=status["action"])
            public = relative_paths(result.structured_content, runner.root)
            result = ToolResult(content=[TextContent(type="text", text=json.dumps(public, ensure_ascii=False)),
                                         *result.content[1:]],
                                structured_content=public, meta=meta or None, is_error=result.is_error)
            return result

    mcp.add_middleware(Incidents())

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    def get_spec_rule(topic: str, max_chars: int = 2600, include_history: bool = False) -> dict:
        """Read an exact current Markdown rule with its working-tree hash and source lines.

        Ambiguous queries return candidates. Large sections require an explicit larger budget.
        """
        return index.search(topic, max_chars, include_history)

    async def run(operation: str, file: str | None = None, closure: str = "", entry: str = "") -> dict:
        stop = Event()
        task = asyncio.create_task(asyncio.to_thread(runner.run, operation, file, stop, closure, entry))
        try:
            return public_result(await asyncio.shield(task))
        except asyncio.CancelledError:
            stop.set()
            with anyio.CancelScope(shield=True):
                await task
            raise

    @mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": False})
    async def check_file(file: str, phase: Literal["syntax", "static", "translate"] = "syntax",
                         closure: str = "", entry: str = "") -> dict:
        """Check source without executing its body/tests or compiling machine code.

        New sources under src/ or lmx-dev/ automatically use python-bootstrap. syntax parses; static validates
        the bootstrap subset (including C lowering in memory, discarded); translate publishes C and a closure
        manifest. A nearby bootstrap-check.json declares the source closure and entry; entry may also be given
        explicitly. The supported subset is not full sys\\check. No entry is guessed. This source-only route
        shares the machine lock and leaves the legacy permit unchanged.

        Other files keep the configured legacy route: syntax=P0, static=hosted CHECK where declared,
        translate=L1. Legacy static is not the normative sys\\check and has no library or machine context.
        A nonempty closure selects a registered legacy bundle or python-bootstrap by NAME,
        never an executable or command. Legacy checks require their existing permit and pins. This tool
        never opens a compiler window. Every started check has a fresh log and receipt.
        """
        return await run("check:" + phase, file, closure, entry)

    @mcp.tool(annotations={"readOnlyHint": False, "destructiveHint": True, "openWorldHint": False})
    async def bootstrap(profile: Literal["smoke", "selfHost"] = "smoke") -> dict:
        """Run component smoke or EXPLICIT full G1/G2 selfHost; both execute target programs.

        Uses a private stage copy, accepted pinned producers and the shared pipeline lock.
        selfHost includes the full suite and may take hours. Never automatic after a check.
        """
        return await run("bootstrap:" + profile)

    async def document_check(files, budget, offset, limit, report_id):
        stop = Event()
        task = asyncio.create_task(asyncio.to_thread(DocsAudit(runner.root, index.catalogue).run,
                                  files, budget, offset, limit, report_id, stop))
        try:
            return await asyncio.shield(task)
        except asyncio.CancelledError:
            stop.set()
            with anyio.CancelScope(shield=True):
                await task
            raise

    async def graph_operation(name, *arguments):
        stop = Event()
        method = getattr(GraphTools(runner.root, runner.config, cancel=stop), name)
        task = asyncio.create_task(asyncio.to_thread(method, *arguments))
        try:
            return await asyncio.shield(task)
        except asyncio.CancelledError:
            stop.set()
            with anyio.CancelScope(shield=True):
                await task
            raise

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def check_docs_edit(files: list[str] | None = None, budget: int = 2600,
                              offset: int = 0, limit: int = 100, report_id: str = "") -> dict:
        """Check document edits, canonical renderings, archive hashes, rule budgets and bytes.

        Empty files checks the documentation working tree. Existing validators run without LMX or the
        compiler lock. Reports and logs go only to build2/lmx_dev. Each check reports its own result;
        findings include the source to edit. Use report_id and nextOffset to continue the saved report.
        """
        return await document_check(files, budget, offset, limit, report_id)

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def catalogue_build(scope: list[str] | str, phase: Literal["syntax", "static", "translate"] = "syntax",
                              entry: str = "", offset: int = 0, limit: int = 100) -> dict:
        """Index a source manifest, source tree or files using the existing bootstrap parser and analysis.

        Saves a derived SQLite catalogue under build2/lmx_dev; never edits sources or executes LMX.
        Uses the shared machine lock. Rejected files retain located diagnostics. Rows are tied to
        source and producer SHA-256 hashes; stale rows are never returned as current.
        """
        return await graph_operation("catalogue_build", scope, phase, entry, offset, limit)

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def query_catalogue(query: str = "", parameters: dict | None = None, sql: str = "",
                              offset: int = 0, limit: int = 100, timeout_ms: int = 1000) -> dict:
        """Read current source graph facts with a named query or a bounded read-only SELECT.

        Named queries: definition, references, forms, diagnostics, symbol, ledger. SQL runs on a
        read-only connection with a read authorizer and a time limit. INSERT, ATTACH and PRAGMA are
        refused. Results report stale-file counts and explicit pagination.
        """
        return await asyncio.to_thread(GraphTools(runner.root, runner.config).query_catalogue,
                                       query, parameters, sql, offset, limit, timeout_ms)

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def check_doc_examples(files: list[str], offset: int = 0, limit: int = 100) -> dict:
        """Parse lmx/lm2/lm3 Markdown fences with the bootstrap syntax parser, without execution.

        Preserved text fences are ignored. Each result names its Markdown line and nearest anchor.
        Deliberately invalid examples must match file, anchor and exact block SHA-256 in
        doc_examples.json. Parsing support does not establish semantic or runtime correctness.
        """
        return await graph_operation("check_doc_examples", files, offset, limit)

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def graph_diff(revA: str, revB: str, files: list[str], offset: int = 0, limit: int = 100) -> dict:
        """Compare parsed source graphs from two Git revisions without checkout or program execution.

        Reports added, removed and moved nodes and changed leaves, including changed parents.
        Uses the same bootstrap parser and shared machine lock; results are not textual heuristics.
        """
        return await graph_operation("graph_diff", revA, revB, files, offset, limit)

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def service_status() -> dict:
        """Show coverage, locks and the identity of this running server against current source files.

        server.tools gives hashes of descriptions and actual parameter names declared by this process.
        A stale server must be reconnected; restart the client session if it retains its old command
        or tool schema. This status never opens a compiler window or executes a program.
        """
        result = runner.status()
        result["server"] = state.status(await declared_tools(mcp))
        return relative_paths(result, runner.root)

    return mcp
