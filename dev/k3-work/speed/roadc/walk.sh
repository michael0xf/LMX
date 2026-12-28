# the second build of tests/graph_tool.lm2 over one module: the copy built by the class's commands against the same source read and built (GraphToolRun's own ms)
R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; W=/tmp/k3-speed-gw; rm -rf "${W:?}"; mkdir -p $W/tree $W/out $W/gt $W/out2
git -c safe.directory='*' -C $R archive be5e0b91d lmx-dev/kernel-3 lmx-dev/libraries tools third_party | tar -x -C $W/tree
P=$(LMX_REPO=$W/tree sh $R/tools/lmx_dev/prepare_program.sh /home/mtk/k3-tool/lmx 2>$W/pp.note) || exit 1
. $R/tools/lmx_dev/target_row.sh; lmx_target /home/mtk/k3-tool/lmx.build /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
build() { # case folder, out folder
  /home/mtk/k3-tool/lmx $1/recipe.lm2 $1 $1/program.lm2 $2 > $2/tool.out 2>&1 || { tail -4 $2/tool.out; return 1; }
  /usr/bin/gcc -O1 -w $(printf '%s' "$CFLAGS" | sed 's/-Werror//g') -o $2/lmx $2/lmx.c $LMX_CSOURCES $LIBS -latomic -lm > $2/cc.out 2>&1 || { tail -4 $2/cc.out; return 1; }; }
LMX_PREPARE=$P sh $R/tools/lmx_dev/prepare_case.sh $W/tree/lmx-dev/kernel-3 $W/case $W/tree/lmx-dev/kernel-3/tests/graph_tool.lm2 'GraphToolCheck\make' > $W/prep.out 2>&1 || { tail -5 $W/prep.out; exit 1; }
build $W/case $W/out || exit 1
for m in builder; do
echo $W/tree/lmx-dev/kernel-3/kernel/$m.lm2 > $W/sources.list; rm -rf $W/gt/*
( cd $W/out && GT_SOURCES=$W/sources.list GT_OUT=$W/gt ./lmx > run.out 2>&1 ); echo "$m make: $? $(wc -c < $W/tree/lmx-dev/kernel-3/kernel/$m.lm2) bytes of source; class $(cat $W/gt/graph_built_*.lm2 | wc -c) bytes, commands $(cat $W/gt/graph_built_*.lm2 | grep -c GraphPut)"
cp $W/gt/*.lm2 $W/tree/lmx-dev/kernel-3/tests/
rm -rf $W/case2; LMX_CASE_KERNEL=1 LMX_PREPARE=$P sh $R/tools/lmx_dev/prepare_case.sh $W/tree/lmx-dev/kernel-3 $W/case2 $W/tree/lmx-dev/kernel-3/tests/graph_tool_run.lm2 'GraphToolRun\run' > $W/prep2.out 2>&1 || { tail -5 $W/prep2.out; grep -m2 "" $W/gt/graph_tool_run.lm2; exit 1; }
s=$(date +%s); build $W/case2 $W/out2 || exit 1; echo "translate and compile of the class: $(( $(date +%s)-s )) s"
( cd $W/out2 && GT_SOURCES=$W/sources.list GT_OUT=$W/gt ./lmx > run.out 2>&1; echo "run $?"; grep -E "ms|alike|cases" run.out | head -8 | cut -c1-200 )
done
rm -rf $W
