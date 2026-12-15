"""gdb traces of the S1 base binaries (run_s1.py build) and of the bare-name probes, in the sandbox-build slot.

    python -I -B trace_s1.py <name> [...]
"""
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = ROOT / "build2/sonnet-s1base"
DRIVER = ROOT / "build2/lmx_dev/native/lmx-dev.exe"
GDB = Path("C:/Qt/Tools/mingw1310_64/bin/gdb.exe")
# name: (watched names, the base answer the binary runs with)
PLAN = {"a1_short_before": (["SumContext"], 5), "a2_path_before": (["base", "const", "SumContext", "sum"], 5),
        "a3_short_after": (["SumContext"], 5), "a4_code_early": (["SumContext"], 1), "b1_box": (["Box"], 12),
        "c1_detached": (["C"], 11), "d1_grandchild": (["K"], 1), "e1_inner": (["Inner", "x"], 1),
        "f1_two_k": (["K"], 1), "z1_bare_const": (["Inner"], 7), "z2_bare_plain": (["Inner"], 7), "f1_before": (["K"], 1), "f1_outer": (["K"], 5),
        "k1_own_name": (["K"], 7)}


def fwd(path):
    return str(path).replace("\\", "/")


builds = {}
for directory in sorted(OUT.glob("build-[0-9][0-9]")):
    for exe in directory.glob("*/p-prod.exe"):
        builds[exe.parent.name] = exe
work = OUT / ("trace-%02d" % (1 + len(list(OUT.glob("trace-[0-9][0-9]")))))
work.mkdir()
for name in sys.argv[1:] or list(PLAN):
    watch, answer = PLAN[name]
    if name not in builds:
        print(name, "no binary")
        continue
    command = work / (name + ".gdb")
    trace = work / (name + ".trace.txt")
    command.write_text('python TRACE_OUT = r"%s"\npython WATCH = %r\nsource %s\n' % (fwd(trace), watch,
                       fwd(HERE / "s1_trace.py")), encoding="utf-8", newline="\n")
    argv = [fwd(DRIVER), "--root", fwd(ROOT), "sandbox-build", "--cwd", fwd(builds[name].parent), "--", fwd(GDB), "-nx",
            "-batch", "-x", fwd(command), "--args", fwd(builds[name]), "0", "entry", str(answer)]
    for attempt in range(60):
        done = subprocess.run(argv, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
        said = (done.stdout + done.stderr).decode("utf-8", "replace")
        if "Pipeline busy" not in said:
            break
        time.sleep(5)
    found = re.search(r"sandbox-build log: (.*)", said)
    log = Path(found.group(1).strip()).read_text(encoding="utf-8", errors="replace") if found else said
    (work / (name + ".gdb.log")).write_text(log, encoding="utf-8", newline="\n")
    lines = trace.read_text(encoding="utf-8").split("\n") if trace.is_file() else []
    print(name, "gdb exit", done.returncode, "| trace lines", len(lines), "|", lines[-2] if len(lines) > 1 else log[-600:])
print(work)
