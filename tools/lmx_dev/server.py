"""MCP facade for rule lookup, source-only bootstrap checks and legacy jobs.

The shell keeps the tool declarations, the middleware and the start snapshot. Every tool body runs in a fresh
worker process (worker.py) on the code of the current checkout, so implementation changes need no reconnect.
"""
import json
from typing import Literal

from fastmcp import FastMCP
from fastmcp.exceptions import NotFoundError, ToolError, ValidationError
from fastmcp.server.middleware import Middleware
from fastmcp.tools.base import ToolResult
from mcp.types import TextContent

from .incidents import record
from .server_state import ServerState, declared_tools, relative_paths
from .worker_client import WorkerError, call_worker

# An answer that is no verdict is marked as an error of the call, so that a client does not mistake it for one: the
# execution of the answer says it (a run that was unavailable, timed out, crashed or broke its protocol, a check of the
# rules that was asked wrongly). A refusal of a source or of a document is a verdict: it is not marked.
FAILED_EXECUTION = ("protocolError", "crash", "unavailable", "timeout", "resourceLimit")
FAILED_STATUS = ("invalidRequest", "indexError")


class RequestError(ToolError):
    """The request was refused by its own rule (a name, a path, an argument): the rule is in the message."""


def _raise_worker_error(error: WorkerError):
    """Keep the request/server split of the middleware: a ValueError in the worker is a refused request, the rest a
    server error."""
    if error.kind == "ValueError":
        raise RequestError(str(error)) from None
    raise RuntimeError(f"{error.kind}: {error}") from None


def create_server(runner) -> FastMCP:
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
                kind = ("requestError" if isinstance(error, (NotFoundError, ValidationError, RequestError))
                        else "serverError")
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
            failed = result.is_error or payload.get("execution") in FAILED_EXECUTION or payload.get("status") in FAILED_STATUS
            result = ToolResult(content=[TextContent(type="text", text=json.dumps(public, ensure_ascii=False)),
                                         *result.content[1:]],
                                structured_content=public, meta=meta or None, is_error=failed)
            return result

    mcp.add_middleware(Incidents())

    async def worker(tool: str, args: dict):
        try:
            return await call_worker(runner.root, runner.config, tool, args)
        except WorkerError as error:
            _raise_worker_error(error)

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def get_spec_rule(topic: str, max_chars: int = 2600, include_history: bool = False) -> dict:
        """Read an exact current Markdown rule with its working-tree hash and source lines.

        Ambiguous queries return candidates. Large sections require an explicit larger budget.
        """
        return await worker("spec", {"topic": topic, "max_chars": max_chars, "include_history": include_history})

    async def run(operation: str, file: str | None = None, closure: str = "", entry: str = "") -> dict:
        return await worker("run", {"operation": operation, "file": file, "closure": closure, "entry": entry})

    @mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "openWorldHint": False})
    async def check_file(file: str, phase: Literal["syntax", "static", "translate"] = "syntax",
                         closure: str = "", entry: str = "") -> dict:
        """Check source without execution or machine-code compilation.

        The syntax of any .lm2, .lm3 or .lmx source of the repository, wherever it lies, is checked by the native
        kernel-3 parser while its pin is fresh; the answer names the producer that decided it. Otherwise the
        answer says that the native route is unavailable and names the state of the native checker; no other
        route answers in its place. static and translate of a source under src/ or lmx-dev/ are one run of
        the kernel's own tool in WSL: the kernel, the file with the files of its folder whose modules it names,
        and a program file of one root line `entry()`, or the file itself when it has root code and no entry is
        given. Exit 0 passed (translate keeps the C); 9 refused by the parser with places; 11 notTranslated,
        with the note's name and place (a rule's refusal or a form not written yet, the note does not say
        which: neither passed nor refused); anything else notRun with the tool's line. No entry is guessed, and a pass is not full semantic or runtime admission. closure="python-bootstrap"
        still asks the temporary bootstrap (with its bootstrap-check.json) until it leaves. This source-only
        route shares the machine lock and leaves the legacy permit unchanged.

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

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def check_docs_edit(files: list[str] | None = None, budget: int = 2600,
                              offset: int = 0, limit: int = 100, report_id: str = "") -> dict:
        """Check document edits, canonical renderings, archive hashes, rule budgets and bytes.

        Empty files checks the documentation working tree. Existing validators run without LMX or the
        compiler lock. Reports and logs go only to build/lmx_dev. Each check reports its own result;
        findings include the source to edit. Use report_id and nextOffset to continue the saved report.
        """
        return await worker("docs_check", {"files": files, "budget": budget, "offset": offset, "limit": limit,
                                           "report_id": report_id})

    async def graph_operation(name, *arguments):
        return await worker("graph", {"name": name, "arguments": list(arguments)})

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def catalogue_build(scope: list[str] | str, phase: Literal["syntax", "static", "translate"] = "syntax",
                              entry: str = "", offset: int = 0, limit: int = 100,
                              tree_root: str = "lmx-dev/kernel-3") -> dict:
        """Index a source manifest, source tree or files using the existing bootstrap parser and analysis.

        Saves a derived SQLite catalogue under build/lmx_dev; never edits sources or executes LMX.
        Uses the shared machine lock. Rejected files retain located diagnostics. Rows are tied to
        source and producer SHA-256 hashes; stale rows are never returned as current.
        """
        return await graph_operation("catalogue_build", scope, phase, entry, offset, limit, tree_root)

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def query_catalogue(query: str = "", parameters: dict | None = None, sql: str = "",
                              offset: int = 0, limit: int = 100, timeout_ms: int = 1000,
                              tree_root: str = "lmx-dev/kernel-3") -> dict:
        """Read current source graph facts with a named query or a bounded read-only SELECT.

        Named queries: definition, references, forms, diagnostics, symbol, ledger. SQL runs on a
        read-only connection with a read authorizer and a time limit. INSERT, ATTACH and PRAGMA are
        refused. Results report stale-file counts and explicit pagination.
        """
        return await worker("query", {"query": query, "parameters": parameters, "sql": sql, "offset": offset,
                                      "limit": limit, "timeout_ms": timeout_ms, "tree_root": tree_root})

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    async def check_doc_examples(files: list[str], offset: int = 0, limit: int = 100) -> dict:
        """Check the LMX fences of Markdown documents with the native kernel-3 checker, without execution.

        Preserved text fences are ignored. Each result names its file, Markdown line and nearest anchor, and is
        accepted, refused with the checker's positions and messages, or unavailable. Deliberately invalid examples
        must match file, anchor and exact block SHA-256 in doc_examples.json. A page of fences is checked in one
        call; while the pin of the checker is not fresh the answer says so and runs nothing. Parsing support does
        not establish semantic or runtime correctness.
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
        result = await worker("status", {})
        result["server"] = state.status(await declared_tools(mcp))
        return relative_paths(result, runner.root)

    return mcp
