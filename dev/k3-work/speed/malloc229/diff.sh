# the allocations of the tools of 228 (seed 2af657e69) and 229 (the shared tool) over the one text of 228, by the two callers above
R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; T=/tmp/k3-speed-md-tree; W=/tmp/k3-speed-md; rm -rf "${T:?}" "${W:?}"; mkdir -p $T $W/t228 $W/t229
git -c safe.directory='*' -C $R archive 6a9eb0ed1 lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md | tar -x -C $T
git -c safe.directory='*' -C $R show 2af657e69:seed/linux/lmx.c > $W/t228/lmx.c; git -c safe.directory='*' -C $R show 2af657e69:seed/linux/lmx.lmx > $W/t228/lmx.lmx; cp /home/mtk/k3-tool/lmx.build $W/t228/
cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/t229/
for k in 228 229; do /usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/t$k/lmx $W/t$k/lmx.c $R/dev/k3-work/speed/malloc229/wrap.c -Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc -latomic -lm || exit 1
  S=$T/lmx-dev/kernel-3; mkdir -p $W/out$k; ( cd $W/out$k && $W/t$k/lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1; echo "$k exit $?" ); done
python3 -I - $W <<'PY'
import sys, subprocess, collections, re
W = sys.argv[1]
def load(k):
    rows = [l.split("\t") for l in open("%s/out%s/malloc.tsv" % (W, k)).read().split("\n") if l]
    addrs = sorted({a for r in rows for a in r[2:8]})
    out = subprocess.run(["addr2line", "-f", "-e", "%s/t%s/lmx" % (W, k)] + addrs, capture_output=True, text=True).stdout.split("\n")
    name = {a: re.sub(r"_[0-9a-f]{16}$", "", out[2 * i])[2:] for i, a in enumerate(addrs)}
    n = collections.Counter(); b = collections.Counter()
    for r in rows:
        chain = [name[a] for a in r[2:8]]
        if not any(x.startswith("Writer_arena_structure_to_int_refusal") for x in chain): continue
        up = [x for x in chain if not x.startswith(("Memory_", "Writer_", "GraphWalk_"))]
        key = " < ".join(up[:3]); n[key] += int(r[0]); b[key] += int(r[1])
    return n, b
na, ba = load("228"); nb, bb = load("229")
for k, (n, b) in (("228", (na, ba)), ("229", (nb, bb))): print("%s: %d allocations, %.2f GB" % (k, sum(n.values()), sum(b.values()) / 1e9))
print("-- grew by count"); [print("%+9d (%d -> %d)  %s" % (nb[k] - na[k], na[k], nb[k], k)) for k in sorted(set(na) | set(nb), key=lambda k: na[k] - nb[k])[:9]]
print("-- grew by bytes"); [print("%+8.1f MB (%.1f -> %.1f)  %s" % ((bb[k] - ba[k]) / 1e6, ba[k] / 1e6, bb[k] / 1e6, k)) for k in sorted(set(ba) | set(bb), key=lambda k: ba[k] - bb[k])[:7]]
PY
rm -rf $T $W
