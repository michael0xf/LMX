# a copy of the tool that appends every L1 text it reads to /tmp/k3-speed-ar3-l1.txt: dump.sh TOOLFOLDER
W=/tmp/k3-speed-ar3-tool; rm -rf "${W:?}"; mkdir -p $W; cp $1/lmx.c $1/lmx.build $W/; [ -f $1/lmx.lmx ] && cp $1/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
ms = list(re.finditer(r"^static [^\n;]*\b(l_L1EmitDecl[A-Za-z0-9_]*rule_array[A-Za-z0-9_]*)\([^\n;]*\)\n\{\n", s, re.M))
print([m.group(1) for m in ms])
for m in reversed(ms):
    s = s[:m.end()] + '{ void *bt[40]; int n = backtrace(bt, 40); backtrace_symbols_fd(bt, n, 2); }\n' + s[m.end():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write("#include <execinfo.h>\n" + re.sub(r"^static (?=[^\n=]*\bl_[A-Za-z0-9_]+\()", "", s, flags=re.M))
PY
/usr/bin/gcc -O0 -g -rdynamic -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm && echo built
