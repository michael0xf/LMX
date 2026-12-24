#!/bin/bash
# three_translate.sh (haiku, 23 December 2026, for opus's whole table of be50a6b6c on Windows): the three rows whose texts changed after the
# acceptance folder was made (refused_rows_b, refused_rows_f, refused_rows_g; opus's note) are translated again with the be50 tree's own
# prepare_case.sh and the generation-3 tool of haiku-be50, one product folder each. The other rows are taken as they stand from opus's acceptance folder.
# Usage: three_translate.sh   (in the room: bash tools/lmx_dev/room_wsl.sh bash <this>)
set -u
TREE=/tmp/k3-haiku-be50/tree
TOOL=/tmp/k3-coder-fast-haiku-be50/generations/b/3/lmx
OUT=/tmp/k3-haiku-be50-three
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 2; }
mkdir -p "$OUT" || exit 2
for x in b f g; do
    case=refused_rows_$x
    d=$OUT/$case
    mkdir -p "$d/src" "$d/product"
    LMX_DEV_TOOLS=$TREE/tools/lmx_dev sh "$TREE/tools/lmx_dev/prepare_case.sh" "$TREE/lmx-dev/kernel-3" "$d/src" "$TREE/lmx-dev/kernel-3/tests/$case.lm2" "RefusedRows${x^^}\\run" > "$d/prepare.out" 2>&1 || { echo "$case: not prepared: $(head -n 2 "$d/prepare.out")"; continue; }
    ( cd "$d/product" && timeout 1200 "$TOOL" "$d/src/recipe.lm2" "$d/src" "$d/src/program.lm2" "$d/product" > run.out 2> run.err ); c=$?
    echo "$case: translate exit $c, lmx.c $(test -f "$d/product/lmx.c" && echo yes || echo no), lmx.lmx $(test -f "$d/product/lmx.lmx" && echo yes || echo no)"
done
echo "THREE-END"
