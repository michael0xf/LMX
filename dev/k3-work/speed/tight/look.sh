# one program by the tool of 226: the C of its hot method, and where its instructions go (perf annotate by instructions), ours and by hand
R=/mnt/c/Nyasha_Planet/LMX; P=$R/dev/k3-work/cloud-sonnet-3/programs; G=/tmp/k3-coder-fast-speed-tg/generations/b/3; M=/tmp/k3-speed-tgh; PERF=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/tool; cp $G/lmx.lmx $G/lmx.build $G/lmx.c $M/tool/; /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
for n in hashtab; do d=$M/$n; mkdir -p $d/src $d/product; cp $P/$n.lm2 $d/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2
  $M/tool/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/product > $d/tool.log 2>&1 || { head -5 $d/tool.log; continue; }
  awk '/^static int l_lm_program__Get_Get_run.*\)$/ {p=1} p {print} p && /^}/ {exit}' $d/product/lmx.c
done
rm -rf "${M:?}"
