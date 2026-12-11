r"""Compile and run every C probe printed by lower_run.

Usage: run_probes.py LOWER_RUN_OUT WORKDIR [COMPILER [COMPILER_ARG ...]]
       run_probes.py LOWER_RUN_OUT WORKDIR --compiler-report REPORT.json

The positional compiler form keeps its historical flags. A structured report
reuses the recorded compiler prefix, compile flags and link flags. Older reports
retain the historical probe flags. No form chooses a different compiler on error.
"""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


LEGACY_FLAGS = ["-std=c99", "-Wall", "-Wextra", "-O0"]


def verify_binary(path, expected, label):
    if not isinstance(path, str) or not path or not isinstance(expected, str) or len(expected) != 64:
        raise ValueError(f"Missing {label} path or SHA-256 in report")
    try:
        digest = hashlib.sha256()
        with Path(path).open("rb") as source:
            for chunk in iter(lambda: source.read(1 << 20), b""):
                digest.update(chunk)
    except OSError as error:
        raise ValueError(f"Recorded {label} is unavailable: {error}") from error
    if digest.hexdigest().lower() != expected.lower():
        raise ValueError(f"{label.capitalize()} differs from the recorded SHA-256")


def report_compiler(report):
    """Validate the recorded driver identity and return its prefix and flags."""
    compiler = report["compiler"]
    path = compiler["path"]
    prefix = compiler.get("prefix", [path])
    if not isinstance(prefix, (list, tuple)) or not prefix or prefix[0] != path or not all(
            isinstance(value, str) for value in prefix):
        raise ValueError("Invalid compiler prefix in report")
    verify_binary(path, compiler.get("sha256"), "compiler driver")
    if "underlying" in compiler:
        underlying = compiler["underlying"]
        if not isinstance(underlying, dict):
            raise ValueError("Invalid underlying compiler in report")
        index = underlying.get("prefixIndex")
        if type(index) is not int or index < 0 or index >= len(prefix) or prefix[index] != underlying.get("path"):
            raise ValueError("Underlying compiler path does not match its prefix index")
        verify_binary(underlying["path"], underlying.get("sha256"), "underlying compiler")
    if "compileFlags" not in compiler:
        if "linkFlags" in compiler:
            raise ValueError("Incomplete structured compiler flags in report")
        return list(prefix), None, None
    if "underlying" not in compiler:
        raise ValueError("Missing underlying compiler identity in structured report")
    compile_flags = compiler["compileFlags"]
    link_flags = compiler.get("linkFlags")
    if not isinstance(compile_flags, list) or not isinstance(link_flags, list) or not all(
            isinstance(value, str) for value in compile_flags + link_flags):
        raise ValueError("Invalid structured compiler flags in report")
    return list(prefix), list(compile_flags), list(link_flags)


def probe_compiler(arguments, environment=None):
    """Keep the old positional CLI and add a report-based form."""
    if arguments and arguments[0] == "--compiler-report":
        if len(arguments) != 2:
            raise ValueError("--compiler-report requires exactly one report path")
        report = json.loads(Path(arguments[1]).read_text(encoding="utf-8"))
        prefix, compile_flags, link_flags = report_compiler(report)
        if compile_flags is None:
            return prefix, list(LEGACY_FLAGS), []
        return prefix, compile_flags, link_flags
    env = os.environ if environment is None else environment
    return list(arguments) or [env.get("LMX_GCC", "gcc")], list(LEGACY_FLAGS), []


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) < 2:
        raise SystemExit("Usage: run_probes.py LOWER_RUN_OUT WORKDIR [COMPILER ... | --compiler-report REPORT]")
    out = Path(args[0]).read_text(encoding="utf-8", errors="replace")
    work = Path(args[1])
    work.mkdir(parents=True, exist_ok=True)
    try:
        compiler, compile_flags, link_flags = probe_compiler(args[2:])
        report_digest = (hashlib.sha256(Path(args[3]).read_bytes()).hexdigest()
                         if args[2:3] == ["--compiler-report"] else None)
    except (ValueError, OSError, KeyError) as error:
        raise SystemExit(str(error)) from error
    results = []
    for block in out.split("=== run\n")[1:]:
        lines = block.split("\n")
        name = lines[0]
        expected = None
        for line in lines[1:3]:
            if line.startswith("expected "):
                expected = int(line.split()[1])
        body = "\n".join(lines[1:])
        if "=== c\n" not in body:
            print(f"{name}: NOT PRINTED\n" + body[:600])
            results.append(False)
            continue
        code = body.split("=== c\n", 1)[1].split("=== run")[0].split("=== end")[0]
        c_file = work / f"{name}.c"
        # Reference probes need the small registry stubs that accompany their unit.
        prelude = ""
        if name.startswith("ref_"):
            prelude = (
                "#include <stddef.h>\n#include <stdlib.h>\n"
                "typedef struct Lmx Lmx;\nstruct Lmx { Lmx * parent; size_t length; void ** storage; };\n"
                "static void * lm_stub_keys[8];\nstatic void * lm_stub_codes[8];\nstatic int lm_stub_count;\n"
                "static void lm_stub_put(void * key, void * code) { lm_stub_keys[lm_stub_count] = key; lm_stub_codes[lm_stub_count] = code; lm_stub_count++; }\n"
                "static void * lm_stub_get(void * key) { for (int i = 0; i < lm_stub_count; i++) { if (lm_stub_keys[i] == key) { return lm_stub_codes[i]; } } return 0; }\n")
        c_file.write_text(prelude + code + "\n#include <stdio.h>\nint main(void) {\n    printf(\"%d\\n\", lmx_probe());\n    return 0;\n}\n", encoding="utf-8")
        exe = work / f"{name}.exe"
        compiled = subprocess.run([*compiler, *compile_flags, str(c_file), "-o", str(exe), *link_flags],
                                  capture_output=True, text=True)
        warnings = compiled.stderr.count("warning:")
        if compiled.returncode != 0:
            print(f"{name}: C COMPILATION FAILED ({warnings} warnings)\n" + compiled.stderr[:1500])
            results.append(False)
            continue
        run = subprocess.run([str(exe)], capture_output=True, text=True, timeout=30)
        got = run.stdout.strip()
        good = got == str(expected) and run.returncode == 0
        print(f"{name}: expected {expected}, got {got!r}, compiler warnings {warnings}, {'OK' if good else 'FAIL'}")
        results.append(good)
    print(f"{sum(results)}/{len(results)} probes agree with the norm")
    if args[2:3] == ["--compiler-report"]:
        try:
            if hashlib.sha256(Path(args[3]).read_bytes()).hexdigest() != report_digest:
                raise ValueError("Compiler report changed during the probes")
            if probe_compiler(args[2:]) != (compiler, compile_flags, link_flags):
                raise ValueError("Compiler configuration changed during the probes")
        except (ValueError, OSError, KeyError) as error:
            raise SystemExit(str(error)) from error
    return 0 if results and all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
