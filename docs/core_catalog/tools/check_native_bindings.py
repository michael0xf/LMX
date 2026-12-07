#!/usr/bin/env python3
"""Addressed C declaration probes for selected generated native bindings.

All C output is generated from bindings/native LMX facts and the binding DATA
projection under build2/. No LMX method runs and no library is linked. The
positive checks compare exact function-pointer types to actual header symbols;
negative checks deliberately change constness, array indirection, callback
indirection or aggregate passing, and must be rejected by the C compiler.
"""
from __future__ import annotations

import argparse
import copy
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

import native_bindings as native


CASES = (
    ("readonly_genann", "genann_act_linear", "genann", 0, "@c.genann", ()),
    ("callback_value", "json_set_alloc_funcs", "jansson", 0, "@c.json_malloc_t", ()),
    ("callback_cell", "json_get_alloc_funcs", "jansson", 0, "c.json_malloc_t", ()),
    ("function_typedef", "vterm_output_set_callback", "libvterm", 1, "@@c.VTermOutputCallback", ()),
    ("array_typedef", "glm_mat4_copy", "cglm", 0, "@@float", ()),
    ("aggregate_value", "ZSTD_CCtxParams_init_advanced", "zstd", 1, "@c.ZSTD_parameters", ("-DZSTD_STATIC_LINKING_ONLY=1",)),
    ("yaml_export_return", "yaml_parser_initialize", "libyaml", 0, "@@c.yaml_parser_t", ()),
)


def c_type(requirement):
    if requirement is None:
        return "void"
    stars = len(requirement) - len(requirement.lstrip("@"))
    base = requirement[stars:]
    if base.startswith("c."):
        base = base[2:]
    if not base:
        base = "void"
    if not native.IDENT.fullmatch(base):
        raise ValueError("probe requires a named native type: " + requirement)
    return base + " *" * stars


def signature_source(record, header, data=None):
    fields = record["data"] if data is None else data
    arguments = ", ".join(c_type(native.backend_requirement(record, f["type"], parameter_name=f["name"]))
                          for f in fields) or "void"
    return ('#include "' + header + '"\n'
            + "typedef " + c_type(native.backend_requirement(record, record["return"])) + " (*lmx_probe_signature)(" + arguments + ");\n"
            + "lmx_probe_signature lmx_probe_target = &" + record["native_symbol"] + ";\n")


