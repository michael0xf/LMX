"""Pinned pointer-difference projection for the historical machine seed.

The L1 helpers use the original pointer subtraction operator and return its
signed ptrdiff_t. The maintained outer size_t/int conversion stays in L2.
This is one recovery hop, not a change to the current compiler or ABI.
"""
from __future__ import annotations

import difflib
import hashlib
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
INVENTORY = HERE / "pointer_difference_inventory.json"
INVENTORY_SHA256 = "0eebb02ffadb422255ebf1ea4a8e544c4119a274de384c5af10573db00349941"
COUNTS = {"p0_parser.lm2": 12, "l2_frontend_emit.lm2": 1, "l2_frontend_lower.lm2": 6}


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _inventory() -> tuple[dict, bytes]:
    data = INVENTORY.read_bytes()
    if _sha(data) != INVENTORY_SHA256:
        raise ValueError("pointer-difference inventory differs from the reviewed fixed sites")
    return json.loads(data), data


def _excerpt(source: bytes, note: dict) -> str:
    start, length = note["offset"], note["length"]
    if type(start) is not int or type(length) is not int or start < 0 or length < 1:
        raise ValueError("invalid pointer-difference source range")
    text = source[start:start + length].decode("utf-8")
    prefix = source[:start].decode("utf-8")
    if (text != note["text"] or len(text.encode("utf-8")) != length
            or prefix.count("\n") + 1 != note["line"]
            or len(prefix.rsplit("\n", 1)[-1]) + 1 != note["column"]):
        raise ValueError("pointer-difference inventory differs from its source excerpt or location")
    return text


def _record(abi: str, name: str) -> str:
    matches = re.findall(r"^struct:\s+" + re.escape(name) + r"\s*\n(.*?)^end:\s+"
                         + re.escape(name) + r"\s*$", abi, re.M | re.S)
    if len(matches) != 1:
        raise ValueError(f"pointer-difference recovery requires one complete ABI record {name}")
    return matches[0]


def _field(block: str, name: str, expected: str) -> None:
    lines = [line.split("#", 1)[0].strip() for line in block.splitlines()]
    matches = [line for line in lines if re.search(r"\b" + re.escape(name) + r"\b", line)]
    if len(matches) != 1 or matches[0] != expected:
        raise ValueError(f"pointer-difference ABI field must be exactly {expected}")


def combine_projections(source_text: str, notes: list[dict]) -> tuple[str, dict]:
    """Apply independently verified edits expressed in ORIGINAL UTF-8 offsets.

    Each projector must receive source_text, not another projector's result.
    Refuse overlapping edits, mismatched original hashes/bytes, and new lines.
    Spelling normalization is a later, single operation by the adapter.
    """
    original = source_text.encode("utf-8")
    source_hash = _sha(original)
    selected = [note for note in notes if note]
    changes = []
    for index, note in enumerate(selected):
        if note["source_sha256"] != source_hash:
            raise ValueError("recovery projections do not share the original source hash")
        for change in note["changes"]:
            item = dict(change)
            item["projection_index"] = index
            changes.append(item)
    changes.sort(key=lambda item: item["offset"])
    pieces, reverse = [], []
    cursor, adjustment = 0, 0
    for change in changes:
        start, length = change["offset"], change["length"]
        if type(start) is not int or type(length) is not int or start < cursor or length < 1:
            raise ValueError("recovery projections have overlapping or invalid original-byte ranges")
        before, after = change["before"].encode("utf-8"), change["after"].encode("utf-8")
        if length != len(before) or original[start:start + length] != before:
            raise ValueError("recovery projection original-byte premise failed")
        if before.count(b"\n") != after.count(b"\n"):
            raise ValueError("recovery projection would change source line mapping")
        pieces.extend((original[cursor:start], after))
        reverse.append((start + adjustment, after, before))
        adjustment += len(after) - length
        cursor = start + length
    pieces.append(original[cursor:])
    projected = b"".join(pieces)
    restored = bytearray(projected)
    for start, after, before in reversed(reverse):
        if restored[start:start + len(after)] != after:
            raise ValueError("recovery projection reverse check failed")
        restored[start:start + len(after)] = before
    if bytes(restored) != original or projected.count(b"\n") != original.count(b"\n"):
        raise ValueError("recovery projections changed unrelated source bytes")
    return projected.decode("utf-8"), {
        "source_sha256": source_hash, "projected_sha256": _sha(projected),
        "offset_unit": "UTF-8 byte", "projection_count": len(selected), "changes": changes,
        "all_other_bytes_unchanged": True, "line_count_equal": True,
    }


