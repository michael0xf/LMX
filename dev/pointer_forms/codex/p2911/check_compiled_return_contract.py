"""Run inside lmx-dev sandbox-build with STAGE LABEL OUTPUT."""

import argparse
import hashlib
import re
import shutil
import subprocess
from pathlib import Path


SOURCE = Path(__file__).with_name("compiled-return-contract.lm3")
FN_SOURCE = SOURCE.with_name("compiled-fn-return-contract.lm3")
ARG_SOURCE = SOURCE.with_name("compiled-structural-argument-contract.lm3")
FN_ARG_SOURCE = SOURCE.with_name("compiled-fn-argument-contract.lm3")
POINTER_ARG_SOURCE = SOURCE.with_name("compiled-pointer-argument-contract.lm3")
NESTED_SOURCE = SOURCE.with_name("compiled-nested-call-contract.lm3")
NESTED_GC_SOURCE = SOURCE.with_name("compiled-nested-call-gc.lm3")
AFTER = re.compile(r"^GRAPH-AFTER-BEGIN\n(.*?)^GRAPH-AFTER-END$", re.MULTILINE | re.DOTALL)
D_FIELDS = "D:\n    size_t: n 3000000000\n    int: marker 77\n"
EXPECTED_FIELDS = ("size_t: before 3000000000", "    int: marker 19")
INSTALL = """        @: Lmx fixture_data (cast: (@: Lmx) lmx_graph_get_in(l2_g, l2_program_unit, lmx_graph_named(l2_g, l2_program_unit, lmx_graph_intern("D", 1U))))
        if: fixture_data = 0
            return: 1
        @: Lmx fixture_code (cast: (@: Lmx) lmx_graph_get_in(l2_g, fixture_data, lmx_graph_named(l2_g, fixture_data, lmx_graph_intern("C", 1U))))
        @: Lmx fixture_signature fixture_result_signature(l2_g)
        if: fixture_code = 0 || fixture_signature = 0
            return: 1
        if: lmx_native_install(arena, fixture_code, (cast: (LmxPrimitiveEntry) fixture_entry), fixture_signature, 0, "fixture_entry", 0, 0) != 0
            return: 1
"""
ADAPTER = r"""
prototype:
    fn: fixture_result_signature (@: LmxGraph g) @: Lmx
    fn: fixture_result_method (@: void owner; @@: void refs; size_t: nargs; @: void dest; @@: void out; @: LmxArena arena; @: Lmx code; @: LmxWalkValue input; @: LmxWalkValue result) int
end: prototype

external:
    fn: fixture_entry (@: void owner; @@: void refs; size_t: nargs; @: void dest; @@: void out; @: LmxArena arena; @: Lmx code; @: LmxWalkValue input; @: LmxWalkValue result) int
        c.fputs("ABI-ENTRY\n", c.stdout)
        return: fixture_result_method(owner, refs, nargs, dest, out, arena, code, input, result)
    end: fixture_entry
end: external

"""


def run(log, cwd, *command):
    args = [arg.as_posix() if isinstance(arg, Path) else str(arg) for arg in command]
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=120)
    output = result.stdout + result.stderr
    log.write_text(f"{args}\n{output}", encoding="utf-8")
    if result.returncode:
        raise RuntimeError(f"exit {result.returncode}, see {log}")
    return output


def after(log):
    match = AFTER.search(log)
    if not match:
        raise RuntimeError("missing final Graph snapshot")
    return match[1]


def compile_image(stage, frontend, driver, out, cc, *objects, expected=0):
    run(out / "image-l1.log", stage / "src", frontend / "l1trans.exe", out / "image.lm1", out / "image.c")
    run(out / "image-cc.log", out, *cc, "-Dmain=l2_generated_main",
        "-Dlmx_root_launch_tapped=l2_driver_root_launch_tapped", "-c", "image.c", "-o", "image.o")
    run(out / "link.log", out, cc[0], "image.o", *objects, driver, frontend / "l2_libc.o", "-o", "proof.exe")
    return run(out / "compiled.log", out, out / "proof.exe", 0, "entry", expected, "--")


def stamp_method(l1, label, stamp):
    pattern = rf"(    fn: lm_graph_method{label} [^\n]+\n)"
    instrumented, count = re.subn(pattern, lambda match: match[1] + f'        c.fputs("{stamp}\\n", c.stdout)\n', l1)
    if count == 0:
        raise RuntimeError(f"could not instrument the emitted entry {label}")
    return instrumented


