"""Resolve companion DATA outside the native adapter's library scope.

Native C representations stay in the binding registration. Only references to
its colocated LMX type declarations acquire a library path here. Observation
results are authored LMX values and use the scalar names in the shared table.
"""
from __future__ import annotations

import re

from native_type_table import FORMAT, TypeTableError, load_table, split_public_type


# Exact earlier draft scalar spellings from types/c_abi_types.py BASE_TYPES.
# These aliases apply only to authored observation values, never C typedefs.
LEGACY_OBSERVATION_C = {
    "unsigned": "unsigned int", "llong": "long long",
    "ullong": "unsigned long long", "flong": "long double",
    **{prefix + str(bits): ("u" if prefix == "u" else "") + "int" + str(bits) + "_t"
       for prefix in ("i", "u") for bits in (8, 16, 32, 64)},
}


def companion_type(binding, typ, *, table=None):
    """Keep a shared type or qualify an explicitly registered local name."""
    if typ in (None, "void", "unknown"):
        return typ
    table = table or load_table()
    registration = binding.get("native_types", {})
    if registration.get("format") != FORMAT:
        raise TypeTableError("Library help requires a readable native registration")
    qualifier, pointers, base = split_public_type(typ)
    if not base:
        return typ
    declarations = {row["name"]: row for row in registration.get("declarations", ())}
    if base in declarations:
        library = binding.get("library_path", "")
        if not re.fullmatch(r"[A-Za-z_]\w*(?:\\[A-Za-z_]\w*)*", library):
            raise TypeTableError("Local companion TYPE has no library scope: " + typ)
        return qualifier + pointers + library + "\\" + base
    if base not in table.by_name:
        raise TypeTableError("Companion TYPE has no shared or local declaration: " + typ)
    return typ


def companion_header(binding, *, table=None):
    table = table or load_table()
    return {"formals": [dict(field, type=companion_type(binding, field["type"], table=table))
                        for field in binding["data"]],
            "required": [],
            "return_type": companion_type(binding, binding.get("return"), table=table)}


def observation_type(typ, *, table=None):
    """Normalize known draft aliases without changing the value model."""
    table = table or load_table()
    array = typ.startswith("[]")
    base = typ[2:] if array else typ
    if base in LEGACY_OBSERVATION_C:
        row = table.lookup(LEGACY_OBSERVATION_C[base], "result")
        if row is None:
            raise TypeTableError("Observation scalar is absent from type settings: " + typ)
        base = row["lmxType"]
    row = table.by_name.get(base)
    if row is None or (row["binding"] != "bootstrap_scalar" and base not in {"_Bool", "native_bool"}):
        raise TypeTableError("Observation needs an explicit shared scalar type: " + typ)
    if array and base != "uint8_t":
        raise TypeTableError("Only a byte-array observation is supported: " + typ)
    return ("[]" if array else "") + base
