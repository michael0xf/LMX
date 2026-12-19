"""check:syntax reaches the native kernel-3 checker from the CLI and from the service worker.

The server of the service is its own FastMCP facade (tools/lmx_dev/server.py). The cloud server of tools/astra_mcp and the
JavaScript parser of the site's highlighter are never reached by tools/lmx_dev."""
import ast
import asyncio
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from tools.lmx_dev import __main__ as cli
from tools.lmx_dev import native_syntax as ns
from tools.lmx_dev import worker

SOURCE = "lmx-dev/kernel-3/kernel/reader.lm2"
PACKAGE = Path(__file__).resolve().parents[1]
CLOUD = "tools.astra_mcp"
# what a source of the service must not name in its code: the cloud server and the JavaScript parser of the highlighter
FOREIGN = ("astra_mcp", "check.mjs", ".mjs", "js-parser", "js_parser")


def cloud_modules():
    return sorted(name for name in sys.modules if name == CLOUD or name.startswith(CLOUD + "."))


def docstrings(tree):
    """The docstrings of a module: the string constants that are the first statement of a body."""
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                found.add(id(first.value))
    return found


class CheckRoutesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        source = self.root / SOURCE
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text("x: 1\n", encoding="utf-8", newline="\n")
        self.config = self.root / "config.json"
        self.config.write_text("{}", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_worker_check_syntax_never_reaches_the_cloud_server(self):
        before = cloud_modules()
        result = worker._run(self.root, self.config, {"operation": "check:syntax", "file": SOURCE})
        self.assertEqual(cloud_modules(), before)
        self.assertEqual(result["producer"], ns.NATIVE_UNAVAILABLE)

    def test_cli_check_syntax_goes_through_the_native_route(self):
        argv = ["lmx_dev", "--root", str(self.root), "--config", str(self.config), "check", SOURCE, "--phase", "syntax"]
        out = io.StringIO()
        before = cloud_modules()
        with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(out):
            code = cli.main()
        self.assertEqual(cloud_modules(), before)
        answer = json.loads(out.getvalue())
        self.assertEqual(answer["producer"], ns.NATIVE_UNAVAILABLE)
        self.assertEqual(code, 1)

    def test_no_source_of_the_service_names_the_cloud_server_or_the_javascript_parser(self):
        """Every module of tools/lmx_dev (tests excluded): no import of tools/astra_mcp, and no string of its code that names
        the cloud server or the JavaScript parser. Comments are not code and may say that the highlighter is elsewhere."""
        named = []
        for path in sorted(PACKAGE.glob("*.py")):
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            prose = docstrings(tree)
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom):
                    module = node.module or ""
                    if "astra_mcp" in module or any(alias.name == "astra_mcp" for alias in node.names):
                        named.append(f"{path.name}:{node.lineno}: imports {module}")
                elif isinstance(node, ast.Import):
                    if any(alias.name.startswith("tools.astra_mcp") for alias in node.names):
                        named.append(f"{path.name}:{node.lineno}: imports the cloud server")
                elif isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in prose:
                    for token in FOREIGN:
                        if token in node.value:
                            named.append(f"{path.name}:{node.lineno}: names {token}")
        self.assertEqual(named, [])

    def test_serve_starts_the_fastmcp_facade_of_the_service(self):
        """`serve` builds the server of tools/lmx_dev/server.py, the FastMCP facade, and runs it over stdio: its tools are
        the ones the sessions call. The start imports the facade only when it runs."""
        from tools.lmx_dev import server
        argv = ["lmx_dev", "--root", str(self.root), "--config", str(self.config), "serve"]
        with mock.patch.object(server, "create_server", wraps=server.create_server) as build, \
                mock.patch("fastmcp.FastMCP.run") as run, \
                mock.patch.object(sys, "argv", argv), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            code = cli.main()
        self.assertEqual(build.call_count, 1)
        self.assertEqual(run.call_count, 1)
        self.assertEqual(run.call_args.kwargs, {"transport": "stdio", "show_banner": False})
        self.assertEqual(code, 0)

    def test_the_facade_declares_the_nine_tools_the_sessions_call(self):
        """The facade is a FastMCP server and declares exactly the tools of the sessions, each with its parameters."""
        from tools.lmx_dev import server, server_state
        runner = mock.Mock(root=self.root, config=self.config)
        facade = server.create_server(runner)
        self.assertEqual(type(facade).__module__, "fastmcp.server.server")
        declared = asyncio.run(server_state.declared_tools(facade))
        self.assertEqual([tool["name"] for tool in declared], [
            "bootstrap", "catalogue_build", "check_doc_examples", "check_docs_edit", "check_file", "get_spec_rule",
            "graph_diff", "query_catalogue", "service_status"])
        by_name = {tool["name"]: tool["parameters"] for tool in declared}
        self.assertEqual(by_name["check_file"], ["closure", "entry", "file", "phase"])
        self.assertEqual(by_name["check_doc_examples"], ["files", "limit", "offset"])
        self.assertEqual(by_name["catalogue_build"], ["entry", "limit", "offset", "phase", "scope", "tree_root"])
        self.assertEqual(by_name["query_catalogue"], ["limit", "offset", "parameters", "query", "sql", "timeout_ms", "tree_root"])
        self.assertEqual(by_name["graph_diff"], ["files", "limit", "offset", "revA", "revB"])
        self.assertEqual(by_name["get_spec_rule"], ["include_history", "max_chars", "topic"])
        self.assertEqual(by_name["check_docs_edit"], ["budget", "files", "limit", "offset", "report_id"])
        self.assertEqual(by_name["bootstrap"], ["profile"])
        self.assertEqual(by_name["service_status"], [])


if __name__ == "__main__":
    unittest.main()
