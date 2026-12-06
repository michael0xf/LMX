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


def create_server(index: SpecIndex, runner: Runner) -> FastMCP:
    mcp = FastMCP("LMX local development (Python)")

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

    @mcp.tool(annotations={"readOnlyHint": False, "destructiveHint": False, "openWorldHint": False})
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

    @mcp.tool(annotations={"readOnlyHint": True, "openWorldHint": False})
    def service_status() -> dict:
        """Show configured operation coverage, compiler permit and pipeline lock state."""
        return runner.status()

    return mcp
