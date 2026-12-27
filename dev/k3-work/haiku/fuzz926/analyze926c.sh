#!/bin/sh
# analyze926c.sh (haiku, 27 Dec 2026): the product of the whole program 926 made again from the sources that one.sh keeps (the tool step of one.sh,
# the same tool: /tmp/k3-opus-t225d/lmx), then analyze_product.sh over it. one.sh deletes the product C at its end (its line 170), so the first
# analysis (analyze926b.sh) found nothing to build. Result: /tmp/k3-haiku-analysis/analysis926. Run in the room.
set -u
TOOLX=/tmp/k3-opus-t225d/lmx
SRC=/tmp/k3-haiku-analysis/given926/926
W=$(ls -d "$SRC"/a_folder*/ 2>/dev/null | head -n 1)
[ -n "$W" ] || { echo "no long folder under $SRC"; exit 2; }
PROD="${W}product"
mkdir -p "$PROD" || exit 2
( cd "$SRC" && timeout 300 "$TOOLX" "${W}sources/recipe.lm2" "${W}sources" "${W}sources/program.lm2" "$PROD" > "$SRC/tool-again.out" 2>&1 )
echo "tool rc $? at $(date '+%H:%M:%S'); product: $(ls "$PROD" | tr '\n' ' ')"
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/fuzz926/analyze_product.sh "$PROD" /tmp/k3-opus-fuzz225d/build/cloud-fable-1/run-2-900-30/926/p.expect /tmp/k3-haiku-analysis/analysis926
echo "analyze926c exit $?"
