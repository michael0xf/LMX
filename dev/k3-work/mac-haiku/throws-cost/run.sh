#!/bin/sh
# run.sh (mac-haiku, 2 January 2027): six LM2 programs for the throws and capacity timing (examples, 79), built by the examples' tool build/examples/gx3/3/lmx; three runs each under /usr/bin/time -l.
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
TOOL=$ROOT/build/examples/gx3/3/lmx
OUT=$ROOT/build/mac-haiku/throws-cost
P=$ROOT/dev/k3-work/mac-haiku/throws-cost/programs
mkdir -p "$OUT"
cd "$ROOT" || exit 1
. tools/lmx_dev/target_row.sh
lmx_target "$TOOL.build" ""
for name in p0_empty p0c_empty_total p1_resize p2_resize_method p3_capacity p4_capacity_method; do
  D=$OUT/$name; rm -rf "$D"; mkdir -p "$D/src/test" "$D/product"
  cp "$P/$name.lm2" "$D/src/test/$name.lm2"
  printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$D/src/recipe.lm2"
  printf 'Bench.run()\n' > "$D/src/program.lm2"
  ( cd "$D/product" && "$TOOL" "$D/src/recipe.lm2" "$D/src" "$D/src/program.lm2" "$PWD" > "$D/build.tool.txt" 2>&1; echo "tool exit $?" >> "$D/build.tool.txt" )
  ( cd "$D/product" && gcc $CFLAGS -I"$ROOT/third_party/sljit/sljit_src" -o lmx lmx.c $LIBS > "$D/build.gcc.txt" 2>&1; echo "gcc exit $?" >> "$D/build.gcc.txt" )
  for k in 1 2 3; do
    ( cd "$D/product" && /usr/bin/time -l ./lmx > "$D/run$k.out" 2> "$D/run$k.time"; echo "exit $?" >> "$D/run$k.out" )
  done
  echo "$name: $(tail -n 1 $D/build.tool.txt) | $(tail -n 1 $D/build.gcc.txt) | $(tail -n 1 $D/run1.out)"
done
