# family_types wrapped, run by the interpreter: tool and tree of 214 and of 215, three runs each
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
W=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad/own_count.py; c=family_types
for t in 214 215; do M=/tmp/k3-speed-ft/$t; rm -rf "${M:?}"; mkdir -p $M/tree $M/o; cp -r /tmp/k3-tree-opus-j$t/. $M/tree/; mkdir -p $M/tree/dev/k3-work/texts/own-count; cp $W $M/tree/dev/k3-work/texts/own-count/; G=/tmp/k3-coder-fast-j$t/generations/b/3; K=$M/tree/lmx-dev/kernel-3
  made=$(python3 -I $M/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//')
  LMX_CASE_WAY=short sh $M/tree/tools/lmx_dev/prepare_case.sh $K $M/s $K/tests/own_$c.lm2 "$E\\run" >$M/p 2>&1 && cd $M/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . >../t 2>&1 && $CC -o lmx lmx.c $A -lm >../cc 2>&1 || { echo "$t not built: $made"; tail -2 $M/t; continue; }
  for i in 1 2 3; do (cd $M/tree && LMX_KERNEL_TEST_ROOT=$M/tree LMX_KERNEL_TEST_MODULES=$K /usr/bin/time -f "$t user %U elapsed %e" timeout 600 $M/o/lmx > $M/out 2>$M/err; echo "$t exit $?"; tail -1 $M/err; grep -a RESULT $M/out | cut -c1-90); done
done
uptime
