"""Current document syntax checks, independent of the archived bootstrap.

No translation, language execution or global graph catalogue is performed.
Unsupported syntax is reported separately from definite spelling errors.

HTML and textbook sources use ``lmx-dev/js-parser`` (``check.mjs``), the same
frontend family as ``html/reader.js`` highlighting — not the Python bootstrap
translator subset.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess


FENCE = re.compile(r"^[ \t]{0,3}(\x60{3,}|~{3,})[ \t]*(lmx|lm2|lm3)(?:[ \t].*)?$", re.I)


def read_rule(root, arguments):
    from tools.lmx_dev.spec import SpecIndex
    catalogue = Path(root) / "tools/lmx_dev/catalogue.json"
    if not catalogue.is_file():
        catalogue = Path(__file__).with_name("catalogue.json")
    index = SpecIndex(Path(root), catalogue)
    return index.search(arguments["topic"], arguments.get("max_chars", 2600),
                        arguments.get("include_history", False))


def parser_status(root):
    parser = Path(root) / "lmx-dev/js-parser/check.mjs"
    modules = sorted(parser.parent.glob("*.mjs")) if parser.is_file() else []
    code = b"".join(module.name.encode() + b"\0" + module.read_bytes() for module in modules)
    return {"implementation": "restored-js-parser", "profile": "repair-2026-12-14",
            "path": str(parser.relative_to(root)), "available": parser.is_file() and bool(shutil.which("node")),
            "scope": "source structure and supported expression spelling; no name/type/runtime admission",
            "hashScope": "all JavaScript modules in lmx-dev/js-parser",
            "sha256": hashlib.sha256(code).hexdigest() if modules else None}


def local_file(root, name):
    root = Path(root).resolve()
    path = (root / name).resolve()
    if not path.is_relative_to(root):
        raise ValueError("Document/source must be inside the served repository")
    if not path.is_file():
        raise ValueError("File not found: " + name)
    return path


def fences(text, source):
    lines = text.splitlines(keepends=True)
    result, index = [], 0
    while index < len(lines):
        match = FENCE.match(lines[index].rstrip("\r\n"))
        if not match:
            index += 1
            continue
        marker = match[1]
        opening = index
        index += 1
        start = index
        while index < len(lines):
            if re.fullmatch(r"[ \t]{0,3}" + re.escape(marker[0]) + "{" + str(len(marker)) + r",}[ \t]*[\r\n]*", lines[index]):
                break
            index += 1
        if index == len(lines):
            raise ValueError(f"Unclosed LMX fence: {source}:{opening + 1}")
        context = "".join(lines[max(0, opening - 3):opening]).lower()
        intentional = bool(re.search(r"invalid|incorrect|syntax error|ошибоч|ошибка|неверн|недопустим", context))
        result.append({"source": f"{source}#L{start + 1}", "text": "".join(lines[start:index]),
                       "line": start + 1, "intentionalInvalidExample": intentional})
        index += 1
    return result


def run_parser(root, sources):
    status = parser_status(root)
    if not status["available"]:
        return {"execution": "unavailable", "result": "indeterminate", "parser": status}
    process = subprocess.run(["node", str(Path(root) / status["path"])],
                             input=json.dumps({"sources": sources}, ensure_ascii=False),
                             text=True, capture_output=True, cwd=root, timeout=45)
    if process.returncode:
        raise ValueError("Document parser failed: " + process.stderr.strip())
    result = json.loads(process.stdout)
    result["execution"] = "completed"
    return result


def check_file(root, name):
    path = local_file(root, name)
    result = run_parser(root, [{"source": name, "text": path.read_text(encoding="utf-8")}])
    if result.get("execution") == "completed":
        row = result["results"][0]
        result["result"] = "rejected" if row["errors"] else "indeterminate" if row["unsupported"] else "accepted"
    return result


def check_examples(root, names, offset=0, limit=100):
    if offset < 0 or limit < 1 or limit > 1000:
        raise ValueError("offset must be nonnegative; limit must be between 1 and 1000")
    sources = []
    for name in names:
        path = local_file(root, name)
        text = path.read_text(encoding="utf-8")
        if path.suffix.lower() == ".md":
            sources.extend(fences(text, name))
        else:
            sources.append({"source": name, "text": text, "line": 1, "intentionalInvalidExample": False})
    page = sources[offset:offset + limit]
    result = run_parser(root, page)
    if result.get("execution") != "completed":
        return result
    for row, source in zip(result["results"], page):
        row["intentionalInvalidExample"] = source["intentionalInvalidExample"]
        row["documentLine"] = source["line"]
    result["total"] = len(sources)
    result["nextOffset"] = offset + len(page) if offset + len(page) < len(sources) else None
    result["result"] = "rejected" if any(row["errors"] and not row["intentionalInvalidExample"] for row in result["results"]) else (
        "indeterminate" if any(row["unsupported"] for row in result["results"]) else "accepted")
    result["invalidExamplePolicy"] = "nearby prose marks likely intentional negatives for review; no semantic proof"
    return result