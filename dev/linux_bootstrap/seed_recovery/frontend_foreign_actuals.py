"""Nine reviewed foreign scalar actuals for one historical frontend seed hop.

This is a byte-range projection of four pinned source versions, not a source
rewriter or a compiler inference rule. It reads ABI declarations only from the
same stage and returns new text without writing the maintained source.
"""
from __future__ import annotations

import difflib
import hashlib
import json
from pathlib import Path
import re


INVENTORY = Path(__file__).with_name("frontend_foreign_actuals_inventory.json")
INVENTORY_SHA256 = "c3f704575fe0b432146a6e99f4d1660021e803e057c8ff54c599bcf6dbb0f68f"
MODULES = {"l2_frontend_emit.lm2", "l2_frontend_lower.lm2",
           "l2_frontend_resolve.lm2", "l2_frontend_values.lm2"}
ABI_PATHS = {"l1src/p0.h.lm1", "l2src/l2_application.h.lm1"}


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError("frontend foreign actual projection: " + message)


def _location(source: bytes, item: dict) -> tuple[int, int]:
    start, length = item["offset"], item["length"]
    expected = item["text"].encode("utf-8")
    _require(isinstance(start, int) and isinstance(length, int) and start >= 0 and length > 0,
             "invalid reviewed source range")
    _require(length == len(expected) and source[start:start + length] == expected,
             "reviewed source range no longer matches")
    prefix = source[:start].decode("utf-8")
    _require(prefix.count("\n") + 1 == item["line"] and
             len(prefix) - prefix.rfind("\n") == item["column"],
             "reviewed source coordinates no longer match")
    return start, start + length


def _field_premise(abi: str, record: str, field: str, expected: str) -> str:
    blocks = re.findall(r"^struct:\s+" + re.escape(record) + r"\s*\n(.*?)^end:\s+" +
                        re.escape(record) + r"\s*$", abi, flags=re.M | re.S)
    _require(len(blocks) == 1, "needs exactly one ABI record " + record)
    declarations = [" ".join(line.split("#", 1)[0].split()) for line in blocks[0].splitlines()]
    selected = [line for line in declarations if re.search(r"\b" + re.escape(field) + r"\b", line)]
    _require(selected == [expected], "ABI field differs: " + record + "." + field + " must be " + expected)
    return selected[0]


