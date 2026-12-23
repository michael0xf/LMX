#!/bin/sh
# numbers, probes (b) and (c) on the Mac: for each program here, translates it with the kernel's tool, builds the C with
# TinyCC and the switches of the lmx.build beside it, and runs it. The recipe's target rows hold one more field,
# `sources:`; it is read back from lmx.build and its files of decNumber are built with the C of a program that includes
# decQuad.h (probe (b)). One line for each program says where it stopped.
#   sh run_probes.sh <out folder, not there yet> [<the tool; else the seed's tool that the service built>]
# From the root of the checkout. The outputs stay in <out> until their reader removes them.
set -u
R=${1:?}
[ -e "$R" ] && { echo "there already: $R"; exit 2; }
P=dev/k3-work/mac-numbers/probes
DEC=third_party/lmx_c99_compact/vendor/decnumber
TCC=$HOME/.local/opt/lmx-tcc-mac/bin/tcc
TOOL=${2:-}
if [ -z "$TOOL" ]; then
    key=$(cat seed/linux/lmx.c seed/linux/lmx.lmx | shasum -a 256 | cut -c1-16)
    TOOL=/tmp/lmx-seed-tool-$key/lmx
fi
[ -x "$TOOL" ] || { echo "no tool: $TOOL (check:translate of the service builds it)"; exit 2; }
. tools/lmx_dev/target_row.sh
mkdir -p "$R" || exit 2
R=$(cd "$R" && pwd)
echo "HEAD $(git rev-parse --short HEAD), tool $(shasum -a 256 "$TOOL" | cut -c1-12)"

for pair in place_local:NumbersPlaceLocal place_input:NumbersPlaceInput place_result:NumbersPlaceResult \
    place_result_ptr:NumbersPlaceResultPtr control_result_ptr_int:NumbersControlPtrInt place_sum:NumbersPlaceSum \
    place_dec:NumbersPlaceDec place_dec_ptr:NumbersPlaceDecPtr; do
    one=${pair%%:*}
    F=$R/$one
    mkdir -p "$F/product" || exit 2
    sh tools/lmx_dev/prepare_case.sh lmx-dev/kernel-3 "$F/sources" "$P/$one.lm2" "${pair#*:}\\check\\run" > "$F/prepare.out" 2>&1 ||
        { echo "$one: not prepared: $(head -n 1 "$F/prepare.out")"; continue; }
    {
        printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    targets:\n'
        for row in default mac; do
            printf '        %s:\n' "$row"
            printf '            switches: "-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror"\n'
            printf '            libraries: ""\n'
            printf '            sources: "decContext.c" "decQuad.c"\n'
        done
        printf '    checks:\n'
    } > "$F/sources/recipe.lm2" || exit 2
    ( cd "$F/product" && "$TOOL" "$F/sources/recipe.lm2" "$F/sources" "$F/sources/program.lm2" "$F/product" > "$F/tool.out" 2>&1 )
    told=$?
    if [ "$told" != 0 ]; then
        echo "$one: not translated, the tool's exit $told: $(grep 'form\|rule\|refus' "$F/tool.out" | grep -v 'every method is walked' | head -n 1 | cut -c1-200)"
        continue
    fi
    lmx_target "$F/product/lmx.build"
    extra=
    sources=
    if grep -q '<decQuad.h>' "$P/$one.lm2"; then
        extra=-I$DEC
        for name in $(sed -n 's/^mac\.sources=//p' "$F/product/lmx.build"); do sources="$sources $DEC/$name"; done
        echo "$one: lmx.build says mac.sources=$(sed -n 's/^mac\.sources=//p' "$F/product/lmx.build")"
    fi
    "$TCC" $CFLAGS $extra -o "$F/product/probe" "$F/product/lmx.c" $sources $LIBS > "$F/compile.out" 2>&1
    built=$?
    if [ "$built" != 0 ]; then
        echo "$one: translated; TinyCC exit $built: $(head -n 1 "$F/compile.out" | sed "s#$F/product/##" | cut -c1-200)"
        continue
    fi
    # the program reads the text of its graph beside itself, under its own name with the ending .lmx
    cp "$F/product/lmx.lmx" "$F/product/probe.lmx" || exit 2
    "$F/product/probe" > "$F/run.out" 2>&1
    echo "$one: translated, built, run: exit $?"
done
