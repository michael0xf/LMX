#!/bin/sh
# numbers, probes (b) and (c): translates each place_*.lm2 with the kernel's tool, builds the C with the pinned TinyCC and
# the switches of seed/linux/lmx.build, and runs it. Inside WSL Ubuntu.
#   sh run_place.sh <the checkout as WSL sees it> <run name>
# One line for each step that says something; the outputs stay in /tmp/k3-coder-numbers-<name> until their reader removes them.
set -u
C=${1:?}
R=/tmp/k3-coder-numbers-${2:?}
[ -e "$R" ] && { echo "there already: $R"; exit 2; }
P=$C/dev/k3-work/numbers/probes
DEC=$C/third_party/lmx_c99_compact/vendor/decnumber
T=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr
TCC=$T/bin/tcc
. "$C/tools/lmx_dev/target_row.sh"
lmx_target "$C/seed/linux/lmx.build" /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
mkdir -p "$R/tool" || exit 2
cp /home/mtk/k3-tool/lmx /home/mtk/k3-tool/lmx.lmx "$R/tool/" || exit 2

for pair in place_local:NumbersPlaceLocal place_input:NumbersPlaceInput place_result:NumbersPlaceResult place_dec:NumbersPlaceDec; do
    one=${pair%%:*}
    entry="${pair#*:}\\check\\run"
    F=$R/$one
    mkdir -p "$F/product" || exit 2
    sh "$C/tools/lmx_dev/prepare_case.sh" "$C/lmx-dev/kernel-3" "$F/sources" "$P/$one.lm2" "$entry" > "$F/prepare.out" 2>&1 ||
        { echo "$one: not prepared: $(head -n 1 "$F/prepare.out")"; continue; }
    extra=
    sources=
    if [ "$one" = place_dec ]; then
        # probe (b): the recipe's targets hold one more field; the tool writes every field of a row into lmx.build
        {
            printf 'recipe:\n    components: kernel test\n    product: "lmx.c"\n    targets:\n        default:\n'
            printf '            switches: "-pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror"\n'
            printf '            libraries: "atomic"\n            sources: "decContext.c" "decQuad.c"\n    checks:\n'
        } > "$F/sources/recipe.lm2"
        extra=-I$DEC
    fi
    ( cd "$F" && ulimit -v $((1212 * 1024)) && exec timeout 600 "$R/tool/lmx" "$F/sources/recipe.lm2" "$F/sources" "$F/sources/program.lm2" "$F/product" > "$F/tool.out" 2>&1 )
    told=$?
    if [ "$told" != 0 ]; then
        echo "$one: the tool's exit $told: $(grep -v '^[[:space:]]*$' "$F/tool.out" | head -n 3)"
        continue
    fi
    if [ "$one" = place_dec ]; then
        echo "$one: lmx.build of the product:"
        sed 's/^/    /' "$F/product/lmx.build"
        for name in $(sed -n 's/^default\.sources=//p' "$F/product/lmx.build"); do sources="$sources $DEC/$name"; done
    fi
    ( ulimit -v $((1212 * 1024)) && exec timeout 300 "$TCC" -B"$T/lib/x86_64-linux-gnu/tcc" $CFLAGS $extra -o "$F/product/lmx" "$F/product/lmx.c" $sources $LIBS > "$F/compile.out" 2>&1 )
    built=$?
    if [ "$built" != 0 ]; then
        echo "$one: TinyCC exit $built: $(head -n 3 "$F/compile.out")"
        continue
    fi
    ( cd "$F" && exec timeout 60 "$F/product/lmx" > "$F/run.out" 2>&1 )
    echo "$one: translated, built, run: exit $?"
done
