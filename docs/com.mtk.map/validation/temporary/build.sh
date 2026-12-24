#!/usr/bin/env bash
# TEMPORARY — временная обвязка для проверки черновика Mix.
# Run from LMX with a prebuilt kernel-3 Tool. Use a fresh output directory.
set -eu
base=$PWD/docs/com.mtk.map
tool=$(realpath "$1")
out=$(realpath -m "$2")/engine
test -x "$tool" && test -f "$tool.lmx" || exit 2
mkdir -p "$out"
src=$(mktemp -d "$out/sources.XXXXXXXX")
mkdir "$src/modules"
cp "$base/http/"*.lm2 "$base/mixamanager/"*.lm2 "$base/validation/temporary/engine.lm2" "$src/modules/"
printf 'recipe:\n    packages: modules\n    product: "lmx.c"\n    checks:\n' > "$src/recipe.lm2"
echo 'MixExercise.start\run()' > "$src/program.lm2"
. tools/lmx_dev/target_row.sh
lmx_target "$(dirname "$tool")/lmx.build" ""
"$tool" "$src/recipe.lm2" "$src" "$src/program.lm2" "$out"
gcc $CFLAGS -O0 -o "$out/lmx" "$out/lmx.c" $LIBS
