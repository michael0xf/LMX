#!/bin/sh
# build_wrapper_wsl.sh — haiku, 24 December 2026: the acceptance wrapper (acceptance_run.lm2, with the NativeRows line and the recipe of
# components kernel and packages test) built with the shared translator in WSL and TinyCC for Linux, for the interpreted count over 203 (v6: the cure of the reached methods; the 203 interpreter takes its own mark, so no erasing lines).
# The generation folder GEN has 3/lmx (the shared tool) and sources/kernel (the kernel of the tool); the tree TREE is the checkout of the
# same commit (its third_party sljit and decnumber). Usage (in WSL):
#   sh build_wrapper_wsl.sh GEN OUT TREE     (OUT must not exist yet)
set -u
GEN=${1:?the generation folder}
OUT=${2:?the folder to make, not there yet}
TREE=${3:?the tree of the commit}
SRC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/count/wrapper/acceptance_run_v6.lm2
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
LIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
SJ=$TREE/third_party/sljit/sljit_src
DN=$TREE/third_party/lmx_c99_compact/vendor/decnumber
[ -x "$GEN/3/lmx" ] && [ -d "$GEN/sources/kernel" ] && [ -f "$SRC" ] && [ -x "$TCC" ] || { echo "not there: the tool, its kernel, the wrapper source or TinyCC" >&2; exit 2; }
[ ! -e "$OUT" ] || { echo "the folder is there already: $OUT" >&2; exit 2; }
mkdir -p "$OUT/sources/kernel" "$OUT/sources/test" "$OUT/product" || exit 2
GEN=$(cd "$GEN" && pwd)
OUT=$(cd "$OUT" && pwd)
cp "$GEN"/sources/kernel/*.lm2 "$OUT/sources/kernel/" || exit 2
cp "$SRC" "$OUT/sources/test/acceptance_run.lm2" || exit 2
# the interpreter of the kernel decides the call of the wrapper (the same branches as build_wrapper.sh)
if grep -q 'payload :@@KernelLmx 0' "$GEN/sources/kernel/interpreter.lm2"; then
    :
elif grep -q 'named :int 0' "$GEN/sources/kernel/interpreter.lm2"; then
    sed 's/ @said 0 0)/ @said 0)/' "$OUT/sources/test/acceptance_run.lm2" > "$OUT/sources/test/acceptance_run.tmp" && mv "$OUT/sources/test/acceptance_run.tmp" "$OUT/sources/test/acceptance_run.lm2" || exit 2
else
    sed 's/ @said 0 0)/ @said)/' "$OUT/sources/test/acceptance_run.lm2" > "$OUT/sources/test/acceptance_run.tmp" && mv "$OUT/sources/test/acceptance_run.tmp" "$OUT/sources/test/acceptance_run.lm2" || exit 2
fi
echo "wrapper's run call: $(grep -o 'run(arena group method[^)]*)' "$OUT/sources/test/acceptance_run.lm2" | head -n 1)"
printf 'recipe:\n    components: kernel\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$OUT/sources/recipe.lm2" || exit 2
printf '%s\n' 'AcceptanceRun.launched\run(Thread.item_to_ref_lmx\launch(Thread.ref_lmx\current()))' > "$OUT/sources/program.lm2" || exit 2
( cd "$OUT/product" && "$GEN/3/lmx" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/program.lm2" "$OUT/product" > run.out 2> run.err )
code=$?
echo "--- wrapper, translated by the shared tool: exit $code"
[ "$code" = 0 ] && [ -f "$OUT/product/lmx.c" ] || { head -n 20 "$OUT/product/run.out" | cut -c1-300; head -n 10 "$OUT/product/run.err" | cut -c1-300; echo "wrapper: not translated"; exit 2; }
"$TCC" -B"$LIB" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -I"$SJ" -I"$DN" -o "$OUT/product/acceptance-run" "$OUT/product/lmx.c" "$AT" -lm > "$OUT/product/tcc.out" 2>&1 || { head -n 5 "$OUT/product/tcc.out" | cut -c1-200; echo "wrapper: not built"; exit 2; }
cp "$OUT/product/lmx.lmx" "$OUT/product/acceptance-run.lmx" || exit 2
echo "=== wrapper built: $OUT/product/acceptance-run"
