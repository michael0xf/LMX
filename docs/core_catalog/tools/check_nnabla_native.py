#!/usr/bin/env python3
"""Compile exact NNabla public prototypes against the selected native archive.

Every admitted LMX gate has a corresponding typed C function pointer in this
probe. The probe links them all but does not execute every neural operation.
Production LMX execution and BridgeLower admission are not exercised here.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import os
import build_c_catalog as catalog


def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--project", type=Path, required=True)
    ap.add_argument("--archive", type=Path, required=True)
    ap.add_argument("--include", type=Path, action="append", required=True)
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--report", type=Path, required=True)
    args = ap.parse_args()
    project, work = args.project.resolve(), args.work.resolve()
    root = project / "docs/core_catalog"
    components, _ = catalog.read_catalog(root, "nnabla_c_runtime:nnabla_c_runtime")
    entries = [components[0].decode_entry(eid, row)[0] for eid, row in components[0].entries.items()]
    selected = [e for e in entries if catalog.is_callable(e)]
    work.mkdir(parents=True, exist_ok=True)
    headers = sorted({e["canonical_header"] for e in selected})
    lines = ['/* Generated from exact canonical LMX declarations. */', '#include <stdio.h>', '#include <string.h>']
    lines += ['#include "' + h + '"' for h in headers]
    for number, e in enumerate(selected):
        if e.get("unresolved"):
            raise ValueError("Unresolved selected declaration: " + e["name"])
        if not e.get("parameters") and "( void )" not in e["signature"] and "(void)" not in e["signature"]:
            raise ValueError("Not a full selected prototype: " + e["name"])
        params = ", ".join(p["declaration"] for p in e.get("parameters", [])) or "void"
        ret = e["return_type"]
        lines.append("static " + ret + " (*volatile lmx_probe_" + str(number) + ")(" + params + ") = " + e["abi_symbol"] + ";")
    lines += ["int main(void) {", "    int missing = 0;"]
    lines += ["    missing += lmx_probe_" + str(n) + " == 0;" for n in range(len(selected))]
    lines += [
        "    missing += strcmp(rt_nnabla_version(), NN_NNABLA_VERSION) != 0;",
        "    missing += strcmp(rt_c_runtime_version(), NN_C_RUNTIME_VERSION) != 0;",
        "    missing += rt_nnb_version() != NN_BINARY_FORMAT_VERSION;",
        '    printf("api_level=%d\\nnnb_minimum=%d\\nnnb_version=%d\\n", NN_API_LEVEL, NN_BINARY_FORMAT_MINIMUM_VERSION, NN_BINARY_FORMAT_VERSION);',
        '    printf("nnabla_version=%s\\nruntime_version=%s\\nrevision=%s\\n", rt_nnabla_version(), rt_c_runtime_version(), rt_nnb_revision());',
        "    return missing != 0;", "}", ""]
    source = work / "nnabla_public_prototypes.c"; source.write_text("\n".join(lines))
    binary = work / "nnabla_public_prototypes"
    command = shlex.split(os.environ.get("CC", "cc")) + ["-std=c99", "-pedantic-errors", "-Werror=incompatible-pointer-types", "-Werror=implicit-function-declaration"]
    for include in args.include: command += ["-I", str(include.resolve())]
    command += [str(source), str(args.archive.resolve()), "-lm", "-o", str(binary)]
    build = subprocess.run(command, capture_output=True, text=True)
    (work / "compile.log").write_text(build.stdout + build.stderr)
    if build.returncode: raise RuntimeError("Native prototype probe failed: " + build.stderr[-8000:])
    run = subprocess.run([str(binary)], capture_output=True, text=True)
    if run.returncode: raise RuntimeError("Native symbol address probe failed: " + run.stderr)
    versions = dict(line.split("=", 1) for line in run.stdout.splitlines() if "=" in line)
    for name in ("api_level", "nnb_minimum", "nnb_version"):
        versions[name] = int(versions[name])
    if versions["revision"] != "API_LEVEL_" + str(versions["api_level"]):
        raise ValueError("Runtime revision accessor disagrees with compiled API level")
    report = {"schema_version": 1, "status": "PASS", "component": components[0].cid,
        "commit": components[0].info["commit"], "typed_public_functions": len(selected),
        "excluded_metadata_records": len(entries) - len(selected), "native_archive_sha256": sha(args.archive),
        "catalog_sha256": sha(root / "bindings/source/catalog/nnabla_c_runtime_nnabla_c_runtime.lmx"),
        "probe_source_sha256": sha(source), "compiler": subprocess.check_output(command[:1] + ["--version"], text=True).splitlines()[0],
        "checks": ["C99 exact function pointer type assignment", "all admitted symbols linked together", "all typed function addresses non-null", "runtime version accessors agree with selected public header macros"],
        "selected_versions": versions,
        "operation_behavior": "VERSION_ACCESSORS_RUN; NEURAL_OPERATORS_NOT_EXERCISED_BY_THIS_PROBE", "lmx_runtime": "NOT_RUN",
        "limits": ["This is native declaration/link validation, not a production LMX bridge test", "Kernel behavior and lifetime are covered only by separately listed component tests"]}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__": main()
