# a copy of the tool that says who writes `lm_out :` into a text, and the words after it: dump3.sh TOOLFOLDER
W=/tmp/k3-speed-ar3-tool3; rm -rf "${W:?}"; mkdir -p $W; cp $1/lmx.c $1/lmx.build $W/; [ -f $1/lmx.lmx ] && cp $1/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static [^\n;]*\bl_LowerOut_text_bytes_count_to_int_add_[0-9a-f]+\(([^\n;]*)\)\n\{\n", s, re.M)
n = [a.split()[-1].lstrip("*") for a in m.group(1).split(",")]
probe = '{ size_t u = %s->used; if (%s->bytes && u >= 6) { size_t from = u > 14 ? u - 14 : 0; if (memmem(%s->bytes + from, u - from, "lm_out :", 8) && memchr(%s, 91, %s)) { void *bt[30]; int k = backtrace(bt, 30); fprintf(stderr, "HIT %%.*s <- %%.*s\\n", (int)(u - from), %s->bytes + from, (int)%s, %s); backtrace_symbols_fd(bt, k, 2); } } }\n' % (n[0], n[0], n[0], n[1], n[2], n[0], n[2], n[1])
s = s[:m.end()] + probe + s[m.end():]
s = re.sub(r"^static (?=[^\n=]*\bl_[A-Za-z0-9_]+\()", "", s, flags=re.M)
open(p, "w", encoding="utf-8", errors="surrogateescape").write("#include <execinfo.h>\n" + s)
PY
/usr/bin/gcc -O0 -rdynamic -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm && echo built
