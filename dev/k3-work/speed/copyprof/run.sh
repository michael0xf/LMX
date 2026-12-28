# coder's copy_measure probe built by the released tool (230 = be5e0b91d), then callgrind over its product: who spends in the copy
R=/mnt/c/Nyasha_Planet/LMX; W=/tmp/k3-speed-copy; T=$W/tree; OUT=/tmp/k3-coder-speed-copy; rm -rf "${W:?}" "${OUT:?}"; mkdir -p $T
(cd /tmp/k3-tree-opus-j230c && tar -c --exclude=.git --exclude=third_party lmx-dev tools tests docs html) | tar -x -C $T || exit 2
mkdir -p $T/third_party; cp -r /tmp/k3-tree-opus-j230c/third_party/. $T/third_party/ 2>/dev/null
tr -d '\r' < $R/dev/k3-work/coder/kernel-3/tests/copy_measure.lm2 > $T/lmx-dev/kernel-3/tests/copy_measure.lm2
printf 'copy_measure\tcopy_measure.lm2\tCopyMeasure\\run\t0\tmeasure\n' > $W/table.tsv
LMX_KEEP=1 ulimit -s 524288; LMX_KEEP=1 bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx $OUT --jobs 1 --table $W/table.tsv copy_measure > $W/acc.log 2>&1
tail -5 $W/acc.log | cut -c1-200
P=$(find $OUT -name lmx -type f -perm -u+x | head -1); C=$(find $OUT -name lmx.c | head -1); echo "product $P $C"; [ -n "$C" ] || exit 1
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -I$(dirname $C) -o $W/lmx $C -latomic -lm || exit 1
cp $(dirname $C)/lmx.lmx $(dirname $C)/lmx.build $W/ 2>/dev/null; cd $W
/usr/bin/time -f "native: exit %x %es %M KiB" ./lmx 2>&1 | tail -12 | cut -c1-200
timeout 3000 valgrind --tool=callgrind --callgrind-out-file=$W/cg.out ./lmx > $W/vg.run 2> $W/vg.err; echo "callgrind exit $?"
callgrind_annotate $W/cg.out | head -30 | cut -c1-200
echo "== inclusive"; callgrind_annotate --inclusive=yes $W/cg.out | grep -E "GraphTransfer|copy|Total|PROGRAM" | head -30 | cut -c1-200
cp $W/cg.out /tmp/k3-speed-copy.cg
