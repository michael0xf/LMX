#!/bin/sh
# analyze926b.sh (haiku, 27 Dec 2026): the analysis of the whole program 926 (the reproduction of given926.sh): its product folder under the
# long name, the expected answers of Opus's run folder, and the result in /tmp/k3-haiku-analysis/analysis926. Run in the room.
set -u
SRC=/tmp/k3-haiku-analysis/given926/926
PROD=$(ls -d "$SRC"/a_folder*/product 2>/dev/null | head -n 1)
[ -n "$PROD" ] || { echo "no product folder under $SRC"; exit 2; }
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/fuzz926/analyze_product.sh "$PROD" /tmp/k3-opus-fuzz225d/build/cloud-fable-1/run-2-900-30/926/p.expect /tmp/k3-haiku-analysis/analysis926
echo "analyze926b exit $?"
