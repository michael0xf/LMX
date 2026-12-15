#!/usr/bin/env python3
"""Project current raw machine spelling into the frozen 2026-10-25 seed dialect.

Only pointer type spelling and the assignment token change.  Strings, quoted
names, comments, algorithms, declarations, and canonical inputs are retained.
This is a one-hop input projection, not the language parser or normal builder.
"""
from __future__ import annotations

import argparse
import bisect
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re


@dataclass(frozen=True)
class Token:
    kind: str
    start: int
    end: int
    text: str


IDENT = re.compile(r"[A-Za-z_][A-Za-z_0-9]*(?:\.[A-Za-z_][A-Za-z_0-9]*)*")


def tokens(text: str) -> list[Token]:
    result = []
    i = 0
    n = len(text)
    while i < n:
        begin = i
        ch = text[i]
        if ch.isspace():
            i += 1
            while i < n and text[i].isspace():
                i += 1
            kind = "space"
        elif ch == "#":
            end = text.find("\n", i)
            i = n if end < 0 else end
            kind = "comment"
        elif ch in ('"', "'", "`"):
            # Ordinary escaped strings/characters and byte-preserved quoted names.
            # Three matching quotes fence a multiline payload; no payload token is edited.
            quote = ch
            count = 1
            while i + count < n and text[i + count] == quote:
                count += 1
            width = count if count >= 3 else 1
            marker = quote * width
            i += width
            while True:
                if i >= n:
                    raise ValueError(f"Unclosed quoted token at character {begin}")
                if text.startswith(marker, i):
                    i += width
                    break
                if width == 1 and text[i] == "\\" and quote != "`":
                    if i + 1 >= n:
                        raise ValueError(f"Incomplete escape at character {i}")
                    i += 2
                else:
                    i += 1
            kind = "quoted_name" if quote == "`" else "string"
        elif ch == "@":
            i += 1
            while i < n and text[i] == "@":
                i += 1
            kind = "at"
        elif text.startswith(":=", i):
            i += 2
            kind = "assign"
        else:
            ident = IDENT.match(text, i)
            if ident:
                i = ident.end()
                kind = "name"
            else:
                i += 1
                kind = "punct"
        result.append(Token(kind, begin, i, text[begin:i]))
    return result


def bare_pointer_types(text: str, stream: list[Token]) -> list[tuple[int, int, str, str]]:
    """Add the historical void leaf only in proven bare-pointer type positions.

    @ remains the address operator in values and remains unchanged in bare
    declarations/formals, which the frozen frontend already supports. A cast
    type, an unqualified sizeof type, or a function result is a separate type
    position. Their @ series denotes void pointers, not another evaluation.
    """
    sig = [token for token in stream if token.kind not in ("space", "comment")]
    edits: dict[int, tuple[int, int, str, str]] = {}

    def add(token: Token, kind: str) -> None:
        edits[token.start] = (token.start, token.end, token.text + ": void", kind)

    for i, token in enumerate(sig):
        if token.kind == "name" and token.text == "cast" and i + 4 < len(sig):
            if sig[i + 1].text != ":" or sig[i + 2].text != "(":
                continue
            j = i + 3
            if j + 3 < len(sig) and sig[j].text == "const" and sig[j + 1].text == ":":
                j += 2
            if j + 1 < len(sig) and sig[j].kind == "at" and sig[j + 1].text == ")":
                add(sig[j], "bare_pointer_cast_type")
        if token.kind == "name" and token.text in ("sizeof", "c.sizeof") and i + 3 < len(sig):
            if sig[i + 1].text != "(":
                continue
            j = i + 2
            qualified = False
            if j + 3 < len(sig) and sig[j].text == "const" and sig[j + 1].text == ":":
                qualified = True
                j += 2
            if j + 1 < len(sig) and sig[j].kind == "at" and sig[j + 1].text == ")":
                if token.text != "sizeof" or qualified:
                    raise ValueError(f"Frozen seed does not support this bare-pointer sizeof contract at character {token.start}")
                add(sig[j], "bare_pointer_sizeof_type")
        if token.kind != "name" or token.text != "fn" or i + 4 >= len(sig):
            continue
        if sig[i + 1].text != ":" or sig[i + 2].kind not in ("name", "quoted_name") or sig[i + 3].text != "(":
            continue
        j = i + 4
        level = 1
        while j < len(sig) and level:
            if sig[j].text == "(":
                level += 1
            elif sig[j].text == ")":
                level -= 1
            j += 1
        if level or j >= len(sig):
            continue
        closing = sig[j - 1]
        if j + 2 < len(sig) and sig[j].text == "const" and sig[j + 1].text == ":":
            j += 2
        if sig[j].kind != "at":
            continue
        pointer = sig[j]
        # Result spelling stays on the signature line. In particular, never
        # turn a leading address expression in the following body into a type.
        if "\n" in text[closing.end:pointer.start] or "\r" in text[closing.end:pointer.start]:
            continue
        end = text.find("\n", pointer.end)
        tail = text[pointer.end:len(text) if end < 0 else end]
        if tail.strip() and not tail.lstrip().startswith("#"):
            if tail.lstrip().startswith(":"):
                continue  # Already an explicit historical @: T result.
            raise ValueError(f"Unsupported continuation after a bare pointer result at character {pointer.start}")
        add(pointer, "bare_pointer_result_type")
    return list(edits.values())


