#!/bin/sh
# The WSL phase of the first native run of generation 1 of the build tool (dev/k3-actors/coder/first-native/first_native.py
# starts it): the C that the Python bootstrap wrote is compiled by the pinned TinyCC with the flags of the kernel natives,
# and the program runs with the four launch values of generation 1.
# Usage: sh first_native_wsl.sh <out folder in the VM> <tree folder in the VM> [<bound of the run in seconds, 600> [<announced peak in MiB, 700>]]
# A native started by hand on WSL (the lead, 20 December): the free memory is printed first; the address space of each step is bounded by the
# announced peak and 512 MiB and each step by a timeout; the resident set of each step is measured and kept beside its output.
set -u
OUT="$1"
TREE="$2"
BOUND="${3:-600}"
PEAK="${4:-700}"
LIMIT_KIB=$(( (PEAK + 512) * 1024 ))
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
if [ ! -f "$OUT/lmx.c" ]; then
    echo "no C to compile: $OUT/lmx.c" >&2
    exit 2
fi
echo "--- free memory at the start, in MiB:"
free -m
rm -f "$OUT/compile.time" "$OUT/tool.out" "$OUT/tool.err" "$OUT/tool.time"
echo "--- the compile by TinyCC: bound 300 seconds, address space at most $((LIMIT_KIB / 1024)) MiB"
( ulimit -v "$LIMIT_KIB" && exec /usr/bin/time -f "greatest resident set of the compile %M KiB, %e seconds" -o "$OUT/compile.time" \
    timeout 300 "$TCC" -B"$TCC_LIBDIR" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$OUT/lmx" "$OUT/lmx.c" "$ATOMIC" -pthread )
code=$?
echo "compile exit $code, $(cat "$OUT/compile.time" 2>/dev/null)"
[ "$code" = 0 ] || exit 1
mkdir -p "$OUT/product" "$OUT/kept"
cd "$OUT"
# the run is bounded: the walk over the reach of the tool took 115 seconds on 20 December; a program that does not end inside the bound is
# held, not waited for (124 is the bound). The tool reports at its end only: its answer is kept whole in tool.out and said here by counts
export LMX_TOOL_RECIPE="$TREE/recipe.lm2" LMX_TOOL_SOURCES="$TREE" LMX_TOOL_PROGRAM="$TREE/tool-program.lm2"
export LMX_TOOL_PRODUCT="$OUT/product" LMX_TOOL_KEEP_UNIT="$OUT/kept"
echo "--- the run of the tool: bound $BOUND seconds, address space at most $((LIMIT_KIB / 1024)) MiB"
( ulimit -v "$LIMIT_KIB" && exec /usr/bin/time -f "greatest resident set of the run %M KiB, %e seconds" -o "$OUT/tool.time" \
    stdbuf -oL timeout "$BOUND" "$OUT/lmx" > "$OUT/tool.out" 2> "$OUT/tool.err" )
echo "run exit $?, $(cat "$OUT/tool.time" 2>/dev/null)"
echo "lines of the answer: $(wc -l < "$OUT/tool.out")"
echo "--- each rule of a refusal with its number:"
grep -v "^in \|^tool" "$OUT/tool.out" | sort | uniq -c | sort -rn | head -80 | cut -c1-400
echo "--- the first 40 lines of the answer:"
head -40 "$OUT/tool.out" | cut -c1-300
echo "--- the last 12 lines of the answer:"
tail -12 "$OUT/tool.out" | cut -c1-300
echo "--- what the error output says, its first lines:"
head -5 "$OUT/tool.err"
ls -la "$OUT/product"
ls -la "$OUT/kept"
if [ -f "$OUT/product/lmx.c" ]; then
    echo "--- the product: $(wc -l < "$OUT/product/lmx.c") lines"
    head -40 "$OUT/product/lmx.c"
    # the product as a program: compiled by the same TinyCC and run with three arguments; its exit is its answer (124 is the bound)
    "$TCC" -B"$TCC_LIBDIR" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$OUT/product/lmx" "$OUT/product/lmx.c" "$ATOMIC" -pthread \
        > "$OUT/product/compile.out" 2>&1
    echo "product compile exit $?"
    if [ -x "$OUT/product/lmx" ]; then
        (cd "$OUT/product" && stdbuf -oL timeout 60 ./lmx one two three > run.out 2> run.err; echo "product run exit $?")
        echo "--- the product's output, its first 20 lines"
        head -20 "$OUT/product/run.out" "$OUT/product/run.err" 2>/dev/null
    else
        echo "--- the product's compile said"
        head -20 "$OUT/product/compile.out"
    fi
fi
