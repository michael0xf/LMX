#!/bin/sh
# A probe, not a gate: the guarded copy of a C program (guard_heap.py), built by the pinned TinyCC and started once with the four
# arguments of the tool; when a write lands in a guarded page, the function that holds the instruction, and those of the places the
# callers return to, are read from the lines WHERE the copy says at its start (the binary carries no table of symbols).
# Usage: sh guard_run.sh <the guarded copy of the C in the VM> <the folder of the sources in the VM> <a folder in the VM> [<bound, 900>]
set -u
SOURCE="$1"
TREE="$2"
OUT="$3"
BOUND="${4:-900}"
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
mkdir -p "$OUT"
( ulimit -v $(( (4096 + 512) * 1024 )) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$OUT/lmx" "$SOURCE" "$ATOMIC" -pthread > "$OUT/compile.out" 2>&1 )
echo "compile exit $?; $(grep -c warning "$OUT/compile.out") warnings"
[ -x "$OUT/lmx" ] || { head -20 "$OUT/compile.out"; exit 1; }
( cd "$OUT" && ulimit -v $(( (4096 + 512) * 1024 )) && exec timeout "$BOUND" "$OUT/lmx" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" 3 > run.out 2> run.err )
echo "run exit $?"
echo "--- what was said on the output, its first lines:"; head -12 "$OUT/run.out" | cut -c1-250
echo "--- what was said on the error output besides the addresses (its first lines):"; grep -v "^WHERE" "$OUT/run.err" | head -12 | cut -c1-250
if grep -q "^GUARD:" "$OUT/run.err"
then
    python3 - "$OUT/run.err" <<'PY'
import sys
where, fault, stack = [], None, []
for line in open(sys.argv[1], encoding="utf-8", errors="replace"):
    parts = line.split()
    if len(parts) == 4 and parts[0] == "WHERE":
        where.append((int(parts[2], 16), parts[3]))
    elif parts[:1] == ["GUARD:"] and len(parts) > 12 and parts[10] == "from" and parts[11] == "instruction":
        fault = int(parts[12].rstrip(","), 16)
    elif parts[:2] == ["GUARD:", "stack"]:
        stack.append(int(parts[3], 16))
where.sort()
def owner(address):
    below = [row for row in where if row[0] <= address]
    return "%s + %d" % (below[-1][1], address - below[-1][0]) if below else "(no function below)"
print("--- THE INSTRUCTION THAT WROTE INTO THE GUARDED PAGE: %s" % ("0x%x" % fault if fault is not None else "not said"))
if fault is not None:
    print("    in the function: %s" % owner(fault))
    near = [row for row in where if row[0] <= fault][-3:]
    print("    the functions before it in the text: %s" % ", ".join(name for _, name in near))
print("--- THE PLACES ON THE STACK at the fault, each by the function that holds it:")
for address in stack:
    print("    0x%x  %s" % (address, owner(address)))
PY
fi
