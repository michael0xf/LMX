#!/bin/sh
# speed_count_ro.sh (haiku, 29 December 2026; for speed's rootowner/COUNTS.md: how often hidden taken is asked on root_owner_write,
# and how many different (group, owner) pairs and answers it gives). Read-only for the repository; scratch and /tmp only.
#   1. the tool 232 (/home/mtk/k3-tool/lmx) prepares the row by the acceptance, the sources are kept (as speed's run.sh does);
#   2. the counting copy of the same C (patch_hidden_taken.py on the seed) is built with gcc -O1 -g -w, as run.sh builds its tool;
#   3. two translations of the kept sources: the plain tool 232 and the counting copy; their outputs must be the same (cmp -r).
# The counting copy is taken from the tool's own lmx.c when that equals the seed; otherwise the same patch is applied to the tool's C.
set -u
R=/mnt/c/Nyasha_Planet/LMX
PATCH=$R/dev/k3-work/haiku/speed-count/patch_hidden_taken.py
SEEDC=$R/seed/linux/lmx.c
W=/tmp/k3-haiku-speed-count
OUT=/tmp/k3-haiku-speed-count-prep
[ -e "$W" ] && { echo "exists: $W"; exit 3; }
[ -e "$OUT" ] && { echo "exists: $OUT"; exit 3; }
mkdir -p "$W/tree" "$W/tool" || exit 3
ulimit -s 524288
(cd $R && git -c safe.directory='*' archive HEAD lmx-dev/kernel-3 lmx-dev/libraries tools seed tests docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md) | tar -x -C $W/tree || exit 5
echo "head: $(cd $R && git rev-parse --short HEAD)"
LMX_KEEP=1 timeout 1500 bash $W/tree/tools/lmx_dev/acceptance_by_tool_wsl.sh $W/tree /home/mtk/k3-tool/lmx $OUT --jobs 1 root_owner_write > $W/acc.log 2>&1
echo "acceptance exit $?"; tail -n 4 $W/acc.log | cut -c1-200
S=$(dirname "$(find $OUT -path '*sources/recipe.lm2' | head -n 1)")
echo "sources $S"
[ -f "$S/recipe.lm2" ] || { echo "no recipe.lm2 kept; stop"; exit 1; }
cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/tool/ || exit 5
if cmp -s /home/mtk/k3-tool/lmx.c "$SEEDC"; then
    echo "tool C equals the seed C"
    cp "$SEEDC" "$W/tool/lmx.c.seed"
else
    echo "tool C DIFFERS from the seed C; the patch goes on the tool's C"
fi
python3 -I -B "$PATCH" "$W/tool/lmx.c" "$W/tool/lmx-count.c" || exit 6
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx-count $W/tool/lmx-count.c -latomic -lm || exit 7
cp /home/mtk/k3-tool/lmx $W/tool/lmx-plain || exit 5
mkdir -p $W/outp $W/outc
cd $W/outp && timeout 1500 $W/tool/lmx-plain $S/recipe.lm2 $S $S/program.lm2 . > run.out 2> err.txt; echo "plain exit $?"; tail -n 2 err.txt | cut -c1-200
cd $W/outc && timeout 1500 $W/tool/lmx-count $S/recipe.lm2 $S $S/program.lm2 . > run.out 2> err.txt; echo "counted exit $?"; grep -a "HIDDEN-TAKEN" err.txt | cut -c1-300; tail -n 2 err.txt | cut -c1-200
cd $W && if diff -r outp outc > diff.txt 2>&1; then echo "outputs of plain and counted runs: SAME"; else echo "outputs differ:"; head -n 10 diff.txt | cut -c1-200; fi
echo "speed_count_ro end"
