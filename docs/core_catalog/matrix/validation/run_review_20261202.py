#!/usr/bin/env python3
"""Compile focused current-source probes without changing third_party.

This runner does not reuse the 2026-11-28 receipt as current evidence. It records
the exact current source hashes and executes only the listed native cases.
It is not a production LMX parser, C-shim bridge, or full CMake build.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collection", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cc", default="cc")
    args = parser.parse_args()
    collection, output = args.collection.resolve(), args.output.resolve()
    here = Path(__file__).resolve().parent
    if collection == output or collection in output.parents or here == output or here in output.parents:
        parser.error("output must be outside collection and validation sources")
    compiler = shutil.which(args.cc)
    if not compiler:
        parser.error("C compiler not found")
    output.mkdir(parents=True, exist_ok=True)
    vendor = collection / "vendor"
    generated = output / "generated"
    commands = []

    def run(command: list[str], log: str) -> str:
        commands.append(command)
        result = subprocess.run(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (output / log).write_text(result.stdout)
        if result.returncode:
            raise RuntimeError(f"{log}: exit {result.returncode}\n{result.stdout}")
        return result.stdout

    run([sys.executable, str(collection / "extensions/acoustic/cmake/build_views.py"),
         str(vendor), str(generated / "acoustic")], "acoustic_view.log")
    template = vendor / "liquid_dsp/cmake/liquid.config.h.in"
    config = {"PROJECT_COPYRIGHT": "upstream liquid-dsp", "PROJECT_LICENSE": "MIT",
              "BUILD_ENV": "2026-12-02 selected-source review", "CMAKE_BUILD_TYPE": "Debug",
              "CMAKE_SYSTEM_NAME": "Linux", "CMAKE_SYSTEM_PROCESSOR": "host",
              "ENABLE_LOGGING": "1", "LIQUID_LOG_LEVEL_COMPILE": "0", "ENABLE_COLOR": "0"}
    text = re.sub(r"@([A-Za-z0-9_]+)@",
                  lambda m: config.get(m[1], "0" if m[1].startswith("BUILD_") else ""),
                  template.read_text())
    (generated / "acoustic/liquid_include/liquid.config.h").write_text(text)
    flags = ["-std=c99", "-pedantic-errors", "-O0", "-g", "-ffp-contract=off"]
    numerical_sources = [here / "matrix_review_20261202.c"] + [
        vendor / "liquid_dsp/src/matrix/src" / name for name in ["matrix.c", "matrixcf.c"]
    ] + [vendor / "liquid_dsp/src/core/src/error.c", generated / "acoustic/liquid/logging.c"] + [
        vendor / "cminpack/src" / name for name in ["qrfac.c", "qform.c", "qrsolv.c", "enorm.c", "dpmpar.c"]
    ] + [vendor / "klib/keigen.c"]
    includes = [generated / "acoustic/liquid_include", vendor / "liquid_dsp/include",
                vendor / "cminpack/include", vendor / "cminpack/src", vendor / "klib"]
    defines = ["_XOPEN_SOURCE=700", "LIQUID_LOGGING_ENABLE=1", "LIQUID_LOG_LEVEL_COMPILE=0", "CMINPACK_NO_DLL"]
    executable = output / "matrix_review_20261202"
    run([compiler] + flags + ["-D"+d for d in defines] + ["-I"+str(p) for p in includes]
        + [str(p) for p in numerical_sources] + ["-lm", "-o", str(executable)], "matrix_compile.log")
    raw = run([str(executable)], "matrix_output.log")

    # These exact utility overrides are selected by NNablaView.cmake; BatchMatmul
    # itself has no override. The namespace include matches the generated view.
    nnabla = collection / "extensions/nnabla_c_runtime"
    nn_vendor = vendor / "nnabla_c_runtime"
    nn_sources = [here / "nnabla_matrix_review_20261202.c",
                  nn_vendor / "src/functions/implements/math/batch_matmul.c",
                  nn_vendor / "src/functions/utilities/list.c",
                  nnabla / "compat/src/functions/utilities/accessor.c",
                  nnabla / "compat/src/functions/utilities/shape.c"]
    nn_includes = [nn_vendor / "include", nn_vendor / "src/functions/utilities", nnabla / "include"]
    nn_executable = output / "nnabla_matrix_review_20261202"
    run([compiler] + flags + ["-DLMX_NNABLA_INTERNAL_NAMES=1", "-include", str(nnabla / "include/lmx_nnabla_symbols.h")]
        + ["-I"+str(p) for p in nn_includes] + [str(p) for p in nn_sources]
        + ["-lm", "-o", str(nn_executable)], "nnabla_compile.log")
    raw += run([str(nn_executable)], "nnabla_output.log")
    cases = [json.loads(line) for line in raw.splitlines() if line.startswith("{")]
    if len(cases) != 12 or not all(case.get("pass") is True for case in cases):
        raise RuntimeError("expected twelve successful behavior/counterexample checks")
    reviewed = numerical_sources + nn_sources + [
        template, Path(__file__).resolve(), collection / "SOURCES.json",
        collection / "extensions/acoustic/CMakeLists.txt",
        collection / "extensions/acoustic/cmake/build_views.py",
        nnabla / "CMakeLists.txt", nnabla / "cmake/NNablaView.cmake",
        nnabla / "include/lmx_nnabla_symbols.h"]
    def source_name(path: Path) -> str:
        if collection in path.parents:
            return "third_party/lmx_c99_compact/" + path.relative_to(collection).as_posix()
        if here in path.parents:
            return "docs/core_catalog/matrix/validation/" + path.relative_to(here).as_posix()
        return "generated/" + path.relative_to(generated).as_posix()
    report = {
        "schema_version": 1, "date": "2026-12-02", "status": "PASS",
        "kind": "selected_source_native_probe", "production_lmx": "NOT_RUN",
        "cases": cases, "commands": commands, "compiler": run([compiler,"--version"],"compiler.log").splitlines()[0],
        "flags": flags, "translation_units": len(numerical_sources)+len(nn_sources),
        "sources_sha256": {source_name(path):digest(path) for path in reviewed},
        "counterexamples_are_backend_limitations": True,
        "not_run": ["production LMX parser/translator/runtime", "C-shim bridge",
                    "whole collection CMake/CTest", "large numerical stability study", "GPU", "external BLAS/LAPACK"]}
    (output / "report.json").write_text(json.dumps(report, indent=2)+"\n")
    print(f"PASS: {len(cases)} focused native checks; {len(numerical_sources)+len(nn_sources)} C units")
    print(output / "report.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
