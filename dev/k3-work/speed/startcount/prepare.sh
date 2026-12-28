# what the preparation of one row is made of: perf over prepare_case.sh with its children, by process and by symbol of the program
T=/tmp/k3-tree-opus-j228b; W=/tmp/k3-speed-pc; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; rm -rf "${W:?}"; mkdir -p $W
C=$(ls -t /home/mtk/.cache/lmx/prepare/*/prepare-program | head -1)
for f in data_rows callback; do line=$(awk -F"\t" -v n=$f '$1==n' $T/tools/lmx_dev/acceptance_cases.tsv); file=$(printf "%s" "$line" | cut -f2); entry=$(printf "%s" "$line" | cut -f3); src=$(find $T/lmx-dev/kernel-3 -path "*$file" | head -1)
  rm -rf $W/case; LMX_PREPARE=$C $P record -q -e task-clock -F 4000 -o $W/p sh $T/tools/lmx_dev/prepare_case.sh $T/lmx-dev/kernel-3 $W/case $src "$entry" >$W/out 2>&1; echo "== $f exit $?"
  echo "-- by process (% of task clock)"; $P report -i $W/p --sort comm 2>/dev/null | grep -v '^#' | grep % | head -8
  echo "-- the program, by symbol"; $P report -i $W/p --comms prepare-program --sort sym 2>/dev/null | grep -v '^#' | grep % | head -12 | cut -c1-120; echo "-- its libraries"; $P report -i $W/p --comms prepare-program --sort dso 2>/dev/null | grep -v '^#' | grep % | head -5
  rm -rf $W/case; /usr/bin/time -f "one row: %e s wall, %U user %S sys" env LMX_PREPARE=$C sh $T/tools/lmx_dev/prepare_case.sh $T/lmx-dev/kernel-3 $W/case $src "$entry" >$W/out 2>&1; grep "one row" $W/out; du -sh $W/case | cut -f1; ls $W/case | wc -l; done
rm -rf "${W:?}"
