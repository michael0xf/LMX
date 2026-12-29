# every name of a result that is written into the unit text, with the function writing it: the built tool's C, the ten lines
W=$(mktemp -d /tmp/k3-speed-ar-tr.XXXX); G=/tmp/k3-coder-fast-speed-ar/generations/b/3; cp $G/lmx.c $G/lmx.build $G/lmx.lmx $W/
grep -c '"var@"' $G/lmx.c; python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
names = []
for m in reversed(list(re.finditer(r"^static [^\n;=]*\b(l_(?:Walk|Unit)_[A-Za-z_]*(?:result_type|header|own|signature)[A-Za-z_]*)\(([^\n;]*)\)\n\{\n", s, re.M))):
    s = s[:m.end()] + '    { extern int dprintf(int, const char *, ...); static int n; if (n++ < 40) dprintf(2, "IN %s\\n"); }\n' % m.group(1)[2:-17] + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/ten.sh $W/lmx >/dev/null; grep "^IN" $(ls -td /tmp/k3-speed-ten.* | head -1)/o | sort | uniq -c | head -20
