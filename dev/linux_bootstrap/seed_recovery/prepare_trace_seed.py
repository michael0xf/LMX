#!/usr/bin/env python3
"""Prepare an isolated, diagnostic-only copy of the pinned 722b machine seed.

Default: copy frozen recovery inputs and add stderr progress statements in L1.
--build also translates that copy with the frozen B0 and compiles it with the
same optimized flags. This tool NEVER runs an L2 translation, changes the
canonical compiler, or applies its separately written hoist proposal.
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
import signal
import subprocess
import time


REVISION = "722b30dce0a9c71027494dffa232bb2bbf60c8a8"
SOURCE_HASH = "4dba97dc5c6c1fdeaa7bc0c295d0be705498712cf9333d45132cd8d3f814b314"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def function_span(source: str, name: str) -> tuple[int, int]:
    signature = "\nfn: " + name + " "
    if source.count(signature) != 1:
        raise ValueError(f"expected one definition of {name}")
    start = source.index(signature) + 1
    end = source.find("\nfn: ", start)
    return start, len(source) if end < 0 else end


def diagnostic(label: str, indent: str = "    ", index: str | None = None) -> str:
    # Integer indexes avoid treating LmP0Text data as NUL-terminated strings.
    arguments = "l2_m_n, l2_own_n, l2_ns_n"
    fields = "methods=%d own=%d ns=%d"
    if index is not None:
        fields = "index=%d " + fields
        arguments = index + ", " + arguments
    return (indent + 'c.fprintf(l1_stderr(), "SEED_TRACE ' + label + " " + fields
            + '\\n", ' + arguments + ")\n"
            + indent + "c.fflush(l1_stderr())\n")


def instrument(original: str) -> tuple[str, list[dict]]:
    source = original
    hooks = []

    def change(name: str, anchor: str, label: str, *, position: str = "before",
               indent: str = "    ", index: str | None = None) -> None:
        nonlocal source
        baseline_start, baseline_end = function_span(original, name)
        baseline = original[baseline_start:baseline_end]
        if baseline.count(anchor) != 1:
            raise ValueError(f"non-unique original anchor: {name} / {label}")
        start, end = function_span(source, name)
        body = source[start:end]
        if body.count(anchor) != 1:
            raise ValueError(f"non-unique current anchor: {name} / {label}")
        trace = diagnostic(label, indent, index)
        replacement = trace + anchor if position == "before" else anchor + trace
        source = source[:start] + body.replace(anchor, replacement, 1) + source[end:]
        hooks.append({"label": label, "function": name, "position": position,
                      "original_line": original.count("\n", 0, baseline_start + baseline.index(anchor)) + 1})

    def around(name: str, anchor: str, label: str, **kwargs) -> None:
        change(name, anchor, label + ".begin", **kwargs)
        change(name, anchor, label + ".done", position="after", **kwargs)

    around("l2_translate", "    status: l2_snap_parse(in_path, @ document)\n", "parse")
    around("l2_translate",
           "    if: l2_reject_named_selector_node(root, in_path) != 0 || l2_program_tables(root, in_path) != 0 || l2_parts_read() != 0\n        return: 1\n",
           "source-index")
    around("l2_translate", "    if: l2_translate_unit(unit, in_path) != 0\n        return: 1\n", "unit")
    around("l2_translate", "    status: l2_emit_unit(out_path)\n", "emit")
    around("l2_collect_method", "    status: l2_collect_method_body(fn_node, path, lexical_mi)\n",
           "collect.method", index="lexical_mi")
    around("l2_translate_unit",
           "    if: l2_parse_unit(path) != 0 || l2_providers_check(path) != 0\n        return: 1\n",
           "analyze")

    # Existing calls and short-circuit expressions remain byte-for-byte in
    # place. A missing .done identifies an early refusal or unfinished phase.
    for call, label in (("l2_bind_calls(path)", "bind"), ("l2_dyn_local(path)", "dynamic-local"),
                        ("l2_pap_prepare(path)", "pap"), ("l2_m2_close(path)", "m2"),
                        ("l2_throws_close()", "throws-close"), ("l2_dyn_close(path)", "dynamic-close"),
                        ("l2_wait_run(path)", "wait-checks"), ("l2_split_close(path)", "split-close"),
                        ("l2_copy_calls_verify(path)", "copy-verify"),
                        ("l2_check_immutable_calls(path)", "immutable-checks")):
        around("l2_parse_unit", "    if: " + call + " != 0\n        return: 1\n", label)
    change("l2_parse_unit",
           "        if: l2_m_body[i] != 0 && l2_m_body[i]\\as != 0 && l2_ml_rebuild(l2_m_body[i]\\as\\structure, i, path) != 0\n",
           "check.method.begin", indent="        ", index="i")
    change("l2_parse_unit",
           "        if: l2_mad_captures_dynamic(i) != 0 && l2_admit_site(i) != 0\n            return: 1\n",
           "check.method.done", position="after", indent="        ", index="i")
    around("l2_parse_unit", "        l2_m_sig[i]: l2_intern_mi(i)\n", "intern.method",
           indent="        ", index="i")
    change("l2_collect_asgn_method", "    l2_vis_method(i)\n", "bind-scan.method.begin", index="i")
    change("l2_collect_asgn_method", "return: 0\n", "bind-scan.method.done", index="i")
    around("l2_m2_method", "    status: l2_m2_body(body, mi, state)\n", "m2.method", index="mi")
    around("l2_m2_close", "    if: status = 0\n        status: l2_m2_effects()\n", "m2.effects")
    change("l2_m2_effects", "    while: changed != 0\n", "m2.effects.iteration", position="after", indent="        ")
    around("l2_emit_machine_module", "    if: l2_machine_validate() != 0\n        return: 1\n", "machine-validate")
    around("l2_emit_machine_module",
           "        if: l2_m_machine(i) != 0 && l2_emit_machine_method(i) != 0\n            bad: 1\n",
           "emit.method", indent="        ", index="i")
    # This second validation loop is where membership was repeatedly scanned
    # for every local in the whole unit. Trace it without changing that work.
    change("l2_machine_validate", "        if: i != l2_e && l2_m_machine(i) = 0\n",
           "validate.method.begin", indent="        ", index="i")
    change("l2_machine_validate",
           "                return: l2_error(l2_src, l2_own_decl[j], \"a field of a machine function is neither a number nor a pointer: it needs the graph\")\n            j: j + 1\n        ---\n",
           "validate.method.done", position="after", indent="        ", index="i")
    return source, hooks


def hoist_proposal(original: str) -> str:
    """Produce a reviewable proposal, not an applied repair or validation."""
    start, end = function_span(original, "l2_machine_validate")
    body = original[start:end]
    body = body.replace("    int: found\n", "    int: found\n    int: machine\n", 1)
    anchor = "    i: 0\n    while: i < l2_m_n\n        if: i != l2_e"
    if body.count(anchor) != 1:
        raise ValueError("non-unique validation loop for proposal")
    split = body.index(anchor)
    prefix, loop = body[:split], body[split:]
    loop = loop.replace("l2_m_machine(i)", "machine")
    loop = loop.replace("    while: i < l2_m_n\n", "    while: i < l2_m_n\n        machine: l2_m_machine(i)\n", 1)
    return original[:start] + prefix + loop + original[end:]


def patch(before: str, after: str) -> str:
    return "".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
                                       "a/l2src/l2trans.lm1", "b/l2src/l2trans.lm1"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, required=True, help="completed snapshot_722b03 recovery directory")
    parser.add_argument("--out", type=Path, required=True, help="new private directory")
    parser.add_argument("--build", action="store_true", help="build traced O2 seed, but do not run an L2 translation")
    args = parser.parse_args()
    base, out = args.base.resolve(), args.out.resolve()
    if out == base or out.is_relative_to(base):
        parser.error("trace output must be outside the frozen input directory")
    receipt_in = json.loads((base / "receipt.json").read_text())
    if receipt_in.get("revision") != REVISION:
        parser.error("base receipt is not the pinned historical revision")
    original_path = base / "src/l2src/l2trans.lm1"
    if digest(original_path) != SOURCE_HASH:
        parser.error("historical L1 source differs from the reviewed pointer-truth-normalized snapshot")
    original = original_path.read_text()
    traced, hooks = instrument(original)
    restored, removed = re.subn(r'^ *c\.fprintf\(l1_stderr\(\), "SEED_TRACE [^\n]+\n *c\.fflush\(l1_stderr\(\)\)\n',
                               "", traced, flags=re.M)
    if restored != original or removed != len(hooks):
        raise ValueError("trace must consist only of the recorded diagnostic pairs")
    proposal = hoist_proposal(original)
    optimized_path = base / "optimize-receipt.json"
    if optimized_path.is_file():
        optimized = json.loads(optimized_path.read_text())
        if optimized.get("exit") != 0 or "-O2" not in optimized.get("argv", []):
            parser.error("base optimized compiler receipt is not a successful -O2 command")
        command_source = "optimize-receipt.json"
    else:
        # A fresh probe produces the actual baseline C command in receipt.json.
        # No manually created optimized executable/receipt is a prerequisite:
        # this command will compile the traced source with the explicit flags.
        builds = [item for item in receipt_in.get("commands", [])
                  if item.get("label") == "build_frontend" and item.get("exit") == 0]
        if receipt_in.get("status") != "HISTORICAL_MACHINE_SEED_PASS" or len(builds) != 1:
            parser.error("base lacks one successful, witnessed historical frontend build")
        optimized = dict(builds[0])
        optimized["argv"] = [optimized["argv"][0], "-O2", "-fno-strict-aliasing",
                             *optimized["argv"][1:]]
        command_source = "receipt.json:build_frontend plus explicit -O2 -fno-strict-aliasing"
    inputs = [p for directory in (base / "src", base / "headers", base / "original/lm1/build")
              for p in directory.rglob("*") if p.is_file()]
    inputs += [base / name for name in ("l1trans", "l2_libc.c", "receipt.json")]
    if optimized_path.is_file():
        inputs.append(optimized_path)
    input_hashes = {str(p.relative_to(base)): digest(p) for p in sorted(inputs)}
    out.mkdir(parents=True, exist_ok=False)
    shutil.copytree(base / "src", out / "src")
    (out / "src/l2src/l2trans.lm1").write_text(traced)
    (out / "stderr-trace.patch").write_text(patch(original, traced))
    (out / "validation-hoist.PROPOSAL.patch").write_text(patch(original, proposal))
    recorded_base = str(Path(optimized["cwd"]).parent)
    compile_argv = [arg.replace(recorded_base, str(base))
                    .replace(str(base / "src"), str(out / "src"))
                    .replace(str(base / "l2trans.c"), str(out / "l2trans.c"))
                    for arg in optimized["argv"]]
    if compile_argv.count("-o") != 1:
        raise ValueError("expected exactly one compiler output option")
    output_index = compile_argv.index("-o") + 1
    if output_index >= len(compile_argv) or compile_argv[output_index] not in (
            str(base / "l2trans"), str(base / "l2trans-O2")):
        raise ValueError("unexpected recorded frontend compiler output")
    compile_argv[output_index] = str(out / "l2trans-trace-O2")
    commands = [
        {"name": "historical-b0", "argv": [str(base / "l1trans"), "l2src/l2trans.lm1", str(out / "l2trans.c")],
         "cwd": str(out / "src")},
        {"name": "compile-traced-seed", "argv": compile_argv, "cwd": str(out / "src")},
    ]
    receipt = {"revision": REVISION, "base": str(base), "inputs_sha256": input_hashes,
               "scope": "stderr diagnostics in recovery copy only; no L2 translation",
               "hooks": hooks, "commands": commands, "compiler_command_source": command_source,
               "hoist_proposal_applied": False,
               "exact_original_recovered_by_removing_diagnostics": True,
               "status": "PREPARED_NOT_COMPILED"}
    try:
        if args.build:
            for command in commands:
                began = time.monotonic()
                log = out / (command["name"] + ".log")
                with log.open("wb") as stream:
                    process = subprocess.Popen(command["argv"], cwd=command["cwd"], stdout=stream,
                                               stderr=subprocess.STDOUT, start_new_session=True)
                    try:
                        returncode = process.wait(timeout=180)
                    except BaseException:
                        if process.poll() is None:
                            try:
                                os.killpg(process.pid, signal.SIGKILL)
                            except ProcessLookupError:
                                pass
                        process.wait()
                        raise
                command.update(returncode=returncode, seconds=round(time.monotonic() - began, 6), log=log.name)
                if returncode != 0:
                    raise RuntimeError(f"{command['name']} failed; inspect {log}")
                print(command["name"] + ": PASS", flush=True)
            receipt["status"] = "BUILT_NOT_RUN"
        if any(digest(base / path) != value for path, value in input_hashes.items()):
            raise RuntimeError("a frozen recovery input changed")
        receipt["outputs_sha256"] = {str(p.relative_to(out)): digest(p) for p in sorted(out.rglob("*")) if p.is_file()}
    except BaseException as error:
        receipt.update(status="FAILED", error=type(error).__name__ + ": " + str(error))
        raise
    finally:
        (out / "trace-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(receipt["status"] + " " + str(out / "trace-receipt.json"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
