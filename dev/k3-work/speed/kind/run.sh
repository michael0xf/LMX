# the sample of the looping interpreter (loop_interp.lm2): what stands under cell_asked fill
R=/mnt/c/Nyasha_Planet/LMX; S=$R/dev/k3-work/speed; T=/tmp/k3-speed-kd/tree; O=/tmp/k3-coder-speed-kd; D=/tmp/k3-speed-kd/p
rm -rf /tmp/k3-speed-kd $O; mkdir -p $T $D
git -c safe.directory=$R -C $R archive origin/main lmx-dev/kernel-3 tools seed third_party | tar -x -C $T
cp $S/kind/loop_interp.lm2 $T/lmx-dev/kernel-3/tests/
printf 'loop_interp\tloop_interp.lm2\tLoopInterp\\run\t0\tloop\n' >> $T/tools/lmx_dev/acceptance_cases.tsv
bash $R/tools/lmx_dev/room_wsl.sh bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx $O loop_interp 2>&1 | grep "^===\|REFUSED\|FAIL" | tail -2
P=$O/loop_interp/product; cat $O/loop_interp/run.out
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root
$TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -g -I$T/third_party/sljit/sljit_src -o $D/lmx $P/lmx.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>/dev/null; cp $P/lmx.lmx $D/
ulimit -s 524288; cd $D && SAMPLE_UNDER=Graph_cell_asked_fill,Names_arena_slot_lookup,Literal_arena_spelled timeout 600 python3 -I $S/sample.py $D/lmx 16
