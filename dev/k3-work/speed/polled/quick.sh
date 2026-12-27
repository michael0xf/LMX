# generation 1 only: the shared tool translates the tree with the pieces (and a trace of why a loop is not counted); the product translates one program
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-speed-pl-tree; M=/tmp/k3-speed-plq; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/tool $M/src $M/out
K=$T/lmx-dev/kernel-3; cp $R/dev/k3-work/opus/join224/kernel/*.lm2 $K/kernel/ 2>/dev/null
rm -rf $K/kernel; mkdir -p $K/kernel; (cd $R && for f in $(git ls-tree --name-only origin/main lmx-dev/kernel-3/kernel/); do git show origin/main:$f > $K/kernel/$(basename $f); done); cp $R/dev/k3-work/opus/join224/kernel/*.lm2 $K/kernel/
for p in field-read path-read pointer-index storage-once; do python3 -I $R/dev/k3-work/texts/$p/apply.py $K/kernel >/dev/null || exit 1; done
python3 -I $R/dev/k3-work/speed/polled/apply.py $K/kernel || exit 1
python3 -I - $K/kernel/walk.lm2 <<'PY'
import re,sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read()
a=s.index("            counted:\n                arena"); b=s.index("            # 1 where `@name`", a)
body=s[a:b]; out=[]; n=0
for line in body.split("\n"):
    if line.strip()=="return: 0":
        n+=1; ind=line[:len(line)-len(line.lstrip())]
        out.append(ind+'c.fprintf(c.stderr "counted: no %d\\n" '+str(n)+')')
    out.append(line)
s=s[:a]+"\n".join(out)+s[b:]; open(p,"w",encoding="utf-8").write(s); print("traces",n)
PY
( cd $M/tool && /home/mtk/k3-tool/lmx $K/recipe.lm2 $K $K/tool-program.lm2 $M/tool > run.out 2>run.err ) || { grep -v "^$" $M/tool/run.out $M/tool/run.err | head; exit 1; }
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2; cp $R/dev/k3-work/cloud-sonnet-3/programs/matmul.lm2 $M/src/program.lm2
$M/tool/lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 $M/out 2>&1 | grep counted | sort | uniq -c; grep -c "size_t lm_q" $M/out/lmx.c
