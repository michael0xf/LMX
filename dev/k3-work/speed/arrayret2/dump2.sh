# a copy of the tool that says each word the thunk writer is asked to spell: dump2.sh TOOLFOLDER
W=/tmp/k3-speed-ar3-tool2; rm -rf "${W:?}"; mkdir -p $W; cp $1/lmx.c $1/lmx.build $W/; [ -f $1/lmx.lmx ] && cp $1/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static [^\n;]*\bl_NativeThunks_text_bytes_count_stars_to_int_typed_[0-9a-f]+\(([^\n;]*)\)\n\{\n", s, re.M)
n = [a.split()[-1].lstrip("*") for a in m.group(1).split(",")]
s = s[:m.end()] + '{ fprintf(stderr, "TYPED [%%.*s] stars %%d\\n", (int)%s, %s, (int)%s); }\n' % (n[2], n[1], n[3]) + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm && echo built
