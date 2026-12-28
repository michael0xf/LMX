# the bytes asked of the arena during the start, by asker (a counter put at the head of arena_count_alignment_owner_behind in a copy of the C)
R=/mnt/c/Nyasha_Planet/LMX; W=/tmp/k3-speed-by; ulimit -s 524288; rm -rf "${W:?}"; mkdir -p $W; cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/
python3 -I - $W/lmx.c <<'PY'
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
m = list(re.finditer(r'^static [^\n;]*\bl_Arena_arena_count_alignment_owner_behind_[0-9a-f]{16}\([^\n]*\)\n\{\n', s, re.M))
for x in reversed([x for x in m if "size_t count" in s[x.start():x.end()]]): s = s[:x.end()] + "    sp_note(count);\n" + s[x.end():]
s = s[:m[0].start()] + "extern void sp_note(size_t);\n" + s[m[0].start():]
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
PY
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c $R/dev/k3-work/speed/roadc/bytes.c -latomic -lm || exit 1
cd $W; ./lmx >/dev/null 2>&1; echo "exit $?"
python3 -I - $W <<'PY'
import sys, subprocess, collections, re
W = sys.argv[1]; rows = [l.split("\t") for l in open(W + "/bytes.tsv").read().split("\n") if l]
addrs = sorted({a for r in rows for a in r[2:5] if a != "(nil)"})
out = subprocess.run(["addr2line", "-f", "-e", W + "/lmx"] + addrs, capture_output=True, text=True).stdout.split("\n")
name = {a: re.sub(r"_[0-9a-f]{16}$", "", out[2 * i])[2:] for i, a in enumerate(addrs)}; name["(nil)"] = ""
n = collections.Counter(); b = collections.Counter()
for r in rows:
    k = " < ".join(x for x in (name[a] for a in r[2:5]) if x and not x.startswith("Arena_arena_count"))
    n[k] += int(r[0]); b[k] += int(r[1])
print("asked %.1f MB in %d allocations" % (sum(b.values()) / 1e6, sum(n.values())))
for k, v in b.most_common(12): print("%8.1f MB %9d  %s" % (v / 1e6, n[k], k[:150]))
PY
rm -rf $W
