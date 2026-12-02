#!/usr/bin/env python3
"""Recover only the four primitive-profile data declarations needed by P0.

This one-hop projector accepts the literal, rectangular source table used by
the pinned current tree. It does not implement a table receiver, scalar ABI,
runtime profile, or compiler. The current frontend must regenerate the full
profile and pass verify_prefix before the recovered frontend is accepted.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

from seed_spelling import tokens


ROOT = Path(__file__).resolve().parents[3]
CONTRACT = Path(__file__).with_name("primitive_profile_contract.json")
IDENT = re.compile(r"[A-Za-z_][A-Za-z_0-9]*\Z")
HEADER = "# Generated from primitive.description by the existing frontend table projection.\n"
DECLARATIONS = (
    "lmx_primitive_profile_count", "lmx_primitive_profile_names",
    "lmx_primitive_profile_cells", "lmx_primitive_profile_c_names",
)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def function_source(text: str, name: str) -> str:
    """Read one exact top-level function, including its explicit end if present."""
    start = re.search(r"(?m)^fn: " + re.escape(name) + r"\s", text)
    if start is None:
        raise ValueError(f"Missing producer function {name}")
    lines = text[start.start():].splitlines(keepends=True)
    result = [lines[0]]
    for line in lines[1:]:
        if line.startswith("end: " + name):
            result.append(line)
            break
        if line.strip() and not line[0].isspace():
            break
        result.append(line)
    return "".join(result).rstrip() + "\n"


def producer_contract() -> list[dict]:
    contract = json.loads(CONTRACT.read_text())
    result = []
    for item in contract["functions"]:
        path = ROOT / item["path"]
        raw = path.read_bytes()
        body = function_source(raw.decode("utf-8"), item["name"])
        digest = sha(body.encode("utf-8"))
        if digest != item["sha256"]:
            raise ValueError(f"Producer changed: {item['path']}:{item['name']}; review this bounded projector")
        result.append({**item, "file_sha256": sha(raw)})
    return result


def c_string(data: bytes) -> str:
    """Exactly lm_compiler_emit_cstr, including fixed-width octal byte escapes."""
    parts = ['"']
    for byte in data:
        if byte in (34, 92):
            parts.append("\\" + chr(byte))
        elif byte < 32 or byte > 126:
            parts.append("\\%03o" % byte)
        else:
            parts.append(chr(byte))
    return "".join(parts) + '"'


def project(source_text: str, source_path: str = "") -> tuple[str, dict]:
    producers = producer_contract()
    stream = [t for t in tokens(source_text) if t.kind not in ("space", "comment")]
    at = 0

    def take(want: str | None = None):
        nonlocal at
        if at >= len(stream):
            raise ValueError(f"Unexpected end of primitive table; wanted {want!r}")
        token = stream[at]
        if want is not None and token.text != want:
            raise ValueError(f"Expected {want!r}, found {token.text!r} at character {token.start}")
        at += 1
        return token

    for word in ("table", ":", "source", "name", ":", "`primitive.description`", "columns", ":"):
        take(word)
    columns = []
    while at < len(stream) and stream[at].text == "(":
        take("(")
        kind = take().text
        if kind not in ("class", "categoryFlag"):
            raise ValueError(f"Unsupported column type {kind!r}")
        take(":")
        column = take().text
        if not IDENT.fullmatch(column) or column in columns:
            raise ValueError(f"Invalid or duplicate primitive column {column!r}")
        columns.append(column)
        take(")")
    if not {"class", "cell", "convert", "spelling"}.issubset(columns):
        raise ValueError("Primitive table is missing a required column")
    take("rows")
    take(":")
    rows = []
    names_seen = set()
    while at < len(stream) and stream[at].text != "end":
        row_tokens = [take() for _ in columns]
        for token in row_tokens:
            if token.kind not in ("name", "quoted_name", "string") and token.text not in ("0", "1"):
                raise ValueError(f"Nonliteral or unsupported table cell {token.text!r}")
            if "\n" in token.text or "\r" in token.text or "\\" in token.text:
                raise ValueError("Recovery table cells cannot contain escapes or multiline payloads")
        cells = dict(zip(columns, row_tokens))
        class_token = cells["class"]
        name = class_token.text
        if class_token.kind == "quoted_name":
            name = name[1:-1]
        if not IDENT.fullmatch(name) or name in names_seen:
            raise ValueError(f"Invalid, duplicate or unsupported primitive class {name!r}")
        names_seen.add(name)
        cell = cells["cell"].text
        if cell not in ("0", "1"):
            raise ValueError(f"Cell flag for {name} is not a literal 0 or 1")
        spelling = cells["spelling"].text
        c_name = spelling
        if len(c_name) >= 2 and c_name[0] in ('"', '`') and c_name[-1] == c_name[0]:
            c_name = c_name[1:-1]
        c_name = "c." + c_name if cell == "1" and IDENT.fullmatch(c_name) else ""
        rows.append({"class": name, "cell": int(cell), "spelling": spelling, "c_name": c_name,
                     "line": source_text.count("\n", 0, class_token.start) + 1})
    take("end")
    take(":")
    take("`primitive.description`")
    if at != len(stream):
        raise ValueError("Recovery accepts exactly one primitive source table")
    if not rows or not {"int", "char", "size_t", "unsigned", "ulong", "void"}.issubset(names_seen):
        raise ValueError("Primitive table is missing a builtin row required by prim_load")
    names = b"".join(row["class"].encode("ascii") + b"\0" for row in rows)
    flags = bytes(row["cell"] for row in rows)
    c_names = b"".join(row["c_name"].encode("ascii") + b"\0" for row in rows)
    result = (HEADER + f"size_t: {DECLARATIONS[0]} {len(rows)}U\n"
              + f"const: @: char {DECLARATIONS[1]} {c_string(names)}\n"
              + f"const: @: char {DECLARATIONS[2]} {c_string(flags)}\n"
              + f"const: @: char {DECLARATIONS[3]} {c_string(c_names)}\n")
    receipt = {
        "status": "RECOVERY_PREFIX_REQUIRES_CANONICAL_COMPARISON",
        "scope": "Four data declarations for standalone P0/language_words only; no runtime scalar profile",
        "source": str(source_path), "source_sha256": sha(source_text.encode("utf-8")),
        "output_sha256": sha(result.encode("utf-8")), "producers": producers,
        "columns": columns, "count": len(rows), "rows": rows,
        "payload_sizes": {"names": len(names), "cells": len(flags), "c_names": len(c_names)},
        "required_followup": "Current frontend --primitive-profile on the same source, then verify_prefix",
    }
    return result, receipt


def verify_prefix(recovery_text: str, canonical_text: str) -> dict:
    """Compare exact declarations against the actual current frontend output."""
    recovery = recovery_text.splitlines(keepends=True)
    canonical = canonical_text.splitlines(keepends=True)
    if len(recovery) != 5 or not recovery_text.startswith(HEADER):
        raise ValueError("Recovery profile is not exactly the expected four-declaration prefix")
    if len(canonical) <= 5 or not canonical[5].startswith("size_t: lmx_primitive_profile_columns "):
        raise ValueError("Canonical profile lacks the full producer output after its prefix")
    prefix = "".join(canonical[:5])
    if prefix != recovery_text:
        mismatch = next(i for i, pair in enumerate(zip(recovery, canonical), 1) if pair[0] != pair[1])
        raise ValueError(f"Canonical primitive profile differs at prefix line {mismatch}")
    return {"status": "CANONICAL_PRIMITIVE_PREFIX_MATCH", "matched_declarations": list(DECLARATIONS),
            "prefix_sha256": sha(prefix.encode("utf-8")),
            "canonical_sha256": sha(canonical_text.encode("utf-8"))}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    emit = sub.add_parser("project")
    emit.add_argument("source", type=Path)
    emit.add_argument("output", type=Path)
    emit.add_argument("--receipt", type=Path)
    verify = sub.add_parser("verify")
    verify.add_argument("recovery", type=Path)
    verify.add_argument("canonical", type=Path)
    verify.add_argument("--receipt", type=Path)
    args = parser.parse_args()
    if args.command == "project":
        if args.source.resolve() == args.output.resolve():
            parser.error("The canonical source must never be overwritten")
        output, receipt = project(args.source.read_bytes().decode("utf-8"), str(args.source.resolve()))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(output.encode("utf-8"))
        receipt_path = args.receipt or args.output.with_suffix(args.output.suffix + ".recovery.json")
    else:
        receipt = verify_prefix(args.recovery.read_bytes().decode("utf-8"), args.canonical.read_bytes().decode("utf-8"))
        receipt.update({"recovery": str(args.recovery.resolve()), "canonical": str(args.canonical.resolve())})
        receipt_path = args.receipt
    if receipt_path:
        receipt_path.parent.mkdir(parents=True, exist_ok=True)
        receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(receipt["status"])


if __name__ == "__main__":
    main()
