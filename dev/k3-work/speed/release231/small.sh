# which methods of the small translation grew in 231: callgrind self, both tools, difference
R=/mnt/c/Nyasha_Planet/LMX; W=/tmp/k3-speed-sm-$$; rm -rf "${W:?}"; mkdir -p $W/src; ulimit -s 524288
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > $W/src/program.lm2; printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > $W/src/recipe.lm2
ha=$(sha256sum /home/mtk/k3-tool-230/lmx.c | cut -c1-12); hb=$(sha256sum /home/mtk/k3-tool/lmx.c | cut -c1-12); echo "tools: A lmx.c $ha, B lmx.c $hb"; [ "$ha" != "$hb" ] || { echo "the two tools are the same: stopped"; exit 1; }
for k in 230 231; do [ $k = 230 ] && G=/home/mtk/k3-tool-230 || G=/home/mtk/k3-tool; mkdir -p $W/$k/out; cp $G/lmx.c $G/lmx.lmx $G/lmx.build $W/$k/ 2>/dev/null
  /usr/bin/gcc -O1 -g -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$k/lmx $W/$k/lmx.c -latomic -lm || exit 1
  cd $W/$k/out; valgrind --tool=callgrind --callgrind-out-file=cg.out ../lmx $W/src/recipe.lm2 $W/src $W/src/program.lm2 . >run.out 2>vg.err; echo "$k exit $? $(grep -o 'Collected : [0-9]*' vg.err | awk '{print $3}')"; callgrind_annotate cg.out > $W/$k.txt; done
python3 -I - $W <<'PY'
import sys, re, collections
W = sys.argv[1]
def load(k):
    d = collections.Counter()
    for l in open("%s/%s.txt" % (W, k)):
        m = re.match(r"\s*([\d,]+) \([ \d.]+%\)\s+(.*)", l)
        if m:
            n = re.sub(r" \([\d,]+x\)$", "", m.group(2).split(" [")[0]).split(":", 1)[-1]; n = re.sub(r"_[0-9a-f]{16}", "", n)
            d[n] += int(m.group(1).replace(",", ""))
    return d
a, b = load("230"), load("231")
for n in sorted(set(a) | set(b), key=lambda n: -(b[n] - a[n]))[:12]: print("%+9.1f M  (%.1f -> %.1f) %s" % ((b[n] - a[n]) / 1e6, a[n] / 1e6, b[n] / 1e6, n[:90]))
PY
rm -rf $W
