# the kept answers of is_type: build base, mend and witness; family_types wrapped by each; the witness's counts
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad; W=$S/istp; R=/mnt/c/Nyasha_Planet/LMX; ulimit -s 524288
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
for t in tree wit base; do rm -rf "/tmp/k3-coder-fast-speed-istp-$t"; bash $R/tools/lmx_dev/fast_check_wsl.sh speed-istp-$t $W/$t - walk_v3_hand9 >/dev/null 2>&1
  n=0; until grep -q FAST-DONE /tmp/k3-coder-fast-speed-istp-$t/log || [ $n -gt 1500 ]; do sleep 5; n=$((n+5)); done; echo "== $t $(grep -E 'GENERATIONS|error' /tmp/k3-coder-fast-speed-istp-$t/log | head -2 | tr '\n' ' ')"; done
for t in wit base tree; do M=/tmp/k3-speed-istp/$t; G=/tmp/k3-coder-fast-speed-istp-$t/generations/b/3; rm -rf "${M:?}"; mkdir -p $M/tree $M/o; tar -x -C $M/tree -f $W/main.tar; cp $W/$t/lmx-dev/kernel-3/kernel/interpreter.lm2 $W/$t/lmx-dev/kernel-3/kernel/layout.lm2 $M/tree/lmx-dev/kernel-3/kernel/
  mkdir -p $M/tree/dev/k3-work/texts/own-count; cp $S/own_count.py $M/tree/dev/k3-work/texts/own-count/; K=$M/tree/lmx-dev/kernel-3; c=family_types
  made=$(python3 -I $M/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//')
  LMX_CASE_WAY=short sh $M/tree/tools/lmx_dev/prepare_case.sh $K $M/s $K/tests/own_$c.lm2 "$E\\run" >$M/p 2>&1 && cd $M/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . >../t 2>&1 && $CC -o lmx lmx.c $A -lm >../cc 2>&1 || { echo "$t not built: $made"; tail -2 $M/t; continue; }
  for i in 1 2 3; do (cd $M/tree && LMX_KERNEL_TEST_ROOT=$M/tree LMX_KERNEL_TEST_MODULES=$K /usr/bin/time -f "$t user %U" $M/o/lmx >$M/out 2>$M/err; echo "$t exit $? $(grep -a -o 'magnitude=[0-9]*' $M/out | head -1) $(tail -1 $M/err)"); [ $t = wit ] && break; done
  [ $t = wit ] && echo "witness asks $(grep -c '^WITNESS-ASK' $M/err) differences $(grep -c '^WITNESS is' $M/err)"
done
uptime
