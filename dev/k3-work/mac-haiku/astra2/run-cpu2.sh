#!/bin/bash
# run-cpu2.sh TOOL: the CPU time of a process that waits 10 s for a letter, against its 1 ms control, built by TOOL (mac-haiku).
set -eu
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
A=$ROOT/dev/k3-work/mac-haiku/astra
OUT=$ROOT/build/mac-haiku/astra2/cpu
mkdir -p "$OUT"
cd "$ROOT"
tool="$1"
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
for ms in 1 10000; do
  work=$(mktemp -d)
  mkdir -p "$work/src/test" "$work/product"
  sed "s/__MS__/${ms}U/" "$A/idle_wait.lm2" > "$work/src/test/idle_wait.lm2"
  printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
  printf 'Idle.run()\n' > "$work/src/program.lm2"
  cd "$work/product"
  "$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$PWD" > "$OUT/build-$ms.txt" 2>&1
  gcc $CFLAGS -I"$ROOT/third_party/sljit/sljit_src" -o lmx lmx.c $LIBS >> "$OUT/build-$ms.txt" 2>&1
  set +e
  /usr/bin/time -p ./lmx > "$OUT/wait-$ms.out" 2> "$OUT/wait-$ms.time"
  echo "exit $?" >> "$OUT/wait-$ms.out"
  set -e
  cd "$ROOT"
  cat "$OUT/wait-$ms.time"
  rm -rf "$work"
done
