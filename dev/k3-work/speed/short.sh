#!/bin/sh
# short.sh (speed, 23 December 2026), in WSL:  sh short.sh RUN TOOL_FOLDER [case …]
# A case by the long way and by the short way (a recipe without components) with one tool: lmx.c and lmx.lmx compared. (haiku's both_ways.sh takes the whole table.)
set -u
RUN=${1:?}
TOOL=${2:?}
shift 2
W=/tmp/k3-speed-$RUN
K=$W/tree/lmx-dev/kernel-3
for one in "$@"; do
    row=$(awk -F'\t' -v n="$one" '$1 == n' "$W/tree/tools/lmx_dev/acceptance_cases.tsv")
    file=$(printf '%s' "$row" | cut -f2)
    entry=$(printf '%s' "$row" | cut -f3)
    C=$W/short/$one
    rm -rf "$C"
    mkdir -p "$C/long" "$C/short"
    sh "$W/tree/tools/lmx_dev/prepare_case.sh" "$K" "$C/src" "$K/tests/$file" "$entry" > /dev/null 2>&1 || { echo "$one: not prepared"; continue; }
    { printf 'recipe:\n    product: "lmx.c"\n'; [ ! -d "$C/src/test" ] || printf '    program: test\n'; printf '    checks:\n'; } > "$C/short.recipe.lm2"
    /usr/bin/time -o "$C/long.time" -f %U "$TOOL/lmx" "$C/src/recipe.lm2" "$C/src" "$C/src/program.lm2" "$C/long" > "$C/long.out" 2>&1
    a=$?
    /usr/bin/time -o "$C/short.time" -f %U "$TOOL/lmx" "$C/short.recipe.lm2" "$C/src" "$C/src/program.lm2" "$C/short" > "$C/short.out" 2>&1
    b=$?
    said=same
    [ "$a" = "$b" ] || said="EXITS DIFFER"
    for f in lmx.c lmx.lmx lmx.build; do
        [ ! -e "$C/long/$f" ] && [ ! -e "$C/short/$f" ] && continue
        cmp -s "$C/long/$f" "$C/short/$f" || said="$said; $f DIFFERS"
    done
    echo "$one: exit $a/$b, user s $(tail -n 1 "$C/long.time")/$(tail -n 1 "$C/short.time"): $said"
done
