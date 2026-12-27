# cloud-sonnet-3's programs by the tool of 226 (gcc -O1 of its lmx.c): our C and the C by hand, both gcc -O2; instructions (perf), peak memory, answers
R=/mnt/c/Nyasha_Planet/LMX; P=$R/dev/k3-work/cloud-sonnet-3/programs; G=/tmp/k3-coder-fast-speed-le/generations/b/3; M=/tmp/k3-speed-ple; PERF=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/tool; cp $G/lmx.lmx $G/lmx.build $G/lmx.c $M/tool/; /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
printf 'program\tc_instructions\tl2_instructions\tratio\tc_peak_kb\tl2_peak_kb\tanswer\n' > $M/table.tsv
for f in $P/*.lm2; do n=$(basename $f .lm2); d=$M/$n; mkdir -p $d/src $d/product $d/o; cp $f $d/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2
  if ! timeout 300 $M/tool/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/product > $d/tool.log 2>&1; then printf '%s\t-\t-\t-\t-\t-\tnot translated: %s\n' $n "$(grep -v '^$' $d/tool.log | head -1 | cut -c1-80)" >> $M/table.tsv; continue; fi
  timeout 300 /usr/bin/gcc -O2 -w $P/$n.c -lm -o $d/c || { printf '%s\tC by hand did not build\n' $n >> $M/table.tsv; continue; }
  timeout 300 /usr/bin/gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $d/l2 $d/product/lmx.c -latomic -lm || { printf '%s\tC of L2 did not build\n' $n >> $M/table.tsv; continue; }
  cp $d/product/lmx.lmx $d/l2.lmx
  ( cd $d/o && timeout 600 $PERF stat -x, -e instructions:u -o $d/c.stat $d/c > c.out 2> c.err; echo $? > c.exit; timeout 600 $PERF stat -x, -e instructions:u -o $d/l2.stat $d/l2 > l2.out 2> l2.err; echo $? > l2.exit
    timeout 600 /usr/bin/time -f %M -o $d/c.peak $d/c > /dev/null 2>&1; timeout 600 /usr/bin/time -f %M -o $d/l2.peak $d/l2 > /dev/null 2>&1 )
  a=same; { [ "$(cat $d/o/c.exit)" = "$(cat $d/o/l2.exit)" ] && cmp -s $d/o/c.out $d/o/l2.out; } || a="DIFFERS exit $(cat $d/o/c.exit)/$(cat $d/o/l2.exit)"
  ci=$(awk -F, '/^[0-9]/{print $1; exit}' $d/c.stat); li=$(awk -F, '/^[0-9]/{print $1; exit}' $d/l2.stat)
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $n $ci $li "$(awk -v a=$li -v b=$ci 'BEGIN{printf "%.2f", a/b}')" "$(tail -1 $d/c.peak)" "$(tail -1 $d/l2.peak)" "$a" >> $M/table.tsv
done
cp $M/table.tsv $R/dev/k3-work/speed/lequal/table.tsv; rm -rf "${M:?}"
awk -F'\t' 'NR==FNR { if ($2=="gcc") old[$1]=$8; next } FNR==1 { print $1"\tratio_222\tratio_226\tl2_instr_G\tc_peak\tl2_peak\tanswer"; next } { printf "%s\t%s\t%s\t%.2f\t%s\t%s\t%s\n", $1, (($1 in old)?old[$1]:"-"), $4, $3/1e9, $5, $6, $7 }' $R/dev/k3-work/cloud-sonnet-3/SPEED.tsv $R/dev/k3-work/speed/lequal/table.tsv
