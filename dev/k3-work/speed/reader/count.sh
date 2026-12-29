# the closer scan and the sign search at the start: calls, distinct places, characters walked
W=/tmp/k3-speed-rc; rm -rf "${W:?}"; mkdir -p $W; ulimit -s 524288; G=/home/mtk/k3-tool; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = re.search(r"^static size_t (l_Reader_state_at_stop_to_size_t_closer_[0-9a-f]{16})\(([^\n]*)\)\n\{\n", s, re.M); assert m
name, params = m.group(1), m.group(2)
ps = [a.split()[-1].lstrip("*") for a in params.split(",")]
s = s[:m.start()] + "static size_t %s(%s);\n" % (name, params) + s[m.start():].replace(name + "(", "cl_inner(", 1)
e = s.index("\n}\n", s.index("cl_inner(")) + 3
wrap = """static size_t %s(%s)
{
    size_t r = cl_inner(%s); static unsigned long long calls, walked, same; static size_t seen_at[1u << 20]; static unsigned long long distinct;
    size_t pos = %s; calls++; walked += r > pos ? r - pos : 0;
    size_t h = (pos * 2654435761u) & ((1u << 20) - 1); while (seen_at[h] && seen_at[h] != pos + 1) h = (h + 1) & ((1u << 20) - 1);
    if (!seen_at[h]) { seen_at[h] = pos + 1; distinct++; }
    if ((calls & 4095) == 0 || calls == 115668) { extern int dprintf(int, const char *, ...); dprintf(2, "closer calls %%llu distinct places %%llu characters %%llu\\n", calls, distinct, walked); }
    return r;
}
""" % (name, params, ", ".join(ps), ps[1])
s = s[:e] + wrap + s[e:]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c -latomic -lm || exit 1
cd $W; ./lmx 2>&1 | grep closer | tail -1; rm -rf $W
