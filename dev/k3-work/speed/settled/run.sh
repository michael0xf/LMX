# settled_out of each call of Builder continued, on the tool of 226f: an empty program and hashtab
R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-opus-t226f; M=/tmp/k3-speed-st; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/tool; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/tool/
python3 -I - $M/tool/lmx.c <<'PY' || exit 1
import re, sys
p = sys.argv[1]; s = open(p).read()
m = re.search(r"^static int (l_Builder_arena_root_bytes_count_refusal_c_[0-9a-f]{16})\(([^\n]*)\)\n\{\n", s, re.M)
a = [x.split()[-1].lstrip("*") for x in m[2].split(",")]
end = re.compile(r"^\}\n", re.M).search(s, m.end()).end()
inner = s[m.start():end].replace(m[1] + "(", "st_inner(", 1)
wrap = s[m.start():m.end()] + "    int st_r = st_inner(%s);\n    FILE *f = fopen(\"/tmp/k3-speed-st/said\", \"a\"); fprintf(f, \"continued: answered %%d, bytes %%zu, settled_out %%zu, root cells %%zu\\n\", st_r, (size_t) %s, *%s, (size_t) %s->length);\n    fclose(f);\n    return st_r;\n}\n" % (", ".join(a), a[3], a[5], a[1])
open(p, "w").write(s[:m.start()] + "#include <stdio.h>\n" + inner + wrap + s[end:])
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
for n in empty hashtab; do d=$M/$n; mkdir -p $d/src $d/out; if [ $n = empty ]; then printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $d/src/program.lm2; else cp $R/dev/k3-work/cloud-sonnet-3/programs/hashtab.lm2 $d/src/program.lm2; fi
  printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $d/src/recipe.lm2; echo "== $n"; rm -f $M/said; $M/tool/lmx $d/src/recipe.lm2 $d/src $d/src/program.lm2 $d/out >$d/run.out 2>&1; echo "exit $?"; cat $M/said; done
rm -rf "${M:?}"