def installed_method(l1, slot):
    labels = re.findall(rf"l2_method: .*lmx_graph_get_in\(l2_g, lmx_call_code, {slot}U\)\)\n"
                        r" +l2_signature: lm_graph_signature(\d+)\(l2_g\)", l1)
    if len(labels) != 1:
        raise RuntimeError(f"expected one typed machine entry for source slot {slot}, got {labels}")
    return labels[0]


def check_emitted_fn(stage, frontend, driver, out, cc, graph, entry):
    out.mkdir()
    baseline = after(run(out / "walker.log", out, graph, 0, "entry", 4, "--", "run", FN_SOURCE, 1, entry))
    if not all(field in baseline for field in ("int: edited 1", "size_t: before 3000000000", "size_t: after 0")):
        raise RuntimeError("the interpreted fn did not reach the changed return")
    emitted = out / "image-generated.lm1"
    run(out / "emit.log", out, graph, 0, "entry", 0, "--", "emit-check", FN_SOURCE, emitted, "native", 1, entry)
    original = emitted.read_text(encoding="utf-8")
    signatures = re.findall(r'fn: lm_graph_signature(\d+) [^\n]+\n'
                            r' +@: Lmx l2_signature lmx_graph_compiled_signature\(l2_g, lmx_graph_intern\("size_t",',
                            original)
    if len(signatures) != 1:
        raise RuntimeError("the emitted fn lacks a unique wide signature")
    instrumented = stamp_method(original, signatures[0], "FN-ENTRY")
    if entry == "Nested":
        if "lmx_graph_invoke_values_variant(" not in original:
            raise RuntimeError("the nested trial lacks a generated caller")
        instrumented = stamp_method(instrumented, rf"(?!{signatures[0]} )\d+", "FN-CALLER")
    (out / "image.lm1").write_text(instrumented, encoding="utf-8", newline="\n")
    log = compile_image(stage, frontend, driver, out, cc)
    if (log.splitlines().count("FN-ENTRY") != 2
            or not all(field in after(log) for field in ("int: edited 1", "size_t: after 3000000000"))):
        raise RuntimeError("the fn did not keep its emitted ABI across the live return edit")
    if entry == "Nested" and log.splitlines().count("FN-CALLER") != 1:
        raise RuntimeError("the two calls did not come from the compiled caller")
    print(f"{entry}: both calls used the compiled fn entry across the live return edit")


def attach_translated_module(stage, frontend, driver, out, cc, graph, source, entry, module):
    emitted = out / "image-generated.lm1"
    run(out / "emit.log", out, graph, 0, "entry", 0, "--", "emit-check", source, emitted, "forced", 1, entry)
    original = emitted.read_text(encoding="utf-8")
    boundary = "        return: 0\n    end: l2_program_build\n"
    point = "\nfn: l2_program_qualified_count"
    if original.count(boundary) != 1 or original.count(point) != 1:
        raise RuntimeError("could not locate the generated image installation point")
    (out / "image.lm1").write_text(original.replace(point, ADAPTER + point).replace(boundary, INSTALL + boundary),
                                  encoding="utf-8", newline="\n")
    return compile_image(stage, frontend, driver, out, cc, module)


def check_structural_trial(stage, frontend, driver, out, cc, graph, entry, refusal, replacement, module):
    out.mkdir()
    expected = (*EXPECTED_FIELDS, D_FIELDS + replacement)
    baseline = run(out / "walker.log", out, graph, 0, "entry", refusal, "--", "run", SOURCE, 1, entry)
    snapshot = after(baseline)
    if (f"graph: run answered {refusal}" not in baseline or "size_t: after 0" not in snapshot
            or not all(field in snapshot for field in expected)):
        raise RuntimeError("the interpreted trial did not reach the changed return")
    compiled = attach_translated_module(stage, frontend, driver, out, cc, graph, SOURCE, entry, module)
    if compiled.splitlines().count("ABI-ENTRY") != 2:
        raise RuntimeError("the ordinary named calls did not both enter the emitted module")
    snapshot = after(compiled)
    if "size_t: after 3000000000" not in snapshot or not all(field in snapshot for field in expected):
        raise RuntimeError("the old machine result or neighboring data changed")
    print(f"{entry}: walker refused; both ordinary machine calls returned 3000000000")


