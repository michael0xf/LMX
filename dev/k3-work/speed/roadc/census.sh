# the author's graph tool (tests/graph_tool.lm2, GraphToolCheck make) over the text the tool reads at its start (its lmx.lmx): the commands of the class by name
R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; W=/tmp/k3-speed-gt; rm -rf "${W:?}"; mkdir -p $W/tree $W/out $W/gt
git -c safe.directory='*' -C $R archive be5e0b91d lmx-dev/kernel-3 lmx-dev/libraries tools third_party | tar -x -C $W/tree
P=$(LMX_REPO=$W/tree sh $R/tools/lmx_dev/prepare_program.sh /home/mtk/k3-tool/lmx 2>$W/pp.note) || { tail -3 $W/pp.note; exit 1; }
LMX_PREPARE=$P sh $R/tools/lmx_dev/prepare_case.sh $W/tree/lmx-dev/kernel-3 $W/case $W/tree/lmx-dev/kernel-3/tests/graph_tool.lm2 'GraphToolCheck\make' > $W/prep.out 2>&1 || { tail -5 $W/prep.out; exit 1; }
/home/mtk/k3-tool/lmx $W/case/recipe.lm2 $W/case $W/case/program.lm2 $W/out > $W/tool.out 2>&1 || { tail -5 $W/tool.out; exit 1; }
. $R/tools/lmx_dev/target_row.sh; lmx_target /home/mtk/k3-tool/lmx.build /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
/usr/bin/gcc -O1 -w $(printf '%s' "$CFLAGS" | sed 's/-Werror//g') -o $W/out/lmx $W/out/lmx.c $LMX_CSOURCES $LIBS -latomic -lm > $W/cc.out 2>&1 || { tail -5 $W/cc.out; exit 1; }
tail -n +3 /home/mtk/k3-tool/lmx.lmx > $W/kernel.lmx; echo $W/kernel.lmx > $W/sources.list
cd $W/out; GT_SOURCES=$W/sources.list GT_OUT=$W/gt /usr/bin/time -f "tool: %e s, %M KiB" ./lmx > run.out 2>&1; echo "run exit $? "; grep -vE "^$" run.out | tail -6 | cut -c1-200
ls -l $W/gt | head; for f in $W/gt/graph_built_*.lm2; do [ -f "$f" ] && { echo "bytes $(stat -c %s $f), lines $(wc -l < $f)"; grep -oE "GraphPut\\\\[a-z_]+" $f | sort | uniq -c | sort -rn | head -40; grep -oE "GraphPut\\\\[a-z_]+" $f | wc -l; }; done
cp $W/gt/graph_built_*.lm2 /tmp/k3-speed-graph_built.lm2 2>/dev/null; rm -rf $W
