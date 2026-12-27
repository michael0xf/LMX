# edge.lm2 against edge.c by the new tool, then the loop rows of the acceptance
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/tight; G=/tmp/k3-coder-fast-speed-tg/generations/b/3; M=/tmp/k3-speed-tgc; rm -rf "${M:?}"; mkdir -p $M/src $M/out; ulimit -s 524288
cp $D/edge.lm2 $M/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2
$G/lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 $M/out > $M/tool.log 2>&1 || { head -8 $M/tool.log; exit 1; }
gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/l2 $M/out/lmx.c -latomic -lm && gcc -O2 -w $D/edge.c -o $M/c || exit 1
cp $M/out/lmx.lmx $M/l2.lmx; echo "two-loop forms in the C: $(grep -c "while (lm_work >= 0" $M/out/lmx.c)"
(cd $M && ./c > c.out; ./l2 > l2.out; echo "exit $?"); cmp $M/c.out $M/l2.out && echo "edge: same, $(wc -l < $M/c.out) lines" || { echo "edge DIFFERS"; diff $M/c.out $M/l2.out; }
rm -rf "${M:?}" /tmp/k3-coder-speed-tgacc
bash $R/tools/lmx_dev/acceptance_by_tool_wsl.sh /tmp/k3-speed-tg-tree $G/lmx /tmp/k3-coder-speed-tgacc --jobs 3 $(cat $R/dev/k3-work/speed/polled/rows/loops.txt) > /tmp/k3-coder-speed-tgacc.log 2>&1; echo "acceptance exit $?"; grep -E "^=== " /tmp/k3-coder-speed-tgacc.log; tail -5 /tmp/k3-coder-speed-tgacc.log | cut -c1-160
