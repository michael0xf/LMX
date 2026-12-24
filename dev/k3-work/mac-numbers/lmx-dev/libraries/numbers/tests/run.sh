#!/bin/sh
# One test of the numbers library on the Mac, by the path of the acceptance: prepare_case.sh makes the folder (the test,
# the modules of the library that it names, and, where `<test>.sources` stands beside it, a recipe whose target rows carry
# `sources:`), the kernel's tool translates it, TinyCC builds the C with the row of the seed or, where the case names
# sources, of the product, and the program runs.
#   sh run.sh <test file.lm2> <Module of the test> <out folder, not there yet> [<the tool; else the seed's>]
# From the root of the checkout. One line says where it stopped; the outputs stay in <out> until their reader removes them.
# Exit: 0 the test ran and exited 0; 1 it did not; 2 cannot.
set -u
FILE=${1:?}
MODULE=${2:?}
R=${3:?}
[ -e "$R" ] && { echo "there already: $R"; exit 2; }
SCRIPTS=$(cd "$(dirname "$0")/../../../../tools/lmx_dev" && pwd) || exit 2
# the folder of the libraries is the caller's: a recipe names a library's files, never a path of third_party
export LMX_LIBRARIES="${LMX_LIBRARIES:-$(pwd)/third_party/lmx_c99_compact/vendor}"
TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
# the kernel the test is prepared over: main's, or a folder of sources of a generations run (with that run's tool as the 4th argument)
KERNEL3=${LMX_KERNEL3:-lmx-dev/kernel-3}
TOOL=${4:-}
if [ -z "$TOOL" ]; then
    key=$(cat seed/linux/lmx.c seed/linux/lmx.lmx | shasum -a 256 | cut -c1-16)
    TOOL=/tmp/lmx-seed-tool-$key/lmx
fi
[ -x "$TOOL" ] || { echo "no tool: $TOOL (check:translate of the service builds it)"; exit 2; }
. "$SCRIPTS/target_row.sh"
# `\c` in a module (`Unit\check`) would end what the echo of sh prints, so a line is printed by printf
say() { printf '%s\n' "$*"; }
mkdir -p "$R/product" || exit 2
R=$(cd "$R" && pwd)
sh "$SCRIPTS/prepare_case.sh" "$KERNEL3" "$R/sources" "$FILE" "$MODULE\\run" > "$R/prepare.out" 2>&1 ||
    { say "$MODULE: not prepared: $(head -n 1 "$R/prepare.out")"; exit 2; }
( cd "$R/product" && "$TOOL" "$R/sources/recipe.lm2" "$R/sources" "$R/sources/program.lm2" "$R/product" > "$R/tool.out" 2>&1 )
told=$?
if [ "$told" != 0 ]; then
    say "$MODULE: not translated, the tool's exit $told: $(grep -v '^[[:space:]]*$' "$R/tool.out" | grep -v 'every method is walked' | head -n 3)"
    exit 1
fi
lmx_target seed/linux/lmx.build
# a program that takes decNumber by `include: "<lmx_decquad.c>"` finds its headers here, as the acceptance gives them
[ -d "$LMX_LIBRARIES/decnumber" ] && CFLAGS="$CFLAGS -I$LMX_LIBRARIES/decnumber"
grep -q '\.sources=' "$R/product/lmx.build" 2> /dev/null && lmx_target "$R/product/lmx.build"
"$TCC" $CFLAGS -o "$R/product/probe" "$R/product/lmx.c" $LMX_CSOURCES $LIBS > "$R/compile.out" 2>&1 ||
    { say "$MODULE: translated; TinyCC: $(head -n 2 "$R/compile.out" | sed "s#$R/product/##")"; exit 1; }
# the program reads the text of its graph beside itself, under its own name with the ending .lmx
cp "$R/product/lmx.lmx" "$R/product/probe.lmx" || exit 2
"$R/product/probe" > "$R/run.out" 2>&1
ran=$?
say "$MODULE: translated, built, run: exit $ran"
[ "$ran" = 0 ] || { head -n 3 "$R/run.out"; exit 1; }
