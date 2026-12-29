# the words the thunk writer writes after `lm_out :` with the built tool, on the ten lines
W=$(mktemp -d /tmp/k3-speed-ar-tr.XXXX); G=/tmp/k3-coder-fast-speed-ar/generations/b/3; cp $G/lmx.c $G/lmx.build $G/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static int (l_NativeThunks_text_bytes_count_stars_to_i_[0-9a-f]{16})\(([^\n]*)\)\n\{\n", s, re.M); assert m
ps = [a.split()[-1].lstrip("*") for a in m.group(2).split(",")]
t, b, c, st = ps[:4]
s = s[:m.end()] + '    { extern int dprintf(int, const char *, ...); size_t u = %s->used; if (u >= 8 && __builtin_memcmp(%s->bytes + u - 8, "lm_out :", 8) == 0) dprintf(2, "OUT TYPE stars %%d word [%%.*s]\\n", %s, (int)%s, %s); }\n' % (t, t, st, c, b) + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/ten.sh $W/lmx >/dev/null; grep "OUT TYPE" $(ls -td /tmp/k3-speed-ten.* | head -1)/o
