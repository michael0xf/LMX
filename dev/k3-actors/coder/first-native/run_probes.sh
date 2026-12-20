#!/bin/sh
# A probe, not a gate: the copy of generation 2's C with heap probes (heap_probes.py), built by the pinned TinyCC and started once with
# the four arguments; the last number the probe says before the death is the place asked of heap_probes.py.
# Usage: sh run_probes.sh <the copy of the C in the VM> <the folder of the sources in the VM> <a folder in the VM for the binary>
set -u
SOURCE="$1"
TREE="$2"
OUT="$3"
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
sed -i 's/    void \* probe = malloc(16);/    { char said[40]; int length = snprintf(said, sizeof(said), "probe %d\\n", n); fwrite(said, 1, length, stderr); fflush(stderr); }\
    void * probe = malloc(16);/' "$SOURCE"
mkdir -p "$OUT"
( ulimit -v $(( (700 + 512) * 1024 )) && exec timeout 300 "$TCC" -B"$TCC_LIBDIR" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$OUT/lmx" "$SOURCE" "$ATOMIC" -pthread > "$OUT/compile.out" 2>&1 )
echo "compile exit $?; $(grep -c warning "$OUT/compile.out") warnings"
[ -x "$OUT/lmx" ] || { head -20 "$OUT/compile.out"; exit 1; }
( cd "$OUT" && ulimit -v $(( (700 + 512) * 1024 )) && exec timeout 120 "$OUT/lmx" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" 3 > run.out 2> run.err )
echo "run exit $?"
echo "--- the last probes said, and what glibc said:"
grep "probe" "$OUT/run.err" | uniq -c | tail -6
grep -v "^probe" "$OUT/run.err" | head -5
echo "--- the lines of the C that hold a probe, with their numbers, and the line after each:"
grep -n -A1 "lm_probe([0-9]" "$SOURCE" | cut -c1-200 | head -40
