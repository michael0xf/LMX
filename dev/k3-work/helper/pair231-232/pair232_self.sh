#!/bin/sh
# pair232_self.sh (helper, 29 December 2026; opus's correction of the self case, which exited 15 in both tools): the kernel translating itself in the form of
# the generations (tools/lmx_dev/generations_wsl.sh:74): tool recipe.lm2 KERNEL tool-program.lm2 out, with KERNEL = lmx-dev/kernel-3 of a commit (git archive).
# Set A: each tool with its own kernel (231 with c2409cf9d, 232 with 7a222fa51). Set B: both tools with the sources of 231 (c2409cf9d). The 231 run with its own
# kernel is the same run in both sets, so nine runs in all, three each, the tools interleaved. Instructions by perf stat instructions:u; wall, user seconds and
# the greatest resident set by /usr/bin/time; the words of each run are kept (run.out copies beside pair-self.tsv). Builds: the gcc flags of run.sh (speed).
set -u
R=/mnt/c/Nyasha_Planet/LMX
W=/tmp/k3-helper-pair-self-$$
OUTD=$R/dev/k3-work/helper/pair231-232
rm -rf "$W"; mkdir -p "$W" "$OUTD/self-words" || exit 2
ulimit -s 524288
P=/usr/lib/linux-tools/5.15.0-217-generic/perf
T231=/home/mtk/k3-tool-231-full
T232=/home/mtk/k3-tool
for t in 231 232; do
  if [ "$t" = 231 ]; then G=$T231; else G=$T232; fi
  mkdir -p "$W/$t" || exit 2
  cp "$G/lmx.c" "$G/lmx.lmx" "$G/lmx.build" "$W/$t/" || exit 2
  ( cd "$W/$t" && /usr/bin/gcc -O1 -w -s -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm ) || { echo "build $t failed"; exit 1; }
  echo "tool $t: COMMIT $(cat "$G/COMMIT" 2>/dev/null) lmx.c $(sha256sum "$G/lmx.c" | cut -c1-12) binary $(sha256sum "$W/$t/lmx" | cut -c1-12)"
done
mkdir -p "$W/k231" "$W/k232" || exit 2
( cd "$R" && git archive c2409cf9d lmx-dev/kernel-3 ) | tar -x -C "$W/k231" || exit 2
( cd "$R" && git archive 7a222fa51 lmx-dev/kernel-3 ) | tar -x -C "$W/k232" || exit 2
for k in k231 k232; do
  test -f "$W/$k/lmx-dev/kernel-3/recipe.lm2" && test -f "$W/$k/lmx-dev/kernel-3/tool-program.lm2" || { echo "no recipe or tool-program in $k"; exit 1; }
  echo "kernel $k: $(ls "$W/$k/lmx-dev/kernel-3" | wc -l) entries under lmx-dev/kernel-3"
done
OUTF=$OUTD/pair-self.tsv
printf 'set\trun\ttool\tkernel\tinstructions_G\twall_s\tuser_s\tpeak_KiB\texit\n' > "$OUTF"
one() {
  set_name=$1; run=$2; t=$3; k=$4
  K=$W/$k/lmx-dev/kernel-3
  d=$W/$set_name.$t.$run; mkdir -p "$d/out"
  ( cd "$d/out" && $P stat -x, -e instructions:u -o "$d/stat" /usr/bin/time -f "%e %U %M" -o "$d/time" "$W/$t/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" . > "$d/run.out" 2>&1 ); rc=$?
  cp "$d/run.out" "$OUTD/self-words/${set_name}_${t}_run${run}.out"
  ins=$(awk -F, '/^[0-9]/ { printf "%.3f", $1 / 1e9 }' "$d/stat")
  set -- $(tail -n 1 "$d/time"); wall=$1; user=$2; peak=$3
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$set_name" "$run" "$t" "$k" "$ins" "$wall" "$user" "$peak" "$rc" | tee -a "$OUTF"
}
for run in 1 2 3; do
  one A "$run" 231 k231
  one A "$run" 232 k232
  one B "$run" 232 k231
done
rm -rf "$W"
uptime
