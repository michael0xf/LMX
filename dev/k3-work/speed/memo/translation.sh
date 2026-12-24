# what the memo gives a translation: two tools (on, off) over origin/main plus the memo; each translates the same whole kernel; calls, then user time by turns
R=/mnt/c/Nyasha_Planet/LMX; S=$R/dev/k3-work/speed
for v in on off; do
  T=/tmp/k3-speed-tr-$v/tree; rm -rf /tmp/k3-speed-tr-$v /tmp/k3-coder-fast-speed-tr-$v; mkdir -p $T
  git -c safe.directory=$R -C $R archive origin/main lmx-dev/kernel-3 tools seed third_party | tar -x -C $T
  grep -q "KernelCellMemo" $T/lmx-dev/kernel-3/kernel/printer.lm2 || cp $S/memo/kernel-3/kernel/*.lm2 $T/lmx-dev/kernel-3/kernel/
  [ $v = off ] && sed -i 's/if: arena\\memo = 0 \&\& arena\\root != 0/if: arena\\memo = 0 \&\& arena\\root = 0/' $T/lmx-dev/kernel-3/kernel/printer.lm2
  echo origin > $T/.k3-work; cd $T
  bash $R/tools/lmx_dev/room_wsl.sh bash tools/lmx_dev/fast_check_wsl.sh speed-tr-$v "$T" - data_rows >/dev/null 2>&1
  i=0; while [ $i -lt 300 ]; do grep -q FAST-DONE /tmp/k3-coder-fast-speed-tr-$v/log 2>/dev/null && break; i=$((i+1)); sleep 5; done
  echo "$v: $(grep -E 'GENERATIONS|^=== [0-9]' /tmp/k3-coder-fast-speed-tr-$v/log | tr '\n' ' ')"
done
D=/tmp/k3-speed-tr-on/third; mkdir -p $D/tree; git -c safe.directory=$R -C $R archive origin/main lmx-dev/kernel-3 tools | tar -x -C $D/tree; ulimit -s 524288
LMX_CASE_WAY=long sh $D/tree/tools/lmx_dev/prepare_case.sh $D/tree/lmx-dev/kernel-3 $D/src $D/tree/lmx-dev/kernel-3/tests/data_rows.lm2 "$(awk -F"\t" '$1=="data_rows"{print $3}' $D/tree/tools/lmx_dev/acceptance_cases.tsv)" >/dev/null 2>&1
T=/tmp/k3-speed-tr-on/tree; TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root; G=/tmp/k3-coder-fast-speed-tr-on/generations/b/3
python3 -I $S/memo/calls.py $G/lmx.c $D/count.c && $TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -I$T/third_party/sljit/sljit_src -o $D/count $D/count.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null && { cp $G/lmx.lmx $D/count.lmx; mkdir -p $D/o0; $D/count $D/src/recipe.lm2 $D/src $D/src/program.lm2 $D/o0 >/dev/null 2>$D/count.err; grep "field asked" $D/count.err; }
for k in 1 2 3 4 5 6 7; do for v in on off; do
  O=$D/o-$v; rm -rf $O; mkdir -p $O
  /usr/bin/time -o $D/one -f "%U %M" /tmp/k3-coder-fast-speed-tr-$v/generations/b/3/lmx $D/src/recipe.lm2 $D/src $D/src/program.lm2 $O >/dev/null 2>&1
  echo "$v $(tail -1 $D/one)" >> $D/times; done; done
uptime
sort -k1,1 -k2n $D/times | awk '{a[$1,++c[$1]]=$2; m[$1]=$3} END {for (k in c) printf "translation, memo %s: min %.2f median %.2f s user, %d KiB\n", k, a[k,1], a[k,int((c[k]+1)/2)], m[k]}'
