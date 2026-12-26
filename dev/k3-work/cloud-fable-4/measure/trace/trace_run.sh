#!/bin/sh
# trace_run.sh TRACED_TOOL PLAIN_TOOL CASE OUT: one traced translation of the case folder (recipe.lm2, program.lm2 and what the recipe names), its product compared with the
# plain tool's. Writes OUT.tsv (trace_rt.c cf4_dump: a line for each item of the root, then the bytes asked of the arena) and OUT.cells (the cells read in the phases of
# CF4_NEED, 0x78 where it is not given: the two walks outside the reach for `context:`, the declarations of the unit, the printing of the C).
set -u
TRACED=${1:?}; PLAIN=${2:?}; CASE=${3:?}; OUT=${4:?}
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$CASE" || exit 2
rm -rf "$OUT.plain" "$OUT.traced" && mkdir -p "$OUT.plain" "$OUT.traced" || exit 2
"$PLAIN" recipe.lm2 "$CASE" program.lm2 "$OUT.plain" > "$OUT.said" 2>&1 || { cat "$OUT.said"; echo "the plain tool refused the case"; exit 2; }
CF4_NEED=${CF4_NEED:-0x78} CF4_TRACE="$OUT.tsv" CF4_CELLS="$OUT.cells" gdb -q -batch -x "$HERE/trace_gdb.py" --args "$TRACED" recipe.lm2 "$CASE" program.lm2 "$OUT.traced" > "$OUT.gdb" 2>&1
cmp -s "$OUT.plain/lmx.c" "$OUT.traced/lmx.c" && cmp -s "$OUT.plain/lmx.lmx" "$OUT.traced/lmx.lmx" || { echo "DIFFERENT PRODUCT under the trace"; exit 1; }
echo "traced: $OUT.tsv, the product is the plain tool's"
