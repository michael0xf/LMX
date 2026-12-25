# calls per turn of a small interpreted loop, before (main 215) and with the print of levels
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad; I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-calls
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M
for v in before:base2:/home/mtk/k3-tool after:tree3:/tmp/k3-coder-fast-speed-print3/generations/b/3; do n=${v%%:*}; rest=${v#*:}; tr=${rest%%:*}; G=${rest#*:}
  mkdir -p $M/$n/tree/dev/k3-work/texts/own-count; cp -r $S/print/$tr/. $M/$n/tree/; cp $S/own_count.py $M/$n/tree/dev/k3-work/texts/own-count/; K=$M/$n/tree/lmx-dev/kernel-3
  for kind in store native; do for turns in 10 1010; do c=calls_${kind}_$turns; D=$M/$n/$kind-$turns; mkdir -p $D/o
    body='            StepBox\a := 1'; [ $kind = native ] && body='            StepBox\a := 1
            kept := c.abs(-1)'
    printf '%s\n' 'include: "<stddef.h>"' 'include: "<stdlib.h>"' '' 'StepBox:' '    a :int 0' 'CallsLoop:' '    return: int' '    run:' '        i :size_t 0U' '        kept :int 0' "        while: i < ${turns}U" "$body" '            i := i + 1U' '        if: kept < 0' '            return: 1' '        return: 0' 'end: CallsLoop' > $K/tests/$c.lm2
    printf '%s\t%s.lm2\t%s\t0\t\n' $c $c 'CallsLoop\run' >> $M/$n/tree/tools/lmx_dev/acceptance_cases.tsv
    made=$(python3 -I $M/$n/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//')
    LMX_CASE_WAY=short sh $M/$n/tree/tools/lmx_dev/prepare_case.sh $K $D/s $K/tests/own_$c.lm2 "$E\\run" >$D/p 2>&1 && cd $D/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . >../t 2>&1 && python3 -I $I/calls.py lmx.c c.c && $CC -o lmx c.c $A -lm >../cc 2>&1 || { echo "$n $c not built: $made"; tail -2 $D/t; continue; }
    (cd $M/$n/tree && CALLS_OUT=$D/calls timeout 300 $D/o/lmx > $D/out 2>$D/err); echo "$n $kind $turns exit $? $(grep -a -o 'magnitude=[0-9]*' $D/out | head -1)"
    rm -f $K/tests/own_$c.lm2 $K/tests/$c.lm2
  done; done
done
python3 -I - $M <<'PY'
import sys, collections
M = sys.argv[1]
def load(p):
    try: return {l.split()[1]: int(l.split()[0]) for l in open(p)}
    except OSError: return {}
for kind in ("store", "native"):
    per = {}
    for n in ("before", "after"):
        a, b = load("%s/%s/%s-10/calls" % (M, n, kind)), load("%s/%s/%s-1010/calls" % (M, n, kind))
        per[n] = {k: (b.get(k, 0) - a.get(k, 0)) / 1000.0 for k in set(a) | set(b)}
    print("== %s: calls per turn, total before %.0f after %.0f" % (kind, sum(per["before"].values()), sum(per["after"].values())))
    for k in sorted(per["before"], key=lambda k: -max(per["before"][k], per["after"].get(k, 0)))[:14]:
        print("%8.1f %8.1f %s" % (per["before"][k], per["after"].get(k, 0), k[:80]))
PY
