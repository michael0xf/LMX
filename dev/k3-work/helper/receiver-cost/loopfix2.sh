#!/bin/sh
# loopfix2.sh (helper, 2 January 2027; coder's request): the loop program translated the way fifth's check_places translates the kernel: the tool of the rebuilt
# 234 tree (b/3, with its lmx.c, lmx.lmx and lmx.build beside it), the kernel tree's own recipe (components: kernel) and its sources, and the loop as the program.
# Output: the translator's last lines and the folder of the product. Scratch only in /tmp/k3-helper-loopfix2. Done line: == loopfix2 done.
set -u
TREE=/tmp/k3-tree-opus-gn234
B3=/tmp/k3-coder-fast-gn234/generations/b/3
W=/tmp/k3-helper-loopfix2
rm -rf "$W"; mkdir -p "$W/tool" "$W/out" || exit 2
cp "$B3/lmx" "$B3/lmx.c" "$B3/lmx.lmx" "$B3/lmx.build" "$W/tool/" || exit 2
cp /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/receiver-cost/loop/program.lm2 "$W/loop.lm2" || exit 2
cd "$W/out" && ulimit -s 524288 && timeout 900 ../tool/lmx "$TREE/lmx-dev/kernel-3/recipe.lm2" "$TREE/lmx-dev/kernel-3" "$W/loop.lm2" "$W/out" > run.txt 2>&1
echo "translation exit $?"
tail -n 12 run.txt | cut -c1-240
ls "$W/out" | head -n 8
echo "== loopfix2 done"
