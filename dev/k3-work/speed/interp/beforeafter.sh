# parser_random wrapped: by main's tool (before) and by the mended tool (after), the two at once
R=/mnt/c/Nyasha_Planet/LMX; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288
W=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad/print
one() { t=$1; G=$2; M=/tmp/k3-speed-ba/$t; rm -rf "${M:?}"; mkdir -p $M/tree $M/o; cp -r $W/$3/. $M/tree/; mkdir -p $M/tree/dev/k3-work/texts/own-count; (cd $R && git show origin/main:dev/k3-work/texts/own-count/own_count.py) > $M/tree/dev/k3-work/texts/own-count/own_count.py
  K=$M/tree/lmx-dev/kernel-3; c=parser_random; made=$(python3 -I $M/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//')
  LMX_CASE_WAY=short sh $M/tree/tools/lmx_dev/prepare_case.sh $K $M/s $K/tests/own_$c.lm2 "$E\\run" >$M/p 2>&1 && cd $M/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . >../t 2>&1 && $CC -o lmx lmx.c $A -lm >../cc 2>&1 || { echo "$t not built"; tail -2 $M/t; return; }
  cd $M/tree && /usr/bin/time -f "$t user %U elapsed %e maxKiB %M" timeout 3000 $M/o/lmx > $M/out 2>$M/err; echo "$t exit $?"; grep -a RESULT $M/out | cut -c1-120; tail -1 $M/err; }
one before /home/mtk/k3-tool base > /tmp/k3-speed-ba.before 2>&1 &
one after /tmp/k3-coder-fast-speed-print/generations/b/3 tree > /tmp/k3-speed-ba.after 2>&1 &
wait; cat /tmp/k3-speed-ba.before /tmp/k3-speed-ba.after; uptime