def project(source_text: str, staged_path: str | Path) -> tuple[str, dict]:
    path = Path(staged_path)
    if path.name not in MODULES:
        return source_text, {}
    inventory_bytes = INVENTORY.read_bytes()
    _require(_sha(inventory_bytes) == INVENTORY_SHA256, "inventory differs from the reviewed version")
    inventory = json.loads(inventory_bytes)
    _require(inventory["format"] == "lmx-frontend-foreign-actuals-1" and
             set(inventory["modules"]) == MODULES, "unexpected inventory scope")
    module = inventory["modules"][path.name]
    source = source_text.encode("utf-8")
    source_hash = _sha(source)
    _require(source_hash == module["source_sha256"], "source differs from the reviewed " + path.name)
    path = path.resolve(strict=True)
    _require(path.parent.name == "l2src" and path.parent.parent.name == "src",
             "needs a staged src/l2src module path")
    _require(path.read_bytes() == source, "supplied text differs from the staged file")
    stage_src = path.parent.parent
    abi_inputs, abi_texts = {}, {}
    changes = []
    for site in module["sites"]:
        start, end = _location(source, site["actual"])
        _location(source, site["formal_declaration"])
        _location(source, site["record_declaration"])
        actual, scalar = site["actual"]["text"], site["formal_type"]
        _require(scalar in ("int", "size_t"), "unreviewed scalar type")
        _require(re.fullmatch(r"[A-Za-z_]\w*(?:\\[A-Za-z_]\w*)+", actual) is not None,
                 "actual is not one direct member path")
        _require(re.fullmatch(re.escape(scalar) + r":\s+[A-Za-z_]\w*",
                             site["formal_declaration"]["text"]) is not None,
                 "formal is not the same scalar type")
        declared = re.fullmatch(r"c\.([A-Za-z_]\w*)(@*):\s*([A-Za-z_]\w*)",
                                site["record_declaration"]["text"])
        _require(declared is not None and declared.group(1) == site["record_type"] and
                 len(declared.group(2)) == site["record_pointer_depth"] and
                 declared.group(3) == site["record_variable"], "record variable declaration differs")
        parts, chain = actual.split("\\"), site["field_chain"]
        _require(parts[0] == site["record_variable"] and len(chain) == len(parts) - 1,
                 "member path differs from its reviewed field chain")
        expected_record = site["record_type"]
        proof = []
        for index, field in enumerate(chain):
            relative = field["abi"]
            _require(relative in ABI_PATHS, "unreviewed ABI input")
            _require(field["record"] == expected_record and field["field"] == parts[index + 1],
                     "field chain no longer follows its record types")
            if relative not in abi_texts:
                abi_path = stage_src / relative
                abi_bytes = abi_path.read_bytes()
                abi_texts[relative] = abi_bytes.decode("utf-8")
                abi_inputs[relative] = {"path": str(abi_path), "sha256": _sha(abi_bytes)}
            declaration = _field_premise(abi_texts[relative], field["record"], field["field"],
                                         field["declaration"])
            proof.append({**field, "observed_declaration": declaration})
            if index + 1 == len(chain):
                _require(declaration == scalar + ": " + field["field"],
                         "leaf ABI scalar differs from the formal")
            else:
                next_record = re.fullmatch(r"@:\s+([A-Za-z_]\w*)\s+" + re.escape(field["field"]), declaration)
                _require(next_record is not None, "intermediate field is not the reviewed record pointer")
                expected_record = next_record.group(1)
        after = "(cast: (" + scalar + ") " + actual + ")"
        changes.append({"offset": start, "length": end - start,
                        "line": site["actual"]["line"], "column": site["actual"]["column"],
                        "before": actual, "after": after, "caller": site["caller"],
                        "callee": site["callee"], "argument": site["argument"],
                        "scalar_type": scalar, "formal_declaration": site["formal_declaration"],
                        "record_declaration": site["record_declaration"], "abi_field_chain": proof,
                        "reason": "explicit same-type foreign scalar actual for the frozen historical seed"})
    cursor, adjustment, parts, reversals = 0, 0, [], []
    for change in sorted(changes, key=lambda item: item["offset"]):
        start, length = change["offset"], change["length"]
        before, after = change["before"].encode(), change["after"].encode()
        _require(start >= cursor and source[start:start + length] == before, "overlapping or changed ranges")
        parts.extend((source[cursor:start], after))
        reversals.append((start + adjustment, after, before))
        adjustment += len(after) - len(before)
        cursor = start + length
    parts.append(source[cursor:])
    projected_bytes = b"".join(parts)
    restored = bytearray(projected_bytes)
    for start, after, before in reversed(reversals):
        _require(bytes(restored[start:start + len(after)]) == after, "projected range differs")
        restored[start:start + len(after)] = before
    _require(bytes(restored) == source, "bytes outside the reviewed actuals changed")
    _require(projected_bytes.count(b"\n") == source.count(b"\n"), "source line structure changed")
    projected = projected_bytes.decode("utf-8")
    note = {"scope": "one historical seed hop; reviewed same-type frontend foreign actuals",
            "source": str(path), "source_sha256": source_hash,
            "projected_sha256": _sha(projected_bytes),
            "inventory": {"path": str(INVENTORY), "sha256": INVENTORY_SHA256},
            "abi": abi_inputs, "offset_unit": "UTF-8 byte", "changes": changes,
            "all_other_bytes_unchanged": True, "line_count_equal": True,
            "canonical_source_modified": False,
            "patch": "".join(difflib.unified_diff(source_text.splitlines(True), projected.splitlines(True),
                                                   "a/recovery-input/" + path.name,
                                                   "b/recovery-input/" + path.name))}
    return projected, note
