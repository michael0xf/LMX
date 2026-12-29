# every TYPE that the thunk writer writes right after `lm_out :`, by the H tool on the ten lines. The work folder stays in /tmp.
W=$(mktemp -d /tmp/k3-speed-tt.XXXX); G=/tmp/k3-coder-fast-t232H/generations/tool-gcc; cp $G/lmx.c $G/lmx.build $W/; [ -f $G/lmx.lmx ] && cp $G/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
name = "l_NativeThunks_text_bytes_count_stars_to_i_b6d3fb574e8e3632"
m = re.search(r"^static int %s\(([^\n]*)\)\n\{\n" % name, s, re.M); assert m
ps = [a.split()[-1].lstrip("*") for a in m.group(1).split(",")]
t, b, c, st = ps[:4]
s = s[:m.end()] + '    { extern int dprintf(int, const char *, ...); size_t u = %s->used; if (u >= 8 && __builtin_memcmp(%s->bytes + u - 8, "lm_out :", 8) == 0) dprintf(2, "OUT TYPE stars %%d word [%%.*s] size %%zu\\n", %s, (int)%s, %s, %s); }\n' % (t, t, st, c, b, c) + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/ten.sh $W/lmx 2>&1
cat $(ls -td /tmp/k3-speed-ten.* | head -1)/o | grep "OUT TYPE" | head
