# the commands as a literal table in C: 586 738 rows, its bytes, and gcc -O1, TinyCC, clang on it (seconds, memory, binary)
W=/tmp/k3-speed-tb; rm -rf "${W:?}"; mkdir -p $W; F=/tmp/k3-speed-graph_built.lm2
python3 -I - $F $W <<'PY'
import sys, re, collections
src, W = sys.argv[1], sys.argv[2]
kinds, names, rows, extra = {}, {}, [], 0
for line in open(src, encoding="utf-8", errors="surrogateescape"):
    m = re.search(r"GraphPut\\([a-z_0-9]+)(?:\\[a-z_0-9]+)?\((.*)\)", line)
    if not m: continue
    k = kinds.setdefault(m.group(1), len(kinds)); args = m.group(2)
    words = re.findall(r'"(?:[^"\\]|\\.)*"', args)
    ids = [names.setdefault(w, len(names)) for w in words]
    nums = [int(x) for x in re.findall(r"(?<![A-Za-z_\"0-9])(\d+)U?(?![0-9A-Za-z_\"])", re.sub(r'"(?:[^"\\]|\\.)*"', "", args))]
    vals = (nums + ids + [0, 0, 0])[:3]
    extra += max(0, len(nums) + len(ids) - 3)
    rows.append((k, vals[0] & 0xffffffff, vals[1] & 0xffffffff, vals[2] & 0xffffffff))
text = sum(len(w) - 1 for w in names)
print("commands %d, kinds %d, distinct words %d, their bytes %d, values beyond three a row %d" % (len(rows), len(kinds), len(names), text, extra))
for width, name in ((16, "4 words a row"), (12, "kind in the top byte of 3 words")):
    print("table %s: %.2f MB + %.2f MB of words" % (name, len(rows) * width / 1e6, text / 1e6))
with open(W + "/t.c", "w") as o:
    o.write("#include <stdint.h>\nconst uint32_t graph_table[%d][4] = {\n" % len(rows))
    for r in rows: o.write("{%uu,%uu,%uu,%uu},\n" % r)
    o.write("};\nint main(void){ unsigned s=0; for (unsigned i=0;i<%d;i++) s+=graph_table[i][0]; return (int)(s&1); }\n" % len(rows))
PY
ls -l $W/t.c | awk '{printf "t.c %.1f MB\n", $5/1e6}'
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc; LD=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc; CL=/home/mtk/.local/opt/lmx-clang14/clang
for c in "/usr/bin/gcc -O1 -w" "$TCC -B$LD" "$CL -O1 -w"; do /usr/bin/time -f "%e s %M KiB" -o $W/tm $c -o $W/out $W/t.c 2>$W/err; echo "$(echo $c | awk '{print $1}' | sed 's#.*/##'): exit $? $(tail -1 $W/tm), binary $(stat -c %s $W/out 2>/dev/null)"; grep -m2 -i error $W/err; rm -f $W/out; done
rm -rf $W
