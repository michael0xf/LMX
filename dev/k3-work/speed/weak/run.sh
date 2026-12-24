# rows weak by record over origin/main: the whole acceptance, kept.lm2 (times and rows), and the dropped-row lookups of kept and of the cases that post and turn
R=/mnt/c/Nyasha_Planet/LMX; S=$R/dev/k3-work/speed; T=/tmp/k3-speed-wk/tree
rm -rf /tmp/k3-speed-wk /tmp/k3-coder-fast-speed-wk; mkdir -p $T/.
git -c safe.directory=$R -C $R archive origin/main lmx-dev/kernel-3 tools seed third_party | tar -x -C $T
cp $S/weak/kernel-3/kernel/*.lm2 $T/lmx-dev/kernel-3/kernel/
cp $S/growth/kept.lm2 $T/lmx-dev/kernel-3/tests/kept.lm2; printf 'kept\tkept.lm2\tKept\\run\t0\tkept\n' >> $T/tools/lmx_dev/acceptance_cases.tsv
echo origin > $T/.k3-work; cd $T
bash $R/tools/lmx_dev/room_wsl.sh --whole bash tools/lmx_dev/fast_check_wsl.sh speed-wk "$T" - all >/dev/null 2>&1
i=0; while [ $i -lt 700 ]; do grep -q FAST-DONE /tmp/k3-coder-fast-speed-wk/log 2>/dev/null && break; i=$((i+1)); sleep 5; done
grep -E "GENERATIONS|FAIL|^=== [0-9]|^tool: exit" /tmp/k3-coder-fast-speed-wk/log | head -16
A=/tmp/k3-coder-fast-speed-wk/generations/acceptance; cat $A/kept/run.out
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root; D=/tmp/k3-speed-wk/d; mkdir -p $D; ulimit -s 524288
for c in kept post_form two_threads post_named thread_leave turn_lent; do
  P=$A/$c/product; [ -f $P/lmx.c ] || continue
  python3 -I $S/weak/dropped.py $P/lmx.c $D/$c.c || continue
  $TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -I$T/third_party/sljit/sljit_src -o $D/$c $D/$c.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null || { echo "$c not built"; continue; }
  cp $P/lmx.lmx $D/$c.lmx; echo "$c: exit $(cd $D && timeout 600 ./$c >/dev/null 2>$c.err; echo $?) $(grep -m3 'dropped\|asked' $D/$c.err | tr '\n' ' ')"
done
