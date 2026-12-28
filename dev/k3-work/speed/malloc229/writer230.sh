# who writes texts by the Writer while the tool of 230 translates its own unit and Commander would not differ: allocations of the Writer by the callers above it
R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; G=/tmp/k3-coder-fast-j230c/generations/b/3; S=/tmp/k3-tree-opus-j230c/lmx-dev/kernel-3; W=/tmp/k3-speed-w230; rm -rf "${W:?}"; mkdir -p $W/out
cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/lmx $W/lmx.c $R/dev/k3-work/speed/malloc229/wrap.c -Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc -latomic -lm || exit 1
( cd $W/out && $W/lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1; echo "exit $?" )
python3 -I - $W <<'PY'
import sys, subprocess, collections, re
W = sys.argv[1]
rows = [l.split("\t") for l in open(W + "/out/malloc.tsv").read().split("\n") if l]
addrs = sorted({a for r in rows for a in r[2:8]})
out = subprocess.run(["addr2line", "-f", "-e", W + "/lmx"] + addrs, capture_output=True, text=True).stdout.split("\n")
name = {a: re.sub(r"_[0-9a-f]{16}$", "", out[2 * i])[2:] for i, a in enumerate(addrs)}
n = collections.Counter(); b = collections.Counter(); total = 0; tb = 0
for r in rows:
    total += int(r[0]); tb += int(r[1])
    chain = [name[a] for a in r[2:8]]
    if not any(x.startswith(("Writer_", "WalkText_")) for x in chain): continue
    up = [x for x in chain if not x.startswith(("Memory_", "Writer_", "GraphWalk_", "WalkText_"))]
    k = " < ".join(up[:2]) or "(above six frames)"; n[k] += int(r[0]); b[k] += int(r[1])
print("all allocations %d, %.2f GB; of the writer %d, %.2f GB" % (total, tb / 1e9, sum(n.values()), sum(b.values()) / 1e9))
for k, v in b.most_common(9): print("%9d %8.1f MB  %s" % (n[k], v / 1e6, k))
PY
rm -rf $W
