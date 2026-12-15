#!/usr/bin/env python3
"""Create the explicitly named one-hop P0 runtime recovery recipe.

Canonical sources are never edited. The temporary tool is solely for the
seed-runtime command: obtain the first runtime, link the current hosted
frontend, then return to the original builder and its real --graph commands.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
from pathlib import Path

from seed_spelling import Token, tokens


MODULES = (
    ("lmx_clock", "clock_names", 7),
    ("lmx_process_deadline", "deadline_names", 3),
    ("lmx_schedule", "schedule_names", 4),
)


def _significant(source: str) -> list[Token]:
    return [token for token in tokens(source) if token.kind not in ("space", "comment")]


def _function_span(source: str, stream: list[Token], name: str) -> tuple[int, int]:
    def top_level(token: Token) -> bool:
        return source[source.rfind("\n", 0, token.start) + 1:token.start] == ""

    starts = [i for i in range(len(stream) - 2)
              if [t.text for t in stream[i:i + 3]] == ["fn", ":", name] and top_level(stream[i])]
    ends = [i for i in range(len(stream) - 2)
            if [t.text for t in stream[i:i + 3]] == ["end", ":", name] and top_level(stream[i])]
    if len(starts) != 1 or len(ends) != 1 or starts[0] >= ends[0]:
        raise ValueError(f"Expected one explicitly closed top-level function {name}")
    first, last = starts[0], ends[0] + 3
    for i in range(first + 1, last):
        if stream[i].text == "fn" and top_level(stream[i]):
            raise ValueError(f"Another top-level function interrupts {name}")
    return first, last


def _words(source: str) -> list[str]:
    return [t.text for t in _significant(source)]


def _digest(source: str) -> str:
    return hashlib.sha256(source.encode("utf-8")).hexdigest()


def _apply(source: str, edits: list[dict], path: str, scope: str) -> tuple[str, dict, str]:
    cursor = 0
    parts = []
    receipt_edits = []
    unchanged = []
    for edit in sorted(edits, key=lambda item: item["start"]):
        start, end, before, after = (edit[key] for key in ("start", "end", "before", "after"))
        if start < cursor or source[start:end] != before:
            raise ValueError("Overlapping edits or changed source at a selected token")
        segment = source[cursor:start]
        unchanged.append(segment)
        parts.extend((segment, after))
        receipt_edits.append({
            "offset": len(source[:start].encode("utf-8")),
            "length": len(before.encode("utf-8")),
            "line": source.count("\n", 0, start) + 1,
            "column": start - source.rfind("\n", 0, start),
            "before": before, "after": after, "purpose": edit["purpose"],
            "expected_source": edit["expected_source"],
        })
        cursor = end
    parts.append(source[cursor:])
    unchanged.append(source[cursor:])
    projected = "".join(parts)
    # Reconstruct the input from the result using byte offsets. This proves the
    # projection changes only the explicitly selected byte ranges, even when a
    # replacement changes length or source comments contain non-ASCII text.
    restored = bytearray(projected.encode("utf-8"))
    adjustment = 0
    locations = []
    for edit in receipt_edits:
        offset = edit["offset"] + adjustment
        before = edit["before"].encode("utf-8")
        after = edit["after"].encode("utf-8")
        if bytes(restored[offset:offset + len(after)]) != after:
            raise ValueError("Projected token location is inconsistent")
        locations.append((offset, after, before))
        adjustment += len(after) - len(before)
    for offset, after, before in reversed(locations):
        restored[offset:offset + len(after)] = before
    if bytes(restored) != source.encode("utf-8"):
        raise ValueError("Projection changed bytes outside selected tokens")
    if source.count("\n") != projected.count("\n"):
        raise ValueError("Projection changed line structure")
    patch = "".join(difflib.unified_diff(
        source.splitlines(keepends=True), projected.splitlines(keepends=True),
        fromfile="a/" + path, tofile="b/" + path,
    ))
    receipt = {
        "status": "RECOVERY_P0_RUNTIME_RECIPE", "scope": scope,
        "source_path": path, "source_sha256": _digest(source),
        "projected_sha256": _digest(projected), "offset_unit": "UTF-8 byte",
        "changes": receipt_edits, "all_other_bytes_unchanged": True,
        "unchanged_segments_sha256": _digest("".join(unchanged)),
        "line_count_equal": True, "patch": patch,
        "permitted_command": "seed-runtime",
        "required_followup": "Build current hosted frontend, restore the canonical builder, then regenerate the runtime with true --graph for all three modules and run the C-door witnesses",
    }
    return projected, receipt, patch


def project_build(source_text: str) -> tuple[str, dict, str]:
    stream = _significant(source_text)
    first, last = _function_span(source_text, stream, "bld_kernel_l2")
    calls = [i for i in range(first, last) if stream[i].text == "bld_machine_module_from"]
    if len(calls) != len(MODULES):
        raise ValueError(f"Expected exactly three direct machine-module route calls in bld_kernel_l2, found {len(calls)}")
    edits = []
    for index, (module, exports, count) in zip(calls, MODULES):
        expected = f'bld_machine_module_from(rec, fe, 1, src, base, out, res, "{module}", {exports}, {count}, 0)'
        words = _words(expected)
        if [t.text for t in stream[index:index + len(words)]] != words:
            raise ValueError(f"Changed route, order or arguments for expected {module}: {expected}")
        if [t.text for t in stream[index - 2:index]] != ["if", ":"]:
            raise ValueError(f"Expected guarded recipe call for {module}")
        if [t.text for t in stream[index + len(words):index + len(words) + 3]] != ["!", "=", "0"]:
            raise ValueError(f"Expected nonzero-error check for {module}")
        # Callee, (, rec, comma, fe, comma, graph. The entire call was validated.
        graph = stream[index + 6]
        if graph.text != "1":
            raise ValueError(f"Expected original graph route for {module}")
        edits.append({"start": graph.start, "end": graph.end, "before": "1", "after": "0",
                      "purpose": f"Initial P0 runtime only: {module}", "expected_source": expected})
    return _apply(source_text, edits, "selfbuild/tools/build.lm2", "Only the three graph flags inside bld_kernel_l2; all bodies, exports, order and other bytes retained")


def project_cli(source_text: str) -> tuple[str, dict, str]:
    stream = _significant(source_text)
    first, last = _function_span(source_text, stream, "tool_main")
    expected = 'c.strcmp(args[1], "build-runtime") = 0'
    words = _words(expected)
    matches = [i for i in range(len(stream) - len(words) + 1)
               if [t.text for t in stream[i:i + len(words)]] == words]
    if len(matches) != 1 or not first <= matches[0] < last:
        raise ValueError("Expected exactly one build-runtime command comparison, inside tool_main")
    renamed = _words('c.strcmp(args[1], "seed-runtime") = 0')
    if any([t.text for t in stream[i:i + len(renamed)]] == renamed
           for i in range(len(stream) - len(renamed) + 1)):
        raise ValueError("The source already dispatches seed-runtime")
    token = stream[matches[0] + 7]
    if token.kind != "string" or token.text != '"build-runtime"':
        raise ValueError("Expected the literal runtime command name")
    return _apply(source_text, [{"start": token.start, "end": token.end,
                                "before": '"build-runtime"', "after": '"seed-runtime"',
                                "purpose": "Name the temporary tool's initial runtime command explicitly",
                                "expected_source": expected}],
                  "selfbuild/tools/lmxtool_methods.lm2", "Only the build-runtime command literal in tool_main becomes seed-runtime; this temporary tool is not for bootstrap or normal runtime builds")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("build", "cli"))
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--receipt", type=Path)
    parser.add_argument("--patch", type=Path)
    args = parser.parse_args()
    receipt_path = args.receipt or args.output.with_suffix(args.output.suffix + ".recovery.json")
    patch_path = args.patch or args.output.with_suffix(args.output.suffix + ".recovery.patch")
    paths = [args.source, args.output, receipt_path, patch_path]
    if len({path.resolve() for path in paths}) != len(paths):
        parser.error("Source, projected output, receipt and patch must be distinct files")
    projector = project_build if args.kind == "build" else project_cli
    projected, receipt, patch = projector(args.source.read_bytes().decode("utf-8"))
    for path, content in ((args.output, projected), (receipt_path, json.dumps(receipt, ensure_ascii=False, indent=2) + "\n"), (patch_path, patch)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8"))
    print(f"{receipt['status']}: {len(receipt['changes'])} selected token changes")


if __name__ == "__main__":
    main()
