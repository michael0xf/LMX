#!/bin/bash
# run-cpu.sh: the CPU time of a process that waits 10 s for a letter, against its 1 ms control (pkt 71 item 5, mac-haiku).
set -eu
. "$(dirname "$0")/shims.sh"
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra
A=$ROOT/dev/k3-work/mac-haiku/astra
LOG=$ROOT/build/mac-haiku/astra/cpu
mkdir -p "$LOG"
cd "$ROOT"
tool="$W/build/two/lmx"
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
for ms in 1 10000; do
  work=$(mktemp -d)
  mkdir -p "$work/src/test" "$work/product"
  sed "s/__MS__/${ms}U/" "$A/idle_wait.lm2" > "$work/src/test/idle_wait.lm2"
  printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
  printf 'Idle.run()\n' > "$work/src/program.lm2"
  cd "$work/product"
  "$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$PWD" > "$LOG/build-$ms.txt" 2>&1
  gcc $CFLAGS -I"$ROOT/third_party/sljit/sljit_src" -o lmx lmx.c $LIBS >> "$LOG/build-$ms.txt" 2>&1
  set +e
  /usr/bin/time -p ./lmx > "$LOG/wait-$ms.out" 2> "$LOG/wait-$ms.time"
  echo "exit $?" >> "$LOG/wait-$ms.out"
  set -e
  cd "$ROOT"
  cat "$LOG/wait-$ms.time"
  rm -rf "$work"
done
