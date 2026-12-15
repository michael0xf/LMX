#!/usr/bin/env python3
"""Focused host/C99 and conservative classifier checks; LMX stays NOT_RUN."""
from __future__ import annotations
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from c_abi_types import BASE_TYPES, classify_c_type

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT.parent


def main():
    compiler = shutil.which("cc")
    if not compiler:
        raise SystemExit("A C99 compiler is required for this host check")
    records = []
    with tempfile.TemporaryDirectory(prefix="lmx-c-abi-") as directory:
        for name, options in (("default", []), ("unsigned_char", ["-funsigned-char"]),
                              ("signed_char", ["-fsigned-char"]),
                              ("without_complex", ["-DLMX_ABI_NO_COMPLEX=1"])):
            exe = Path(directory) / name
            command = [compiler, "-std=c99", "-Wall", "-Wextra", "-Werror", "-pedantic"] + options + [
                str(ROOT / "abi_value_bridge.c"), str(ROOT / "test_abi_value_bridge.c"), "-lm", "-o", str(exe)]
            built = subprocess.run(command, capture_output=True, text=True)
            if built.returncode:
                raise SystemExit(built.stderr)
            ran = subprocess.run([str(exe)], capture_output=True, text=True)
            record = {"profile": name, "compile_flags": command[1:6] + options,
                      "compile_exit": built.returncode, "run_exit": ran.returncode,
                      "probe": json.loads(ran.stdout), "diagnostic": ran.stderr}
            records.append(record)
            if ran.returncode:
                raise SystemExit(ran.stderr)

    checks = []
    cases = [
        ("int (*)[4]", {}, "pointer", "pointer_to_array", 1),
        ("const char * const *", {}, "pointer", "object_pointer", 2),
        ("void (*)(void *)", {}, "callback", "function_pointer", 1),
        ("void (*a[3])(void *)", {"name": "a"}, "array", "callback_array", None),
        ("int a[static restrict 4]", {"name": "a"}, "array", "native_array", 0),
        ("long unsigned int", {}, "scalar", "unsigned_integer", 0),
        ("signed long long int", {}, "scalar", "signed_integer", 0),
        ("unsigned long long int", {}, "scalar", "unsigned_integer", 0),
        ("ptrdiff_t", {}, "scalar", "signed_integer", 0),
        ("intptr_t", {}, "scalar", "signed_integer", 0),
        ("time_t", {}, "scalar", "arithmetic_time", 0),
        ("wint_t", {}, "scalar", "wide_character_or_eof", 0),
        ("long double", {}, "scalar", "extended_real", 0),
        ("double _Complex", {}, "scalar", "complex", 0),
        ("long double complex", {}, "scalar", "complex", 0),
        ("enum color", {}, "enum", "native_enum", 0),
        ("struct date", {}, "record", "native_record", 0),
        ("FILE", {}, "opaque_stream_type", "opaque_stream_type", 0),
        ("va_list", {}, "opaque_varargs_state", "opaque_varargs_state", 0),
        ("...", {"variadic": True}, "variadic", "finite_varargs", 0),
        ("mp_int", {}, "unresolved", "component_scoped_unresolved", 0),
        ("int callback(int *)", {}, "unresolved", "component_scoped_unresolved", None),
        ("char *(*)(void *)", {}, "unresolved", "component_scoped_unresolved", None),
        ("char *(*)(void *)", {"callback": True, "pointer": True}, "unresolved", "component_scoped_unresolved", None),
        ("int (**)(void)", {}, "unresolved", "component_scoped_unresolved", None),
        ("int (**)(void)", {"callback": True, "pointer": True}, "unresolved", "component_scoped_unresolved", None),
        ("int *(*p)[4]", {"name": "p", "pointer": True}, "unresolved", "component_scoped_unresolved", None),
    ]
    for source, parameter, kind, family, depth in cases:
        plan = classify_c_type(source, component="fixture", parameter=parameter)
        actual = (plan["kind"], plan["abi_family"], plan["pointer_depth"])
        expected = (kind, family, depth)
        checks.append({"source": source, "expected": expected, "actual": actual, "pass": actual == expected})
        if actual != expected:
            raise SystemExit(f"Classifier mismatch: {checks[-1]}")
    qualifiers = classify_c_type("const char * const *", component="fixture")["qualifiers"]
    assert qualifiers == [{"level": 0, "tokens": ["const"]}, {"level": 1, "tokens": ["const"]}, {"level": 2, "tokens": []}]
    bound = classify_c_type("int a[static restrict 4]", component="fixture", parameter={"name": "a"})
    assert bound["base_spelling"] == "int" and bound["array_qualifiers"][0]["tokens"] == ["restrict"]
    assert bound["array_qualifiers"][0]["static_minimum"]
    assert classify_c_type("x", component="one")["component"] != classify_c_type("x", component="two")["component"]
    for optional in ("intptr_t", "uintptr_t", "int8_t", "uint64_t"):
        assert classify_c_type(optional, component="fixture")["availability"] == "OPTIONAL_C99"
    assert classify_c_type("_Bool", component="fixture")["lmx_type"] == "_Bool"

    spec = importlib.util.spec_from_file_location("lmx_static_subset", CATALOG / "tools/check_lmx_sources.py")
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    static = [checker.check(p) for p in sorted(p for p in ROOT.rglob("*") if p.suffix in {".lmx", ".lm2"})]
    errors = sum(len(r["errors"]) + len(r["unsupported"]) for r in static)
    for r in static:
        r["file"] = Path(r["file"]).relative_to(CATALOG).as_posix()
    if errors:
        print(json.dumps(static, indent=2))
        raise SystemExit("Static LMX subset check failed")
    report = {
        "status": "HOST_C99_AND_CLASSIFIER_PASS",
        "scope": "Local C99 converter executable and conservative text classifier; not LMX execution or other target ABIs",
        "compiler": subprocess.run([compiler, "--version"], capture_output=True, text=True).stdout.splitlines()[0],
        "native_runs": records, "type_plans": len(BASE_TYPES), "classifier_cases": checks,
        "additional_classifier_assertions": 9,
        "static_lmx_files": len(static), "static_lmx_errors": errors,
        "lmx_runtime": "NOT_RUN", "other_platform_builds": "NOT_RUN",
        "source_sha256": {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in sorted(ROOT.rglob("*"))
                          if p.is_file() and p.suffix in {".py", ".h", ".c", ".lmx", ".lm2"}},
    }
    (ROOT / "abi_verification.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": report["status"], "native_checks": [r["probe"]["checks"] for r in records],
                      "classifier_cases": len(checks), "static_lmx_files": len(static), "lmx_runtime": "NOT_RUN"}))


if __name__ == "__main__":
    main()
