#!/bin/bash
# run-counts.sh (haiku, 24 December 2026): the counting translation of the kernel of 5fed73496 by the counting build of the shared tool
# (among_counts.py), and the reference translation by the shared tool itself, one after the other, with their outputs side by side.
# Nothing is removed; the folders are new under /tmp/k3-haiku-among-lists. Usage: bash run-counts.sh (in WSL, through the room).
set -u
W=/tmp/k3-haiku-among-lists
K=/tmp/k3-haiku-tree-5fed73496/lmx-dev/kernel-3
mkdir -p "$W/out-count" "$W/out-ref" || exit 2
cd "$W" || exit 2
ulimit -s 524288
CT_AMONG_OUT="$W/among-counts.txt" "$W/c" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/out-count" > "$W/count.log" 2>&1
echo "count-run exit $?"
/home/mtk/k3-tool/lmx "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$W/out-ref" > "$W/ref.log" 2>&1
echo "ref-run exit $?"
