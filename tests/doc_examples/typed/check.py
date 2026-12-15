#!/usr/bin/env python3
"""Check C interfaces directly from the DATA in bindings/typed/*.lm2.

Run with Python 3 and GCC. --local-curl links libcurl for a file:// transfer.
--apr-config DIR expects configured apr/include and apr-util/include under DIR.
"""
import argparse
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
VENDOR = ROOT / "third_party/lmx_c99_compact/vendor"
CATALOG = ROOT / "docs/core_catalog"
TYPED = CATALOG / "bindings/typed"
sys.path.insert(0, str(CATALOG / "tools"))
from native_type_table import is_array_borrow, load_table, split_public_type
from typed_adapters import load_adapters


def declarations(adapters):
    names = {"": "void"}
    names.update({key: row["cType"] for key, row in load_table().by_name.items()})
    for file in sorted({row["file"] for row in adapters}):
        source = (TYPED / file).read_text(encoding="utf-8")
        local = dict(re.findall(
            r'^\s*\[\]char:\n +lmxType := "(\w+)"\n +cType := "([^"]+)"$', source, re.M))

        def ctype(name):
            qualifier, constructors, base = split_public_type(name)
            value = local[base] if base in local else names[base]
            if is_array_borrow(name):
                # These reviewed typed adapters borrow a rank-one Array and
                # pass sys\storage to the C function. Its native argument is
                # an element pointer, never an Array descriptor address.
                if not constructors.startswith("@[]"):
                    raise ValueError("Review the exact C shape of typed Array " + name)
                constructors = "@" + constructors[len("@[]"):]
            if not re.fullmatch(r"@*", constructors):
                raise ValueError("Review the C representation of typed TYPE " + name)
            # Composed public forms are not reverse C lookup keys: different
            # C qualifiers and bounds can have the same public spelling.
            return ("const " if qualifier else "") + value + "*" * len(constructors)

        for row in adapters:
            if row["file"] != file:
                continue
            result = ctype(row["return"])
            target = row["target"]
            args = [(ctype(arg["type"]), arg["name"]) for arg in row["data"]]
            if "selector" in row:
                # curl's variadic entry points require real calls with constant selectors.
                name = row["path"].split("\\")[-1]
                formals = ", ".join(t + " " + n for t, n in args)
                actuals = (args[0][1], row["selector"], args[1][1])
                yield f"{result} lmx_{name}({formals}) {{ return {target}({', '.join(actuals)}); }}"
            else:
                # Assignment to a function pointer checks the exact prototype, including
                # const, callback signatures and every level of indirection.
                types = ", ".join(t for t, _ in args) or "void"
                yield f"{result} (*const check_{target})({types}) = {target};"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apr-config", type=Path)
    parser.add_argument("--local-curl", action="store_true")
    opts = parser.parse_args()
    rows = list(load_adapters(CATALOG).values())
    if len(rows) != 69 or sum("selector" in row for row in rows) != 52:
        raise ValueError("Review coverage of typed adapters")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        cc = ["gcc", "-std=c99", "-Werror", "-Wall", "-Wextra", "-O2", f"-I{TYPED}"]
        for part in ("curl/include", "cares/include", "libssh2/include", "cute_headers", "mbedtls/include"):
            cc.append(f"-I{VENDOR / part}")
        headers = ["curl/curl.h", "ares.h", "libssh2.h", "cute_sync_prototypes.h", "session_id.h", "roots.h"]
        if opts.apr_config:
            headers.append("apr_ldap.h")
            for name in ("apr", "apr-util"):
                cc += [f"-I{opts.apr_config / name}/include", f"-I{VENDOR / name}/include"]
        else:
            rows = [row for row in rows if not row["target"].startswith("apr_ldap_")]
            print("Skipping LDAP prototypes. Supply --apr-config for an APR-util build with LDAP.")
        code = ["#define _GNU_SOURCE", "#define CURL_DISABLE_DEPRECATION", "#define CARES_NO_DEPRECATED"]
        code += [f"#include <{h}>" for h in headers]
        code += ["#ifndef CURLINC_TYPECHECK_GCC_H", '#error "libcurl type checks are disabled"', "#endif"]
        code += list(declarations(rows))
        # Compile through object generation. Syntax-only checks miss libcurl's warning attributes.
        probe = tmp / "interfaces.c"
        probe.write_text("\n".join(code) + "\n", encoding="utf-8")
        subprocess.run([*cc, "-c", probe, "-o", tmp / "interfaces.o"], check=True)
        print(f"Checked {len(rows)} adapter interfaces against C headers", flush=True)
        for name in ("test_session_id", "test_roots"):
            subprocess.run([*cc, HERE / (name + ".c"), "-lm", "-o", tmp / name], check=True)
            subprocess.run([tmp / name], check=True)
        if opts.local_curl:
            sample = tmp / "sample"
            sample.write_bytes(bytes(range(256)) * 16)
            curl = tmp / "curl_calls.h"
            wrappers = declarations([row for row in rows if "selector" in row])
            curl.write_text("#define CURL_DISABLE_DEPRECATION\n#include <curl/curl.h>\n"
                            + "\n".join(wrappers) + "\n", encoding="utf-8")
            subprocess.run([*cc, "-include", curl, HERE / "test_curl.c", "-lcurl", "-o", tmp / "curl"], check=True)
            subprocess.run([tmp / "curl", sample.as_uri()], check=True)


if __name__ == "__main__":
    main()
