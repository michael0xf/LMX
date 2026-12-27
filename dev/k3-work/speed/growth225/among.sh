# Walk lmx_text_to_int among on the tool of 226 translating the Commander: calls by caller and name lengths, and how many answer yes
R=/mnt/c/Nyasha_Planet/LMX; G=/tmp/k3-opus-t226; M=/tmp/k3-speed-am; ulimit -s 524288; rm -rf "${M:?}"; mkdir -p $M/t $M/stand $M/stage $M/o
cp $G/lmx.lmx $G/lmx.build $G/lmx.c $M/t/
python3 -I - $M/t/lmx.c $M/t/c.c <<'PY' || exit 1
import re,sys
s=open(sys.argv[1]).read()
m=re.search(r"^static int l_Walk_lmx_text_to_int_among_[0-9a-f]{16}\(([^\n]*)\)\n\{\n",s,re.M)
a=[x.split()[-1].lstrip("*") for x in m[1].split(",")]
end=re.compile(r"^\}\n",re.M).search(s,m.end()).end()
body=s[m.start():end].replace("l_Walk_lmx_text_to_int_among_","am_inner_among_",1)
wrap=s[m.start():m.end()]+"    int am_r = am_inner_among_"+re.search(r"among_([0-9a-f]{16})",m[0])[1]+"("+", ".join(a)+");\n    am_note(__builtin_return_address(0), "+a[1]+", "+a[0]+" == 0 ? 0 : "+a[0]+"->length, am_r);\n    return am_r;\n}\n"
s=s[:m.start()]+body+wrap+s[end:]
top=r'''#include <stdio.h>
#include <stdlib.h>
static struct { void *a; const char *t; unsigned long long n, yes, longer; } am[2048]; static int am_on;
static void am_say(void) { for (int i = 0; i < 2048; i++) if (am[i].n > 200000) fprintf(stderr, "am %p %llu %llu %llu %.60s\n", am[i].a, am[i].n, am[i].yes, am[i].longer, am[i].t); }
static __attribute__((noinline)) void am_note(void *from, const char *text, size_t len, int r) {
    if (!am_on) { am_on = 1; atexit(am_say); }
    size_t h = ((size_t) from >> 2) & 2047; while (am[h].a && am[h].a != from) h = (h + 1) & 2047;
    if (!am[h].a) { am[h].a = from; am[h].t = text; } am[h].n++; am[h].yes += r != 0;
    size_t longest = 0, w = 0; for (const char *p = am[h].t; ; p++) { if (*p == ' ' || !*p) { if (w > longest) longest = w; w = 0; if (!*p) break; } else w++; }
    am[h].longer += len > longest; }
'''
open(sys.argv[2],"w").write(top+s)
PY
/usr/bin/gcc -O1 -fno-inline -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $M/t/lmx $M/t/c.c -latomic -lm || exit 1
printf '#!/bin/sh\ncp -R "$2" "$STAGE/src" && cp "$1" "$STAGE/recipe.lm2" && cp "$3" "$STAGE/program.lm2" && : > "$STAGE/ready"\nexit 3\n' > $M/stand/lmx; chmod +x $M/stand/lmx
(cd $R && STAGE=$M/stage sh docs/com.mtk.map/lmx_commander/native/build.sh $M/stand/lmx $M/b >/dev/null 2>&1); [ -f $M/stage/ready ] || { echo "not staged"; exit 1; }
( cd $M/o && $M/t/lmx $M/stage/recipe.lm2 $M/stage/src $M/stage/program.lm2 $M/o >run.out 2>err ); echo "exit $?"
awk '$1=="am" {n+=$3} END {printf "listed calls %.1f M\n", n/1e6}' $M/o/err
grep -a "^am " $M/o/err | sort -k3 -rn | head -8 | while read x a n yes longer text; do f=$(nm -n $M/t/lmx | awk -v a=$a 'BEGIN{v=strtonum(a)} $2 ~ /[tT]/ { if (strtonum("0x" $1) <= v) f=$3; else exit } END {print substr(f,3,48)}'); echo "$n yes=$yes longer=$longer  $f  | $text"; done
rm -rf "${M:?}"
