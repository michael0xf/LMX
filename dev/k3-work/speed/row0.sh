#!/bin/sh
# row0.sh (speed, 23 December 2026), in WSL:  sh row0.sh RUN TOOL_FOLDER
# The probe tool translates unlike cases of the acceptance, one by one; after each it says whether its own graph is still its lmx.lmx.
set -u
RUN=${1:?}
TOOL=${2:?}
W=/tmp/k3-speed-$RUN
K=$W/tree/lmx-dev/kernel-3
for one in data_rows callback running layout_alias signature_aliases os_branch_signature address_other_layout_refused; do
    row=$(awk -F'\t' -v n="$one" '$1 == n' "$W/tree/tools/lmx_dev/acceptance_cases.tsv")
    [ -n "$row" ] || { echo "$one: no such case"; continue; }
    file=$(printf '%s' "$row" | cut -f2)
    entry=$(printf '%s' "$row" | cut -f3)
    rm -rf "$W/row0/$one"
    mkdir -p "$W/row0/$one/out"
    sh "$W/tree/tools/lmx_dev/prepare_case.sh" "$K" "$W/row0/$one/src" "$K/tests/$file" "$entry" > /dev/null 2>&1 || { echo "$one: not prepared"; continue; }
    "$TOOL/lmx" "$W/row0/$one/src/recipe.lm2" "$W/row0/$one/src" "$W/row0/$one/src/program.lm2" "$W/row0/$one/out" > "$W/row0/$one/out.txt" 2>&1
    echo "$one: exit $?; $(grep '^probe' "$W/row0/$one/out.txt" || echo 'no probe line (the translation did not end with 0)')"
done
