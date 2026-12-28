# the rows root_*, block_*, package_* by the tools r0 and r1 over the one tree r0, the products compared; then each tool's translation of the kernel's own unit; then prepare.lm2
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-r0-tree; A=/tmp/k3-coder-speed-ra-a; B=/tmp/k3-coder-speed-ra-b; rm -rf "${A:?}" "${B:?}"; ulimit -s 524288
table=$T/tools/lmx_dev/acceptance_cases.tsv; rows=$(grep -v '^#' $table | cut -f1 | grep -E '^(root_|block_|package_)' | tr '\n' ' '); echo "rows: $(echo $rows | wc -w)"
for k in a b; do [ $k = a ] && { O=$A; G=r0; } || { O=$B; G=r1; }
  LMX_KEEP=1 bash $T/tools/lmx_dev/room_wsl.sh bash $R/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /tmp/k3-coder-fast-speed-$G/generations/b/3/lmx $O --jobs 8 --list --table $table $rows > /tmp/k3-speed-ra.$k.log 2>&1
  echo "== $k $(grep -E '^=== [0-9]' /tmp/k3-speed-ra.$k.log | cut -c1-160)"; done
echo "verdict lines that differ: $(diff <(grep -v '^#' $A/results.tsv) <(grep -v '^#' $B/results.tsv) | grep -c '^[<>]')"; diff <(grep -v '^#' $A/results.tsv) <(grep -v '^#' $B/results.tsv) | head -8 | cut -c1-200
same=0; other=0; bad=0
for d in $A/*/; do n=$(basename $d); for f in product/lmx.c product/lmx.lmx; do [ -f $d$f ] || [ -f $B/$n/$f ] || continue
  if cmp -s <(tail -n +3 $d$f) <(tail -n +3 $B/$n/$f); then same=$((same+1)); else
    extra=$(diff <(tail -n +3 $d$f) <(tail -n +3 $B/$n/$f) | grep '^[<>]' | grep -vc 'kernel_cell\|below := 0\|below = 0\|the kernel stands under the root')
    other=$((other+1)); [ "$extra" -gt 12 ] && { bad=$((bad+1)); echo "more than the mend's own text: $n $f $extra"; }; fi; done; done 2>&1 | head -12
echo "products: same $same, differ by text $other, of those more than the mend: $bad"
S=$T/lmx-dev/kernel-3; W=/tmp/k3-speed-ra-u; rm -rf $W
for G in r0 r1; do mkdir -p $W/$G; ( cd $W/$G && /tmp/k3-coder-fast-speed-$G/generations/b/3/lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1; echo "$G unit exit $?" ); done
for f in lmx.c lmx.lmx; do cmp -s <(tail -n +3 $W/r0/$f) <(tail -n +3 $W/r1/$f) && echo "unit $f same" || echo "unit $f differs"; done
for G in r0 r1; do D=/tmp/k3-speed-ra-pp-$G; rm -rf $D; mkdir -p $D; /usr/bin/time -f "$G prepare.lm2: %e s, %U user" env CC=gcc LM3_PROGRAM=$R/tools/lm3/case/prepare.lm2 LM3_ENTRY='Prepare\run' LM3_SOURCES=$T sh $R/tools/lm3/build.sh /tmp/k3-coder-fast-speed-$G/generations/b/3/lmx $D/prep > $D/build.log 2>&1; grep "prepare.lm2" $D/build.log; tail -1 $D/build.log | cut -c1-120; rm -rf $D; done
rm -rf $W
