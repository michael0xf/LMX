# who allocates while the tool of 229 translates the unit of 229, and how many bytes
R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288; T=/tmp/k3-speed-mc-tree; W=/tmp/k3-speed-mc; rm -rf "${T:?}" "${W:?}"; mkdir -p $T $W/tool $W/out
git -c safe.directory='*' -C $R archive 96304a03b lmx-dev/kernel-3 lmx-dev/libraries tools seed tests third_party docs/spec/patterns/LMX_Fn_Receivers/src html/LMX_grammar.en.md | tar -x -C $T
cp /home/mtk/k3-tool/lmx.c /home/mtk/k3-tool/lmx.lmx /home/mtk/k3-tool/lmx.build $W/tool/
/usr/bin/gcc -O1 -g -fno-omit-frame-pointer -fno-optimize-sibling-calls -no-pie -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/tool/lmx $W/tool/lmx.c $R/dev/k3-work/speed/malloc229/wrap.c -Wl,--wrap=malloc,--wrap=calloc,--wrap=realloc -latomic -lm || exit 1
S=$T/lmx-dev/kernel-3; cd $W/out; $W/tool/lmx $S/recipe.lm2 $S $S/tool-program.lm2 . >run.out 2>&1; echo "exit $?"
python3 -I - $W/tool/lmx <<'PY'
import sys, subprocess, collections, re
rows = [l.split("\t") for l in open("malloc.tsv").read().split("\n") if l]
addrs = sorted({a for r in rows for a in r[2:4]})
out = subprocess.run(["addr2line", "-f", "-e", sys.argv[1]] + addrs, capture_output=True, text=True).stdout.split("\n")
name = {a: re.sub(r"_[0-9a-f]{16}$", "", out[2 * i])[2:] for i, a in enumerate(addrs)}
by = collections.Counter(); size = collections.Counter()
for n, b, a0, a1 in rows:
    k = name[a0] + " < " + name[a1]; by[k] += int(n); size[k] += int(b)
print("allocations %d, %.1f GB" % (sum(by.values()), sum(size.values()) / 1e9))
print("-- by count"); [print("%9d %8.1f MB  %s" % (v, size[k] / 1e6, k)) for k, v in by.most_common(10)]
print("-- by bytes"); [print("%9d %8.1f MB  %s" % (by[k], v / 1e6, k)) for k, v in size.most_common(8)]
PY
rm -rf $T $W
