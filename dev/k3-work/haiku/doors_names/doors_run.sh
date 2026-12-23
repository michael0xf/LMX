#!/bin/bash
# doors_run.sh (haiku, 23 December 2026, for fifth): the eight cases whose refusal named c.lmx_thread_current (names_refused/RESULT.md),
# through the interpreter of dev/k3-work/fifth/doors/kernel laid over kernel 2291210b0. In that interpreter the name of the current Thread's
# door is answered; the refusal that remains is printed with its name first (names_refused/instrument.py, the computed site).
# Generation 1 is a product tool of the current language (here j154's generation 3); generations 2, 3 and 4 are translated and 3 and 4 must be
# equal; the wrapper and mac-haiku's harness (run_cases.py) run the eight rows. Nothing is committed: the work is in WSL /tmp.
# Usage: doors_run.sh <out folder, not there yet> <tar of 2291210b0's lmx-dev/kernel-3 and tools/lmx_dev> <overlay interpreter.lm2> <rows.tsv> <generation 1 tool, with lmx.lmx beside it>
set -u
OUT=$1
TAR=$2
OVER=$3
ROWS=$4
G1=$5
INSTR=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/names_refused/instrument.py
HARN=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/mac-haiku/acceptance
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/src" "$OUT/sources" "$OUT/2" "$OUT/3" "$OUT/4" || exit 2
tar -x -f "$TAR" -C "$OUT/src" || exit 2
cp -R "$OUT/src/lmx-dev/kernel-3/." "$OUT/sources/" || exit 2
cp "$OVER" "$OUT/sources/kernel/interpreter.lm2" || exit 2
python3 -I -B "$INSTR" "$OUT/sources/kernel/interpreter.lm2" || { echo "instrument failed"; exit 2; }
python3 -I -B /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/doors_names/instrument_pointer.py "$OUT/sources/kernel/interpreter.lm2" || { echo "instrument 2 failed"; exit 2; }
build() {  # <the C> <the binary>, in the folder of the C
    $TCC -B"$TL" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -o "$2" "$1" "$AT"
}
translate() {  # <the tool> <the sources> <the program> <the folder of the product> <what>
    ( cd "$4" && timeout 1200 "$1" "$2/recipe.lm2" "$2" "$3" "$4" > run.out 2> run.err )
    code=$?
    echo "--- $5: exit $code"
    [ "$code" = 0 ] && [ -f "$4/lmx.c" ] || { tail -n 4 "$4/run.out" | cut -c1-200; head -n 4 "$4/run.err" | cut -c1-200; echo "$5: no C"; exit 2; }
}
translate "$G1" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$OUT/2" "product 2 by generation 1"
( cd "$OUT/2" && build lmx.c lmx ) || { echo "product 2: not built"; exit 2; }
translate "$OUT/2/lmx" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$OUT/3" "product 3 by product 2"
( cd "$OUT/3" && build lmx.c lmx ) || { echo "product 3: not built"; exit 2; }
translate "$OUT/3/lmx" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$OUT/4" "product 4 by product 3"
cmp -s "$OUT/3/lmx.c" "$OUT/4/lmx.c" && cmp -s "$OUT/3/lmx.lmx" "$OUT/4/lmx.lmx" || { echo "=== GENERATIONS DIFFER (3 and 4)"; exit 1; }
echo "=== GENERATIONS EQUAL (3 and 4)"
WRAP=$OUT/wrap
mkdir -p "$WRAP/sources/kernel" "$WRAP/sources/test" "$WRAP/product" || exit 2
cp "$OUT"/sources/kernel/*.lm2 "$WRAP/sources/kernel/" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/doors_names/acceptance_run_fixed.lm2 "$WRAP/sources/test/acceptance_run.lm2" || exit 2
printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    checks:\n' > "$WRAP/sources/recipe.lm2"
printf '%s\n' 'AcceptanceRun\launched\run(Thread\item_to_ref_lmx\launch(Thread\ref_lmx\current()))' > "$WRAP/sources/program.lm2"
( cd "$WRAP/product" && "$OUT/3/lmx" "$WRAP/sources/recipe.lm2" "$WRAP/sources" "$WRAP/sources/program.lm2" "$WRAP/product" > run.out 2> run.err ); c=$?
echo "--- wrapper translated by generation 3: exit $c"
[ "$c" = 0 ] && [ -f "$WRAP/product/lmx.c" ] || { tail -n 4 "$WRAP/product/run.out" | cut -c1-200; head -n 4 "$WRAP/product/run.err" | cut -c1-200; exit 2; }
( cd "$WRAP/product" && build lmx.c acceptance-run ) || { echo "wrapper: not built"; exit 2; }
cp "$WRAP/product/lmx.lmx" "$WRAP/product/acceptance-run.lmx" || exit 2
echo "=== wrapper built: $WRAP/product/acceptance-run"
ROOT=$OUT/root
mkdir -p "$ROOT/tools/lmx_dev" "$ROOT/lmx-dev/kernel-3" || exit 2
cp "$ROWS" "$ROOT/tools/lmx_dev/acceptance_cases.tsv" || exit 2
cp -R "$OUT/src/lmx-dev/kernel-3/tests" "$ROOT/lmx-dev/kernel-3/" || exit 2
( cd "$ROOT" && python3 -B "$HARN/run_cases.py" "$WRAP/product/acceptance-run" "$OUT/runs" "$OUT/table.tsv" --gen-sources "$OUT/sources" --kernel "e356eeb3c with fifth's doors/kernel/interpreter.lm2" --timeout 60 ) > "$OUT/harness.out" 2>&1
echo "=== harness exit $?"
echo DOORS-RUN-DONE
