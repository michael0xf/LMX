# the sources of the row run without any mend (ra-a), translated by r2; only lmx.lmx compared (after its first two lines) and the size of lmx.c noted; nothing kept
A=/tmp/k3-coder-speed-ra-a; T=/tmp/k3-coder-fast-speed-r2/generations/b/3/lmx; W=/tmp/k3-speed-p1; rm -rf $W; mkdir -p $W; ulimit -s 524288
export A T W
ls -d $A/*/product/lmx.lmx | sed "s#$A/##; s#/product/lmx.lmx##" | xargs -P 8 -I N sh -c 'd=$W/N; mkdir -p $d; cd $d; S=$A/N/sources; $T $S/recipe.lm2 $S $S/program.lm2 . >run.out 2>&1; c=$?
  if [ $c != 0 ] || [ ! -f lmx.lmx ]; then echo "N refused $c"; elif cmp -s lmx.lmx $A/N/product/lmx.lmx; then echo "N same"; elif [ $(wc -l < lmx.lmx) = $(wc -l < $A/N/product/lmx.lmx) ]; then echo "N samesize"; else echo "N TURNED $(wc -l < $A/N/product/lmx.lmx) $(wc -l < lmx.lmx)"; fi; cd /; rm -rf $d' > /tmp/k3-speed-p1.txt
echo "rows $(wc -l < /tmp/k3-speed-p1.txt): same $(grep -c ' same$' /tmp/k3-speed-p1.txt), same lines $(grep -c ' samesize' /tmp/k3-speed-p1.txt), turned $(grep -c TURNED /tmp/k3-speed-p1.txt), refused $(grep -c refused /tmp/k3-speed-p1.txt)"
grep -E "TURNED|refused" /tmp/k3-speed-p1.txt | head -6; rm -rf $W
