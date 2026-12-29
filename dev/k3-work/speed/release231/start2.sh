# the start alone (no arguments) of two tools: instructions, cycles, resident; and the methods that differ. start2.sh FOLDER_A FOLDER_B
W=/tmp/k3-speed-st2-$$; rm -rf "${W:?}"; ulimit -s 524288; P=/usr/lib/linux-tools/5.15.0-217-generic/perf
ha=$(sha256sum "$1"/lmx.c | cut -c1-12); hb=$(sha256sum "$2"/lmx.c | cut -c1-12); echo "tools: A lmx.c $ha, B lmx.c $hb"; [ "$ha" != "$hb" ] || { echo "the two tools are the same: stopped"; exit 1; }
i=0; for G in "$1" "$2"; do i=$((i+1)); mkdir -p $W/$i; cp $G/lmx.c $G/lmx.build $W/$i/; [ -f $G/lmx.lmx ] && cp $G/lmx.lmx $W/$i/
  /usr/bin/gcc -O1 -g -w -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o $W/$i/lmx $W/$i/lmx.c -latomic -lm || exit 1; done
for r in 1 2 3 4 5; do for i in 1 2; do cd $W/$i; $P stat -x, -e instructions:u,cycles:u -o s /usr/bin/time -f "%es %MKiB" -o t ./lmx >/dev/null 2>&1; echo "tool $i run $r $(awk -F, '/^[0-9]/{printf "%.2f ", $1/1e9}' s)G(instr cycles) $(tail -1 t)"; done; done
for i in 1 2; do cd $W/$i; valgrind --tool=callgrind --callgrind-out-file=cg ./lmx >/dev/null 2>&1; callgrind_annotate cg > $W/$i.txt; done
python3 -I - $W <<'PY'
import sys, re, collections
W = sys.argv[1]
def load(i):
    d = collections.Counter()
    for l in open("%s/%s.txt" % (W, i)):
        m = re.match(r"\s*([\d,]+) \([ \d.]+%\)\s+(.*)", l)
        if m:
            n = m.group(2).split(" [")[0]; n = n.split(":", 1)[-1]; n = re.sub(r" \([\d,]+x\)$", "", n); n = re.sub(r"_[0-9a-f]{16}", "", n)
            d[n] += int(m.group(1).replace(",", ""))
    return d
a, b = load(1), load(2)
print("total instructions, G: %.2f -> %.2f" % (a.get("PROGRAM TOTALS", sum(a.values())) / 1e9, b.get("PROGRAM TOTALS", sum(b.values())) / 1e9))
for n in sorted(set(a) | set(b), key=lambda n: -abs(b[n] - a[n]))[:14]: print("%+9.1f M  (%.1f -> %.1f) %s" % ((b[n] - a[n]) / 1e6, a[n] / 1e6, b[n] / 1e6, n[:90]))
PY
rm -rf $W; uptime
