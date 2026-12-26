M=/tmp/k3-speed-lt-a; R=/mnt/c/Nyasha_Planet/LMX; rm -rf "${M:?}"; mkdir -p $M/src $M/out; ulimit -s 524288
NEW=/tmp/k3-coder-fast-speed-lt/generations/b/3/lmx
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $M/src/recipe.lm2; cp $R/dev/k3-work/speed/listtree/addr.lm2 $M/src/program.lm2
$NEW $M/src/recipe.lm2 $M/src $M/src/program.lm2 $M/out > $M/tool.log 2>&1 || { tail -3 $M/tool.log; exit 1; }
python3 -I - $M/out/lmx.c <<PY
import re,sys
s=open(sys.argv[1]).read()
m=re.search(r"^static KernelLmx \* l_Arrays_instance_owner_to_ref_lmx_made_\w+\([^\n]*\)\n\{\n",s,re.M); e=s.index("return instance;",m.end())
s=s[:e]+'if (length(instance) == 2U) { fprintf(stderr, "desc %p table %p c0 %p c1 %p\\\\n", (void *) instance, instance->storage, ((void **) instance->storage)[0], ((void **) instance->storage)[1]); }\n    '+s[e:]
s=s.replace("length(instance) == 2U", "1")
open(sys.argv[1],"w").write("\x23include <stdio.h>\n"+s)
PY
/usr/bin/gcc -O2 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/bin $M/out/lmx.c -latomic -lm || exit 1
cp $M/out/lmx.lmx $M/bin.lmx; cd $M/out && $M/bin; rm -rf "${M:?}"
