#!/usr/bin/env python3
"""Rebuild reviewable C ABI type rows and real LMX forwarding drafts.

This is a metadata/source generator, not an LMX compiler or runtime test.
"""
from itertools import groupby
from pathlib import Path
import json
import sys

from c_abi_types import BASE_TYPES, SCHEMA_VERSION

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "tools"))

from call_syntax import format_actuals
from native_type_table import TypeTableError, load_table
from lmx_declarations import single


def quote(value):
    return json.dumps(str(value), ensure_ascii=False)


def integer_adapters(table=None):
    # C contracts and bridge symbols stay fixed; LMX names come from settings.
    table = table or load_table()
    rows = [
        ("char", "char", ""), ("signed char", "schar", ""),
        ("unsigned char", "uchar", ""), ("short", "short", ""),
        ("unsigned short", "ushort", ""), ("int", "int", ""),
        ("unsigned int", "uint", ""), ("long", "long", ""),
        ("unsigned long", "ulong", ""), ("long long", "llong", ""),
        ("unsigned long long", "ullong", ""), ("_Bool", "bool", ""),
        ("size_t", "size", ""), ("ptrdiff_t", "ptrdiff", ""),
        ("intmax_t", "intmax", ""), ("uintmax_t", "uintmax", ""),
        ("wchar_t", "wchar", ""), ("wint_t", "wint", ""),
        ("sig_atomic_t", "sig_atomic", ""),
        ("intptr_t", "intptr", "INTPTR_MAX"),
        ("uintptr_t", "uintptr", "UINTPTR_MAX"),
    ]
    for bits in (8, 16, 32, 64):
        for unsigned in (False, True):
            prefix = "u" if unsigned else ""
            rows.append((f"{prefix}int{bits}_t", f"{'u' if unsigned else 'i'}{bits}",
                         f"{prefix.upper()}INT{bits}_MAX"))
            for speed in ("least", "fast"):
                name = f"{prefix}int_{speed}{bits}_t"
                rows.append((name, f"{prefix}{speed}{bits}", ""))
    mapped = []
    for c_type, suffix, optional in rows:
        parameter = table.lookup(c_type, "parameter")
        result = table.lookup(c_type, "result")
        if parameter is None or result is None or parameter["lmxType"] != result["lmxType"]:
            raise TypeTableError("ABI converter needs one shared input/result TYPE: " + c_type)
        mapped.append((c_type, parameter["lmxType"], suffix, optional))
    return mapped


def call(symbol, *values):
    return symbol + "(" + format_actuals(values) + ")"


def declarations(fields, *, published=False):
    """Keep the original field order and share a head only within a run."""
    for head, run in groupby(fields, key=lambda field: field[0]):
        entries = list(run)
        assignments = [name + " := " + value for _, name, value in entries]
        if len(entries) == 1 or published:
            for _, name, value in entries:
                yield "            " + single(name, head, value)
        else:
            yield "            " + head + ":"
            for assignment in assignments:
                yield "                " + assignment


def adapter_text(c_type, lmx_type, suffix, optional):
    symbol_read = "lmx_abi_parse_" + suffix if suffix in ("intmax", "uintmax") else "lmx_abi_read_" + suffix
    symbol_write = "lmx_abi_format_" + suffix if suffix in ("intmax", "uintmax") else "lmx_abi_write_" + suffix
    title = "".join(part[:1].upper() + part[1:] for part in suffix.split("_"))
    lines = [
        "L2:",
        "    include: " + quote("abi_value_bridge.h"),
        "    include: " + quote("<stdlib.h>"),
        "    BridgeAbi" + title + "Read:",
        "        source :@BridgeAbi\\Integer",
        "        return: " + lmx_type,
        "        read:",
        "            throws: BridgeAbiError",
        "            text :[]char source\\decimal",
        "            fields :@ sys\\descriptor(text)",
        "            bytes :@char (cast: (@char) (fields\\storage)@)",
        *declarations([(lmx_type, "value", "0"),
                       ("int", "status", call("c." + symbol_read, "bytes", "length(text)", "(@value)"))]),
        "            if: status != 0",
        "                throw: " + call("BridgeAbiError", "status", quote("Integer does not fit " + c_type)),
        "            return: value",
        "    ---",
        "    BridgeAbi" + title + "Write:",
        "        value :" + lmx_type,
        "        return: @BridgeAbi\\Integer",
        "        write:",
        "            throws: BridgeAbiError",
        "            capacity :size_t c.lmx_abi_integer_text_capacity()",
        "            if: capacity = 0",
        "                throw: " + call("BridgeAbiError", "3", quote("Integer text capacity overflow")),
        "            bytes :@char (cast: (@char) c.malloc(capacity))",
        "            if: bytes = 0",
        "                throw: " + call("BridgeAbiError", "1", quote("Integer text allocation failed")),
        "            finally:",
        "                c.free(bytes)",
        "            written :size_t 0",
        "            status :int " + call("c." + symbol_write, "value", "bytes", "capacity", "(@written)"),
        "            if: status != 0",
        "                throw: " + call("BridgeAbiError", "status", quote("Integer text conversion failed")),
        "            text :@ ([]char: [])",
        "            " + call("sys\\resize", "text", "written"),
        "            i :size_t 0",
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
             "BridgeAbiRegistry:", "    schemaVersion :int " + str(SCHEMA_VERSION),
             "    Types:"]
    for i, row in enumerate(registry["types"]):
        lines.append("        type_" + str(i).zfill(3) + ":")
        fields = []
        for key, value in row.items():
            if isinstance(value, bool):
                fields.append(("int", key, str(int(value))))
            else:
                fields.append(("[]char", key, quote("; ".join(value) if isinstance(value, list) else value)))
        lines.extend(declarations(fields, published=True))
    lines += ["    ---", "    IntegerAdapters:", "        case:"]
    for row in adapters:
        lines.append("            " + row["converter_suffix"] + ":")
        lines.extend("    " + line for line in declarations((("[]char", key, quote("" if value is None else value))
                                   for key, value in row.items()), published=True))
    (ROOT / "abi_registry.lmx").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"types": len(BASE_TYPES), "integer_adapters": len(adapters), "lmx_methods": 2 * len(adapters)}))


if __name__ == "__main__":
    main()
