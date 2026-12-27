# carried: calls, distinct triples (method, name, number), answers, and calls under which a cycle was cut
G=/tmp/k3-coder-fast-speed-j227/generations/b/3; M=/tmp/k3-speed-crd; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/tool $M/out
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $M/tool/
python3 -I - $M/tool/lmx.c <<'PY' || exit 1
import re, sys
p = sys.argv[1]; s = open(p).read()
def body(name):
    m = re.search(r"^static [^\n;]*?(%s)\(([^\n]*)\)\n\{\n" % name, s, re.M)
    end = re.compile(r"^\}\n", re.M).search(s, m.end()).end()
    return m, end
m, end = body("l_Walk_state_method_name_number_to_ref_lmx_7d971aae8420f735")
a = [x.split()[-1].lstrip("*") for x in m[2].split(",")]
ret = s[m.start():m.end()].split(m[1])[0].replace("static", "").strip()
inner = s[m.start():end].replace(m[1] + "(", "cd_inner(", 1)
cut = re.search(r"if \(l_Walk_visits_method_to_int_met_[0-9a-f]+\([^\n]*\n[^\n]*\n(?=\s*return 0;)", inner)
if cut: inner = inner[:cut.end()] + "cd_cuts++;\n" + inner[cut.end():]
top = r'''#include <stdio.h>
#include <stdlib.h>
static unsigned long long cd_calls, cd_distinct, cd_nonzero, cd_cuts, cd_clean, cd_differ; static struct { void *m, *n; size_t k; void *r; int used, cut; } cd_t[1 << 20]; static int cd_on;
static void cd_say(void) { FILE *f = fopen("/tmp/k3-speed-crd/said", "w"); fprintf(f, "calls %llu distinct %llu nonzero %llu cuts %llu repeats-of-a-clean-answer %llu that-differ %llu\n", cd_calls, cd_distinct, cd_nonzero, cd_cuts, cd_clean, cd_differ); fclose(f); }
static void cd_note(void *m, void *n, size_t k, void *r, int cut) {
    if (!cd_on) { cd_on = 1; atexit(cd_say); }
    cd_calls++; cd_nonzero += r != 0;
    size_t h = (((size_t) m >> 4) * 31 + ((size_t) n >> 4) * 7 + k) & ((1 << 20) - 1);
    while (cd_t[h].used && (cd_t[h].m != m || cd_t[h].n != n || cd_t[h].k != k)) h = (h + 1) & ((1 << 20) - 1);
    if (!cd_t[h].used) { cd_t[h].used = 1; cd_t[h].m = m; cd_t[h].n = n; cd_t[h].k = k; cd_t[h].r = r; cd_t[h].cut = cut; cd_distinct++; }
    else if (!cd_t[h].cut) { cd_clean++; cd_differ += cd_t[h].r != r; }
    else if (!cut) { cd_t[h].r = r; cd_t[h].cut = 0; }
}
'''
wrap = s[m.start():m.end()] + "    unsigned long long before = cd_cuts;\n    %s r = cd_inner(%s);\n    cd_note((void *) %s, (void *) %s, (size_t) %s, (void *) r, cd_cuts != before);\n    return r;\n}\n" % (ret, ", ".join(a), a[1], a[2], a[3])
s = s[:m.start()] + top + inner + wrap + s[end:]
open(p, "w").write(s); print("cut counter", bool(cut))
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/tool/lmx $M/tool/lmx.c -latomic -lm || exit 1
( cd $M/out && $M/tool/lmx /tmp/k3-speed-mix/recipe.lm2 /tmp/k3-speed-mix/src /tmp/k3-speed-mix/program.lm2 . >run.out 2>&1; echo "exit $?" ); cat $M/said; rm -rf "${M:?}"
