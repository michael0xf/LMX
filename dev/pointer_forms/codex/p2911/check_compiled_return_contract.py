"""Run inside lmx-dev sandbox-build with STAGE LABEL OUTPUT."""

import argparse
import hashlib
import re
import shutil
import subprocess
from pathlib import Path


SOURCE = Path(__file__).with_name("compiled-return-contract.lm3")
FN_SOURCE = SOURCE.with_name("compiled-fn-return-contract.lm3")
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


def compile_image(stage, frontend, driver, out, cc, *objects):
    run(out / "image-l1.log", stage / "src", frontend / "l1trans.exe", out / "image.lm1", out / "image.c")
    run(out / "image-cc.log", out, *cc, "-Dmain=l2_generated_main",
        "-Dlmx_root_launch_tapped=l2_driver_root_launch_tapped", "-c", "image.c", "-o", "image.o")
    run(out / "link.log", out, cc[0], "image.o", *objects, driver, frontend / "l2_libc.o", "-o", "proof.exe")
    return run(out / "compiled.log", out, out / "proof.exe", 0, "entry", 0, "--")


def check_emitted_fn(stage, frontend, driver, out, cc, graph, entry):
    out.mkdir()
    baseline = after(run(out / "walker.log", out, graph, 0, "entry", 4, "--", "run", FN_SOURCE, 1, entry))
    if not all(field in baseline for field in ("int: edited 1", "size_t: before 3000000000", "size_t: after 0")):
        raise RuntimeError("the interpreted fn did not reach the changed return")
    emitted = out / "image-generated.lm1"
    run(out / "emit.log", out, graph, 0, "entry", 0, "--", "emit-check", FN_SOURCE, emitted, "native", 1, entry)
    original = emitted.read_text(encoding="utf-8")
    signatures = re.findall(r'fn: lm_graph_signature(\d+) [^\n]+\n'
                            r' +return: lmx_graph_compiled_signature\(l2_g, lmx_graph_intern\("size_t",', original)
    if len(signatures) != 1:
        raise RuntimeError("the emitted fn lacks a unique wide signature")
    pattern = rf"(    fn: lm_graph_method{signatures[0]} [^\n]+\n)"
    instrumented, count = re.subn(pattern, lambda match: match[1] + '        c.fputs("FN-ENTRY\\n", c.stdout)\n', original)
    if count != 1:
        raise RuntimeError("could not instrument the emitted fn entry")
    if entry == "Nested":
        if "lmx_graph_invoke_values_variant(" not in original:
            raise RuntimeError("the nested trial lacks a generated caller")
        caller = rf"(    fn: lm_graph_method(?!{signatures[0]} )\d+ [^\n]+\n)"
        instrumented, count = re.subn(caller, lambda match: match[1] + '        c.fputs("FN-CALLER\\n", c.stdout)\n',
                                      instrumented)
        if count == 0:
            raise RuntimeError("could not instrument the generated caller")
    (out / "image.lm1").write_text(instrumented, encoding="utf-8", newline="\n")
    log = compile_image(stage, frontend, driver, out, cc)
    if (log.splitlines().count("FN-ENTRY") != 2
            or not all(field in after(log) for field in ("int: edited 1", "size_t: after 3000000000"))):
        raise RuntimeError("the fn did not keep its emitted ABI across the live return edit")
    if entry == "Nested" and log.splitlines().count("FN-CALLER") != 1:
        raise RuntimeError("the two calls did not come from the compiled caller")
    print(f"{entry}: both calls used the compiled fn entry across the live return edit")


def check_structural_trial(stage, frontend, driver, out, cc, graph, entry, refusal, replacement, module):
    out.mkdir()
    expected = (*EXPECTED_FIELDS, D_FIELDS + replacement)
    baseline = run(out / "walker.log", out, graph, 0, "entry", refusal, "--", "run", SOURCE, 1, entry)
    snapshot = after(baseline)
    if (f"graph: run answered {refusal}" not in baseline or "size_t: after 0" not in snapshot
            or not all(field in snapshot for field in expected)):
        raise RuntimeError("the interpreted trial did not reach the changed return")

    emitted = out / "image-generated.lm1"
    run(out / "emit.log", out, graph, 0, "entry", 0, "--", "emit-check", SOURCE, emitted, "forced", 1, entry)
    original = emitted.read_text(encoding="utf-8")
    boundary = "        return: 0\n    end: l2_program_build\n"
    point = "\nfn: l2_program_qualified_count"
    if original.count(boundary) != 1 or original.count(point) != 1:
        raise RuntimeError("could not locate the generated image installation point")
    (out / "image.lm1").write_text(original.replace(point, ADAPTER + point).replace(boundary, INSTALL + boundary),
                                  encoding="utf-8", newline="\n")
    compiled = compile_image(stage, frontend, driver, out, cc, module)
    if compiled.splitlines().count("ABI-ENTRY") != 2:
        raise RuntimeError("the ordinary named calls did not both enter the emitted module")
    snapshot = after(compiled)
    if "size_t: after 3000000000" not in snapshot or not all(field in snapshot for field in expected):
        raise RuntimeError("the old machine result or neighboring data changed")
    print(f"{entry}: walker refused; both ordinary machine calls returned 3000000000")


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
    l1 = frontend / "l1trans.exe"
    gcc = shutil.which("gcc")
    if not gcc:
        raise RuntimeError("missing GCC from the pinned toolchain")

    translated = after(run(out / "translate.log", out, graph, 0, "entry", 0, "--",
                           "run", SOURCE, 1, "Translate"))
    text = re.search(r"\bl1 \[([0-9 -]+)\]", translated)
    if not text or "(errors)" not in translated:
        raise RuntimeError("sys\\translate did not return its L1 with zero errors")
    library = out / "translated.lm1"
    library.write_bytes(bytes(int(code) & 255 for code in text[1].split()))

    cc = [gcc, "-std=c99", "-I", stage / "headers", "-Werror=implicit-function-declaration"]
    run(out / "library-l1.log", stage / "src", l1, library, out / "translated.c")
    module = out / "translated.o"
    run(out / "library-cc.log", out, *cc, "-Dlm_graph_method0=fixture_result_method",
        "-Dlm_graph_signature0=fixture_result_signature", "-c", "translated.c", "-o", module)

    check_structural_trial(stage, frontend, driver, out / "different-return", cc, graph,
                           "Trial", 4, "    return: int", module)
    check_structural_trial(stage, frontend, driver, out / "missing-return", cc, graph,
                           "NoReturn", 5, "    int: replacement 19", module)
    print(f"Translated L1 SHA-256 {hashlib.sha256(library.read_bytes()).hexdigest()}")
    check_emitted_fn(stage, frontend, driver, out / "fn", cc, graph, "Trial")
    check_emitted_fn(stage, frontend, driver, out / "fn-nested", cc, graph, "Nested")


if __name__ == "__main__":
    main()
