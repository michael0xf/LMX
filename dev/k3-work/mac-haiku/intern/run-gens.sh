#!/bin/bash
# run-gens.sh: mac-sonnet's patched 233M kernel through three generations: one by the release tool of d17032612, two by one,
# three by two; the way build-tools.sh makes them, with the sljit and the target row of the commit (mac-haiku, 30 December 2026).
set -eu
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
R=$ROOT/build/mac-haiku/release-233
I=/private/tmp/claude-501/s/431164140249/scratchpad/intern
cd "$ROOT"
. "$R/tools/lmx_dev/target_row.sh"
compile_tool() {
  lmx_target "$1/lmx.build" ""
  gcc $CFLAGS -o "$1/lmx" "$1/lmx.c" -I"$R/third_party/sljit/sljit_src" $LIBS
}
generation() {
  from=$1; src=$2; out=$3
  rm -rf "$out"; mkdir -p "$out"
  (cd "$out" && "$from" "$src/recipe.lm2" "$src" "$src/tool-program.lm2" "$out")
  compile_tool "$out"
}
generation "$R/lmx" "$I/tree/kernel-3" "$I/one"
generation "$I/one/lmx" "$I/tree/kernel-3" "$I/two"
generation "$I/two/lmx" "$I/tree/kernel-3" "$I/three"
for f in lmx.c lmx.lmx lmx.build; do
  if cmp -s "$I/two/$f" "$I/three/$f"; then echo "$f two = three"; else echo "$f two DIFFERS from three"; fi
done