def build_translated(stage, frontend, out, cc, graph, source):
    out.mkdir(exist_ok=True)
    translated = after(run(out / "translate.log", out, graph, 0, "entry", 0, "--",
                           "run", source, 1, "Translate"))
    text = re.search(r"\bl1 \[([0-9 -]+)\]", translated)
    if not text or "(errors)" not in translated:
        raise RuntimeError("sys\\translate did not return its L1 with zero errors")
    library = out / "translated.lm1"
    library.write_bytes(bytes(int(code) & 255 for code in text[1].split()))
    run(out / "library-l1.log", stage / "src", frontend / "l1trans.exe", library, out / "translated.c")
    module = out / "translated.o"
    run(out / "library-cc.log", out, *cc, "-Dlm_graph_method0=fixture_result_method",
        "-Dlm_graph_signature0=fixture_result_signature", "-c", "translated.c", "-o", module)
    return library, module


def verify_argument_values(log, before, result, entries, ticks, value_type="size_t"):
    snapshot = after(log)
    expected = [f"{value_type}: before {before}", f"{value_type}: after {result}",
                f"int: entries {entries}", "int: edited 1"]
    if ticks is not None:
        expected.append(f"int: ticks {ticks}")
    fields = {line.strip() for line in snapshot.splitlines()}
    for field in expected:
        if field not in fields:
            raise RuntimeError(f"missing {field} in final snapshot")


def check_argument_trial(stage, frontend, driver, out, cc, graph, source, entry, refusal, module=None):
    out.mkdir()
    before, expected = (11, 23) if entry == "Default" else (3000000000, 3000000000)
    ticks = int(entry == "Default") if source == FN_ARG_SOURCE else None
    walker = run(out / "walker.log", out, graph, 0, "entry", refusal, "--", "run", source, 1, entry)
    if refusal and f"graph: run answered {refusal}" not in walker:
        raise RuntimeError(f"missing walker refusal {refusal}")
    verify_argument_values(walker, before, 0 if refusal else expected, 1 if refusal else 2, ticks)

    if module is not None:
        machine = attach_translated_module(stage, frontend, driver, out, cc, graph, source, entry, module)
        stamp = "ABI-ENTRY"
    else:
        emitted = out / "image-generated.lm1"
        run(out / "emit.log", out, graph, 0, "entry", 0, "--", "emit-check", source, emitted, "native", 1, entry)
        original = emitted.read_text(encoding="utf-8")
        # choose is the third source field, after Seen and Wide.
        installed = installed_method(original, 2)
        stamp = "FN-ENTRY"
        instrumented = stamp_method(original, installed, stamp)
        if entry == "Nested":
            instrumented = stamp_method(instrumented, rf"(?!{installed} )\d+", "FN-CALLER")
        (out / "image.lm1").write_text(instrumented, encoding="utf-8", newline="\n")
        machine = compile_image(stage, frontend, driver, out, cc)
        if entry == "Nested" and machine.splitlines().count("FN-CALLER") != 1:
            raise RuntimeError("the second call did not use the compiled caller")
    if machine.splitlines().count(stamp) != 2:
        raise RuntimeError("the call did not enter the same emitted method twice")
    verify_argument_values(machine, before, expected, 2, ticks)
    print(f"{source.stem}/{entry}: two machine entries, {before} then {expected}")


def check_pointer_argument_trial(stage, frontend, driver, out, cc, graph, entry, slot, walker_status,
                                 walker_result, machine_result, machine_entries):
    out.mkdir()
    walker = run(out / "walker.log", out, graph, 0, "entry", walker_status, "--", "run", POINTER_ARG_SOURCE, 1, entry)
    if walker_status and f"graph: run answered {walker_status}" not in walker:
        raise RuntimeError(f"missing walker refusal {walker_status}")
    verify_argument_values(walker, 7, walker_result, 1 if walker_status else 2, None, "int")

    emitted = out / "image-generated.lm1"
    run(out / "emit.log", out, graph, 0, "entry", 0, "--", "emit-check", POINTER_ARG_SOURCE, emitted, "native", 1, entry)
    original = emitted.read_text(encoding="utf-8")
    label = installed_method(original, slot)
    header = re.search(rf"    fn: lm_graph_signature_inputs{label} .*?end: lm_graph_signature_inputs{label}$",
                       original, re.MULTILINE | re.DOTALL)
    if (not header or 'lmx_types_pointer_of(arena, (cast: (@: Lmx)' not in header[0]
            or 'lmx_graph_compiled_typed_argument(l2_g, l2_arguments, 0U, lmx_graph_intern("p", 1U)' not in header[0]):
        raise RuntimeError("the emitted argument header lacks the typed pointer and original name")
    if (entry == "Mixed"
            and 'lmx_graph_compiled_argument(l2_g, l2_arguments, 1U, lmx_graph_intern("increment",' not in header[0]):
        raise RuntimeError("the scalar argument is missing next to the pointer")
    if entry == "Shape" and "lmx_types_array_of(arena," not in header[0]:
        raise RuntimeError("the emitted pointer header lost the array's shape")
    (out / "image.lm1").write_text(stamp_method(original, label, "POINTER-ENTRY"), encoding="utf-8", newline="\n")
    expect_stop = entry == "Incompatible"
    machine = compile_image(stage, frontend, driver, out, cc, expected=int(expect_stop))
    if machine.splitlines().count("POINTER-ENTRY") != machine_entries:
        raise RuntimeError(f"unexpected count of machine entries, see {out / 'compiled.log'}")
    verify_argument_values(machine, 7, machine_result, machine_entries, None, "int")
    targets = ("int: first 7", "int: second 13", "int: item 9", "[2]int: a [1 7]", "[2]int: b [2 13]")
    snapshot = after(machine)
    if not all(field in snapshot for field in targets):
        raise RuntimeError("pointer argument reception changed a target")
    if expect_stop and "lmx: R0 was stopped" not in machine:
        raise RuntimeError("incompatible address was not refused before the second machine entry")
    print(f"{POINTER_ARG_SOURCE.stem}/{entry}: {machine_entries} machine entries, 7 then {machine_result}")


