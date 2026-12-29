#!/bin/sh
# ysealed_bytes.sh (helper, 29 December 2026; fifth's request for opus): the three diverging paths on the ysealed tool, on both sides, with the TYPE name and the
# value of every leaf (path_words.py): the translation at the entry of Tool\arena_root_made\compile (words_compile_bytes.gdb), and the product start (lmx.c:198139).
# Output: /tmp/k3-helper-ysealed-bytes/tr.txt and pr.txt; the lines PATH, leaf and the done line are copied to the summary.
set -u
GC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare
W=/tmp/k3-helper-ysealed
X=/tmp/k3-helper-ysealed-bytes
SRC=/tmp/k3-fifth-ysealed/lmx-dev/kernel-3
[ -x "$W/tool/lmx" ] && [ -f "$W/product/lmx.lmx" ] || { echo "no ysealed tool or product in $W"; exit 1; }
rm -rf "$X"; mkdir -p "$X/tr" "$X/pr" || exit 2
cd "$X/tr" || exit 2
PROBE_PATHS="$GC/paths-words.txt" gdb -batch -x "$GC/words_compile_bytes.gdb" --args "$W/tool/lmx" "$SRC/recipe.lm2" "$SRC" "$SRC/tool-program.lm2" . > "$X/tr.txt" 2>&1
echo "translation side exit $?"
cd "$X/pr" || exit 2
ln -f "$W/tool/lmx" lmx && ln -f "$W/product/lmx.lmx" lmx.lmx || exit 2
gdb -batch -x "$GC/words_product_ysealed_bytes.gdb" --args ./lmx > "$X/pr.txt" 2>&1
echo "product side exit $?"
echo "== translation side"; grep -a "^PATH\|leaf\|PATH WORDS" "$X/tr.txt" | cut -c1-260
echo "== product side"; grep -a "^PATH\|leaf\|PATH WORDS" "$X/pr.txt" | cut -c1-260
echo "== ysealed bytes done"
