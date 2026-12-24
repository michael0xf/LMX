# base (join199 HEAD) and new (with speed/found): generations, cases, the same C on the 198 input, the calls
R=/mnt/c/Nyasha_Planet/LMX; S=$R/dev/k3-work/speed; D=/tmp/k3-speed-fc; J=/mnt/c/Nyasha_Planet/worktrees/join199
rm -rf $D /tmp/k3-coder-fast-speed-fc /tmp/k3-coder-fast-speed-fcb; mkdir -p $D/tree $D/base
for t in tree base; do git -c safe.directory=$R -C $R archive origin/main tools seed third_party | tar -x -C $D/$t; mkdir -p $D/$t/lmx-dev; cp -r $J/lmx-dev/kernel-3 $J/lmx-dev/libraries $D/$t/lmx-dev/ 2>/dev/null; echo join199 > $D/$t/.k3-work; done
cp $S/found/kernel-3/kernel/*.lm2 $D/tree/lmx-dev/kernel-3/kernel/
wait_done() { i=0; while [ $i -lt 500 ]; do grep -q FAST-DONE /tmp/k3-coder-fast-$1/log 2>/dev/null && break; i=$((i+1)); sleep 5; done; grep -E "GENERATIONS|^=== [0-9]|^tool: exit|\| (FAIL|REFUSED)|^in " /tmp/k3-coder-fast-$1/log | head -8; }
cd $D/base; bash $R/tools/lmx_dev/room_wsl.sh bash tools/lmx_dev/fast_check_wsl.sh speed-fcb "$D/base" - data_rows >/dev/null 2>&1; wait_done speed-fcb
cd $D/tree; C=$(grep -iE "^[a-z0-9_]*(walk_check|physical|graph|owner|data_rows|pair|writer|refused|callback|library|decimal|array|record|translate_asked|translate)[a-z0-9_]*\s" tools/lmx_dev/acceptance_cases.tsv | cut -f1 | head -90 | tr "\n" " ")
bash $R/tools/lmx_dev/room_wsl.sh bash tools/lmx_dev/fast_check_wsl.sh speed-fc "$D/tree" - $C >/dev/null 2>&1; wait_done speed-fc
K=/tmp/k3-tree-opus-in198/lmx-dev/kernel-3; ulimit -s 524288
for v in speed-fcb speed-fc; do O=$D/o-$v; mkdir -p $O; /tmp/k3-coder-fast-$v/generations/b/3/lmx $K/recipe.lm2 $K $K/tool-program.lm2 $O >/dev/null 2>&1; echo "$v exit $?"; sh $S/calls.sh /tmp/k3-coder-fast-$v/generations/b/3 $K; done
echo "lmx.lmx $(cmp -s $D/o-speed-fcb/lmx.lmx $D/o-speed-fc/lmx.lmx && echo same || echo DIFFER)"; diff $D/o-speed-fcb/lmx.c $D/o-speed-fc/lmx.c | cut -c1-100 | head -6
