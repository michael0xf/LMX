# an empty program by the tool of 226f (gcc -O1, frame pointers): instruction samples with call chains
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-ph; P=/usr/lib/linux-tools/5.15.0-217-generic/perf; G=/tmp/k3-opus-t226f; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/src $M/out $M/tool
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $M/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/tool/
/usr/bin/gcc -O1 -fno-omit-frame-pointer -fno-optimize-sibling-calls -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
( cd $M/out && $P stat -x, -e instructions:u -o ../stat ../tool/lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 . >run.out 2>&1; echo "exit $? instructions $(awk -F, '/^[0-9]/{print $1}' ../stat)"; $P record -q -c 2000003 -e instructions:u --user-callchains -g -o ../perf.data ../tool/lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 . >rec.out 2>&1 )
tail -3 $M/out/rec.out; ls -l $M/perf.data; $P script -i $M/perf.data > $M/script.txt 2>$M/script.err; head -3 $M/script.err; head -12 $M/script.txt
python3 -I - $M/script.txt <<'PY'
import sys, re, collections
incl=collections.Counter(); n=0; stack=[]
def flush():
    global n
    if not stack: return
    n+=1
    for s in set(stack): incl[s]+=1
for l in open(sys.argv[1]):
    p=l.split()
    if p and not l.startswith(('\t',' ')): continue
    if not p: flush(); stack=[]; continue
    stack.append(re.sub(r"_[0-9a-f]{16}(\+0x[0-9a-f]+)?$","",p[1] if len(p)>1 else "?")[2:])
flush()
print("samples",n)
for s,c in incl.most_common(70):
    if c*100/n>=3: print("%5.1f %s"%(c*100/n,s[:95]))
PY
cp $M/script.txt /tmp/k3-speed-ph.script; rm -rf "${M:?}"
