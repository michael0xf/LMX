"""Native lmx-dev entry point using the shared, dependency-free MCP transport.

The optional Astra command and the native command expose the same rules and
current syntax frontend. Translation still uses the isolated worker, its locks,
source manifests and explicit subset; no transport grants compiler permits.
"""
from tools.astra_mcp.backend import Backend
from tools.astra_mcp.server import serve as shared_serve
from tools.astra_mcp.tool_registry import TOOLS


async def serve(root, config=None):
    await shared_serve(Backend(root, config, implementation="lmx-dev-stdlib"))


async def status(root, config=None):
    backend = Backend(root, config, implementation="lmx-dev-stdlib")
    result = await backend.call("status", {})
    result["server"] = backend.status(TOOLS, "2025-11-25")
    return result
