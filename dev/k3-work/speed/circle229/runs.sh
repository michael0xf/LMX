# what a row of the acceptance pays besides its own text: the translation of an empty program (profile), and the preparation of one row
R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-coder-fast-j228b/generations/b/3; T=/tmp/k3-tree-opus-j228b; W=/tmp/k3-speed-p229r; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${W:?}"; mkdir -p $W/tool $W/src $W/out; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/tool/
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c -latomic -lm || exit 1
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $W/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/src/recipe.lm2
cd $W/out; $P stat -x, -e instructions:u,task-clock -o stat $W/tool/lmx $W/src/recipe.lm2 $W/src $W/src/program.lm2 . >run.out 2>&1; echo "== empty $(awk -F, '/instructions/{printf "%.2f G", $1/1e9} /task-clock/{printf " %.2f s", $1/1000}' stat)"
$P record -q -e instructions:u -F 997 --user-callchains -g -o p $W/tool/lmx $W/src/recipe.lm2 $W/src $W/src/program.lm2 . >rec.out 2>&1
$P report -i p --no-children -g none 2>/dev/null | grep -v '^#' | grep % | head -8 | awk '{print $1, $NF}'; echo "-- with callees"; $P report -i p --children -g none 2>/dev/null | grep -v '^#' | grep -E 'l_(Stub|Reader|L1Graph|Tool|Splice|Builder|Unit|Walk|Names|NativeRows|GraphWalk|Graph)' | head -22 | awk '{print $1, $NF}'
# the preparation program: one row's sources, as the acceptance prepares them
C=$(ls -t /home/mtk/.cache/lmx/prepare/*/prepare-program | head -1)
for f in data_rows callback; do line=$(awk -F"\t" -v n=$f "\$1==n" $T/tools/lmx_dev/acceptance_cases.tsv); file=$(printf "%s" "$line" | cut -f2); entry=$(printf "%s" "$line" | cut -f3); echo "row $f: $file $entry"
  src=$(find $T/lmx-dev/kernel-3 -path "*$file" | head -1)
  rm -rf $W/case; LMX_PREPARE=$C $P stat -x, -e instructions:u,task-clock -o $W/cs sh $T/tools/lmx_dev/prepare_case.sh $T/lmx-dev/kernel-3 $W/case $src "$entry" >$W/case.out 2>&1; echo "== prepare_case $f exit $? $(awk -F, '/instructions/{printf "%.2f G", $1/1e9} /task-clock/{printf " %.2f s", $1/1000}' $W/cs)"; tail -2 $W/case.out | cut -c1-200; done
rm -rf "${W:?}"
