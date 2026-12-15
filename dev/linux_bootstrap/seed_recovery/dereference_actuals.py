"""Keep six current call-argument boundaries for the frozen recovery parser.

The old operand reader can join a preceding bare-name argument with a leading
backslash actual, across the comma. Grouping the complete typed dereference
preserves its value, its single evaluation and the current argument boundary.
Only reviewed original-byte sites are projected; no producer code is changed.
"""
from __future__ import annotations

import difflib
import hashlib
import json
from pathlib import Path
import re

from pointer_difference import combine_projections
from seed_spelling import tokens


HERE = Path(__file__).resolve().parent
INVENTORY = HERE / "dereference_actuals_inventory.json"
INVENTORY_SHA256 = "5957082a0be4e1009ff575baff4e12e08bfec6394e586afa164d5211f7f8c60d"
COUNTS = {"l2_frontend_emit.lm2": 5, "l2_frontend_values.lm2": 1}


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def project(source_text: str, source_path: str | Path) -> tuple[str, dict]:
    path = Path(source_path)
    if path.name not in COUNTS:
        return source_text, {}
    inventory_bytes = INVENTORY.read_bytes()
    if _sha(inventory_bytes) != INVENTORY_SHA256:
        raise ValueError("dereference-actual census differs from its reviewed fixed sites")
    inventory = json.loads(inventory_bytes)
    original = source_text.encode("utf-8")
    if _sha(original) != inventory["source_sha256"][path.name]:
        raise ValueError("dereference-actual source is not the reviewed pinned module")
    path = path.resolve(strict=True)
    if path.parent.name != "l2src" or path.parent.parent.name != "src" or path.read_bytes() != original:
        raise ValueError("dereference-actual input must match its staged src/l2src file")
    rows = [row for row in inventory["rows"] if row["module"] == path.name
            and row["predecessor_kind"] == "bare-name"]
    if len(rows) != COUNTS[path.name]:
        raise ValueError("dereference-actual pinned count changed")
    stream = [token for token in tokens(source_text) if token.kind not in ("space", "comment")]
    # Token positions exclude literal payload. Offsets in every receipt are
    # UTF-8 byte offsets, even when comments before a site contain Cyrillic.
    offsets = {}
    previous_end, byte_offset = 0, 0
    for i, token in enumerate(stream):
        byte_offset += len(source_text[previous_end:token.start].encode("utf-8"))
        if token.text == "\\":
            offsets[byte_offset] = i
        byte_offset += len(token.text.encode("utf-8"))
        previous_end = token.end
    changes = []
    target_sources = {}
    for row in rows:
        start, length = row["offset"], row["length"]
        text = original[start:start + length].decode("utf-8")
        prefix = original[:start].decode("utf-8")
        index = offsets.get(start, -1)
        if (text != row["text"] or text != "\\" + row["base"]
                or row["dereference_depth"] != 1 or row["kind"] != "raw_direct_dereference"
                or prefix.count("\n") + 1 != row["line"]
                or len(prefix.rsplit("\n", 1)[-1]) + 1 != row["column"]
                or index < 2 or index + 2 >= len(stream)
                or stream[index - 1].text != ","
                or stream[index - 2].kind != "name"
                or stream[index - 2].text != row["previous_actual"]
                or stream[index + 1].kind != "name"
                or stream[index + 1].text != row["base"]
                or stream[index + 2].text not in (",", ")")
                or source_text[stream[index].start:stream[index + 1].end] != text):
            raise ValueError("dereference is not the reviewed whole actual after a bare-name actual")
        declarations = row["declarations"]
        if len(declarations) != 1:
            raise ValueError("dereference base needs exactly one reviewed pointer declaration")
        declaration = declarations[0]
        declared = declaration["text"].encode("utf-8")
        if (declaration["type"] != "int" or declaration["depth"] != 1
                or declaration["variable"] != row["base"] or declaration["kind"] != "formal"
                or declared != ("int@: " + row["base"]).encode()
                or original[declaration["offset"]:declaration["offset"] + len(declared)] != declared):
            raise ValueError("dereference actual no longer has its exact int pointer formal")
        for formal in row["target_formals"]:
            target = path.parent / formal["module"]
            data = target.read_bytes()
            if _sha(data) != inventory["source_sha256"][formal["module"]]:
                raise ValueError("receiving method source changed")
            line = data.decode("utf-8").splitlines()[formal["line"] - 1]
            callee = row["callee"].removeprefix("c.")
            if (not line.startswith("fn: " + callee + " (")
                    or not re.fullmatch(r"int: [A-Za-z_][A-Za-z_0-9]*", formal["formal"])
                    or formal["formal"] not in line):
                raise ValueError("receiving formal no longer has its reviewed int contract")
            target_sources[str(target)] = _sha(data)
        if not row["target_formals"] and row["callee"] != "c.fprintf":
            raise ValueError("only the reviewed fprintf variadic actual lacks a source formal")
        changes.append({"kind": "whole_dereference_actual_group", "offset": start, "length": length,
                        "line": row["line"], "column": row["column"],
                        "before": text, "after": "(" + text + ")",
                        "caller": row["caller"], "callee": row["callee"],
                        "argument": row["argument"], "argument_count": row["argument_count"],
                        "pointer_declaration": declaration, "value_type": "int",
                        "previous_actual": row["previous_actual"],
                        "cast_added": False, "dereference_occurrences_before": 1,
                        "dereference_occurrences_after": 1})
    note = {"status": "RECOVERY_DEREFERENCE_ACTUAL_GROUPING",
            "scope": "six whole int dereference actuals after bare-name arguments; one historical hop",
            "source": str(path), "source_sha256": _sha(original), "offset_unit": "UTF-8 byte",
            "inventory": {"path": str(INVENTORY), "sha256": _sha(inventory_bytes)},
            "target_sources": [{"path": name, "sha256": value} for name, value in sorted(target_sources.items())],
            "changes": changes, "canonical_source_modified": False, "producer_modified": False,
            "casts_added": False, "values_or_evaluation_count_changed": False}
    projected, combined = combine_projections(source_text, [note])
    note.update(projected_sha256=combined["projected_sha256"],
                all_other_bytes_unchanged=True, line_count_equal=True)
    note["patch"] = "".join(difflib.unified_diff(source_text.splitlines(True), projected.splitlines(True),
                                               "a/recovery-input/" + path.name,
                                               "b/recovery-input/" + path.name))
    return projected, note
