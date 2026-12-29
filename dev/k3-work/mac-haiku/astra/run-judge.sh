#!/bin/bash
# run-judge.sh NAME FILE CALL: one of mac-opus's three rows built by the tool two, run, output and exit code kept (mac-haiku).
set -eu
. "$(dirname "$0")/shims.sh"
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
W=/private/tmp/claude-501/s/431164140249/scratchpad/astra
LOG=$ROOT/build/mac-haiku/astra/judge
mkdir -p "$LOG"
cd "$ROOT"
tool="$W/build/two/lmx"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
lmx_target "$tool.build" ""
mkdir -p "$work/src/test" "$work/product"
cp "$W/work/tree/lmx-dev/kernel-3/tests/$2" "$work/src/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' > "$work/src/recipe.lm2"
printf '%s()\n' "$3" > "$work/src/program.lm2"
cd "$work/product"
"$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$PWD" > "$LOG/$1.tool.txt" 2>&1
gcc $CFLAGS -I"$ROOT/third_party/sljit/sljit_src" -o lmx lmx.c $LIBS >> "$LOG/$1.tool.txt" 2>&1
set +e
./lmx > "$LOG/$1.out" 2>&1
echo "exit $?" >> "$LOG/$1.out"
cat "$LOG/$1.out"
