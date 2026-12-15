#!/usr/bin/env python3
"""Regression checks for native admission and persisted adapter-plan boundaries.

The C probe compiles default-refusing f() shims with every ENABLE macro set. It
links no vendor library and must still refuse every call. Host checks reject
wrong prepared targets/profile facts and invalid pool references before CODE
is written. These checks do not execute LMX or prove any enabled foreign ABI.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import build_c_catalog as catalog
import build_adapter_drafts as adapters


def replace_row(text, section, name, transform):
    current, result, replacements = None, [], 0
    for line in text.splitlines():
        match = re.fullmatch(r"    ([A-Za-z]+):", line)
        if match:
            current = match[1]
        prefix = "        @: " + name + " "
        if current == section and line.startswith(prefix):
            value = catalog.NativeReader(line[len(prefix):]).read()
            line = prefix + catalog.native(transform(value))
            replacements += 1
        result.append(line)
    if replacements != 1:
        raise ValueError("Fixture row not found exactly once")
    return "\n".join(result) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-root", type=Path, required=True)
    parser.add_argument("--compiler", default=os.environ.get("CC", "cc"))
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    root = args.catalog_root.resolve()
    compiler = shlex.split(args.compiler)
    if not compiler:
        parser.error("empty compiler command")
    outcomes, commands = [], []

    def check(name, valid):
        outcomes.append({"case": name, "pass": bool(valid)})

    placement = {"package": "fixture", "primaryModel": "Buffer"}
    source = {"id": "capi_fixture_unproven", "name": "unproven", "component": "fixture:contracts",
              "signature": "int unproven ( )", "return_type": "int", "parameters": [],
              "classification": "function", "publish_candidate": True, "variant_count": 1,
              "availability": "declared_source_profile_not_link_checked", "unresolved": False,
              "canonical_header": "no_prototype_has_been_selected.h", "targets": ["LMX::fixture"],
              "source": {"path": "fixture.h", "line": 1}}
    unknown = adapters.make_plan(source, placement, {})
    check("C99_f_empty_is_never_direct_scalar", not catalog.direct_scalar(source)
          and unknown["adapter_mode"] == "typed_prepared_gate"
          and unknown["profile"]["native_gate_status"] == "REFUSE_UNTIL_FULL_PROTOTYPE_OR_DEFINITION")
    full = {**source, "signature": "int unproven ( void )"}
    check("C99_f_void_retains_known_zero_arity", catalog.direct_scalar(full)
          and catalog.parameter_contract(full) == "SOURCE_PROTOTYPE_REQUIRES_SELECTED_ABI")
    unavailable = {**full, "availability": "declared_unimplemented"}
    check("unavailable_without_extra_disposition_still_refuses", not catalog.direct_scalar(unavailable)
          and "#ifdef LMXC99_ENABLE_" not in catalog.emit_c(unavailable))
    unpublished = {**unavailable, "publish_candidate": False}
    unpublished_plan = adapters.make_plan(unpublished, placement, {})
    check("unpublished_function_keeps_unavailable_evidence", unpublished_plan["status"] == "UNAVAILABLE_IN_SELECTED_PROFILE"
          and unpublished_plan["adapter_mode"] == "metadata_only" and not unpublished_plan["c_gate"])

    source_with_argument = {**source, "id": "capi_fixture_typed", "name": "typed",
                            "signature": "int typed ( const int * values )",
                            "parameters": [{"name": "values", "c_type": "const int *",
                                            "declaration": "const int * values", "pointer": True,
                                            "array": False, "callback": False, "name_in_source": True}]}
    valid = adapters.make_plan(source_with_argument, placement, {})
    check("valid_plan_matches_census", not adapters.plan_contract_errors(valid, source_with_argument, placement))
    for label, field, value in (("wrong_prepared_target", "prepared_binding_path", "C99Calls_fixture_contracts\\another_entry"),
                                 ("wrong_native_symbol", "c_gate", "c.unrelated"),
                                 ("stale_direct_mode", "adapter_mode", "direct_scalar")):
        changed = copy.deepcopy(valid)
        changed[field] = value
        check(label, bool(adapters.plan_contract_errors(changed, source_with_argument, placement)))
    for field, value in (("targets", ["LMX::unrelated"]), ("native_gate_status", "ADMITTED"),
                         ("parameter_contract", "UNSPECIFIED_C99_REQUIRES_DEFINITION")):
        changed = copy.deepcopy(valid)
        changed["profile"][field] = value
        check("stale_profile_" + field, bool(adapters.plan_contract_errors(changed, source_with_argument, placement)))
    changed = copy.deepcopy(valid)
    changed["parameters"][0]["source_flags"]["callback"] = True
    check("callback_flag_cannot_be_silently_reclassified", bool(adapters.plan_contract_errors(changed, source_with_argument, placement)))
    changed = copy.deepcopy(valid)
    changed["parameters"][0]["lmx_name"] = "context"
    check("context_formal_collision_is_rejected", bool(adapters.plan_contract_errors(changed, source_with_argument, placement)))

    components, _ = catalog.read_catalog(root)
    unproven = [entry for component in components for eid, row in component.entries.items()
                for entry, _ in [component.decode_entry(eid, row)]
                if catalog.parameter_contract(entry) == "UNSPECIFIED_C99_REQUIRES_DEFINITION"]
    check("pinned_census_has_unproven_regression_cases", bool(unproven))
    check("all_unproven_routes_use_prepared_refusal", all(not catalog.direct_scalar(entry)
          and "#ifdef LMXC99_ENABLE_" not in catalog.emit_c(entry) for entry in unproven))
    boundary_report, emitted_sha256 = {}, None
    with TemporaryDirectory(prefix="lmx-adapter-admission-") as temporary:
        build = Path(temporary)
        plan_file = build / "fixture.lmx"
        fixture = SimpleNamespace(ci="fixture_contracts", cid="fixture:contracts")
        encoded = adapters.encode_component(fixture, [valid])
        plan_file.write_text(encoded)
        check("primary_plan_roundtrip", list(adapters._read_component(plan_file)) == [valid])

        def changed_entry(index, value):
            return replace_row(encoded, "Entries", valid["id"],
                               lambda row: row[:index] + (value,) + row[index + 1:])

        invalid = {
            "negative_argument_reference": changed_entry(9, (-1,)),
            "negative_return_reference": changed_entry(10, -1),
            "negative_profile_reference": changed_entry(11, -1),
            "negative_parameter_type_reference": replace_row(encoded, "Parameters", "a0",
                lambda rows: (rows[0][:3] + (-1,) + rows[0][4:],) + rows[1:]),
            "negative_return_type_reference": replace_row(encoded, "Returns", "r0",
                lambda rows: ((-1,) + rows[0][1:],) + rows[1:]),
            "unknown_plan_version": encoded.replace(adapters.FORMAT, "lmx.typed-adapter-plans.unknown", 1),
            "missing_column_schema": "\n".join(line for line in encoded.splitlines()
                                                  if not line.startswith("        @: Profiles (")) + "\n",
            "duplicate_entry_identity": encoded + next(line for line in encoded.splitlines()
                                                       if line.startswith("        @: " + valid["id"] + " ")) + "\n",
        }
        for name, text in invalid.items():
            plan_file.write_text(text)
            try:
                list(adapters._read_component(plan_file))
            except ValueError:
                rejected = True
            else:
                rejected = False
            check(name, rejected)

        # Integration boundary: a redirected prepared target previously passed
        # spelling checks and reached the output writes in --bindings-only.
        component = next(c for c in components if c.cid == "base:klib")
        isolated = build / "isolated"
        for directory in ("bindings/source/catalog", "bindings/source/plans", "bindings"):
            (isolated / directory).mkdir(parents=True, exist_ok=True)
        for name in ("schema.lmx", component.ci + ".lmx"):
            shutil.copyfile(root / "bindings/source/catalog" / name, isolated / "bindings/source/catalog" / name)
        plans = list(adapters._read_component(root / "bindings/source/plans" / (component.ci + ".lmx")))
        redirect = next(p for p in plans if p["adapter_mode"] == "typed_prepared_gate")
        redirect["prepared_binding_path"] = "C99Calls_base_klib\\different_entry"
        (isolated / "bindings/source/plans" / (component.ci + ".lmx")).write_text(adapters.encode_component(component, plans))
        binding = isolated / "bindings/math.lm2"
        sentinel = b"existing generated CODE must remain unchanged\n"
        binding.write_bytes(sentinel)
        rejected = False
        try:
            adapters.generate_bindings_only(isolated)
        except ValueError as exc:
            rejected = "route mismatch in prepared_binding_path" in str(exc)
        check("bindings_only_rejects_redirect_before_any_write", rejected and binding.read_bytes() == sentinel
              and not (isolated / "bridge/typed_request.lm2").exists())

        emitted = [source] + unproven
        source_text = ['#include "lmx_catalog_bridge.h"', '#include <stdio.h>', '#include <string.h>']
        source_text += ["#define LMXC99_ENABLE_" + catalog.macro_id(entry) + " 1" for entry in emitted]
        source_text += [catalog.emit_c(entry) for entry in emitted]
        source_text += ["int main(void) {", "    unsigned count = 0, failures = 0;",
                        "    const unsigned char owner = 1;", "    lmx_catalog_frame frame = {0};",
                        "    frame.abi_version = 1; frame.owner = &owner;"]
        for entry in emitted:
            source_text += ["    ++count; frame.result.kind = LMXC_UNSIGNED; frame.result.unsigned_value = 777;",
                            "    if (" + catalog.shim_name(entry) + "(&frame) != LMXC_REVIEW_REQUIRED ||",
                            "        frame.status != LMXC_REVIEW_REQUIRED || frame.result.kind != LMXC_NONE ||",
                            "        frame.diagnostic_symbol == NULL || strcmp(frame.diagnostic_symbol, " + catalog.q(entry["name"]) + ") != 0) ++failures;"]
        source_text += [r'    printf("{\"gates\":%u,\"failures\":%u}\n", count, failures);',
                        "    return failures ? 1 : 0;", "}"]
        driver = build / "refusing_shims.c"
        # C literal quoting stays in the emitted C source; never in the shell.
        driver.write_text("\n".join(source_text) + "\n")
        emitted_sha256 = hashlib.sha256(driver.read_bytes()).hexdigest()
        executable = build / "refusing_shims"

        def run(argv):
            result = subprocess.run([str(x) for x in argv], cwd=build, text=True, capture_output=True)
            commands.append({"argv": [str(x).replace(str(build), "${BUILD}").replace(str(root), "${CATALOG}") for x in argv],
                             "returncode": result.returncode, "stdout": result.stdout, "stderr": result.stderr.replace(str(build), "${BUILD}")})
            if result.returncode:
                raise RuntimeError("Admission probe failed: " + str(argv[0]))
            return result

        run(compiler + ["-std=c99", "-pedantic", "-Wall", "-Wextra", "-Werror", "-I", root / "bridge",
                        driver, root / "bridge/lmx_catalog_bridge.c", "-o", executable])
        boundary_report = json.loads(run([executable]).stdout)
        check("enabled_macros_cannot_call_unproven_native_functions", boundary_report["gates"] == len(emitted)
              and boundary_report["failures"] == 0)

    result = {"status": "ADAPTER_ADMISSION_REGRESSION_PASS" if all(row["pass"] for row in outcomes) else "FAIL",
              "cases": outcomes, "unspecified_c99_declarations": len(unproven), "native_probe": boundary_report,
              "unspecified_entries": [{"id": e["id"], "component": e["component"], "symbol": e["name"],
                                       "signature": e["signature"], "source": e["source"]} for e in unproven],
              "emitted_probe_sha256": emitted_sha256,
              "commands": commands, "LMX_runtime": "NOT_RUN", "enabled_foreign_ABI": "NOT_PROVED",
              "inputs_sha256": {str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
                                for path in (Path(__file__).resolve(), root / "tools/build_c_catalog.py",
                                             root / "tools/build_adapter_drafts.py", root / "bridge/lmx_catalog_bridge.c",
                                             root / "bridge/lmx_catalog_bridge.h")}}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "cases": len(outcomes), "native_probe": boundary_report}))
    raise SystemExit(result["status"] == "FAIL")


if __name__ == "__main__":
    main()
