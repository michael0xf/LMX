# one of the step programs interpreted with N turns: $1 = stepturn|stepstore|stepcall, $2 = N
R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-interp214; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; ulimit -s 524288; G=/home/mtk/k3-tool
CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
[ -d $D/tree/tools ] || { mkdir -p $D/tree/dev/k3-work/texts/own-count && (cd $R && git archive 94b9d978d lmx-dev tools third_party tests | tar -x -C $D/tree && git show 94b9d978d:dev/k3-work/texts/own-count/own_count.py > $D/tree/dev/k3-work/texts/own-count/own_count.py); } || exit 1
K=$D/tree/lmx-dev/kernel-3; S=$D/one; rm -rf "${S:?}"; mkdir -p $S; c=$1_i
python3 -I $R/dev/k3-work/speed/interp/steps/gen.py $K/tests i $2
case $1 in stepstop) M=StepStop;; stepturn) M=StepTurn;; stepstore) M=StepStore;; *) M=StepCall;; esac
grep -v "^$c	" $D/tree/tools/lmx_dev/acceptance_cases.tsv > $D/table && cp $D/table $D/tree/tools/lmx_dev/acceptance_cases.tsv; printf '%s\t%s.lm2\t%s\t0\t\n' $c $c "$M\\run" >> $D/tree/tools/lmx_dev/acceptance_cases.tsv
made=$(python3 -I $D/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_" | sed 's/.* //; s/.run$//')
LMX_CASE_WAY=short sh $D/tree/tools/lmx_dev/prepare_case.sh $K $S/s $K/tests/own_$c.lm2 "$E\\run" >$S/p 2>&1 && cd $S && $G/lmx s/recipe.lm2 s s/program.lm2 . >t 2>&1 && $CC -o lmx lmx.c $A -lm >cc 2>&1 || { echo failed; tail -2 p t; exit 1; }
/usr/bin/time -f "$1 $2 turns: user %U elapsed %e" timeout 100 ./lmx > out 2>err; x=$?; echo "exit $x"; tail -1 err; tail -1 out | cut -c1-120
