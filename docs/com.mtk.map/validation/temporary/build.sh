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
sh "$base/validation/temporary/oldkit.sh" "$tool" "$src/kit"
cp "$base/lmx_commander/ports/"*.lm2 "$base/http/"*.lm2 "$base/lmx_commander/"*.lm2 "$base/validation/temporary/engine.lm2" "$src/modules/"
# The web fixture runs exactly the same line evaluator as Commander.
native=$base/lmx_commander/native
cp "$native/extra_eval.lm2" "$src/modules/"
{
    echo 'static unsigned char nc_calculator_doc[] = {'
    od -An -v -tu1 "$native/calculator.lmx" | awk '{for(i=1;i<=NF;i++)printf "%s,",$i;print ""}'
    echo '0};'
} >"$src/kit/calc_doc.h"
printf 'recipe:\n    packages: modules\n    product: "lmx.c"\n    checks:\n' > "$src/recipe.lm2"
echo 'MixExercise.start\run()' > "$src/program.lm2"
. tools/lmx_dev/target_row.sh
lmx_target "$(dirname "$tool")/lmx.build" ""
"$tool" "$src/recipe.lm2" "$src" "$src/program.lm2" "$out"
dec="$PWD/third_party/lmx_c99_compact/vendor/decnumber"
vt="$PWD/third_party/lmx_c99_compact/vendor/libvterm"
gcc $CFLAGS -O0 -I"$native" -include "$src/kit/calc_doc.h" -I"$vt/include" -I"$src/kit" -I"$dec" -DDECNUMDIGITS=34 -o "$out/lmx" \
    "$out/lmx.c" "$vt/src/"*.c "$dec/decNumber.c" "$dec/decContext.c" $LIBS
