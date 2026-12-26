#!/bin/sh
set -eu
[ "$#" = 2 ] && [ ! -e "$2" ] || { echo "usage: kernel-check.sh TOOL NEW_DIRECTORY" >&2; exit 2; }
D=docs/runtime_server/agent/b3-check
MODULES="$D/probe.lm2" PROGRAM="$D/program.lm2" \
    sh docs/com.mtk.map/http/app/check/build.sh "$1" "$2"
cd "$2"
python3 - <<'PY'
import os
from pathlib import Path
import resource
import subprocess
from textwrap import indent

def limits():
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    memory = 384 * 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (memory, memory))

def check(name, body, *outcome):
    source = "Guest:\n    return: int\n    run:\n" + indent(body + "\n", "        ")
    Path(name + ".lm2").write_text(source)
    log = Path(name + ".log")
    with log.open("w") as output:
        subprocess.run(["./product/lmx"], env=dict(os.environ, B3_SOURCE=source),
                       preexec_fn=limits, timeout=12, check=True,
                       stdout=output, stderr=subprocess.STDOUT)
    lines = log.read_text().splitlines()
    events = [line for line in lines if " used=" not in line]
    if events != ["enter", *outcome, "released"] * 3:
        raise SystemExit(f"{name}: unexpected events\n{log.read_text()}")
    children = [line for line in lines if line.startswith("child used=")]
    if len(children) != 3 or len(set(children)) != 1:
        raise SystemExit(f"{name}: unexpected child sizes {children}")
    print(name, outcome[0], children[0], flush=True)

check("control", "return: 42", "value=42")
check("loop", "n :int 0\nwhile: 1\n    n += 1\nreturn: n", "request", "ended")
check("recursion", r"return: 1 + Guest\run()", "refused",
      "the stack of the interpreter's Thread is at its end")
check("array", "a :[1048576]int\na[1048575] := 73\nreturn: a[1048575]", "value=73")
check("large", "a :[134217728]int\na[0] := 73\nreturn: a[0]", "memory")
check("bounds", "a :[4]int\ni :int 0\nwhile: i < 10\n    a[i] := i\n    i++\nreturn: i",
      "refused", "a failure that no caller handles left the method that was started")
unavailable = "a call of what is not one method of the program is not interpreted yet"
check("c", 'return: c.puts("unexpected")', "refused", unavailable)
check("parse", 'return: sys.fromLmx("Guest")', "refused", unavailable)
print("maximum process RSS (KiB)", resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
PY
