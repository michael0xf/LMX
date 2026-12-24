#!/bin/bash
# not_built_translate.sh (haiku, 23 December 2026, for opus's list of the seven rows that did not build for Windows): each case is
# prepared and translated again with the be50 tree's own tools, as its acceptance row says (file and entry from acceptance_cases.tsv
# of be50a6b6c), so that its C can be read at the lines the TinyCC refusal names. Output: <out>/<case>/product/lmx.c, one folder each.
# Usage: not_built_translate.sh <out folder, not there yet>
set -u
OUT=$1
TREE=/tmp/k3-haiku-be50/tree
TOOL=/tmp/k3-coder-fast-haiku-be50/generations/b/3/lmx
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 2; }
mkdir -p "$OUT" || exit 2
for c in physical graph_tool_types absent_places float_midpoint zeroed_object layout_scalar prototype_result; do
    line=$(awk -F'\t' -v c="$c" '$1==c' "$TREE/tools/lmx_dev/acceptance_cases.tsv")
    file=$(printf '%s' "$line" | cut -f2)
    entry=$(printf '%s' "$line" | cut -f3)
    d=$OUT/$c
    mkdir -p "$d/src" "$d/product"
    LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$d/src" "$TREE/lmx-dev/kernel-3/tests/$file" "$entry" > "$d/prepare.out" 2>&1 || { echo "$c: not prepared ($file, $entry)"; continue; }
    ( cd "$d/product" && timeout 900 "$TOOL" "$d/src/recipe.lm2" "$d/src" "$d/src/program.lm2" "$d/product" > run.out 2> run.err ); t=$?
    echo "$c ($file | $entry): translate $t, lmx.c $(test -f "$d/product/lmx.c" && echo yes || echo no)"
done
echo "NOT-BUILT-TRANSLATE-END"
