R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-interp; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; ulimit -s 524288; G=/tmp/k3-coder-fast-j214/generations/b/3
CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
K=$D/tree/lmx-dev/kernel-3; S=$D/print; rm -rf "${S:?}"; mkdir -p $S/c $S/i
python3 -I $R/dev/k3-work/speed/interp/steps/gen.py $K/tests p ${1:-5}
printf 'stepprint_p\tstepprint_p.lm2\tStepPrint\\run\t0\t\n' >> $D/tree/tools/lmx_dev/acceptance_cases.tsv
made=$(python3 -I $D/tree/dev/k3-work/texts/own-count/own_count.py $K/tests stepprint_p 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_" | sed 's/.* //; s/.run$//')
LMX_CASE_WAY=short sh $D/tree/tools/lmx_dev/prepare_case.sh $K $S/i/s $K/tests/own_stepprint_p.lm2 "$E\\run" >$S/i/p 2>&1 && cd $S/i && $G/lmx s/recipe.lm2 s s/program.lm2 . >t 2>&1 && $CC -o lmx lmx.c $A -lm >cc 2>&1 || { echo failed; tail -2 p t; exit 1; }
/usr/bin/time -f "turns '${1}' user %U elapsed %e" timeout 300 ./lmx > out 2>err; echo "exit $?"; tail -1 err; grep -c ^turn out