def run_compiler(cc, source, includes, flags):
    command = [cc, "-std=c99", "-Wall", "-Wextra", "-Werror=incompatible-pointer-types",
               "-Werror=implicit-function-declaration", "-fsyntax-only", *flags]
    command += [arg for directory in includes for arg in ("-I", str(directory))]
    command.append(str(source))
    result = subprocess.run(command, capture_output=True, text=True, timeout=60)
    return {"command": command, "exit_code": result.returncode,
            "stdout": result.stdout, "stderr": result.stderr,
            "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest()}


def jansson_configuration(project, output, cc):
    source = project / "third_party/lmx_c99_compact/vendor/jansson"
    destination = output / "jansson-config"
    cmake = shutil.which("cmake")
    if not cmake:
        header = source / "android/jansson_config.h"
        if not header.is_file():
            raise RuntimeError("CMake and the pinned upstream Jansson header configuration are unavailable")
        log = {"action": "selected pinned upstream public-header profile",
               "configuration": str(header), "sha256": hashlib.sha256(header.read_bytes()).hexdigest(),
               "reason": "CMake is unavailable; no host library configuration was generated",
               "scope": "callback typedef declarations only; not Android execution or host library ABI acceptance"}
        (output / "jansson-config.json").write_text(json.dumps(log, indent=2) + "\n", encoding="utf-8")
        return header.parent
    command = [cmake, "-S", str(source), "-B", str(destination),
               "-DCMAKE_C_COMPILER=" + cc, "-DJANSSON_BUILD_DOCS=OFF",
               "-DJANSSON_WITHOUT_TESTS=ON", "-DJANSSON_EXAMPLES=OFF"]
    result = subprocess.run(command, capture_output=True, text=True, timeout=120)
    log = {"command": command, "exit_code": result.returncode,
           "stdout": result.stdout, "stderr": result.stderr,
           "action": "upstream configuration only; no library build"}
    (output / "jansson-config.json").write_text(json.dumps(log, indent=2) + "\n", encoding="utf-8")
    if result.returncode:
        raise RuntimeError("upstream Jansson configuration failed; see jansson-config.json")
    headers = list(destination.rglob("jansson_config.h"))
    if len(headers) != 1:
        raise RuntimeError("upstream configuration did not produce one public Jansson configuration header")
    return headers[0].parent


def run(root, output, cc):
    root, output = root.resolve(), output.resolve()
    project = root.parents[1]
    if "build2" not in output.parts:
        raise ValueError("generated probe output belongs to build2/")
    output.mkdir(parents=True, exist_ok=True)
    index = json.loads(gzip.decompress((root / "bindings/index.json.gz").read_bytes()))
    entries = index["entries"]
    if index.get("format") != "lmx.native-bindings.v2":
        raise ValueError("generate the native binding projection first")
    vendor = project / "third_party/lmx_c99_compact/vendor"
    configured = jansson_configuration(project, output, cc)
    includes = {"genann": [vendor / "genann"],
                "jansson": [vendor / "jansson/src", configured],
                "libvterm": [vendor / "libvterm/include"],
                "cglm": [vendor / "cglm/include"],
                "libyaml": [vendor / "libyaml/include"],
                "zstd": [vendor / "zstd/lib"]}
    results = []
    for name, symbol, library, position, changed_type, flags in CASES:
        matches = [row for row in entries.values() if row["symbol"] == symbol and row["library"] == library]
        if len(matches) != 1:
            raise ValueError("probe needs one fixed native source: " + symbol)
        record = matches[0]
        directory = output / name
        directory.mkdir(exist_ok=True)
        facts = native.read_facts(root / record["native_facts"])
        header = directory / "native.h"
        header.write_text(native.emit_header(facts, [record["id"]]), encoding="utf-8")
        positive = directory / "positive.c"
        positive.write_text(signature_source(record, header.name), encoding="utf-8")
        changed = copy.deepcopy(record["data"])
        changed[position]["type"] = changed_type
        negative = directory / "negative.c"
        negative.write_text(signature_source(record, header.name, changed), encoding="utf-8")
        actual = run_compiler(cc, positive, includes[library], flags)
        rejected = run_compiler(cc, negative, includes[library], flags)
        results.append({"case": name, "entry_id": record["id"], "native_symbol": record["native_symbol"],
                        "source": record["source"], "conditions": record["conditions"], "flags": list(flags),
                        "header_sha256": hashlib.sha256(header.read_bytes()).hexdigest(),
                        "positive": actual, "negative": rejected,
                        "pass": actual["exit_code"] == 0 and rejected["exit_code"] != 0
                                and "incompatible" in rejected["stderr"]})
        if name == "function_typedef":
            # C's function-typedef parameter adjustment is different from
            # taking the address of a cell storing a function-pointer typedef.
            function_abi = {"callback_shape": {"slot_kind": "direct_callback_value",
                                               "contracts": [{"pointer_depth": 0}]}}
            required, _ = native.type_requirement("VTermOutputCallback", "probe", parameter=True, abi=function_abi)
            adjusted = copy.deepcopy(record["data"])
            adjusted[position]["type"] = required
            source = directory / "adjusted-function-typedef.c"
            source.write_text(signature_source(record, header.name, adjusted), encoding="utf-8")
            result = run_compiler(cc, source, includes[library], flags)
            results.append({"case": "function_typedef_parameter_adjustment", "requirement": required,
                            "positive": result, "pass": required == "@c.VTermOutputCallback" and result["exit_code"] == 0})
    # Exercise the declaration emitter's raw multidimensional parameter array
    # adjustment, separately from cglm's array typedef parameter adjustment.
    record = {"id": "array_adjustment", "native_symbol": "array_probe", "native_header": "stddef.h",
              "source_signature": "", "source": {"path": "native declaration probe", "line": 1},
              "availability": "declaration fixture", "native_status": "SYNTAX_PROBE_ONLY",
              "conditions": [], "targets": [], "native_aliases": [
                  {"name": "lmx_array_argument", "source": "float [ 3 ] [ 4 ]", "role": "parameter"},
                  {"name": "lmx_array_pointer", "source": "float ( * ) [ 4 ]", "role": "result"},
                  {"name": "lmx_double_pointer", "source": "float * *", "role": "result"}]}
    fixture = output / "array-declarations.lmx"
    fixture.write_text(native.facts_text("probe", [record]), encoding="utf-8")
    header = output / "array-native.h"
    header.write_text(native.emit_header(native.read_facts(fixture), [record["id"]]), encoding="utf-8")
    positive = output / "array-positive.c"
    negative = output / "array-negative.c"
    positive.write_text('#include "array-native.h"\nlmx_array_pointer result = (lmx_array_argument)0;\n', encoding="utf-8")
    negative.write_text('#include "array-native.h"\nlmx_double_pointer result = (lmx_array_argument)0;\n', encoding="utf-8")
    actual, rejected = run_compiler(cc, positive, [], []), run_compiler(cc, negative, [], [])
    results.append({"case": "raw_array_parameter_adjustment", "positive": actual, "negative": rejected,
                    "pass": actual["exit_code"] == 0 and rejected["exit_code"] != 0 and "incompatible" in rejected["stderr"]})
    version = subprocess.run([cc, "--version"], capture_output=True, text=True, timeout=10).stdout.splitlines()[0]
    report = {"status": "NATIVE_DECLARATION_PROBES_PASS" if all(r["pass"] for r in results) else "FAIL",
              "mode": "selected C header/type checks; no link or LMX execution", "compiler": version,
              "jansson_header_profile": json.loads((output / "jansson-config.json").read_text(encoding="utf-8")),
              "cases": results, "runtime": "NOT_RUN", "whole_collection_ABI": "NOT_ESTABLISHED"}
    (output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--cc", default="cc")
    args = parser.parse_args()
    compiler = shutil.which(args.cc)
    if not compiler:
        parser.error("C compiler is not available: " + args.cc)
    report = run(args.catalog_root, args.output_dir, compiler)
    print(json.dumps({"status": report["status"], "cases": len(report["cases"]),
                      "failed": [r["case"] for r in report["cases"] if not r["pass"]]}))
    raise SystemExit(report["status"] != "NATIVE_DECLARATION_PROBES_PASS")


if __name__ == "__main__":
    main()
