"""Check the pre-change generated pointer method and its live admission."""
from pathlib import Path
import shutil
import sys

root = Path.cwd()
kit = root / "dev/pointer_forms/codex/p2911"
sys.path.insert(0, str(kit))
from check_compiled_return_contract import (POINTER_ARG_SOURCE, after, compile_image, installed_method,
                                            run, stamp_method, verify_argument_values)

kind = "s5-held-nested-call-20261204-044131"
stage = root / "build2/opus-lw" / f"stage-{kind}"
prefix = f"opus-{kind}"
graph = stage / f"{prefix}-graph02/graph_trans-prod.exe"
frontend = stage / f"{prefix}-feh01"
driver = stage / f"{prefix}-rt02/driver.o"
cc = [shutil.which("gcc"), "-std=c99", "-I", stage / "headers", "-Werror=implicit-function-declaration"]
base = root / "build2/sol-scope-audit-6mQIUJ7R/compiled-reference-argument-baseline/machine"
base.mkdir()
for entry, slot, result, entries in (("Trial", 3, 0, 1), ("Named", 3, 0, 1), ("Default", 5, 13, 2),
                                     ("Incompatible", 7, 7, 2), ("Mixed", 9, 0, 1), ("Shape", 10, 0, 1)):
    out = base / entry
    out.mkdir()
    emitted = out / "image-generated.lm1"
    run(out / "emit.log", out, graph, 0, "entry", 0, "--", "emit-check", POINTER_ARG_SOURCE, emitted, "native", 1, entry)
    original = emitted.read_text(encoding="utf-8")
    label = installed_method(original, slot)
    assert "lmx_graph_compiled_arguments(" not in original, entry
    (out / "image.lm1").write_text(stamp_method(original, label, "POINTER-ENTRY"), encoding="utf-8", newline="\n")
    machine = compile_image(stage, frontend, driver, out, cc, expected=int(entries == 1))
    assert machine.splitlines().count("POINTER-ENTRY") == entries, (entry, machine)
    verify_argument_values(machine, 7, result, entries, None, "int")
    if entries == 1:
        assert "lmx: R0 was stopped" in machine, entry
    assert "int: item 9" in after(machine), entry
    print(f"{entry}: old machine body entered {entries} times, final result {result}", flush=True)