def check_nested_trial(stage, frontend, driver, out, cc, graph, entry, refusal, walker_producers):
    out.mkdir()
    walker = run(out / "walker.log", out, graph, 0, "entry", refusal, "--", "run", NESTED_SOURCE, 1, entry)
    baseline = {line.strip() for line in after(walker).splitlines()}
    expected = {"size_t: before 3000000000", "size_t: after 0", "int: bodies 1", "int: edited 1",
                f"int: producers {walker_producers}"}
    if f"graph: run answered {refusal}" not in walker or not expected.issubset(baseline):
        raise RuntimeError(f"{entry}: the walker did not reach the expected refusal")

    emitted = out / "image-generated.lm1"
    run(out / "emit.log", out, graph, 0, "entry", 0, "--", "emit-check", NESTED_SOURCE, emitted, "native", 1, entry)
    original = emitted.read_text(encoding="utf-8")
    # Seen and Wide precede choose and effect. toggle is the sixth field.
    machine = stamp_method(original, installed_method(original, 2), "CHOOSE-ENTRY")
    machine = stamp_method(machine, installed_method(original, 3), "EFFECT-ENTRY")
    second_producer = "EFFECT-ENTRY"
    if entry == "During":
        machine = stamp_method(machine, installed_method(original, 5), "TOGGLE-ENTRY")
        second_producer = "TOGGLE-ENTRY"
    (out / "image.lm1").write_text(machine, encoding="utf-8", newline="\n")
    log = compile_image(stage, frontend, driver, out, cc)
    markers = {"CHOOSE-ENTRY", "EFFECT-ENTRY", "TOGGLE-ENTRY"}
    order = [line for line in log.splitlines() if line in markers]
    snapshot = {line.strip() for line in after(log).splitlines()}
    expected = {"size_t: before 3000000000", "size_t: after 3000000000", "int: bodies 2",
                "int: producers 2", "int: edited 1"}
    if order != ["EFFECT-ENTRY", "CHOOSE-ENTRY", second_producer, "CHOOSE-ENTRY"] or not expected.issubset(snapshot):
        raise RuntimeError(f"{entry}: unexpected native call order {order} or result, see {out / 'compiled.log'}")
    print(f"{entry}: two nested producers and two machine receivers in order, result 3000000000")


