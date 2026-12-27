# one program by the tool of 226: the C of its hot method, and where its instructions go (perf annotate by instructions), ours and by hand
R=/mnt/c/Nyasha_Planet/LMX; P=$R/dev/k3-work/cloud-sonnet-3/programs; G=/tmp/k3-opus-t226; M=/tmp/k3-speed-hot; PERF=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/tool; cp $G/lmx.lmx $G/lmx.build $G/lmx.c $M/tool/; /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
for n in "$@"; do d=$M/$n; mkdir -p $d/src $d/product $d/o; cp $P/$n.lm2 $d/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2
  $M/tool/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/product > $d/tool.log 2>&1 || { echo "$n not translated"; continue; }
  /usr/bin/gcc -O2 -g -w $P/$n.c -lm -o $d/c; /usr/bin/gcc -O2 -g -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $d/l2 $d/product/lmx.c -latomic -lm; cp $d/product/lmx.lmx $d/l2.lmx
  for k in c l2; do ( cd $d/o && $PERF record -q -o $d/$k.data -e instructions:u $d/$k >/dev/null 2>&1 ); echo "== $n $k: by function"; $PERF report -i $d/$k.data --stdio 2>/dev/null | grep -v '^#' | grep . | head -3 | sed 's/  */ /g' | cut -c1-110; done
  echo "== $n l2: the C of its methods"; for f in $($PERF report -i $d/l2.data --stdio 2>/dev/null | grep -o "l_lm_program__[A-Za-z0-9_]*" | head -2 | sort -u); do l=$(grep -n "^static.*$f(.*)$" $d/product/lmx.c | tail -1 | cut -d: -f1); [ -n "$l" ] && awk -v s=$l 'NR>=s {print} NR>s && /^}/ {exit}' $d/product/lmx.c | cut -c1-170; done
  f=$($PERF report -i $d/l2.data --stdio 2>/dev/null | grep -o "l_lm_program__[A-Za-z0-9_]*" | head -1)
  echo "== $n l2: hot instructions of $f"; $PERF annotate -i $d/l2.data --stdio -s $f --source 2>/dev/null | grep -v "^ *$" | awk -F: '$1+0 >= 1.5 || /^ +:  +[0-9a-f]+: *$/ {print}' | cut -c1-110 | head -60
done
rm -rf "${M:?}"
