# generations, named cases, then both tools on join191's kernel (neither one's own): outputs and all calls
R=/mnt/c/Nyasha_Planet/LMX; S=$R/dev/k3-work/speed; T=/tmp/k3-speed-wd/tree; D=/tmp/k3-speed-wd
rm -rf $D /tmp/k3-coder-fast-speed-wd; mkdir -p $T
git -c safe.directory=$R -C $R archive origin/main lmx-dev/kernel-3 tools seed third_party | tar -x -C $T
cp $S/words/kernel-3/kernel/*.lm2 $T/lmx-dev/kernel-3/kernel/
echo origin > $T/.k3-work; cd $T
C=$(grep -iE "^[a-z0-9_]*(walk_check|physical|modif|const|context|required|immutable|independent|uninit|translate|data_rows|pair|printer|writer|refused|named)[a-z0-9_]*\s" tools/lmx_dev/acceptance_cases.tsv | cut -f1 | grep -v decimal | head -100 | tr "\n" " ")
bash $R/tools/lmx_dev/room_wsl.sh bash tools/lmx_dev/fast_check_wsl.sh speed-wd "$T" - $C >/dev/null 2>&1
i=0; while [ $i -lt 500 ]; do grep -q FAST-DONE /tmp/k3-coder-fast-speed-wd/log 2>/dev/null && break; i=$((i+1)); sleep 5; done
grep -E "GENERATIONS|^=== [0-9]|^tool: exit|\| (FAIL|REFUSED)|^in " /tmp/k3-coder-fast-speed-wd/log | head -10
mkdir -p $D/n/tree; cp -r /tmp/k3-tree-opus-j191/lmx-dev /tmp/k3-tree-opus-j191/tools $D/n/tree/ || exit 1
M=$D/n/tree; LMX_CASE_WAY=long sh $M/tools/lmx_dev/prepare_case.sh $M/lmx-dev/kernel-3 $D/n/src $M/lmx-dev/kernel-3/tests/data_rows.lm2 "$(awk -F"\t" '$1=="data_rows"{print $3}' $M/tools/lmx_dev/acceptance_cases.tsv)" >/dev/null 2>&1
ulimit -s 524288; N=/tmp/k3-coder-fast-speed-wd/generations/b/3
for v in old new; do B=/home/mtk/k3-tool/lmx; [ $v = new ] && B=$N/lmx; O=$D/n/o-$v; mkdir -p $O; $B $D/n/src/recipe.lm2 $D/n/src $D/n/src/program.lm2 $O >/dev/null 2>&1; echo "$v exit $?"; done
echo "lmx.lmx $(cmp -s $D/n/o-old/lmx.lmx $D/n/o-new/lmx.lmx && echo same || echo DIFFER); lmx.c differing lines $(diff $D/n/o-old/lmx.c $D/n/o-new/lmx.c | grep -c '^<')"
cat /home/mtk/k3-tool/COMMIT; K=$M/lmx-dev/kernel-3; echo "old $(sh $S/calls.sh /home/mtk/k3-tool $K)"; echo "new $(sh $S/calls.sh $N $K)"
