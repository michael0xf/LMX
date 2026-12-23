#!/bin/bash
# names_run.sh (haiku, 23 December 2026, for fifth): the names that the interpreter refuses ("a name that no place of the method has is not
# interpreted yet") for the eleven rows of eleven.tsv, on a scratch copy of 97f9f1ea9 whose refusal prints the name first (instrument.py).
# Generation 3 of that copy as mac-sonnet's interpreter_generations.sh builds it (generation 1 = the seed tool of 97f9f1ea9, products 2, 3 and 4,
# 3 and 4 must be equal), mac-haiku's wrapper as build_wrapper.sh builds it (Linux flags, no Mac paths), and run_cases.py (mac-haiku) over the
# eleven rows. Nothing is committed: the scratch copy is in WSL /tmp. One whole run: start it in a quiet window only.
# Usage: names_run.sh <out folder (WSL, not there yet)> <tar of 97f9f1ea9's lmx-dev/kernel-3 and tools/lmx_dev> <generation 1 tool (seed of 97f9f1ea9, with its .lmx beside it)>
set -u
OUT=$1
TAR=$2
G1=$3
HERE=$(cd "$(dirname "$0")" && pwd)
HARN=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/mac-haiku/acceptance
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/src" "$OUT/sources" "$OUT/2" "$OUT/3" "$OUT/4" || exit 2
tar -x -f "$TAR" -C "$OUT/src" || exit 2
cp -R "$OUT/src/lmx-dev/kernel-3/." "$OUT/sources/" || exit 2
python3 -I -B "$HERE/instrument.py" "$OUT/sources/kernel/interpreter.lm2" || { echo "instrument failed"; exit 2; }
build() {  # <the C> <the binary>, in the folder of the C
    $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$2" "$1" "$AT"
}
translate() {  # <the tool> <the sources> <the program> <the folder of the product> <what>
    ( cd "$4" && timeout 1200 "$1" "$2/recipe.lm2" "$2" "$3" "$4" > run.out 2> run.err )
    code=$?
    echo "--- $5: exit $code"
    [ "$code" = 0 ] && [ -f "$4/lmx.c" ] || { tail -n 4 "$4/run.out" | cut -c1-200; head -n 4 "$4/run.err" | cut -c1-200; echo "$5: no C"; exit 2; }
}
translate "$G1" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$OUT/2" "product 2 by generation 1 (seed tool)"
( cd "$OUT/2" && build lmx.c lmx ) || { echo "product 2: not built"; exit 2; }
translate "$OUT/2/lmx" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$OUT/3" "product 3 by product 2"
( cd "$OUT/3" && build lmx.c lmx ) || { echo "product 3: not built"; exit 2; }
translate "$OUT/3/lmx" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$OUT/4" "product 4 by product 3"
cmp -s "$OUT/3/lmx.c" "$OUT/4/lmx.c" && cmp -s "$OUT/3/lmx.lmx" "$OUT/4/lmx.lmx" || { echo "=== GENERATIONS DIFFER (3 and 4)"; exit 1; }
echo "=== GENERATIONS EQUAL (3 and 4)"
# the wrapper: the kernel of generation 3 with acceptance_run.lm2 as the test component (as build_wrapper.sh does)
WRAP=$OUT/wrap
mkdir -p "$WRAP/sources/kernel" "$WRAP/sources/test" "$WRAP/product" || exit 2
cp "$OUT"/sources/kernel/*.lm2 "$WRAP/sources/kernel/" || exit 2
cp "$HARN/acceptance_run.lm2" "$WRAP/sources/test/acceptance_run.lm2" || exit 2
printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    checks:\n' > "$WRAP/sources/recipe.lm2"
printf '%s\n' 'AcceptanceRun\launched\run(Thread\item_to_ref_lmx\launch(Thread\ref_lmx\current()))' > "$WRAP/sources/program.lm2"
( cd "$WRAP/product" && "$OUT/3/lmx" "$WRAP/sources/recipe.lm2" "$WRAP/sources" "$WRAP/sources/program.lm2" "$WRAP/product" > run.out 2> run.err ); c=$?
echo "--- wrapper translated by generation 3: exit $c"
[ "$c" = 0 ] && [ -f "$WRAP/product/lmx.c" ] || { tail -n 4 "$WRAP/product/run.out" | cut -c1-200; head -n 4 "$WRAP/product/run.err" | cut -c1-200; exit 2; }
( cd "$WRAP/product" && build lmx.c acceptance-run ) || { echo "wrapper: not built"; exit 2; }
cp "$WRAP/product/lmx.lmx" "$WRAP/product/acceptance-run.lmx" || exit 2
echo "=== wrapper built: $WRAP/product/acceptance-run"
# the harness over the eleven rows, in a scratch root that holds only the table and the case files of the kernel
ROOT=$OUT/root
mkdir -p "$ROOT/tools/lmx_dev" "$ROOT/lmx-dev/kernel-3" || exit 2
cp "$HERE/eleven.tsv" "$ROOT/tools/lmx_dev/acceptance_cases.tsv" || exit 2
cp -R "$OUT/src/lmx-dev/kernel-3/tests" "$ROOT/lmx-dev/kernel-3/" || exit 2
( cd "$ROOT" && python3 -B "$HARN/run_cases.py" "$WRAP/product/acceptance-run" "$OUT/runs" "$OUT/table.tsv" --gen-sources "$OUT/sources" --kernel 97f9f1ea9 --timeout 60 ) > "$OUT/harness.out" 2>&1
echo "=== harness exit $?"
echo NAMES-RUN-DONE
