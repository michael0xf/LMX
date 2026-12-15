#!/usr/bin/env python3
"""Source-shape regressions and optional C99 Jansson callback-cell probe.

No LMX parser/runtime is invoked. The native probe requires jansson_config.h
from the actual selected build, supplied with --jansson-include.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
from tempfile import TemporaryDirectory

import build_adapter_drafts as adapters
import migrate_callback_slots as migration


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--compiler", default=os.environ.get("CC", "cc"))
    parser.add_argument("--jansson-include", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    project = args.project.resolve()
    root = project / "docs/core_catalog"
    placement = {"package": "fixture", "primaryModel": "Buffer"}
    outcomes = []

    def check(name, condition):
        outcomes.append({"case": name, "pass": bool(condition)})

    common = {"component": "fixture:callbacks", "classification": "callback", "publish_candidate": False,
              "availability": "source_fixture", "source": {"path": "fixture.h", "line": 1},
              "declarations": [], "return_type": "void", "parameters": [
                  {"name": "value", "c_type": "int", "declaration": "int value", "name_in_source": True}]}
    function_type = {**common, "id": "capi_fixture_function", "name": "Fn",
                     "signature": "typedef void Fn(int value)"}
    pointer_type = {**common, "id": "capi_fixture_pointer", "name": "Ptr",
                    "signature": "typedef void (*Ptr)(int value)"}
    lookup = {row["id"]: (row, placement) for row in (function_type, pointer_type)}
    cases = [
        ("Fn", "capi_fixture_function", "callback", "function_pointer", 1),
        ("Fn *", "capi_fixture_function", "callback", "function_pointer", 1),
        ("Ptr", "capi_fixture_pointer", "callback", "function_pointer", 1),
        ("Ptr *", "capi_fixture_pointer", "pointer", "callback_pointer_cell", 2),
        ("Ptr **", "capi_fixture_pointer", "pointer", "callback_pointer_cell", 3),
        ("Ptr const * const", "capi_fixture_pointer", "pointer", "callback_pointer_cell", 2),
        ("Ptr [3]", "capi_fixture_pointer", "array", "callback_array", None),
    ]
    for spelling, target, kind, family, depth in cases:
        declaration = spelling.replace(" [3]", " f[3]") if "[3]" in spelling else spelling + " f"
        source = {"name": "f", "c_type": spelling, "declaration": declaration,
                  "callback": True, "pointer": True, "name_in_source": True,
                  "callback_type_refs": [target]}
        entry = {**common, "id": "capi_fixture_use", "name": "use", "classification": "function",
                 "publish_candidate": True, "signature": "void use(" + declaration + ")", "parameters": [source]}
        shapes = adapters.callback_slot_facts(entry, placement, lookup)
        plan = adapters.make_plan(entry, placement, {}, shapes)
        abi = plan["parameters"][0]["abi"]
        check(spelling + " has source-proved outer shape",
              (abi["kind"], abi["abi_family"], abi["pointer_depth"]) == (kind, family, depth))
        check(spelling + " preserves spelling and source flags",
              abi["source_c_type"] == spelling and plan["parameters"][0]["source_flags"]["callback"])
        if spelling == "Ptr *":
            old = adapters.make_plan(entry, placement, {})["parameters"][0]
            old["abi"]["typedef_provenance"] = [{"status": "SOURCE_ALIAS", "target": "retained proof"}]
            old["abi"]["native_header"] = "exact_original.h"
            fixed = migration.corrected_parameter(old, source, entry["component"], shapes[0])
            check("migration keeps unrelated typedef/header facts",
                  fixed["abi"]["typedef_provenance"] == old["abi"]["typedef_provenance"]
                  and fixed["abi"]["native_header"] == "exact_original.h")
            check("migration is idempotent", migration.corrected_parameter(fixed, source, entry["component"], shapes[0]) == fixed)
    unknown = adapters.classify_c_type("Unknown *", component=common["component"], parameter={"callback": True})
    check("a callback flag alone does not prove direct/cell shape", unknown["kind"] == "unresolved")
    bad = deepcopy(lookup)
    bad["capi_fixture_pointer"][0]["component"] = "another:component"
    source = {"name": "f", "c_type": "Ptr *", "declaration": "Ptr * f", "callback": True,
              "pointer": True, "callback_type_refs": ["capi_fixture_pointer"]}
    entry = {**common, "id": "capi_fixture_cross", "name": "cross", "parameters": [source]}
    facts = adapters.callback_slot_facts(entry, placement, bad)
    check("same spelling in another component does not prove a typedef", facts[0]["slot_kind"] == "unresolved")

    native = {"status": "NOT_RUN", "reason": "pass --jansson-include from selected native build"}
    if args.jansson_include:
        include = args.jansson_include.resolve()
        config = include / "jansson_config.h"
        if not config.is_file():
            parser.error("--jansson-include must contain actual jansson_config.h")
        vendor = project / "third_party/lmx_c99_compact/vendor/jansson/src"
        probe = root / "types/test_callback_slots.c"
        compiler = shlex.split(args.compiler)
        with TemporaryDirectory(prefix="lmx-callback-slots-") as temporary:
            executable = Path(temporary) / "probe"
            command = [*compiler, "-std=c99", "-Wall", "-Wextra", "-Werror", "-pedantic",
                       "-I" + str(include), "-I" + str(vendor), str(probe), str(vendor / "memory.c"),
                       "-o", str(executable)]
            built = subprocess.run(command, capture_output=True, text=True)
            if built.returncode:
                raise SystemExit(built.stderr)
            ran = subprocess.run([str(executable)], capture_output=True, text=True)
            if ran.returncode:
                raise SystemExit("Callback cell C99 probe failed: " + str(ran.returncode) + " " + ran.stderr)
            native = {"status": "PASS", "probe": json.loads(ran.stdout),
                "flags": command[len(compiler):len(compiler) + 5],
                "compiler": subprocess.run([*compiler, "--version"], capture_output=True, text=True).stdout.splitlines()[0],
                "sources_sha256": {p.relative_to(project).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in (probe, vendor / "memory.c", vendor / "jansson.h")},
                "jansson_config_sha256": hashlib.sha256(config.read_bytes()).hexdigest()}
    report = {"status": "CALLBACK_SLOT_ADAPTERS_PASS" if all(row["pass"] for row in outcomes) else "FAIL",
              "cases": outcomes, "native": native, "parser": "NOT_RUN", "translator": "NOT_RUN", "lmx_runtime": "NOT_RUN"}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "cases": len(outcomes), "native": native["status"],
                      "failed": [row for row in outcomes if not row["pass"]], "lmx_runtime": "NOT_RUN"}))
    raise SystemExit(report["status"] != "CALLBACK_SLOT_ADAPTERS_PASS")


if __name__ == "__main__":
    main()
