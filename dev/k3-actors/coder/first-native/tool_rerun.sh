#!/bin/sh
# The program of generation 1 that first_native_wsl.sh built, run again with a longer bound (the tool reports at its end only, and
# the real walk over the reach of the tool takes longer than the 110 seconds of that script). The tool's answer is kept whole in a
# file (tool.out) and said here by counts: each rule with its number, the first lines and the last. Where the tool wrote a product,
# the product is compiled by the same TinyCC and run with three arguments, as first_native_wsl.sh does.
# Usage: sh tool_rerun.sh <out folder in the VM> <tree folder in the VM> <bound in seconds>
set -u
OUT="$1"
TREE="$2"
BOUND="$3"
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
cd "$OUT" || exit 2
[ -x "$OUT/lmx" ] || { echo "no program in $OUT"; exit 2; }
[ -f "$TREE/recipe.lm2" ] || { echo "no recipe in $TREE"; exit 2; }
rm -rf "$OUT/product" "$OUT/kept" "$OUT/tool.out" "$OUT/tool.err" "$OUT/tool.time"
mkdir -p "$OUT/product" "$OUT/kept"
start=$(date +%s)
LMX_TOOL_RECIPE="$TREE/recipe.lm2" LMX_TOOL_SOURCES="$TREE" LMX_TOOL_PROGRAM="$TREE/tool-program.lm2" \
    LMX_TOOL_PRODUCT="$OUT/product" LMX_TOOL_KEEP_UNIT="$OUT/kept" /usr/bin/time -f "greatest resident set of the run %M KiB" -o "$OUT/tool.time" \
    stdbuf -oL timeout "$BOUND" "$OUT/lmx" > "$OUT/tool.out" 2> "$OUT/tool.err"
code=$?
echo "run exit $code, $(( $(date +%s) - start )) seconds by the clock, $(tail -1 "$OUT/tool.time")"
echo "lines of the answer: $(wc -l < "$OUT/tool.out")"
echo "--- each rule of a refusal with its number (the lines that are no place, no tool line):"
grep -v "^in \|^tool\|^tool_entry" "$OUT/tool.out" | sort | uniq -c | sort -rn | head -80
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
    "$TCC" -B"$TCC_LIBDIR" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$OUT/product/lmx" "$OUT/product/lmx.c" "$ATOMIC" -pthread \
        > "$OUT/product/compile.out" 2>&1
    echo "product compile exit $?"
    if [ -x "$OUT/product/lmx" ]; then
        (cd "$OUT/product" && stdbuf -oL timeout 60 ./lmx one two three > run.out 2> run.err; echo "product run exit $?")
        head -20 "$OUT/product/run.out" "$OUT/product/run.err" 2>/dev/null
    else
        head -20 "$OUT/product/compile.out"
    fi
fi
