# the preparation program built by gcc -O1 beside the kept TinyCC one: same rows, time, the same folder written, and its profile
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-tree-opus-j228b; W=/tmp/k3-speed-pg; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; rm -rf "${W:?}"; mkdir -p $W
C=$(ls -t /home/mtk/.cache/lmx/prepare/*/prepare-program | head -1)
CC=gcc LM3_PROGRAM=$R/tools/lm3/case/prepare.lm2 LM3_ENTRY='Prepare\run' sh $R/tools/lm3/build.sh /home/mtk/k3-tool/lmx $W/prep > $W/build.log 2>&1 || { tail -5 $W/build.log; exit 1; }
tail -3 $W/build.log | cut -c1-200
for f in data_rows callback; do line=$(awk -F"\t" -v n=$f '$1==n' $T/tools/lmx_dev/acceptance_cases.tsv); file=$(printf "%s" "$line" | cut -f2); entry=$(printf "%s" "$line" | cut -f3); src=$(find $T/lmx-dev/kernel-3 -path "*$file" | head -1)
  for k in tcc gcc; do [ $k = tcc ] && prog=$C || prog=$W/prep; rm -rf $W/case-$k; /usr/bin/time -f "$f $k: %e s, %U user %S sys, %M KiB" env LMX_PREPARE=$prog sh $T/tools/lmx_dev/prepare_case.sh $T/lmx-dev/kernel-3 $W/case-$k $src "$entry" >$W/out 2>&1 || tail -3 $W/out; grep " $k:" $W/out; done
  diff -r $W/case-tcc $W/case-gcc >/dev/null && echo "$f: the same folder" || { echo "$f: folders differ"; diff -rq $W/case-tcc $W/case-gcc | head -3; }; done
rm -rf $W/case; LMX_PREPARE=$W/prep $P record -q -e task-clock -F 4000 --user-callchains -g -o $W/p sh $T/tools/lmx_dev/prepare_case.sh $T/lmx-dev/kernel-3 $W/case $src "$entry" >$W/out 2>&1
tail -2 $W/out; echo "-- self"; $P report -i $W/p --no-children -g none 2>/dev/null | grep -v '^#' | grep % | head -12 | awk '{print $1, $NF}'
echo "-- with callees"; $P report -i $W/p --children -g none 2>/dev/null | grep -v '^#' | grep -E ' l_' | head -16 | awk '{print $1, $NF}'
rm -rf "${W:?}"
