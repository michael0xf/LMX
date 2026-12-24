#!/bin/sh
# The acceptance wrapper (acceptance_run.lm2) built by generation 3 of the interpreter, the way the generations script builds its interpreter_check:
# the kernel of that generation as the component `kernel`, the wrapper as the component `test`, and the one root line of the program. The product is
# acceptance-run beside its program text acceptance-run.lmx (the native finds its text by its own name). Run from the root of the checkout, through the
# window tool, after the generations script has made the generation folder:
#   sh dev/k3-work/mac-haiku/acceptance/build_wrapper.sh <generation folder> <folder to make, not there yet>
set -u
GEN=${1:?the generation folder}
OUT=${2:?the folder to make}
SRC=dev/k3-work/mac-haiku/acceptance/acceptance_run.lm2
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
SHIM=$(pwd)/dev/k3-work/mac/mac_shim.h
[ -x "$GEN/3/lmx" ] && [ -d "$GEN/sources/kernel" ] && [ -f "$SRC" ] && [ -x "$TCC" ] || { echo "not there: generation 3, its kernel, the wrapper source or the compiler" >&2; exit 2; }
[ ! -e "$OUT" ] || { echo "the folder is there already: $OUT" >&2; exit 2; }
mkdir -p "$OUT/sources/kernel" "$OUT/sources/test" "$OUT/product" || exit 2
GEN=$(cd "$GEN" && pwd)
OUT=$(cd "$OUT" && pwd)
cp "$GEN"/sources/kernel/*.lm2 "$OUT/sources/kernel/" || exit 2
cp "$SRC" "$OUT/sources/test/acceptance_run.lm2" || exit 2
# the run's inputs differ by interpreter: mac-sonnet's has named and payload (8 arguments, as the file has them); main's has named only (7); the oldest has
# neither (6). The call is cut to the generation's own interpreter (mac-haiku, 24 December 2026: the clean table of 9839ae8fe, no folder laid over main)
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
echo "--- wrapper, translated by generation 3: exit $code"
[ "$code" = 0 ] && [ -f "$OUT/product/lmx.c" ] || { grep -v '^every method\|^the program\|^for:' "$OUT/product/run.out" | head -n 40 | cut -c1-300; head -10 "$OUT/product/run.err" | cut -c1-300; echo "wrapper: no C"; exit 2; }
if grep -q -E '^#(el)?if defined\(__APPLE__\)' "$OUT/product/lmx.c"; then
    "$TCC" -pthread -D_GNU_SOURCE -o "$OUT/product/acceptance-run" "$OUT/product/lmx.c" || { echo "wrapper: not built"; exit 2; }
else
    "$TCC" -pthread -D_GNU_SOURCE -include "$SHIM" -o "$OUT/product/acceptance-run" "$OUT/product/lmx.c" || { echo "wrapper: not built"; exit 2; }
fi
cp "$OUT/product/lmx.lmx" "$OUT/product/acceptance-run.lmx" || exit 2
echo "=== wrapper built: $OUT/product/acceptance-run"