def check_nested_replacement(stage, frontend, driver, out, cc, graph):
    out.mkdir()
    emitted = out / "image-generated.lm1"
    run(out / "emit.log", out, graph, 0, "entry", 0, "--", "emit-check", NESTED_GC_SOURCE, emitted,
        "native", 1, "Trial")
    original = emitted.read_text(encoding="utf-8")
    first = installed_method(original, 2)
    prototype = (
        "prototype:\n"
        "    fn: fixture_replace_nested_variants (@: LmxArena arena; @: Lmx code) int\n"
        "end: prototype\n\n"
    )
    first_entry = rf"(    fn: lm_graph_method{first} [^\n]+\n)"
    replacement = (
        "        if: fixture_replace_nested_variants(lmx_call_arena, lmx_call_code) != 0\n"
        "            return: 1\n"
    )
    image, count = re.subn(first_entry, lambda match: match[1] + replacement, original)
    if count != 1:
        raise RuntimeError("could not attach the replacement to first()")
    point = "\nfn: l2_program_qualified_count"
    if image.count(point) != 1:
        raise RuntimeError("could not declare the replacement fixture")
    image = image.replace(point, "\n" + prototype + point)
    stamps = ((3, "LATER-ENTRY"), (4, "REPLACEMENT-LATER-ENTRY"),
              (5, "OUTER-ENTRY"), (6, "REPLACEMENT-OUTER-ENTRY"))
    for slot, stamp in stamps:
        image = stamp_method(image, installed_method(original, slot), stamp)
    (out / "image.lm1").write_text(image, encoding="utf-8", newline="\n")

    fixture = out / "replace.o"
    run(out / "fixture-cc.log", out, *cc, "-c", NESTED_GC_SOURCE.with_suffix(".c"), "-o", fixture)
    log = compile_image(stage, frontend, driver, out, cc, fixture)
    markers = {stamp for _, stamp in stamps}
    order = [line for line in log.splitlines() if line in markers or line.startswith("VARIANTS-AFTER-SWEEP ")]
    snapshot = {line.strip() for line in after(log).splitlines()}
    if (order != ["REPLACEMENT-LATER-ENTRY", "REPLACEMENT-OUTER-ENTRY", "VARIANTS-AFTER-SWEEP 1 1",
                  "LATER-ENTRY", "OUTER-ENTRY"]
            or not {"size_t: warmed 3000000000", "size_t: result 3000000000"}.issubset(snapshot)):
        raise RuntimeError(f"unexpected variant lifetime or call order {order}, see {out / 'compiled.log'}")
    print("Replacement: the original nested and outer entries survived the sweep and both ran")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", type=Path)
    parser.add_argument("label")
    parser.add_argument("output", type=Path)
    options = parser.parse_args()
    stage = options.stage.resolve(strict=True)
    out = options.output.resolve()
    out.mkdir(parents=True)
    prefix = f"opus-{options.label}"
    graph = stage / f"{prefix}-graph02/graph_trans-prod.exe"
    frontend = stage / f"{prefix}-feh01"
    driver = stage / f"{prefix}-rt02/driver.o"
    gcc = shutil.which("gcc")
    if not gcc:
        raise RuntimeError("missing GCC from the pinned toolchain")

    cc = [gcc, "-std=c99", "-I", stage / "headers", "-Werror=implicit-function-declaration"]
    library, module = build_translated(stage, frontend, out, cc, graph, SOURCE)
    check_structural_trial(stage, frontend, driver, out / "different-return", cc, graph,
                           "Trial", 4, "    return: int", module)
    check_structural_trial(stage, frontend, driver, out / "missing-return", cc, graph,
                           "NoReturn", 5, "    int: replacement 19", module)
    print(f"Translated L1 SHA-256 {hashlib.sha256(library.read_bytes()).hexdigest()}")
    check_emitted_fn(stage, frontend, driver, out / "fn", cc, graph, "Trial")
    check_emitted_fn(stage, frontend, driver, out / "fn-nested", cc, graph, "Nested")

    library, module = build_translated(stage, frontend, out / "argument-module", cc, graph, ARG_SOURCE)
    if ('lmx_graph_compiled_argument(l2_g, l2_arguments, 1U, lmx_graph_intern("x", 1U)'
            not in library.read_text(encoding="utf-8")):
        raise RuntimeError("the emitted argument header lost the physical slot after return")
    for entry, refusal in (("Named", 5), ("Explicit", 5), ("Default", 0)):
        check_argument_trial(stage, frontend, driver, out / f"argument-structure-{entry}", cc, graph,
                             ARG_SOURCE, entry, refusal, module)
    for entry, refusal in (("Named", 5), ("Nested", 4), ("Default", 0)):
        check_argument_trial(stage, frontend, driver, out / f"argument-fn-{entry}", cc, graph,
                             FN_ARG_SOURCE, entry, refusal)
    for case in (("Trial", 3, 4, 0, 13, 2), ("Named", 3, 5, 0, 13, 2), ("Default", 5, 0, 13, 13, 2),
                 ("Incompatible", 7, 0, 7, 0, 1), ("Mixed", 9, 5, 0, 17, 2), ("Shape", 10, 4, 0, 13, 2)):
        check_pointer_argument_trial(stage, frontend, driver, out / f"argument-pointer-{case[0]}", cc, graph, *case)
    for entry, refusal, producers in (("Trial", 4, 1), ("Both", 4, 2), ("During", 11, 2),
                                      ("Grouped", 4, 2), ("Removed", 5, 1)):
        check_nested_trial(stage, frontend, driver, out / f"nested-{entry}", cc, graph, entry, refusal, producers)
    check_nested_replacement(stage, frontend, driver, out / "nested-replacement", cc, graph)


if __name__ == "__main__":
    main()