def normalize(text: str, source: str = "") -> tuple[str, dict]:
    ts = tokens(text)
    edits: list[tuple[int, int, str, str]] = bare_pointer_types(text, ts)
    i = 0
    while i < len(ts):
        tok = ts[i]
        if tok.kind == "assign":
            start = tok.start
            # The historical field head requires p[n]:, rather than p[n] :.
            while start > 0 and text[start - 1] in " \t":
                start -= 1
            edits.append((start, tok.end, ":", "assignment"))
        elif (tok.kind == "name" and i + 1 < len(ts) and ts[i + 1].kind == "at"
              and tok.end == ts[i + 1].start):
            at = ts[i + 1]
            j = i + 2
            if j < len(ts) and ts[j].text == ":" and at.end == ts[j].start:
                j += 1
                if j >= len(ts) or ts[j].kind != "space" or any(c in ts[j].text for c in "\r\n"):
                    raise ValueError(f"Unsupported pointer declaration spacing at character {tok.start}")
                j += 1
                if j >= len(ts) or ts[j].kind not in ("name", "quoted_name"):
                    raise ValueError(f"Unsupported pointer declaration name at character {tok.start}")
                name = ts[j]
                if name.kind == "name" and "." in name.text:
                    raise ValueError(f"Pointer declaration has a path/name ambiguity at character {name.start}")
                replacement = at.text + ": " + name.text + " " + tok.text
                edits.append((tok.start, name.end, replacement, "pointer_declaration"))
                i = j
            else:
                # A bare postfix pointer type occurs in a return type, cast or sizeof.
                if j < len(ts) and ts[j].kind in ("name", "quoted_name", "at") and at.end == ts[j].start:
                    raise ValueError(f"Unsupported adjacent postfix pointer token at character {tok.start}")
                edits.append((tok.start, at.end, at.text + ": " + tok.text, "pointer_type"))
                i += 1
        i += 1
    edits.sort()
    parts = []
    sites = []
    last = 0
    input_byte_offset = 0
    newlines = [-1] + [i for i, c in enumerate(text) if c == "\n"]
    for start, end, replacement, kind in edits:
        if start < last:
            raise ValueError("Overlapping spelling changes")
        between = text[last:start]
        input_byte_offset += len(between.encode("utf-8"))
        before = text[start:end]
        line = bisect.bisect_left(newlines, start)
        sites.append({"kind": kind, "offset": input_byte_offset, "length": len(before.encode("utf-8")),
                      "line": line, "column": start - newlines[line - 1], "before": before, "after": replacement})
        parts.extend((between, replacement))
        input_byte_offset += len(before.encode("utf-8"))
        last = end
    parts.append(text[last:])
    projected = "".join(parts)
    protected = lambda stream: [(t.kind, t.text) for t in stream if t.kind in ("string", "comment", "quoted_name")]
    if protected(ts) != protected(tokens(projected)):
        raise ValueError("Projection changed a protected string, comment or quoted name")
    if text.count("\n") != projected.count("\n"):
        raise ValueError("Projection changed the line count")
    receipt = {"source": source, "offset_unit": "UTF-8 byte", "source_sha256": hashlib.sha256(text.encode()).hexdigest(),
               "projected_sha256": hashlib.sha256(projected.encode()).hexdigest(), "changes": sites,
               "protected_tokens_equal": True, "line_count_equal": True}
    return projected, receipt


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--receipt", type=Path)
    args = ap.parse_args()
    if args.source.resolve() == args.output.resolve():
        ap.error("The canonical source must never be overwritten")
    source = args.source.read_bytes().decode("utf-8")
    result, receipt = normalize(source, str(args.source.resolve()))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(result.encode("utf-8"))
    rp = args.receipt or args.output.with_suffix(args.output.suffix + ".projection.json")
    rp.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(receipt['changes'])} spelling changes; protected tokens unchanged")


if __name__ == "__main__":
    main()
