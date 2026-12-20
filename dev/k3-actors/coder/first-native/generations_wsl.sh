#!/bin/sh
# The generations after the first product (dev/k3-actors/fable/GENERATIONS-20261219.md, section 1): the C that generation 1's tool wrote
# (the product: $OUT/product/lmx.c) is built by the pinned TinyCC — generation 2 —, started on the SAME sources with the four launch
# values as ARGUMENTS (the recipe, the folder of the components, the program file, the folder of the product), and what it answers is
# kept whole; its product — the C of generation 3 — is built the same way, and the two C texts are compared byte for byte (the verdict).
# Every step is bounded in time and in address space and measured; a step that does not end inside its bound is held (124).
# Usage: sh generations_wsl.sh <out folder in the VM> <the folder of the sources in the VM: recipe.lm2, tool-program.lm2, kernel/> [<bound of a run, 900> [<the binary of generation 1 in the VM, to be started on the same sources first: its answer is kept beside generation 2's>]]
set -u
OUT="$1"
TREE="$2"
BOUND="${3:-900}"
GEN1="${4:-}"
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
FLAGS="-B$TCC_LIBDIR -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
LIMIT_KIB=$(( (700 + 512) * 1024 ))
[ -f "$OUT/product/lmx.c" ] || { echo "no product of generation 1 in $OUT/product: the tool wrote none"; exit 2; }
echo "--- free memory at the start, in MiB:"
free -m | sed -n '1,3p'
rm -rf "$OUT/gen2" "$OUT/gen3"
mkdir -p "$OUT/gen2" "$OUT/gen3"
echo "--- generation 2: the product of generation 1 built by TinyCC: $(wc -l < "$OUT/product/lmx.c") lines, $(wc -c < "$OUT/product/lmx.c") bytes"
( ulimit -v "$LIMIT_KIB" && exec /usr/bin/time -f "greatest resident set of the compile %M KiB, %e seconds" -o "$OUT/gen2/compile.time" \
    timeout 300 "$TCC" $FLAGS -o "$OUT/gen2/lmx" "$OUT/product/lmx.c" "$ATOMIC" -pthread > "$OUT/gen2/compile.out" 2>&1 )
code=$?
echo "compile exit $code, $(cat "$OUT/gen2/compile.time" 2>/dev/null)"
[ "$code" = 0 ] || { head -40 "$OUT/gen2/compile.out"; exit 1; }
grep -c "warning" "$OUT/gen2/compile.out" | sed 's/^/warnings of the compile: /'
head -12 "$OUT/gen2/compile.out"
if [ -n "$GEN1" ]
then
    # generation 1 — the kernel translated by the Python bootstrap — on the same sources, with the four launch values of its entry
    mkdir -p "$OUT/gen1" "$OUT/gen1/product"
    echo "--- generation 1 ($GEN1) on the same sources, with the four values of the environment (bound $BOUND seconds):"
    ( cd "$OUT/gen1" && ulimit -v "$LIMIT_KIB" && exec env LMX_TOOL_RECIPE="$TREE/recipe.lm2" LMX_TOOL_SOURCES="$TREE" LMX_TOOL_PROGRAM="$TREE/tool-program.lm2" \
        LMX_TOOL_PRODUCT="$OUT/gen1/product" /usr/bin/time -f "greatest resident set of the run %M KiB, %e seconds" -o "$OUT/gen1/run.time" \
        timeout "$BOUND" "$GEN1" > "$OUT/gen1/run.out" 2> "$OUT/gen1/run.err" )
    echo "run exit $?, $(cat "$OUT/gen1/run.time" 2>/dev/null); $(wc -l < "$OUT/gen1/run.out") lines on the output"
    head -30 "$OUT/gen1/run.out" | cut -c1-300
    head -5 "$OUT/gen1/run.err" | cut -c1-300
    # the same binary of generation 1 a second time on the same sources: a difference from run to run is apart from a difference of the generations
    if [ -f "$OUT/gen1/product/lmx.c" ]
    then
        echo "--- GENERATION 1 AGAINST ITSELF: its product of this run against the product of its first run"
        if cmp -s "$OUT/product/lmx.c" "$OUT/gen1/product/lmx.c"; then echo "GENERATION 1 REPEATS ITS PRODUCT"; else echo "GENERATION 1 DIFFERS FROM RUN TO RUN"; cmp "$OUT/product/lmx.c" "$OUT/gen1/product/lmx.c" | head -2; fi
        sha256sum "$OUT/gen1/product/lmx.c"
    fi
fi
mkdir -p "$OUT/gen3/3"
echo "--- generation 2 started on the same sources with four arguments (bound $BOUND seconds, address space at most $((LIMIT_KIB / 1024)) MiB):"
( cd "$OUT/gen3" && ulimit -v "$LIMIT_KIB" && exec /usr/bin/time -f "greatest resident set of the run %M KiB, %e seconds" -o "$OUT/gen3/run.time" \
    timeout "$BOUND" "$OUT/gen2/lmx" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "3" > "$OUT/gen3/run.out" 2> "$OUT/gen3/run.err" )
code=$?
echo "run exit $code, $(cat "$OUT/gen3/run.time" 2>/dev/null)"
echo "--- WHAT GENERATION 2 SAID: $(wc -l < "$OUT/gen3/run.out") lines on the output, $(wc -l < "$OUT/gen3/run.err") on the error output; the first 40 lines of each:"
head -40 "$OUT/gen3/run.out" | cut -c1-300
head -40 "$OUT/gen3/run.err" | cut -c1-300
ls -la "$OUT/gen3" "$OUT/gen3/3" 2>/dev/null
if [ -f "$OUT/gen3/3/lmx.c" ]
then
    echo "--- generation 3: the product of generation 2: $(wc -l < "$OUT/gen3/3/lmx.c") lines, $(wc -c < "$OUT/gen3/3/lmx.c") bytes; built by TinyCC"
    ( ulimit -v "$LIMIT_KIB" && exec timeout 300 "$TCC" $FLAGS -o "$OUT/gen3/3/lmx" "$OUT/gen3/3/lmx.c" "$ATOMIC" -pthread > "$OUT/gen3/3/compile.out" 2>&1 )
    echo "compile exit $?, $(grep -c warning "$OUT/gen3/3/compile.out") warnings"
    echo "--- THE VERDICT: the C of generation 2 against the C of generation 3, byte for byte"
    if cmp -s "$OUT/product/lmx.c" "$OUT/gen3/3/lmx.c"; then echo "GENERATIONS EQUAL"; else echo "GENERATIONS DIFFER"; cmp "$OUT/product/lmx.c" "$OUT/gen3/3/lmx.c" | head -2; fi
    echo "the first difference by lines, with three lines around it:"
    diff "$OUT/product/lmx.c" "$OUT/gen3/3/lmx.c" | head -8 | cut -c1-240
    echo "lines that differ: $(diff "$OUT/product/lmx.c" "$OUT/gen3/3/lmx.c" | grep -c '^[<>]')"
    sha256sum "$OUT/product/lmx.c" "$OUT/gen3/3/lmx.c" "$OUT/gen2/lmx" "$OUT/gen3/3/lmx" 2>/dev/null
fi
