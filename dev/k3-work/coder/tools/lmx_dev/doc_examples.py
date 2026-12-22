"""The LMX fences of Markdown documents through the native kernel-3 syntax checker.

A fence is a code block whose language is lmx, lm2 or lm3; a block of another language is a preserved text and is ignored.
The fences of the asked page are written as the files of one fresh folder under build/lmx_dev, the pinned checker reads them
in one call into the VM (native_syntax.check_many, syntax_many_wsl.sh), and the folder goes. Each fence comes back accepted,
refused with the positions and messages of the checker on its Markdown lines, or unavailable. A form the kernel's Reader does
not write yet is unavailable with its place and is no error of the page: such fences are counted apart (`notWritten`).

A deliberately invalid fence is declared in tools/lmx_dev/doc_examples.json by file, anchor and the SHA-256 of its exact
text. An undeclared refusal, an exception that matches no current block and a fence that is never closed reject the answer.
The check is the syntax of the fences alone: no execution and no semantic admission.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
import uuid

from . import native_syntax

LANGUAGES = ("lmx", "lm2", "lm3")
EXCEPTIONS = "tools/lmx_dev/doc_examples.json"
CHECK_DIR = "build/lmx_dev/fence-checks"
COVERAGE = ("The syntax of the fenced lmx, lm2 and lm3 examples of the page by the native kernel-3 checker; text fences are "
            "ignored. No execution and no semantic admission.")
_ANCHOR = re.compile(r'<a\s+(?:id|name)=["\']([^"\']+)["\']\s*>')
_HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")
_OPENING = re.compile(r"^ {0,3}(`{3,}|~{3,})\s*([^\s`]*)[^\n]*$")


def blocks(text: str, source: str) -> list[dict]:
    """The LMX fences of a text, in order: the first line of the body, the nearest anchor above, the language, the body and
    whether the fence is closed. The anchor is the explicit one written above, else the slug of the nearest heading."""
    anchor = ""
    fence = None
    body: list[str] = []
    start = 0
    lines = text.splitlines(keepends=True)
    found = []
    for number, line in enumerate(lines, 1):
        if fence is not None:
            if re.match(r"^ {0,3}" + re.escape(fence[0]) + r"{" + str(fence[1]) + r",}\s*$", line):
                if fence[2] in LANGUAGES:
                    found.append({"file": source, "line": start, "anchor": anchor, "language": fence[2],
                                  "text": "".join(body), "closed": True})
                fence = None
                body = []
            else:
                body.append(line)
            continue
        explicit = _ANCHOR.search(line)
        if explicit:
            anchor = explicit[1]
        heading = _HEADING.match(line)
        if heading and not explicit:
            # an explicit anchor written immediately above a heading remains the anchor of that heading
            if number == 1 or not _ANCHOR.search(lines[number - 2]):
                anchor = re.sub(r"[^\w\- ]", "", heading[1].lower()).replace(" ", "-")
        opening = _OPENING.match(line)
        if opening:
            fence = (opening[1][0], len(opening[1]), opening[2].lower())
            start = number + 1
            body = []
    if fence is not None and fence[2] in LANGUAGES:
        found.append({"file": source, "line": start, "anchor": anchor, "language": fence[2],
                      "text": "".join(body), "closed": False})
    return found


def _file(root: Path, name) -> Path:
    """An existing file inside the repository."""
    if not isinstance(name, str) or not name:
        raise ValueError("Expected a project-relative path")
    lexical = Path(os.path.abspath(root / name))
    actual = lexical.resolve()
    if not lexical.is_relative_to(root) or not actual.is_relative_to(root):
        raise ValueError("Path escapes the project")
    if not actual.is_file():
        raise ValueError("File not found: " + name)
    return actual


def _exceptions(root: Path) -> list[dict]:
    path = root / EXCEPTIONS
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    listed = data.get("examples", []) if isinstance(data, dict) else data
    return listed if isinstance(listed, list) else []


def _slot(root: Path, config: Path | None, fences: int):
    """The slot of the machine for the call into the VM (slots.py): taken by the service configuration of the checkout
    (`config`), nothing without one. A run that may not start now raises NotAdmitted (runner.py)."""
    from contextlib import nullcontext
    if config is None:
        return nullcontext(None)
    from .new_sources import native_slot
    return native_slot(config, root, "check_doc_examples", f"{fences} fences")


def check(root: Path, names, offset: int = 0, limit: int = 100, state: dict | None = None,
          runner=subprocess.run, config: Path | None = None) -> dict:
    """Check one page of the LMX fences of the named documents by the native kernel-3 checker.

    Every fence of the documents is found; the page is the fences from `offset`, at most `limit`. While the pin of the
    checker is not fresh nothing runs and the answer says so (`execution` "unavailable"); otherwise each fence of the page is
    accepted, refused or unavailable, and the answer is passed, rejected or indeterminate; a form the Reader does not write yet
    neither passes nor rejects the page. The call into the VM takes a
    slot of the machine by the service configuration (`config`): a run that may not start now is answered notRun with
    the holders and the numbers."""
    if not isinstance(offset, int) or offset < 0 or not isinstance(limit, int) or not 1 <= limit <= 1000:
        raise ValueError("offset must be nonnegative and limit must be 1..1000")
    root = Path(root).resolve()
    sources, unclosed = [], []
    for name in names:
        path = _file(root, name)
        relative = path.relative_to(root).as_posix()
        for block in blocks(path.read_text(encoding="utf-8-sig"), relative):
            body = block.pop("text")
            if not block.pop("closed"):
                unclosed.append(block)
                continue
            sources.append(dict(block, sha256=hashlib.sha256(body.encode("utf-8")).hexdigest(), text=body))
    window = sources[offset:offset + limit]
    answer: dict = {"execution": "unavailable", "result": "notRun", "producer": native_syntax.PRODUCER, "items": [],
                    "total": len(sources), "offset": offset, "limit": limit,
                    "truncated": offset + len(window) < len(sources),
                    "nextOffset": offset + len(window) if offset + len(window) < len(sources) else None,
                    "unclosedFences": unclosed, "staleExceptions": [], "notWritten": 0, "executesProgram": False, "coverage": COVERAGE}
    if state is None:
        state = native_syntax.ensure(root, runner)
    answer["nativeSyntax"] = {key: state[key] for key in ("state", "producer", "reason", "binarySha256", "sourceCommit",
                                                         "builtAt") if key in state}
    if state.get("state") != "fresh":
        answer["reason"] = f"{native_syntax.NATIVE_UNAVAILABLE} ({state['state']}): {state.get('reason')}"
        return answer
    answer["execution"] = "completed"
    rows = []
    if window:
        from .runner import Unavailable, refusal
        try:
            slot = _slot(root, config, len(window))
        except Unavailable as error:
            answer.update(execution="unavailable", reason=str(error), **refusal(error))
            return answer
        with slot as held:
            if held is not None:
                answer["slot"] = held.number
            folder = root / CHECK_DIR / (time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:12])
            folder.mkdir(parents=True)
            try:
                written = []
                for number, fence in enumerate(window, 1):
                    path = folder / f"f{number:06d}.lm2"
                    path.write_bytes(fence["text"].encode("utf-8"))
                    written.append(path)
                run = native_syntax.check_many(root, written, state, runner)
            finally:
                shutil.rmtree(folder, ignore_errors=True)  # the files of this call alone, read already
        if run["execution"] != "completed":
            answer.update(execution="unavailable", reason=run.get("reason"))
            return answer
        rows = run["results"]
    listed = _exceptions(root)
    used = set()
    for fence, row in zip(window, rows):
        item = {"file": fence["file"], "line": fence["line"], "anchor": fence["anchor"], "language": fence["language"],
                "sha256": fence["sha256"], "producer": row.get("producer", native_syntax.PRODUCER), "diagnostics": []}
        code = row["exitCode"]
        if code == 0:
            item["status"] = "accepted"
        elif code == 2:
            item["status"] = "refused"
        elif code == native_syntax.NOT_WRITTEN_CODE:
            item.update(status="unavailable", reason=native_syntax.NOT_WRITTEN, notWritten=True)
            answer["notWritten"] += 1
        else:
            item["status"] = "unavailable"
            said = [entry["text"] for entry in row["diagnostics"] if "text" in entry]
            item["reason"] = (said[0] if said else f"the checker exited with {code}")
        # the positions of the checker count from the fence; on the document they count from its first line
        item["diagnostics"] = [dict(entry, line=fence["line"] + entry["line"] - 1) if "line" in entry else entry
                               for entry in row["diagnostics"]]
        expected = next((index for index, entry in enumerate(listed)
                         if entry.get("file") == fence["file"] and entry.get("anchor") == fence["anchor"]
                         and entry.get("sha256") == fence["sha256"]), None)
        if expected is not None:
            used.add(expected)
            declared = listed[expected]
            wanted, message = declared.get("expected", "refused"), declared.get("messageContains", "")
            item["expected"] = wanted
            item["matchesExpectation"] = (item["status"] == wanted
                                          and (not message or any(message in entry.get("message", "")
                                                                  for entry in item["diagnostics"])))
        else:
            item["matchesExpectation"] = item["status"] == "accepted"
        if item.get("notWritten"):
            item["matchesExpectation"] = None  # nothing was decided about the text
        answer["items"].append(item)
    asked = {fence["file"] for fence in sources}
    answer["staleExceptions"] = [dict(entry, issue="Exception does not match a current block hash")
                                for index, entry in enumerate(listed)
                                if index not in used and entry.get("file") in asked]
    if any(item["status"] == "unavailable" and not item.get("notWritten") for item in answer["items"]):
        answer["result"] = "indeterminate"
    elif unclosed or answer["staleExceptions"] or any(item["matchesExpectation"] is False for item in answer["items"]):
        answer["result"] = "rejected"
    elif answer["notWritten"]:
        answer["result"] = "indeterminate"  # no error found, and not every fence was checked
    else:
        answer["result"] = "passed"
    return answer
