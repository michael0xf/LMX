#!/bin/sh
# dev/k3-work/examples/generations_mac.sh (examples, 23 December 2026): the generations of the kernel with the files of
# dev/k3-work/examples/kernel-3 laid over lmx-dev/kernel-3. Generation 1 is made by mac's tool (a clean main), then each
# product translates the same sources again; products 2 and 3 are compared byte for byte (as dev/k3-work/mac/mac_generations.sh).
#   sh dev/k3-work/examples/generations_mac.sh <out folder, not there yet>      (from the root of the checkout)
set -u
OUT=${1:?out folder}
M=${LMX_TOOL:-$HOME/.local/opt/lmx-mac-tool}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
SHIM=$(pwd)/dev/k3-work/mac/mac_shim.h
[ -e "$OUT" ] && { echo "the out folder is there already: $OUT"; exit 2; }
mkdir -p "$OUT/sources" "$OUT/1" "$OUT/2" "$OUT/3" || exit 2
OUT=$(cd "$OUT" && pwd)
cp -R lmx-dev/kernel-3/. "$OUT/sources/" || exit 2
cp -R dev/k3-work/examples/kernel-3/. "$OUT/sources/" || exit 2
translate() {  # <the tool> <the folder of the product> <what>
    ( cd "$2" && "$1" "$OUT/sources/recipe.lm2" "$OUT/sources" "$OUT/sources/tool-program.lm2" "$2" > run.out 2> run.err )
    code=$?
    echo "--- $3: exit $code"
    head -10 "$2/run.out" | cut -c1-300
    [ "$code" = 0 ] && [ -f "$2/lmx.c" ] || { head -10 "$2/run.err" | cut -c1-300; echo "$3: no C"; exit 2; }
}
build() {  # <the folder of a product>: the shim only for a C that has no branch for this system
    if grep -q -E '^#(el)?if defined\(__APPLE__\)' "$1/lmx.c"; then
        "$TCC" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -o "$1/lmx" "$1/lmx.c" || { echo "not built: $1"; exit 2; }
    else
        "$TCC" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -include "$SHIM" -o "$1/lmx" "$1/lmx.c" || { echo "not built: $1"; exit 2; }
    fi
}
translate "$M/lmx" "$OUT/1" "product 1, by mac's tool"
build "$OUT/1"
translate "$OUT/1/lmx" "$OUT/2" "product 2, by product 1"
build "$OUT/2"
translate "$OUT/2/lmx" "$OUT/3" "product 3, by product 2"
build "$OUT/3"
for n in 1 2 3; do echo "$n: C $(shasum -a 256 "$OUT/$n/lmx.c" | cut -c1-16) ($(wc -c < "$OUT/$n/lmx.c" | tr -d ' ') bytes)"; done
if cmp -s "$OUT/2/lmx.c" "$OUT/3/lmx.c" && { [ ! -f "$OUT/2/lmx.lmx" ] || cmp -s "$OUT/2/lmx.lmx" "$OUT/3/lmx.lmx"; }; then
    echo "=== GENERATIONS EQUAL"
else
    echo "=== GENERATIONS DIFFER"; exit 1
fi
