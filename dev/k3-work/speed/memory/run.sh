# what stays in the arenas after the start alone (tool with no arguments), by asker; released arenas are apart
R=/mnt/c/Nyasha_Planet/LMX; D=$R/dev/k3-work/speed/memory; W=/tmp/k3-speed-live; ulimit -s 524288; rm -rf "${W:?}"; mkdir -p $W; G=/tmp/k3-coder-fast-j231b/generations/b/3
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/; python3 -I $D/patch.py $W/lmx.c || exit 1
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c $D/live.c -latomic -lm || exit 1
cd $W; /usr/bin/time -f "exit %x, %M KiB resident" ./lmx 2>&1 | grep -E "reserved|resident"
python3 -I - $W <<'PY'
import sys, subprocess, collections, re
W = sys.argv[1]; rows = [l.split("\t") for l in open(W + "/live.tsv").read().split("\n") if l]
addrs = sorted({a for r in rows for a in r[3:6] if a != "(nil)"})
out = subprocess.run(["addr2line", "-f", "-e", W + "/lmx"] + addrs, capture_output=True, text=True).stdout.split("\n")
name = {a: re.sub(r"_[0-9a-f]{16}$", "", out[2 * i])[2:] for i, a in enumerate(addrs)}; name["(nil)"] = ""
for gone, title in (("0", "STAYS"), ("1", "released")):
    n = collections.Counter(); b = collections.Counter()
    for r in rows:
        if r[2] != gone: continue
        k = " < ".join(x for x in (name[a] for a in r[3:6]) if x and not x.startswith("Arena_arena_count"))
        n[k] += int(r[0]); b[k] += int(r[1])
    print("== %s: %.1f MB in %d allocations" % (title, sum(b.values()) / 1e6, sum(n.values())))
    for k, v in b.most_common(14 if gone == "0" else 5): print("%8.1f MB %9d  %s" % (v / 1e6, n[k], k[:170]))
PY
rm -rf $W
