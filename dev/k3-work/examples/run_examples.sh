#!/bin/sh
# dev/k3-work/examples/run_examples.sh (examples, 23 December 2026): the programs of dev/k3-work/examples/programs, one at a
# time, through mac's tool on the M1 (dev/k3-work/mac): prepare_case.sh, the tool translates, TinyCC builds, the program runs.
#   sh dev/k3-work/examples/run_examples.sh <work folder, outside the checkout> <name> ...
# From the root of the checkout. One line a program: VALUE (every cell holds), DIFFERS (the cells follow), REFUSED (the
# tool's exit and first line), TCC (the C is not built), ENDED (another exit of the program).
set -u
OUT=${1:?work folder}
shift
M=${LMX_TOOL:-$HOME/.local/opt/lmx-mac-tool}
TCC=${TCC:-$HOME/.local/opt/lmx-tcc-mac/bin/tcc}
R=$PWD
MODS=$(ls "$M"/sources/kernel/*.lm2 "$M"/sources/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
for name in "$@"; do
    W=$OUT/$name
    rm -rf "$W"
    mkdir -p "$W/product" "$W/out" || exit 2
    entry=$(printf '%s' "$name" | tr '[:lower:]' '[:upper:]')'\run'   # printf keeps the backslash
    if ! sh tools/lmx_dev/prepare_case.sh "$M/sources" "$W/sources" "${LMX_PROGRAMS:-$R/dev/k3-work/examples/programs}/$name.lm2" "$entry" > "$W/prep.out" 2>&1; then
        printf '%s PREP: %s\n' "$name" "$(head -n 1 "$W/prep.out")"
        continue
    fi
    ( cd "$W" && "$M/lmx" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" > "$W/tool.out" 2> "$W/tool.err" )
    told=$?
    if [ "$told" != 0 ] || [ ! -f "$W/product/lmx.c" ]; then
        printf '%s REFUSED %s: %s\n' "$name" "$told" "$(cat "$W/tool.out" "$W/tool.err" | grep -v '^ *$' | head -n 2 | grep -v '^tool: exit' | tr '\n' ' ' | cut -c1-260)"
        continue
    fi
    if ! "$TCC" -pthread -D_GNU_SOURCE -Wimplicit-function-declaration -Werror -include "$R/dev/k3-work/mac/mac_shim.h" -o "$W/product/lmx" "$W/product/lmx.c" > "$W/cc.out" 2>&1; then
        printf '%s TCC: %s\n' "$name" "$(grep -m 2 -v '^ *$' "$W/cc.out" | grep -v '^tool: exit' | tr '\n' ' ' | cut -c1-260)"
        continue
    fi
    ( cd "$W" && LMX_KERNEL_TEST_ROOT="$R" LMX_KERNEL_TEST_MODULES="$MODS" LMX_KERNEL_TEST_CASE=cell LMX_KERNEL_TEST_OUT="$W/out" \
        perl -e 'alarm 60; exec @ARGV' "$W/product/lmx" > "$W/run.out" 2> "$W/run.err" )
    ran=$?
    case $ran in
        0) printf '%s VALUE\n' "$name" ;;
        1) printf '%s DIFFERS: %s\n' "$name" "$(tr '\n' ';' < "$W/run.out" | cut -c1-260)" ;;
        *) printf '%s ENDED %s: %s\n' "$name" "$ran" "$(cat "$W/run.out" "$W/run.err" | head -n 3 | grep -v '^tool: exit' | tr '\n' ' ' | cut -c1-260)" ;;
    esac
done
