#!/bin/sh
# The run of a refusal of the program of generation 1 that first_native_wsl.sh built: the stand-in of the walk answers two
# diagnostics (LMX_STAND_IN_REFUSE), and the tool must report both and answer 11 (its code for «the source is refused on its
# way to C: the operator has reported the place»), and write no product. The four launch values are those of the first run.
# Usage: sh first_native_refuse.sh <out folder in the VM> <tree folder in the VM>
set -u
OUT="$1"
TREE="$2"
cd "$OUT" || exit 2
[ -x "$OUT/lmx" ] || { echo "no program in $OUT"; exit 2; }
rm -rf "$OUT/refused"
mkdir -p "$OUT/refused"
LMX_STAND_IN_REFUSE=1 LMX_TOOL_RECIPE="$TREE/recipe.lm2" LMX_TOOL_SOURCES="$TREE" LMX_TOOL_PROGRAM="$TREE/tool-program.lm2" \
    LMX_TOOL_PRODUCT="$OUT/refused" stdbuf -oL timeout 60 "$OUT/lmx" > "$OUT/refused.out" 2> "$OUT/refused.err"
code=$?
echo "run exit $code"
echo "--- the report"
cat "$OUT/refused.out"
cat "$OUT/refused.err"
echo "--- the product folder (must be empty)"
ls -la "$OUT/refused" | tail -n +2
[ "$code" = 11 ] && [ -z "$(ls -A "$OUT/refused")" ] && echo "REFUSAL PASS" || echo "REFUSAL FAIL"
