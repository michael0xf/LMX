#!/bin/bash
# build-main.sh OUTDIR: the kernel of git HEAD (main), built from the seed: generation 1, 2, 3 of the tree, and the check 2 = 3 (mac-haiku, 2 January 2027; the words234 build without its patches).
set -u
ROOT=$PWD
W=$ROOT/dev/k3-work
D=$ROOT/$1
mkdir -p "$D/tree" "$D/seed" "$D/vendor" "$D/gen/3" "$D/1" "$D/2" "$D/3"
git archive HEAD lmx-dev/kernel-3 lmx-dev/libraries tools/lmx_dev third_party/lmx_c99_compact/vendor/decnumber third_party/lmx_c99_compact/vendor/libbf | tar -x -C "$D/tree" || exit 2
echo "HEAD $(git rev-parse --short HEAD)"
cp -R "$D/tree/lmx-dev/kernel-3" "$D/sources" || exit 2
cp seed/linux/lmx.c seed/linux/lmx.lmx seed/linux/lmx.build "$D/seed/" || exit 2
build() {
  if grep -q -E '^#(el)?if defined\(__APPLE__\)' "$1"; then clang -std=gnu99 -O1 -w -D_GNU_SOURCE -o "$2" "$1" -lpthread -lm
  else clang -std=gnu99 -O1 -w -D_GNU_SOURCE -include "$W/mac/mac_shim.h" -o "$2" "$1" -lpthread -lm; fi
}
build "$D/seed/lmx.c" "$D/seed/lmx" || { echo "seed build FAILED"; exit 3; }
tool=$D/seed/lmx
for n in 1 2 3; do
  if ! (cd "$D/$n" && "$tool" "$D/sources/recipe.lm2" "$D/sources" "$D/sources/tool-program.lm2" . > run.out 2> run.err); then echo "generation $n FAILED (the tool exit)"; tail -n 5 "$D/$n/run.err"; exit 4; fi
  if ! build "$D/$n/lmx.c" "$D/$n/lmx"; then echo "generation $n FAILED (the C did not build)"; exit 5; fi
  tool=$D/$n/lmx
  echo "generation $n made"
done
if cmp -s "$D/2/lmx.c" "$D/3/lmx.c"; then echo "GENERATIONS 2=3 EQUAL"; else echo "GENERATIONS DIFFER"; fi
cp "$D/3/lmx" "$D/3/lmx.c" "$D/3/lmx.lmx" "$D/3/lmx.build" "$D/gen/3/" || exit 6
cp -R "$D/sources" "$D/gen/sources" || exit 6
echo "gen ready: $D/gen"