def project(source_text: str, source_path: str | Path) -> tuple[str, dict]:
    """Read and verify a staged source/ABI; return edits without writing files."""
    path = Path(source_path)
    if path.name not in COUNTS:
        return source_text, {}
    inventory, inventory_bytes = _inventory()
    module = inventory["modules"][path.name]
    original = source_text.encode("utf-8")
    source_hash = _sha(original)
    if source_hash != module["source_sha256"] or len(module["sites"]) != COUNTS[path.name]:
        raise ValueError("pointer-difference source is not the reviewed pinned module")
    path = path.resolve(strict=True)
    if path.parent.name != "l2src" or path.parent.parent.name != "src":
        raise ValueError("pointer-difference recovery requires a staged src/l2src source")
    if path.read_bytes() != original:
        raise ValueError("pointer-difference source text differs from the staged source")
    stage_source = path.parent.parent
    kind = module["helper_kind"]
    support = inventory["support_files"][kind]
    artifact = HERE / support["artifact"]
    if _sha(artifact.read_bytes()) != support["sha256"]:
        raise ValueError("pointer-difference L1 helper differs from its reviewed bytes")
    helper = "lmx_recovery_" + kind + "_ptrdiff"
    abi_paths = [stage_source / "l1src/p0.h.lm1"]
    if kind == "actual":
        abi_paths.append(stage_source / "l2src/l2_application.h.lm1")
    abi = []
    for abi_path in abi_paths:
        data = abi_path.read_bytes()
        abi.append({"path": str(abi_path), "sha256": _sha(data)})
    p0_text = abi_paths[0].read_text()
    document = _record(p0_text, "LmP0Document")
    _field(document, "source", "@: char source")
    _field(document, "source_length", "size_t: source_length")
    premises = [{"record": "LmP0Document", "field": "source", "declaration": "@: char source"},
                {"record": "LmP0Document", "field": "source_length", "declaration": "size_t: source_length"}]
    if kind == "actual":
        app_text = abi_paths[1].read_text()
        complete_actual = _record(app_text, "L2ApplicationActual")
        actuals = _record(app_text, "L2ApplicationActuals")
        _field(actuals, "actuals", "@: L2ApplicationActual actuals")
        premises.extend((
            {"record": "L2ApplicationActual", "complete_record_body_sha256": _sha(complete_actual.encode()),
             "element_scaling": "native subtraction of L2ApplicationActual pointers"},
            {"record": "L2ApplicationActuals", "field": "actuals", "declaration": "@: L2ApplicationActual actuals"},
        ))
    changes = []
    predef = module["predef"]
    before = _excerpt(original, predef)
    if before != 'predef: "l1src/p0.h.lm1"':
        raise ValueError("pointer-difference recovery predef anchor differs")
    for site in module["sites"]:
        expr = site["expression"]
        before = _excerpt(original, expr)
        outer = _excerpt(original, site["outer_cast"])
        left, right = site["left"], site["right"]
        if site["helper_kind"] != kind or before != left + " - " + right:
            raise ValueError("pointer-difference site is not its selected subtraction")
        cast_prefix = "(cast: (" + site["conversion"] + ") ("
        if (outer != cast_prefix + before + "))"
                or expr["offset"] != site["outer_cast"]["offset"] + len(cast_prefix.encode())):
            raise ValueError("pointer-difference site lost its original outer conversion")
        left_decl = _excerpt(original, site["left_declaration"])
        if kind == "char":
            if site["conversion"] != "size_t" or left_decl != "char@: " + left:
                raise ValueError("char difference operands do not retain their declared pointer type")
            if "right_addition" in site:
                addition = site["right_addition"]
                base, offset = addition["base"], addition["offset"]
                if (addition["operator"] != "+" or base["type"] != "char" or base["pointer_depth"] != 1
                        or offset["type"] != "size_t" or offset["pointer_depth"] != 0
                        or _excerpt(original, base["declaration"]) != "char@: " + base["name"]
                        or _excerpt(original, offset["declaration"]) != "size_t: " + offset["name"]):
                    raise ValueError("computed difference operand is not the declared char pointer plus size_t offset")
                if (right != "(" + base["name"] + " + " + offset["name"] + ")"
                        or _excerpt(original, addition["expression"]) != right
                        or addition["expression"]["offset"] != expr["offset"] + len((left + " - ").encode())):
                    raise ValueError("computed difference operand differs from its original grouped pointer addition")
            elif _excerpt(original, site["right_declaration"]) != "char@: " + right:
                raise ValueError("char difference right operand does not retain its declared pointer type")
        else:
            right_decl = _excerpt(original, site["right_root_declaration"])
            if (site["conversion"] != "int" or left != "actual"
                    or left_decl != "c.L2ApplicationActual@: actual"
                    or right_decl != "c.L2ApplicationActuals@: arguments"
                    or right != "(cast: (c.L2ApplicationActual@) (arguments\\actuals))"):
                raise ValueError("record difference operands do not retain their declared element type")
        change = {"kind": "pointer_difference", **{key: expr[key] for key in ("offset", "length", "line", "column")},
                  "before": before, "after": "c." + helper + "(" + left + ", " + right + ")",
                  "caller": site["caller"], "helper_kind": kind,
                  "outer_cast": site["outer_cast"], "left_declaration": site["left_declaration"],
                  "signed_result": "ptrdiff_t", "original_conversion_retained": site["conversion"],
                  "operator": "native pointer subtraction in generated L1 helper"}
        right_key = ("right_addition" if "right_addition" in site else "right_declaration") if kind == "char" else "right_root_declaration"
        change[right_key] = site[right_key]
        changes.append(change)
    note = {
        "scope": "one historical seed hop; fixed original pointer differences",
        "source": str(path), "source_sha256": source_hash,
        "inventory": {"path": str(INVENTORY), "sha256": _sha(inventory_bytes)},
        "stage_source": str(stage_source), "abi": abi, "abi_premises": premises,
        "support_files": [{**support, "artifact": str(artifact), "path": str(stage_source / support["relative_path"])}],
        "prelude_lines": ['predef: "' + support["relative_path"] + '"'],
        "original_predef_retained": module["predef"],
        "offset_unit": "UTF-8 byte", "changes": changes, "canonical_source_modified": False,
    }
    projected, combined = combine_projections(source_text, [note])
    note.update(projected_sha256=combined["projected_sha256"], all_other_bytes_unchanged=True, line_count_equal=True)
    note["patch"] = "".join(difflib.unified_diff(source_text.splitlines(True), projected.splitlines(True),
                                               "a/recovery-input/" + path.name, "b/recovery-input/" + path.name))
    return projected, note


