"""Select literal top-level os branches for the one historical bootstrap hop.

The 2026-10-25 producer has only one OS-block slot per translation. Current
machine parts have several independent blocks. This strict input projection
performs the already specified constant target selection before joining parts.
It is not used after the current frontend has been rebuilt.
"""
from __future__ import annotations

import hashlib
import re

from seed_spelling import tokens


def select_os(text: str, target: str = "default") -> tuple[str, list[dict]]:
    if target not in ("win", "default"):
        raise ValueError("Unsupported bootstrap target")
    lines = text.splitlines(keepends=True)
    starts = []
    at = 0
    for line in lines:
        starts.append(at)
        at += len(line)
    stream = tokens(text)
    code = {token.start for token in stream
            if token.kind not in ("space", "comment", "string", "quoted_name")}
    literals = [token for token in stream if token.kind in ("string", "quoted_name")]
    out = lines.copy()
    notes = []
    i = 0
    while i < len(lines):
        if not re.fullmatch(r"os:[ \t]*(?:#[^\r\n]*)?\r?\n?", lines[i]) or starts[i] not in code:
            i += 1
            continue
        end = i + 1
        while end < len(lines):
            if re.fullmatch(r"end:[ \t]+os[ \t]*(?:#[^\r\n]*)?\r?\n?", lines[end]) and starts[end] in code:
                break
            end += 1
        if end == len(lines):
            raise ValueError(f"Unclosed top-level OS block at line {i + 1}")
        branches = []
        for k in range(i + 1, end):
            match = re.fullmatch(r"    ([A-Za-z_][A-Za-z_0-9]*):[ \t]*(?:#[^\r\n]*)?\r?\n?", lines[k])
            if match and starts[k] + 4 in code:
                name = match.group(1)
                if name not in ("win", "default") or name in [n for _, n in branches]:
                    raise ValueError(f"Unsupported/duplicate OS branch {name!r} at line {k + 1}")
                branches.append((k, name))
        if not branches:
            raise ValueError(f"OS block without literal branches at line {i + 1}")
        names = [name for _, name in branches]
        selected = "win" if target == "win" and "win" in names else ("default" if "default" in names else None)
        for k in range(i + 1, branches[0][0]):
            if lines[k].strip() and not lines[k].lstrip().startswith("#"):
                raise ValueError(f"Unexpected OS preamble at line {k + 1}")
        for k in range(i, end + 1):
            # Keep original line numbers. Unselected code is recorded by its
            # complete input digest, not retained as executable source.
            out[k] = "\n" if lines[k].endswith("\n") else ""
        for k in range(i + 1, branches[0][0]):
            out[k] = lines[k].lstrip(" ")
        for j, (header, name) in enumerate(branches):
            stop = branches[j + 1][0] if j + 1 < len(branches) else end
            if name != selected:
                continue
            for k in range(header + 1, stop):
                line = lines[k]
                # Whitespace inside a multiline literal is its payload, not
                # block indentation. Never change it while lifting a branch.
                if any(t.start < starts[k] < t.end for t in literals):
                    out[k] = line
                elif not line.strip():
                    out[k] = "\n" if line.endswith("\n") else ""
                elif line.startswith("        "):
                    out[k] = line[8:]
                elif line.lstrip().startswith("#"):
                    out[k] = line.lstrip(" ")
                else:
                    raise ValueError(f"Unsupported OS-body indentation at line {k + 1}")
        before = "".join(lines[i:end + 1])
        after = "".join(out[i:end + 1])
        notes.append({"first_line": i + 1, "last_line": end + 1, "target": target,
                      "selected": selected, "input_sha256": hashlib.sha256(before.encode()).hexdigest(),
                      "output_sha256": hashlib.sha256(after.encode()).hexdigest()})
        i = end + 1
    result = "".join(out)
    if result.count("\n") != text.count("\n"):
        raise ValueError("OS selection changed source line count")
    return result, notes
