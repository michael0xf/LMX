# a copy of the H tool that prints every TYPE the thunk writer writes that is no single word; the Mix program by it. The work folder stays in /tmp.
W=$(mktemp -d /tmp/k3-speed-tt.XXXX); G=/tmp/k3-coder-fast-t232H/generations/tool-gcc; cp $G/lmx.c $G/lmx.build $W/; [ -f $G/lmx.lmx ] && cp $G/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static int (l_NativeThunks_text_bytes_count_stars_to_i_b6d3fb574e8e3632)\(([^\n]*)\)\n\{\n", s, re.M); assert m, "no typed"
ps = [a.split()[-1].lstrip("*") for a in m.group(2).split(",")]
t, b, c = ps[0], ps[1], ps[2]
s = s[:m.end()] + '    { int bad = (%s == 0); for (size_t i = 0; i < %s; i++) if (%s[i] == \' \' || %s[i] == \'[\') bad = 1; if (bad) { extern int dprintf(int, const char *, ...); size_t u = %s->used, f = u > 700 ? u - 700 : 0; dprintf(2, "BAD TYPE [%%.*s] after:\\n%%.*s\\n", (int)%s, %s, (int)(u - f), %s->bytes + f); } }\n' % (c, c, b, b, t, c, b, t) + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
bash /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/mix.sh $W/lmx 2>&1 | head -50
