R=/mnt/c/Nyasha_Planet/LMX; S=$R/dev/k3-work/speed; D=/tmp/k3-speed-ref; rm -rf $D; mkdir -p $D/c $D/o
cp -r /tmp/k3-tree-opus-j194/lmx-dev /tmp/k3-tree-opus-j194/tools $D/ 2>/dev/null || cp -r /tmp/k3-tree-opus-j191/lmx-dev /tmp/k3-tree-opus-j191/tools $D/
LMX_CASE_WAY=long sh $D/tools/lmx_dev/prepare_case.sh $D/lmx-dev/kernel-3 $D/src $D/lmx-dev/kernel-3/tests/data_rows.lm2 "$(awk -F"\t" '$1=="data_rows"{print $3}' $D/tools/lmx_dev/acceptance_cases.tsv)" >/dev/null 2>&1
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root; T=/home/mtk/k3-tool; cat $T/COMMIT
python3 -I $S/ref/sites.py $T/lmx.c $D/c/tool.c && $TCC/usr/bin/tcc -B$TCC/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread -o $D/c/tool $D/c/tool.c /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 2>&1 | head -4
cp $T/lmx.lmx $D/c/tool.lmx; ulimit -s 524288
$D/c/tool $D/src/recipe.lm2 $D/src $D/src/program.lm2 $D/o >/dev/null 2>$D/err; echo "exit $?"
grep "^sites" $D/err; grep "^ref" $D/err | sort -k2 -rn | head -14; grep "^ref" $D/err | awk '{a[$3]+=$2; n[$3]++} END {for (k in a) printf "%s: %d calls at %d sites\n", k, a[k], n[k]}'
