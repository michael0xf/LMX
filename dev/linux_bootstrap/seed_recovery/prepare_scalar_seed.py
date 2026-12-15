#!/usr/bin/env python3
"""Build an isolated historical recovery producer for the pinned ullong sites.

One old classifier receives the current compiler's existing machine-scalar
route, bounded to the generated name c.LmxRecoveryUllong. Arithmetic, numeric
codes, conversions, ordinary locals and graph paths keep their original code.
The current compiler and the frozen seed directory are never modified.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys

from prepare_trace_seed import instrument


HERE = Path(__file__).resolve().parent
REVISION = "722b30dce0a9c71027494dffa232bb2bbf60c8a8"
SOURCE_SHA256 = "4dba97dc5c6c1fdeaa7bc0c295d0be705498712cf9333d45132cd8d3f814b314"
STRICT_FLAGS = ["-std=c99", "-Wall", "-Wextra", "-Wpedantic",
                "-Werror=incompatible-pointer-types", "-Werror=discarded-qualifiers",
                "-Werror=implicit-function-declaration", "-Werror=implicit-int",
                "-D_POSIX_C_SOURCE=200809L"]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def project_classifier(source: str) -> tuple[str, dict]:
    if hashlib.sha256(source.encode("utf-8")).hexdigest() != SOURCE_SHA256:
        raise ValueError("scalar recovery classifier needs the exact pointer-truth-normalized historical source")
    signature = "\nfn: l2_struct_local "
    if source.count(signature) != 1:
        raise ValueError("historical classifier definition is not unique")
    start = source.index(signature) + 1
    end = source.index("\nfn: ", start)
    original = source[start:end]
    body = original
    edits = [
        ("    @: LmP0Field f\n", "    @: LmP0Field f\n    int: recovery_scalar 0\n"),
        ("    if: l2_count_active(stmt\\as\\frame\\body) != 1\n",
         '    if: l2_here_mi >= 0 && l2_m_machine(l2_here_mi) != 0 && l2_frame_head(stmt, "c.LmxRecoveryUllong") != 0\n'
         "        recovery_scalar: 1\n"
         "    if: (recovery_scalar = 0 && l2_count_active(stmt\\as\\frame\\body) != 1) || l2_count_active(stmt\\as\\frame\\body) < 1\n"),
        ("    if: l2_predef_has_type(stmt\\as\\frame\\head) = 0 || l2_predef_has_fnptr(stmt\\as\\frame\\head) != 0\n",
         "    if: (recovery_scalar = 0 && l2_predef_has_type(stmt\\as\\frame\\head) = 0) || l2_predef_has_fnptr(stmt\\as\\frame\\head) != 0\n"),
    ]
    for old, new in edits:
        if body.count(old) != 1:
            raise ValueError("historical scalar classifier anchor is not unique")
        body = body.replace(old, new, 1)
    projected = source[:start] + body + source[end:]
    reverse = body
    for old, new in reversed(edits):
        if reverse.count(new) != 1:
            raise ValueError("scalar classifier projection is not reversible")
        reverse = reverse.replace(new, old, 1)
    if source[:start] + reverse + source[end:] != source:
        raise ValueError("scalar classifier changed unrelated source bytes")
    return projected, {
        "status": "RECOVERY_MACHINE_SCALAR_CLASSIFIER",
        "function": "l2_struct_local", "source_sha256": SOURCE_SHA256,
        "projected_sha256": hashlib.sha256(projected.encode("utf-8")).hexdigest(),
        "machine_only": True, "generated_name": "c.LmxRecoveryUllong",
        "native_typedef": "unsigned long long", "numeric_type_codes_changed": False,
        "conversions_changed": False, "arithmetic_changed": False,
        "implicit_initializers_added": False, "all_other_bytes_unchanged": True,
        "patch": "".join(difflib.unified_diff(source.splitlines(True), projected.splitlines(True),
                                             "a/l2src/l2trans.lm1", "b/l2src/l2trans.lm1")),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, required=True, help="completed frozen snapshot_722b03")
    parser.add_argument("--out", type=Path, required=True, help="new private output directory")
    parser.add_argument("--build", action="store_true", help="compile traced O2 producer; do not translate current sources")
    args = parser.parse_args()
    base, out = args.base.resolve(strict=True), args.out.resolve()
    if out.exists() or out == base or out.is_relative_to(base):
        parser.error("recovery output must be a new directory outside the frozen snapshot")
    baseline = json.loads((base / "receipt.json").read_bytes())
    if baseline.get("revision") != REVISION or baseline.get("status") != "HISTORICAL_MACHINE_SEED_PASS":
        parser.error("base is not the completed pinned historical machine seed")
    source_path = base / "src/l2src/l2trans.lm1"
    original = source_path.read_bytes().decode("utf-8")
    projected, classifier = project_classifier(original)
    traced, hooks = instrument(projected)
    restored, removed = re.subn(r'^ *c\.fprintf\(l1_stderr\(\), "SEED_TRACE [^\n]+\n *c\.fflush\(l1_stderr\(\)\)\n',
                               "", traced, flags=re.M)
    if restored != projected or removed != len(hooks):
        raise ValueError("trace instrumentation changed more than its diagnostic pairs")
    paths = [p for folder in (base / "src", base / "original/lm1/build")
             for p in folder.rglob("*") if p.is_file()]
    paths.extend([base / "l1trans", base / "receipt.json", Path(__file__).resolve(),
                  HERE / "prepare_trace_seed.py", HERE / "scalar_aliases.py",
                  HERE / "scalar_aliases_inventory.json", HERE / "lmx_recovery_scalar_types.h.lm1"])
    before = {str(p): digest(p) for p in sorted(paths)}
    out.mkdir(parents=True, exist_ok=False)
    shutil.copytree(base / "src", out / "src")
    (out / "src/l2src/l2trans.lm1").write_bytes(traced.encode("utf-8"))
    (out / "scalar-local.patch").write_text(classifier["patch"])
    (out / "stderr-trace.patch").write_text("".join(difflib.unified_diff(
        projected.splitlines(True), traced.splitlines(True),
        "a/l2src/l2trans.lm1", "b/l2src/l2trans.lm1")))
    (out / "headers/l1src").mkdir(parents=True)
    (out / "headers/l2src").mkdir(parents=True)
    executable = out / "l2trans-recovery-scalars-O2"
    commands = [
        ("historical-b0", [str(base / "l1trans"), "l2src/l2trans.lm1", str(out / "l2trans.c")]),
        ("historical-libc", [str(base / "l1trans"), "l2src/l2_libc.lm1", str(out / "l2_libc.c")]),
        ("p0-header", [str(base / "l1trans"), "l1src/p0.h.lm1", str(out / "headers/l1src/p0.lm1.h")]),
        ("application-header", [str(base / "l1trans"), "l2src/l2_application.h.lm1", str(out / "headers/l2src/l2_application.lm1.h")]),
        ("compile", ["gcc", "-O2", "-fno-strict-aliasing", *STRICT_FLAGS,
                     "-I", str(out / "headers"), "-I", str(out / "src"),
                     "-I", str(base / "original/lm1/build"),
                     str(out / "l2trans.c"), str(out / "l2_libc.c"), "-o", str(executable)]),
    ]
    note = {"revision": REVISION, "scope": "isolated historical machine recovery producer; not the current frontend",
            "base": str(base), "classifier": classifier, "trace_hooks": hooks,
            "inputs_sha256": before, "producer": str(executable), "commands": [],
            "planned_commands": [{"step": name, "argv": command, "cwd": str(out / "src")}
                                 for name, command in commands],
            "status": "PREPARED_NOT_COMPILED"}
    sys.path.insert(0, str(HERE.parent / "astra"))
    from build_recovery_tool import run_recorded, write_receipt
    def publish() -> None:
        write_receipt(out / "receipt.json", note)
    try:
        publish()
        if args.build:
            note["status"] = "BUILDING_RECOVERY_PRODUCER"
            for name, command in commands:
                item = {"step": name}
                note["commands"].append(item)
                actual_inputs = [*paths, *[p for p in (out / "src").rglob("*") if p.is_file()]]
                if name == "compile":
                    actual_inputs.extend([out / "l2trans.c", out / "l2_libc.c",
                                          *[p for p in (out / "headers").rglob("*") if p.is_file()]])
                result = run_recorded(command, cwd=out / "src", env=os.environ.copy(),
                                      log=out / (name + ".log"), note=item, publish=publish,
                                      inputs=actual_inputs, timeout=180)
                if result != 0:
                    raise RuntimeError(name + " failed; inspect " + str(out / (name + ".log")))
                print(name + ": PASS", flush=True)
            note.update(status="RECOVERY_SCALAR_SEED_BUILT_NOT_CURRENT_FRONTEND", producer_sha256=digest(executable))
        if any(digest(Path(path)) != value for path, value in before.items()):
            raise ValueError("a frozen input changed during the recovery build")
        note["outputs_sha256"] = {str(p.relative_to(out)): digest(p) for p in sorted(out.rglob("*"))
                                  if p.is_file() and p != out / "receipt.json"}
    except BaseException as error:
        note.update(status="FAILED", error_type=type(error).__name__, error=str(error))
        raise
    finally:
        publish()
    print(note["status"] + " " + str(out / "receipt.json"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
