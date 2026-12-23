#!/bin/sh
# One test of the numbers library on the Mac: the test file and the files of the library are put into one folder (a
# program takes the modules of its folder that it names), translated by the kernel's tool, built by TinyCC with the
# switches of the lmx.build beside the C, and run. A test that includes decQuad.h is built with decNumber's C.
#   sh run.sh <test file.lm2> <Module of the test> <out folder, not there yet> [<the tool; else the seed's>]
# From the root of the checkout. One line says where it stopped; the outputs stay in <out> until their reader removes them.
# Exit: 0 the test ran and exited 0; 1 it did not; 2 cannot.
set -u
FILE=${1:?}
MODULE=${2:?}
R=${3:?}
[ -e "$R" ] && { echo "there already: $R"; exit 2; }
LIBRARY=$(cd "$(dirname "$0")/.." && pwd)
DEC=third_party/lmx_c99_compact/vendor/decnumber
TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
TOOL=${4:-}
if [ -z "$TOOL" ]; then
    key=$(cat seed/linux/lmx.c seed/linux/lmx.lmx | shasum -a 256 | cut -c1-16)
    TOOL=/tmp/lmx-seed-tool-$key/lmx
fi
[ -x "$TOOL" ] || { echo "no tool: $TOOL (check:translate of the service builds it)"; exit 2; }
. tools/lmx_dev/target_row.sh
mkdir -p "$R/case" "$R/product" || exit 2
R=$(cd "$R" && pwd)
cp "$LIBRARY"/*.lm2 "$FILE" "$R/case/" || exit 2
sh tools/lmx_dev/prepare_case.sh lmx-dev/kernel-3 "$R/sources" "$R/case/$(basename "$FILE")" "$MODULE\\run" > "$R/prepare.out" 2>&1 ||
    { echo "$MODULE: not prepared: $(head -n 1 "$R/prepare.out")"; exit 2; }
# the prepared recipe names no target: the Mac's row is added, with the C files of decNumber where the test needs them
decimal=
if grep -q '<decQuad.h>' "$FILE"; then decimal='"decContext.c" "decQuad.c"'; fi
components=$(sed -n 's/^    components: //p' "$R/sources/recipe.lm2")
{
    printf 'recipe:\n    components: %s\n    product: "lmx.c"\n    targets:\n        mac:\n' "$components"
    printf '            switches: "-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror"\n'
    printf '            libraries: ""\n'
    [ -z "$decimal" ] || printf '            sources: %s\n' "$decimal"
    printf '    checks:\n'
} > "$R/sources/recipe.lm2" || exit 2
( cd "$R/product" && "$TOOL" "$R/sources/recipe.lm2" "$R/sources" "$R/sources/program.lm2" "$R/product" > "$R/tool.out" 2>&1 )
told=$?
if [ "$told" != 0 ]; then
    echo "$MODULE: not translated, the tool's exit $told: $(grep -v '^[[:space:]]*$' "$R/tool.out" | grep -v 'every method is walked' | head -n 3)"
    exit 1
fi
lmx_target "$R/product/lmx.build"
# the files the recipe names, in the library's folder, which the caller knows (no path of third_party in a recipe)
extra=
sources=
for name in $(sed -n 's/^mac\.sources=//p' "$R/product/lmx.build"); do
    extra=-I$DEC
    sources="$sources $DEC/$name"
done
"$TCC" $CFLAGS $extra -o "$R/product/probe" "$R/product/lmx.c" $sources $LIBS > "$R/compile.out" 2>&1 ||
    { echo "$MODULE: translated; TinyCC: $(head -n 2 "$R/compile.out" | sed "s#$R/product/##")"; exit 1; }
# the program reads the text of its graph beside itself, under its own name with the ending .lmx
cp "$R/product/lmx.lmx" "$R/product/probe.lmx" || exit 2
"$R/product/probe" > "$R/run.out" 2>&1
ran=$?
echo "$MODULE: translated, built, run: exit $ran"
[ "$ran" = 0 ] || { head -n 3 "$R/run.out"; exit 1; }
