#!/bin/sh
# gen1w.sh OUT APPLY...: a tool made by the 211 tool from main's kernel with the given apply.py laid; OUT/1/lmx, OUT/1/sources
cd /Users/mtk0xf/nyahska_planet/git/LMX; OUT=$PWD/$1; shift; FIRST=${FIRST:-$PWD/build/examples/t212/b/lmx}
TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc; SHIM=$PWD/dev/k3-work/mac/mac_shim.h
rm -rf $OUT; mkdir -p $OUT/sources $OUT/1
cp -R ${BASE:-lmx-dev/kernel-3}/. $OUT/sources/
for a in "$@"; do case "$a" in /*) f=$a;; *) f=$PWD/$a;; esac; python3 -I $f $OUT/sources/kernel || exit 2; done
( cd $OUT/1 && $FIRST $OUT/sources/recipe.lm2 $OUT/sources $OUT/sources/tool-program.lm2 $OUT/1 > run.out 2> run.err ) || { head -8 $OUT/1/run.out | cut -c1-300; head -5 $OUT/1/run.err; echo "gen1: no C"; exit 2; }
if grep -q -E '^#(el)?if defined\(__APPLE__\)' $OUT/1/lmx.c; then $TCC -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -o $OUT/1/lmx $OUT/1/lmx.c; else $TCC -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -include $SHIM -o $OUT/1/lmx $OUT/1/lmx.c; fi || { echo "gen1: not built"; exit 2; }
cp -R $OUT/sources $OUT/1/sources; ls $OUT/1
