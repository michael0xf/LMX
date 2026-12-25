# family_types and book rows run by the interpreter, tool and tree of 217: run time of each, then the sampler over the two longest
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad; I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-others; G=/tmp/k3-coder-fast-j217/generations/b/3
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
rm -rf "${M:?}"; mkdir -p $M/tree; cp -r /tmp/k3-tree-opus-j217/. $M/tree/; mkdir -p $M/tree/dev/k3-work/texts/own-count; cp $S/own_count.py $M/tree/dev/k3-work/texts/own-count/; K=$M/tree/lmx-dev/kernel-3
: > $M/times
for c in family_types book_e105 book_e067 book_g023 book_e085 book_e087 book_example_103 book_e120 book_e121 counted_calls static_rules walk_random_s2; do D=$M/$c; mkdir -p $D/o
  made=$(python3 -I $M/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//'); [ -n "$E" ] || { echo "$c not made"; continue; }
  LMX_CASE_WAY=short sh $M/tree/tools/lmx_dev/prepare_case.sh $K $D/s $K/tests/own_$c.lm2 "$E\\run" >$D/p 2>&1 && cd $D/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . >../t 2>&1 && $CC -g -o lmx lmx.c $A -lm >../cc 2>&1 || { echo "$c not built"; rm -f $K/tests/own_$c.lm2; continue; }
  u=$( (cd $M/tree && LMX_KERNEL_TEST_ROOT=$M/tree LMX_KERNEL_TEST_MODULES=$K /usr/bin/time -f "%U" timeout 120 $D/o/lmx >$D/out) 2>&1 | tail -1); echo "$u $c" >> $M/times; rm -f $K/tests/own_$c.lm2
done
sort -rn $M/times
for c in family_types $(sort -rn $M/times | awk '$2!="family_types" {print $2}' | head -2); do echo "== $c"; (cd $M/tree && LMX_KERNEL_TEST_ROOT=$M/tree LMX_KERNEL_TEST_MODULES=$K python3 -I $I/many.py 60 $M/$c/o/lmx); done
uptime
