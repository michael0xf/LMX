# the counts of carried on Mix's forms: 228 (commit 6a9eb0ed1) and join229 as it stands
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed; ulimit -s 524288
parts="lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md"
bash $D/carried/input.sh >/dev/null
for k in c228 c229; do T=/tmp/k3-speed-$k-tree; rm -rf "${T:?}" /tmp/k3-coder-fast-speed-$k; mkdir -p $T
  if [ $k = c228 ]; then git -c safe.directory='*' -C $R archive 6a9eb0ed1 $parts | tar -x -C $T; else (cd /mnt/c/Nyasha_Planet/worktrees/join229 && tar -c $parts) | tar -x -C $T; fi
  python3 -I $D/carried229/count.py $T/lmx-dev/kernel-3/kernel || exit 1
  bash $T/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/fast_check_wsl.sh speed-$k $T /home/mtk/k3-tool data_rows callback >/dev/null 2>&1
  L=/tmp/k3-coder-fast-speed-$k/log; i=0; sleep 20; while [ $i -lt 200 ] && ! grep -q FAST-DONE $L; do sleep 10; i=$((i+1)); done; grep -E "GENERATIONS" $L
  G=/tmp/k3-coder-fast-speed-$k/generations/b/3; W=/tmp/k3-speed-cnt; rm -rf $W; mkdir -p $W/tool $W/out; cp $G/lmx $G/lmx.c $G/lmx.lmx $G/lmx.build $W/tool/
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
  ( cd $W/out && ../tool/lmx /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2 . >run.out 2>&1; echo "$k mix exit $? asked $(grep -c '^carried-asked' run.out) held $(grep -c '^carried-held' run.out) cut $(grep -c '^carried-cut' run.out) full $(grep -c '^carried-full' run.out)" )
  rm -rf $W $T /tmp/k3-coder-fast-speed-$k; done
