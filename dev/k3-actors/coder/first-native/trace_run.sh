#!/bin/sh
# A probe, not a gate: a copy of a C program with lines of trace inserted after lines of its own (heap_probes.py with `n=<the line>|<text>`),
# built by the pinned TinyCC and started once with the four arguments of the tool; what it said is printed.
# Usage: sh trace_run.sh <the copy of the C in the VM> <the folder of the sources in the VM> <a folder in the VM> [<bound, 900>]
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
echo "--- the error output, its first 60 lines:"; head -60 "$OUT/run.err" | cut -c1-250
echo "--- the output, its first 20 lines:"; head -20 "$OUT/run.out" | cut -c1-250
