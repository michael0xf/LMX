N_I=${1:-20}; R=/mnt/c/Nyasha_Planet/LMX; D=/tmp/k3-speed-interp; T=/home/mtk/.local/opt/lmx-tcc-jammy/root; G=/tmp/k3-tool-214; ulimit -s 524288
CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
K=$D/tree/lmx-dev/kernel-3; S=$D/steps; rm -rf "${S:?}"; mkdir -p $S
python3 -I $R/dev/k3-work/speed/interp/steps/gen.py $K/tests c 300000000; python3 -I $R/dev/k3-work/speed/interp/steps/gen.py $K/tests i $N_I
for p in stepturn:StepTurn stepstore:StepStore stepcall:StepCall; do n=${p%:*}; M=${p#*:}
  printf '%s\t%s\t%s\\run\t0\t\n' ${n}_i ${n}_i.lm2 $M >> $D/tree/tools/lmx_dev/acceptance_cases.tsv
  mkdir -p $S/$n/c $S/$n/i
  # compiled
  LMX_CASE_WAY=short sh $D/tree/tools/lmx_dev/prepare_case.sh $K $S/$n/c/s $K/tests/${n}_c.lm2 "$M\\run" >$S/$n/c/p 2>&1 && cd $S/$n/c && /tmp/k3-coder-fast-j213/generations/b/3/lmx s/recipe.lm2 s s/program.lm2 . >t 2>&1 && $CC -o lmx lmx.c $A -lm >cc 2>&1 && /usr/bin/time -f "$n compiled user %U (300 M turns)" ./lmx || { echo "$n compiled failed"; tail -2 t; }
  # interpreted
  made=$(python3 -I $D/tree/dev/k3-work/texts/own-count/own_count.py $K/tests ${n}_i 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_" | sed 's/.* //; s/.run$//')
  cd $S && LMX_CASE_WAY=short sh $D/tree/tools/lmx_dev/prepare_case.sh $K $S/$n/i/s $K/tests/own_${n}_i.lm2 "$E\\run" >$S/$n/i/p 2>&1 && cd $S/$n/i && /tmp/k3-coder-fast-j213/generations/b/3/lmx s/recipe.lm2 s s/program.lm2 . >t 2>&1 && $CC -o lmx lmx.c $A -lm >cc 2>&1 && /usr/bin/time -f "$n interpreted user %U maxKiB %M (N turns)" timeout 120 ./lmx | grep -a RESULT | cut -c1-150 || { echo "$n interpreted failed: $made"; tail -2 p t; }
done
uptime