def materialize_support(note: dict) -> list[dict]:
    """Create/verify exactly one stable stage-relative body per helper kind.

    All generated modules use the same predef spelling, so B0 imports the body
    once per aggregate. Refuse a different pre-existing helper, including a
    symlink, rather than overwriting arbitrary generated data.
    """
    if not note:
        return []
    inventory, _ = _inventory()
    stage_source = Path(note["stage_source"]).resolve(strict=True)
    if stage_source.name != "src":
        raise ValueError("pointer-difference helper needs a stage src directory")
    results = []
    for item in note["support_files"]:
        matches = [known for known in inventory["support_files"].values()
                   if known["relative_path"] == item["relative_path"] and known["sha256"] == item["sha256"]]
        if len(matches) != 1:
            raise ValueError("unreviewed pointer-difference support file")
        known = matches[0]
        artifact = HERE / known["artifact"]
        target = stage_source / known["relative_path"]
        if target.is_symlink() or target.parent.resolve(strict=True) != stage_source / "l2src":
            raise ValueError("pointer-difference helper destination must be a regular file in staged l2src")
        data = artifact.read_bytes()
        if _sha(data) != known["sha256"]:
            raise ValueError("pointer-difference support artifact changed")
        try:
            with target.open("xb") as stream:
                stream.write(data)
            action = "created"
        except FileExistsError:
            if not target.is_file() or target.read_bytes() != data:
                raise ValueError("staged pointer-difference helper has different existing bytes")
            action = "reused"
        results.append({"path": str(target), "relative_path": known["relative_path"], "sha256": _sha(target.read_bytes()),
                        "artifact": str(artifact), "action": action, "generated_recovery_data": True})
    return results
