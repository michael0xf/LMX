"""Generate a module for an explicit subset of the retained LMX bindings."""

import argparse
import json
import re
import sys
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[4] / "docs/core_catalog"
sys.path.insert(0, str(CATALOG / "tools"))
import native_bindings as native
from build_adapter_drafts import binding_index


def method_name(row, key):
    path = row[key]
    prefix = row["package"]
    if key == "alias_path":
        prefix += "\\" + row["library"]
    if not path.startswith(prefix + "\\"):
        raise ValueError(f"{row['id']} unexpected {key}")
    return prefix.replace("\\", ".") + path[len(prefix):]


def check_signature(row, facts):
    """Only direct C int results and int formals, with no pointer conversion."""
    identity = row["id"]
    declaration = facts["Entries"][identity]
    symbol = row["native_symbol"]
    if (row["mode"] != "direct_scalar" or row["requirements"] or
            row["native_build_requirements"] or declaration.get("Requirements") or
            declaration.get("BuildRequirements") or row["native_aliases"]):
        raise ValueError(f"{identity} needs a different binding profile")
    if (not native.IDENT.fullmatch(symbol) or row["native_gate"] != "c." + symbol or
            facts["component"] != row["component"] or declaration["symbol"] != symbol or
            declaration["header"] != row["native_header"] or
            declaration["signature"] != row["source_signature"] or
            declaration["return_source"] != "int" or row["native_return_source"] != "int"):
        raise ValueError(f"{identity} incompatible native declaration")
    types = row["native_types"]
    if (row["return"] != "int" or types["return"]["lmx_type"] != "int" or
            native.backend_requirement(row, row["return"]) != "int"):
        raise ValueError(f"{identity} expected an int result")
    for field in row["data"]:
        name = field["name"]
        if (field["type"] != "int" or types["parameters"][name]["lmx_type"] != "int" or
                native.backend_requirement(row, field["type"], parameter_name=name) != "int"):
            raise ValueError(f"{identity} expected an int argument")
    count = len(row["data"])
    arg = r"int(?: [A-Za-z_][A-Za-z_0-9]*)?"
    arguments = " , ".join([arg] * count) if count else "void"
    actual = native.type_source(declaration["signature"])
    if count > 256 or count != len(types["parameters"]) or not re.fullmatch(
            rf"int {symbol} \( {arguments} \)", actual):
        raise ValueError(f"{identity} expected a fixed C int signature")


def generate(profile, index):
    ids = profile["entries"]
    if not isinstance(ids, list) or not 1 <= len(ids) <= 65536 or len(ids) != len(set(ids)):
        raise ValueError("expected a nonempty list of unique binding IDs")
    rows = []
    for identity in ids:
        if not re.fullmatch(r"capi_[a-f0-9]{16}", identity) or identity not in index["entries"]:
            raise ValueError(f"unknown or unavailable binding {identity}")
        row = index["entries"][identity]
        if row["id"] != identity or row["component"] != profile["component"]:
            raise ValueError(f"{identity} is outside the selected component")
        rows.append(row)
    sources = {row["native_facts"] for row in rows}
    if len(sources) != 1:
        raise ValueError("expected one native profile")
    facts = native.read_facts(CATALOG / sources.pop())
    for row in rows:
        check_signature(row, facts)

    source = ['#include "lmx_module.h"', '#include "lmx.h"', '#include <limits.h>',
              native.emit_header(facts, ids)]
    entries = []
    names = set()
    for i, row in enumerate(rows):
        name = method_name(row, "alias_path")
        standard = None
        if row.get("default_target_path") == row["body_path"]:
            standard = method_name(row, "default_path")
        for path in filter(None, (name, standard)):
            if path in names:
                raise ValueError(f"ambiguous module name {path}")
            names.add(path)
        count = len(row["data"])
        parameter_types = ", ".join(["int"] * count) or "void"
        arguments = ", ".join(f"(int)args[{j}]" for j in range(count))
        # A typed address assignment checks the implementation header too.
        source += [f"static int call_{i}(const long *args, long *out)", "{",
                   f"    int (*const invoke)({parameter_types}) = &{row['native_symbol']};",
                   "    if (!out) return LMX_ARGUMENT;"]
        if count:
            source += ["    if (!args) return LMX_ARGUMENT;",
                       f"    for (size_t j = 0; j < {count}; ++j)",
                       "        if (args[j] < INT_MIN || args[j] > INT_MAX) return LMX_RANGE;"]
        else:
            source.append("    (void)args;")
        source += [f"    *out = invoke({arguments});", "    return LMX_OK;", "}", ""]
        alias = json.dumps(standard) if standard else "NULL"
        entries.append(f'    {{"{row["id"]}", {json.dumps(name)}, {alias}, {count}, call_{i}}},')
    source += ["static const lmx_entry entries[] = {", *entries, "};",
               "static const lmx_module module = {",
               "    LMX_MODULE_ABI, sizeof entries / sizeof entries[0], entries", "};",
               "const lmx_module *lmx_module_v1(void) { return &module; }", ""]
    return "\n".join(source)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    args = parser.parse_args()
    try:
        settings = json.loads(args.profile.read_text(encoding="utf-8"))
        print(generate(settings, binding_index(CATALOG)), end="")
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.error(str(error))
