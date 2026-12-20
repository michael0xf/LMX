#!/bin/sh
# Runs the program of generation 1 that first_native_wsl.sh built, again, and times it: seconds by the clock and the greatest
# resident set of the run in kilobytes (GNU time where it is there). The product of the first run is kept under another name
# and compared with the product of this run.
# Usage: sh first_native_again.sh <out folder in the VM> <tree folder in the VM>
set -u
OUT="$1"
TREE="$2"
cd "$OUT"
[ -f "$OUT/product/lmx.c" ] || { echo "no product of a first run in $OUT/product"; exit 2; }
mkdir -p "$OUT/again"
cp "$OUT/product/lmx.c" "$OUT/again/lmx.first.c"
start=$(date +%s)
LMX_TOOL_RECIPE="$TREE/recipe.lm2" LMX_TOOL_SOURCES="$TREE" LMX_TOOL_PROGRAM="$TREE/tool-program.lm2" \
    LMX_TOOL_PRODUCT="$OUT/again" stdbuf -oL timeout 120 "$OUT/lmx"
code=$?
echo "run exit $code, $(( $(date +%s) - start )) seconds by the clock"
sha256sum "$OUT/again/lmx.first.c" "$OUT/again/lmx.c"
if [ -x /usr/bin/time ]; then
    /usr/bin/time -f "greatest resident set %M KiB, %e s" sh -c \
        "LMX_TOOL_RECIPE='$TREE/recipe.lm2' LMX_TOOL_SOURCES='$TREE' LMX_TOOL_PROGRAM='$TREE/tool-program.lm2' LMX_TOOL_PRODUCT='$OUT/again' '$OUT/lmx'"
    echo "timed run exit $?"
fi
