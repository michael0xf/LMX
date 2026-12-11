r"""Compile each probe of the case lower_run with gcc, run it and compare what it returns with what the norm gives (lower_run.py).

usage: python -I -B run_probes.py LOWER_RUN_OUT WORKDIR [COMPILER [COMPILER_SUBCOMMAND ...]]
LOWER_RUN_OUT is what the case lower_run printed: for each probe a line `=== run`, its name, `expected N`, then after a line `=== c` the C of its unit, ending at
the next `=== run` or at `=== end`. The C is given a main that prints what the exported entry lmx_probe returns. Without a compiler argument, use LMX_GCC or
gcc on PATH. The flags are -std=c99 -Wall -Wextra -O0. Exit 0 where every probe agrees.
"""
import os
import pathlib
import subprocess
import sys

out = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
work = pathlib.Path(sys.argv[2])
work.mkdir(parents=True, exist_ok=True)
compiler = sys.argv[3:] or [os.environ.get("LMX_GCC", "gcc")]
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
    # the probes of the references call the table of rows the stubs of the library keep: two rows, and the record Lmx of the kernel, which a unit without the layout
    # registry does not declare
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
    compiled = subprocess.run([*compiler, "-std=c99", "-Wall", "-Wextra", "-O0", str(c_file), "-o", str(exe)],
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
sys.exit(0 if results and all(results) else 1)
