R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-interp214; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; ulimit -s 524288; G=/home/mtk/k3-tool
CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
K=$D/tree/lmx-dev/kernel-3; S=$D/ll; rm -rf "${S:?}"; mkdir -p $S
(cd $R && git show origin/main:dev/k3-work/texts/loop-line/interpreter_loop_line.lm2 > $K/tests/interpreter_loop_line.lm2) || exit 1
LMX_CASE_WAY=short sh $D/tree/tools/lmx_dev/prepare_case.sh $K $S/s $K/tests/interpreter_loop_line.lm2 'InterpreterLoopLine\run' >$S/p 2>&1 && cd $S && $G/lmx s/recipe.lm2 s s/program.lm2 . >t 2>&1 && $CC -o lmx lmx.c $A -lm >cc 2>&1 || { echo failed; tail -2 $S/p $S/t | cut -c1-200; exit 1; }
timeout 100 ./lmx >out 2>err; echo "loop-line exit $?"; tail -2 out | cut -c1-200
