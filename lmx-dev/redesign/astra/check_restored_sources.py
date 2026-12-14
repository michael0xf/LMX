#!/usr/bin/env python3
"""Record the current JavaScript syntax coverage of restored LMX sources.

This is a source check. Neither complete static analysis nor native execution
is inferred from the parser's `parsed` status.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from tools.astra_mcp.documentation_backend import run_parser


def main():
    corpora = {}
    for directory in ("lmx-dev/bootstrap", "lmx-dev/kernel-3"):
        sources = [{"source": path.relative_to(ROOT).as_posix(), "text": path.read_text(encoding="utf-8")}
                   for path in sorted((ROOT / directory).rglob("*.lm2"))]
        result = run_parser(ROOT, sources)
        for row, source in zip(result.get("results", []), sources):
            row["sourceSha256"] = hashlib.sha256(source["text"].encode()).hexdigest()
        result["counts"] = dict(Counter(row["status"] for row in result.get("results", [])))
        corpora[directory] = result
    report = {"format": "astra-tool-source-syntax-1", "semanticStatus": "NOT_RUN",
              "runtimeStatus": "NOT_RUN", "corpora": corpora}
    Path(__file__).with_name("tool_source_syntax.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({name: result["counts"] for name, result in corpora.items()}, ensure_ascii=False))
    for name, result in corpora.items():
        for row in result.get("results", []):
            if row["status"] == "invalid":
                print(json.dumps({"source": row["source"], "errors": row["errors"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
