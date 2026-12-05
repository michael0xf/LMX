#!/usr/bin/env python3
"""Rebuild reviewable C ABI type rows and real LMX forwarding drafts.

This is a metadata/source generator, not an LMX compiler or runtime test.
"""
from pathlib import Path
import json

from c_abi_types import BASE_TYPES, SCHEMA_VERSION

ROOT = Path(__file__).resolve().parent


def quote(value):
    return json.dumps(str(value), ensure_ascii=False)


def integer_adapters():
    # native C spelling, LMX/L2 spelling, converter suffix, optional macro.
    rows = [
        ("char", "char", "char", ""), ("signed char", "schar", "schar", ""),
        ("unsigned char", "uchar", "uchar", ""), ("short", "short", "short", ""),
        ("unsigned short", "ushort", "ushort", ""), ("int", "int", "int", ""),
        ("unsigned int", "unsigned", "uint", ""), ("long", "long", "long", ""),
        ("unsigned long", "ulong", "ulong", ""), ("long long", "llong", "llong", ""),
        ("unsigned long long", "ullong", "ullong", ""), ("_Bool", "_Bool", "bool", ""),
        ("size_t", "size_t", "size", ""), ("ptrdiff_t", "c.ptrdiff_t", "ptrdiff", ""),
        ("intmax_t", "c.intmax_t", "intmax", ""), ("uintmax_t", "c.uintmax_t", "uintmax", ""),
        ("wchar_t", "c.wchar_t", "wchar", ""), ("wint_t", "c.wint_t", "wint", ""),
        ("sig_atomic_t", "c.sig_atomic_t", "sig_atomic", ""),
        ("intptr_t", "c.intptr_t", "intptr", "INTPTR_MAX"),
        ("uintptr_t", "c.uintptr_t", "uintptr", "UINTPTR_MAX"),
    ]
    for bits in (8, 16, 32, 64):
        for unsigned in (False, True):
            prefix = "u" if unsigned else ""
            rows.append((f"{prefix}int{bits}_t", f"{'u' if unsigned else 'i'}{bits}",
                         f"{'u' if unsigned else 'i'}{bits}", f"{prefix.upper()}INT{bits}_MAX"))
            for speed in ("least", "fast"):
                name = f"{prefix}int_{speed}{bits}_t"
                rows.append((name, "c." + name, f"{prefix}{speed}{bits}", ""))
    return rows


def adapter_text(c_type, lmx_type, suffix, optional):
    symbol_read = "lmx_abi_parse_" + suffix if suffix in ("intmax", "uintmax") else "lmx_abi_read_" + suffix
    symbol_write = "lmx_abi_format_" + suffix if suffix in ("intmax", "uintmax") else "lmx_abi_write_" + suffix
    title = "".join(part[:1].upper() + part[1:] for part in suffix.split("_"))
    lines = [
        "# DRAFT; actual typed C99 converter exists in ../abi_value_bridge.c.",
        "# Native type: " + c_type + "; LMX runtime execution: NOT_RUN.",
        "# Load only after target admission" + (" and presence of " + optional if optional else "") + ".",
        "# All native pointers/temporaries stay in this synchronous L2 activation.",
        "L2:",
        "    include: " + quote('"abi_value_bridge.h"'),
        "    include: " + quote("<stdlib.h>"),
        "    BridgeAbi" + title + "Read:",
        "        @BridgeAbi\\Integer: source",
        "        return: " + lmx_type,
        "        read:",
        "            throws: BridgeAbiError",
        "            []char: text source\\decimal",
        "            @: fields sys\\descriptor(text)",
        "            @char: bytes (cast: (@char) \\(fields\\storage))",
        "            " + lmx_type + ": value 0",
        "            int: status c." + symbol_read + "(bytes; length(text); (@value))",
        "            if: status != 0",
        "                throw: BridgeAbiError(status; " + quote("Integer does not fit " + c_type) + ")",
        "            return: value",
        "    ---",
        "    BridgeAbi" + title + "Write:",
        "        " + lmx_type + ": value",
        "        return: @BridgeAbi\\Integer",
        "        write:",
        "            throws: BridgeAbiError",
        "            size_t: capacity c.lmx_abi_integer_text_capacity()",
        "            if: capacity = 0",
        "                throw: BridgeAbiError(3; \"Integer text capacity overflow\")",
        "            @char: bytes (cast: (@char) c.malloc(capacity))",
        "            if: bytes = 0",
        "                throw: BridgeAbiError(1; \"Integer text allocation failed\")",
        "            finally:",
        "                c.free(bytes)",
        "            size_t: written 0",
        "            int: status c." + symbol_write + "(value; bytes; capacity; (@written))",
        "            if: status != 0",
        "                throw: BridgeAbiError(status; \"Integer text conversion failed\")",
        "            @: text ([]char: [])",
        "            sys\\resize(text; written)",
        "            size_t: i 0",
        "            while: i < written",
        "                text[i] := bytes[i]",
        "                i += 1",
        "            return: BridgeAbiIntegerMake\\make(text)",
        "    ---",
        "    BridgeAbi" + title + "ReadSignature :: BridgeAbi" + title + "Read",
        "    BridgeAbi" + title + "WriteSignature :: BridgeAbi" + title + "Write",
        "",
    ]
    return "\n".join(line[4:] if line.startswith("    ") else line for line in lines if line != "L2:")


def main():
    output = ROOT / "native_adapters"
    output.mkdir(exist_ok=True)
    for old in output.glob("abi_*.lmx"):
        old.unlink()
    adapters = []
    for c_type, lmx_type, suffix, optional in integer_adapters():
        name = f"abi_{suffix}.lm2"
        (output / name).write_text(adapter_text(c_type, lmx_type, suffix, optional), encoding="utf-8")
        adapters.append({"c_type": c_type, "lmx_native_type": lmx_type, "converter_suffix": suffix,
                         "capability_macro": optional or None, "file": "native_adapters/" + name,
                         "native_status": "C99_REFERENCE", "lmx_status": "NOT_RUN"})
    registry = {"schema_version": SCHEMA_VERSION,
                "purpose": "review metadata; not numeric TypeRef registration",
                "types": [BASE_TYPES[k] for k in sorted(BASE_TYPES)], "integer_adapters": adapters}
    (ROOT / "abi_registry.json").write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Generated review projection of c_abi_types.py; ordinary LMX DATA.",
             "# Entry names are metadata keys, not TypeRef or native representation codes.",
             "BridgeAbiRegistry:", "    int: schemaVersion " + str(SCHEMA_VERSION),
             "    Types:"]
    for i, row in enumerate(registry["types"]):
        lines.append("        type_" + str(i).zfill(3) + ":")
        for key, value in row.items():
            if isinstance(value, bool):
                lines.append("            int: " + key + " " + str(int(value)))
            elif isinstance(value, list):
                lines.append("            []char: " + key + " " + quote("; ".join(value)))
            else:
                lines.append("            []char: " + key + " " + quote(value))
    lines += ["    ---", "    IntegerAdapters:"]
    for row in adapters:
        lines.append("        " + row["converter_suffix"] + ":")
        for key, value in row.items():
            lines.append("            []char: " + key + " " + quote("" if value is None else value))
    (ROOT / "abi_registry.lmx").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"types": len(BASE_TYPES), "integer_adapters": len(adapters), "lmx_methods": 2 * len(adapters)}))


if __name__ == "__main__":
    main()
