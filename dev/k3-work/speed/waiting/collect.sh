# the row `x :@Later 0` in a folder file and `Later:` in the program: settled_out of each continued, and the length of the waiting list, climb against wl
R=/mnt/c/Nyasha_Planet/LMX; M=/tmp/k3-speed-wc; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/src/lib
printf 'Holder:\n    x :@Later 0\n' > $M/src/lib/a.lm2; printf 'Later:\n    y :int 7\nMain:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $M/src/program.lm2
printf 'recipe:\n    product: "lmx.c"\n    program: lib\n    checks:\n' > $M/src/recipe.lm2
for k in cl wl; do mkdir -p $M/$k/out; G=/tmp/k3-coder-fast-speed-$k/generations/b/3; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/$k/
  python3 -I - $M/$k/lmx.c $M/$k.said <<'PY' || exit 1
import re, sys
p, said = sys.argv[1:]; s = open(p).read()
m = re.search(r"^static int (l_Builder_arena_root_bytes_count_refusal_c_[0-9a-f]{16})\(([^\n]*)\)\n\{\n", s, re.M)
a = [x.split()[-1].lstrip("*") for x in m[2].split(",")]
end = re.compile(r"^\}\n", re.M).search(s, m.end()).end()
inner = s[m.start():end].replace(m[1] + "(", "st_inner(", 1); drop = "    if (%s == 81) { %s->waiting_cells = 0; %s->waiting_lost = 1; }\n" % (a[3], a[0], a[0]) if "waiting_lost;" in s else ""
walk = "    for (void **w = (void **) %s->waiting_cells; w; w = (void **) w[1]) n++;\n" % a[0] if "waiting_cells;" in s else ""
wrap = s[m.start():m.end()] + "    %s    int st_r = st_inner(%s);\n    size_t n = 0;\n%s    FILE *f = fopen(\"%s\", \"a\"); fprintf(f, \"bytes %%zu settled_out %%zu waiting %%zu\\n\", (size_t) %s, *%s, n); fclose(f);\n    return st_r;\n}\n" % (drop, ", ".join(a), walk, said, a[3], a[5])
open(p, "w").write(s[:m.start()] + "#include <stdio.h>\n" + inner + wrap + s[end:])
PY
  /usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/$k/lmx $M/$k/lmx.c -latomic -lm || exit 1
  $M/$k/lmx $M/src/recipe.lm2 $M/src $M/src/program.lm2 $M/$k/out > $M/$k/run.out 2>&1; echo "$k exit $?"; cat $M/$k.said; done
rm -rf "${M:?}"
