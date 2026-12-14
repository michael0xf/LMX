"""Verify current rule bytes and hashes through the active Python MCP stdio server."""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.lmx_dev.stdio_client import Client


async def verify(root: Path, rules: list[str]) -> dict:
    catalogue = json.loads((root / "tools/lmx_dev/catalogue.json").read_bytes())
    sources = {rule["id"]: rule["source"] for rule in catalogue["rules"]}
    chosen = rules or list(sources)
    unknown = set(chosen) - set(sources)
    if unknown:
        raise ValueError("Unknown rules: " + ", ".join(sorted(unknown)))
    async with Client(root) as client:
        tools = {tool["name"] for tool in await client.list_tools()}
        assert tools == {"get_spec_rule", "check_file", "bootstrap", "service_status", "check_docs_edit",
                         "catalogue_build", "query_catalogue", "check_doc_examples", "graph_diff"}, tools
        status = await client.call_tool("service_status", {})
        for name in chosen:
            # Verifying the catalogue also verifies deliberately historical
            # entries. This explicit audit must opt in to them; ordinary rule
            # lookup continues to hide historical sources by default.
            reply = await client.call_tool("get_spec_rule", {"topic": name, "max_chars": 80000,
                                                             "include_history": True})
            assert reply["status"] == "found", (name, reply)
            source = reply["source"]
            expected = sources[name]
            assert source["file"] + "#" + source["anchor"] == expected, (name, source)
            lines = (root / source["file"]).read_bytes().decode("utf-8-sig").splitlines(keepends=True)
            body = "".join(lines[source["lineStart"] - 1:source["lineEnd"]])
            assert reply["text"] == body, (name, "text differs")
            assert reply["sectionHash"] == hashlib.sha256(body.encode()).hexdigest(), (name, "hash differs")
    return {"transport": "MCP stdio", "server": "Python", "rulesVerified": len(chosen),
            "compilerWindow": status["compilerWindow"], "sourceChecks": status["sourceChecks"],
            "historicalEntriesExplicitlyIncluded": True, "programsExecuted": False}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--rule", action="append", default=[])
    args = parser.parse_args()
    print(json.dumps(asyncio.run(verify(args.root.resolve(), args.rule)), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
