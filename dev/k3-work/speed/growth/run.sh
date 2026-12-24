# kept.lm2 (mac-opus, dev/k3-work/texts/collection) over HEAD: its times, then a profile of the same product built with symbols
R=/mnt/c/Nyasha_Planet/LMX; S=$R/dev/k3-work/speed; T=/tmp/k3-speed-gr/tree; O=/tmp/k3-coder-speed-gr; D=/tmp/k3-speed-gr/p
rm -rf /tmp/k3-speed-gr $O; mkdir -p $T $D
git -c safe.directory=$R -C $R archive origin/main lmx-dev/kernel-3 tools seed third_party | tar -x -C $T
grep -q "reached:" $T/lmx-dev/kernel-3/kernel/collection.lm2 || cp $S/weak/kernel-3/kernel/collection.lm2 $T/lmx-dev/kernel-3/kernel/
cp $S/growth/kept.lm2 $T/lmx-dev/kernel-3/tests/kept.lm2
printf 'kept\tkept.lm2\tKept\\run\t0\tkept\n' >> $T/tools/lmx_dev/acceptance_cases.tsv
TOOL=/home/mtk/k3-tool/lmx; cat /home/mtk/k3-tool/COMMIT
bash $R/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T $TOOL $O kept 2>&1 | grep "^===\|REFUSED\|FAIL" | tail -2
P=$O/kept/product; cat $O/kept/run.out
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
$TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -g -I$T/third_party/sljit/sljit_src -o $D/lmx $P/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null; cp $P/lmx.lmx $D/
ulimit -s 524288; cd $D && SAMPLE_PARTS=1 timeout 600 python3 -I $S/sample.py $D/lmx 18
