"""Project the reviewed raw ullong type sites for one historical machine hop.

The current table spells ullong as unsigned long long. The old frontend's
existing foreign-value path carries that exact C99 kind through a generated
typedef. Its isolated recovery copy admits this one name as a machine scalar
local. No numeric type code, conversion, arithmetic or graph rule is changed.
"""
from __future__ import annotations

import difflib
import hashlib
import json
from pathlib import Path

from pointer_difference import combine_projections
from seed_spelling import tokens


HERE = Path(__file__).resolve().parent
INVENTORY = HERE / "scalar_aliases_inventory.json"
INVENTORY_SHA256 = "223b68f6bfccb76d4575613c8b69f3e84699f98e199426b2c1eaa2146c7935a5"
SUPPORT = HERE / "lmx_recovery_scalar_types.h.lm1"
SUPPORT_BYTES = (b"# Recovery-only machine ABI spelling. This is the C99 kind, not a width alias.\n"
                 b"type: LmxRecoveryUllong unsigned long long\n")
RELATIVE_SUPPORT = "l2src/lmx_recovery_scalar_types.h.lm1"
COUNTS = {"l2_frontend_core.lm2": 10, "l2_frontend_emit.lm2": 27,
          "l2_frontend_helpers.lm2": 24, "l2_frontend_lower.lm2": 27,
          "l2_frontend_resolve.lm2": 2}


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _inventory() -> tuple[dict, bytes]:
    data = INVENTORY.read_bytes()
    if _sha(data) != INVENTORY_SHA256:
        raise ValueError("scalar alias inventory differs from the reviewed 28-module census")
    return json.loads(data), data


def project(source_text: str, source_path: str | Path) -> tuple[str, dict]:
    """Return pinned ORIGINAL UTF-8 edits and support metadata, without writes.

    This is deliberately not a general substitution of primitive names. All
    90 sites are declarations, formal types or cast types in five exact source
    files. Strings, comments, quoted names, initializers and value expressions
    are kept, including the single bare declaration without an initializer.
    """
    path = Path(source_path)
    if path.name not in COUNTS:
        return source_text, {}
    inventory, inventory_bytes = _inventory()
    raw = source_text.encode("utf-8")
    source_hash = _sha(raw)
    if source_hash != inventory["source_sha256"][path.name]:
        raise ValueError("scalar alias source is not the reviewed pinned module")
    path = path.resolve(strict=True)
    if path.parent.name != "l2src" or path.parent.parent.name != "src":
        raise ValueError("scalar alias recovery requires a staged src/l2src source")
    if path.read_bytes() != raw:
        raise ValueError("scalar alias input differs from the staged source bytes")
    stage_source = path.parent.parent
    primitive = path.parent / "primitive.lm2"
    primitive_bytes = primitive.read_bytes()
    if _sha(primitive_bytes) != inventory["current_primitive_sha256"]:
        raise ValueError("scalar alias primitive table differs from the reviewed C99 mapping")
    if SUPPORT.read_bytes() != SUPPORT_BYTES:
        raise ValueError("scalar alias support does not spell unsigned long long exactly")
    rows = [row for row in inventory["rows"]
            if row["module"] == path.name and row["spelling"] == "ullong"]
    if len(rows) != COUNTS[path.name]:
        raise ValueError("scalar alias inventory count changed")
    lexical_sites = [(len(source_text[:token.start].encode("utf-8")),
                      len(token.text.encode("utf-8")))
                     for token in tokens(source_text)
                     if token.kind == "name" and token.text == "ullong"]
    if lexical_sites != [(row["offset"], row["length"]) for row in rows]:
        raise ValueError("scalar alias inventory does not cover exactly the raw type tokens")
    changes = []
    for row in rows:
        start, length = row["offset"], row["length"]
        prefix = raw[:start].decode("utf-8")
        if (raw[start:start + length] != b"ullong"
                or prefix.count("\n") + 1 != row["line"]
                or len(prefix.rsplit("\n", 1)[-1]) + 1 != row["column"]
                or row["kind"] not in ("local", "formal", "cast")):
            raise ValueError("scalar alias site differs from the reviewed type position")
        changes.append({"kind": "scalar_alias_type", "offset": start, "length": length,
                        "line": row["line"], "column": row["column"],
                        "before": "ullong", "after": "c.LmxRecoveryUllong",
                        "function": row["function"], "type_position": row["kind"],
                        "pointer_depth": row["pointer_depth"],
                        "native_type": "unsigned long long"})
    note = {"status": "RECOVERY_SCALAR_TYPE_PROJECTION",
            "scope": "one historical machine hop; exact unsigned long long C99 kind",
            "source": str(path), "source_sha256": source_hash,
            "inventory": {"path": str(INVENTORY), "sha256": _sha(inventory_bytes)},
            "primitive_table": {"path": str(primitive), "sha256": _sha(primitive_bytes),
                                "source_type": "ullong", "C_spelling": "unsigned long long"},
            "stage_source": str(stage_source), "offset_unit": "UTF-8 byte", "changes": changes,
            "support_files": [{"artifact": str(SUPPORT), "relative_path": RELATIVE_SUPPORT,
                               "sha256": _sha(SUPPORT_BYTES),
                               "path": str(stage_source / RELATIVE_SUPPORT)}],
            "prelude_lines": ['predef: "' + RELATIVE_SUPPORT + '"'],
            "canonical_source_modified": False, "implicit_initializers_added": False,
            "required_producer_contract": "machine-only LmxRecoveryUllong scalar local classifier"}
    projected, combined = combine_projections(source_text, [note])
    note.update(projected_sha256=combined["projected_sha256"],
                all_other_bytes_unchanged=True, line_count_equal=True)
    note["patch"] = "".join(difflib.unified_diff(source_text.splitlines(True), projected.splitlines(True),
                                               "a/recovery-input/" + path.name,
                                               "b/recovery-input/" + path.name))
    return projected, note


def materialize_support(note: dict) -> list[dict]:
    """Create or verify the exact stable L1 typedef in a stage, never overwrite."""
    if not note:
        return []
    stage_source = Path(note["stage_source"]).resolve(strict=True)
    target = stage_source / RELATIVE_SUPPORT
    expected = {"artifact": str(SUPPORT), "relative_path": RELATIVE_SUPPORT,
                "sha256": _sha(SUPPORT_BYTES), "path": str(target)}
    if note["support_files"] != [expected] or SUPPORT.read_bytes() != SUPPORT_BYTES:
        raise ValueError("unreviewed scalar alias support file")
    if (stage_source.name != "src" or target.is_symlink()
            or target.parent.resolve(strict=True) != stage_source / "l2src"):
        raise ValueError("scalar alias support needs a regular staged l2src file")
    try:
        with target.open("xb") as stream:
            stream.write(SUPPORT_BYTES)
        action = "created"
    except FileExistsError:
        if not target.is_file() or target.read_bytes() != SUPPORT_BYTES:
            raise ValueError("staged scalar alias support has different existing bytes")
        action = "reused"
    return [{**expected, "action": action, "generated_recovery_data": True}]
