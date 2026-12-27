# one translation of Mix's forms (opus' input) by the j227c tool, gcc -O1 with frame pointers: instructions, then call chains
G=/tmp/k3-coder-fast-speed-j227/generations/b/3; M=/tmp/k3-speed-cr; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/tool $M/out $M/out2 $M/in
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/tool/; cp /tmp/k3-speed-mix/recipe.lm2 $M/in/; cp -r /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2 $M/in/
/usr/bin/gcc -O1 -fno-omit-frame-pointer -fno-optimize-sibling-calls -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
( cd $M/out2 && $P stat -x, -e instructions:u -o ../stat ../tool/lmx $M/in/recipe.lm2 $M/in/src $M/in/program.lm2 . >run.out 2>&1; awk -F, "/^[0-9]/{printf \"instructions %.1f G\\n\", \$1/1e9}" ../stat )
( cd $M/out && $P record -q -c 30000007 -e instructions:u --user-callchains -g -o ../perf.data ../tool/lmx $M/in/recipe.lm2 $M/in/src $M/in/program.lm2 $M/out >run.out 2>&1; echo "exit $?" ); grep -a "tool: exit\|every method" $M/out/run.out | head -3
$P script -i $M/perf.data 2>/dev/null > /tmp/k3-speed-cr.script; python3 -I /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/phases/tree.py /tmp/k3-speed-cr.script 12 6 | head -5
python3 -I -c "
import re
n=0; st=[]; k={}
for l in open(\"/tmp/k3-speed-cr.script\"):
    if l[:1] in \" \\t\":
        p=l.split()
        if len(p)>1: st.append(p[1])
        continue
    if st:
        n+=1
        for h in (\"7d971aae8420f735\",\"7f448850c37ce18f\",\"ref_lmx_reach\",\"size_size_to_int_reach_f\"):
            if any(h in f for f in st): k[h]=k.get(h,0)+1
    st=[]
for h in k: print(\"inclusive %5.1f %s\" % (100*k[h]/n, h))
"
echo "samples x 30M = instructions"; mkdir -p /tmp/k3-speed-cr-keep; cp $M/out/lmx.c $M/out/lmx.lmx /tmp/k3-speed-cr-keep/; rm -rf "${M:?}"
