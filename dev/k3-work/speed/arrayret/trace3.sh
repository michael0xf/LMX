# the result writer's cell: its name and kind, and whether the module's result was asked at all
W=$(mktemp -d /tmp/k3-speed-ar-tr.XXXX); G=/tmp/k3-coder-fast-speed-ar/generations/b/3; cp $G/lmx.c $G/lmx.build $G/lmx.lmx $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static int l_Walk_state_holder_text_to_int_result_typ_[0-9a-f]{16}\(([^\n]*)\)\n\{\n", s, re.M); assert m
e = s.index("\n}\n", m.end()); body = s[m.end():e]
k = re.search(r"KernelLmx \* result_name = [^;]+;\n", body); assert k
body = body[:k.end()] + '    { extern int dprintf(int, const char *, ...); dprintf(2, "RESULT name [%.*s] pointers %zu\\n", result_name ? (int)result_name->length : 0, result_name ? (char*)result_name->storage : "", (size_t)pointers); }\n' + body[k.end():]
s = s[:m.end()] + '    { extern int dprintf(int, const char *, ...); dprintf(2, "IN result_type\\n"); }\n' + body + s[e:]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/reader/ten.sh $W/lmx >/dev/null; grep "^IN\|^RESULT" $(ls -td /tmp/k3-speed-ten.* | head -1)/o | sort | uniq -c | head -20
