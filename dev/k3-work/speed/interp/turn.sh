# calls per turn and ns per turn of the store loop over 216: main's tool and a mended one. $1: name, $2: the mended tool's folder
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad; I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-turn/$1
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/tree/dev/k3-work/texts/own-count; tar -x -C $M/tree -f $S/t216.tar || exit 1; cp $S/own_count.py $M/tree/dev/k3-work/texts/own-count/; K=$M/tree/lmx-dev/kernel-3
for turns in 10 1010 1000010; do c=calls_store_$turns
  printf '%s\n' 'include: "<stddef.h>"' 'include: "<stdlib.h>"' '' 'StepBox:' '    a :int 0' 'CallsLoop:' '    return: int' '    run:' '        i :size_t 0U' '        kept :int 0' "        while: i < ${turns}U" '            StepBox\a := 1' '            i := i + 1U' '        if: kept < 0' '            return: 1' '        return: 0' 'end: CallsLoop' > $K/tests/$c.lm2
  printf '%s\t%s.lm2\t%s\t0\t\n' $c $c 'CallsLoop\run' >> $M/tree/tools/lmx_dev/acceptance_cases.tsv
  made=$(python3 -I $M/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//')
  for v in base:/home/mtk/k3-tool new:$2; do n=${v%%:*}; G=${v#*:}; D=$M/$n-$turns; mkdir -p $D/o
    LMX_CASE_WAY=short sh $M/tree/tools/lmx_dev/prepare_case.sh $K $D/s $K/tests/own_$c.lm2 "$E\\run" >$D/p 2>&1 && cd $D/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . >../t 2>&1 && $CC -o lmx lmx.c $A -lm >../cc 2>&1 || { echo "$n not built"; tail -2 $D/t; continue; }
    if [ $turns != 1000010 ]; then python3 -I $I/calls.py lmx.c c.c && $CC -o counted c.c $A -lm >../cc2 2>&1 && cp lmx.lmx counted.lmx && (cd $M/tree && CALLS_OUT=$D/calls $D/o/counted >/dev/null 2>&1); fi
  done
  rm -f $K/tests/own_$c.lm2 $K/tests/$c.lm2
done
for n in base new; do python3 -I -c 'import sys
def load(p): return sum(int(l.split()[0]) for l in open(p))
print("%s calls per turn %.0f" % (sys.argv[3], (load(sys.argv[2]) - load(sys.argv[1])) / 1000.0))' $M/$n-10/calls $M/$n-1010/calls $n; done
for i in 1 2 3; do for n in base new; do a=$( (cd $M/tree && /usr/bin/time -f "%U" $M/$n-10/o/lmx >/dev/null) 2>&1 | tail -1); b=$( (cd $M/tree && /usr/bin/time -f "%U" $M/$n-1000010/o/lmx >/dev/null) 2>&1 | tail -1); echo "$n start $a million-turns $b ns/turn $(python3 -c "print(round(($b-$a)*1000))")"; done; done
uptime
