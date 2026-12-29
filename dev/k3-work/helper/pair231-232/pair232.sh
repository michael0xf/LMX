#!/bin/sh
# pair232.sh (helper, 29 December 2026; speed's pair 231/232, opus's order 2): three cases, each three runs, the two tools interleaved (231, then 232, in
# every run) so that load does not favour one: (1) the start alone (no arguments); (2) the empty program (Main returns 0, as small.sh); (3) the kernel's own
# text (the 232 lmx.lmx, the same text for both tools) translated by each tool. Instructions by perf stat (instructions:u); user seconds, wall seconds and the
# greatest resident set by /usr/bin/time. Both tools are built here from their lmx.c with the same gcc flags as speed's run.sh. Fingerprints first.
# Output: pair.tsv beside this script (the table), and the raw lines on stdout.
set -u
W=/tmp/k3-helper-pair-$$
rm -rf "$W"; mkdir -p "$W" || exit 2
ulimit -s 524288
P=/usr/lib/linux-tools/5.15.0-217-generic/perf
OUTF=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/pair231-232/pair.tsv
T231=/home/mtk/k3-tool-231-full
T232=/home/mtk/k3-tool
for t in 231 232; do
  if [ "$t" = 231 ]; then G=$T231; else G=$T232; fi
  mkdir -p "$W/$t" || exit 2
  cp "$G/lmx.c" "$G/lmx.lmx" "$G/lmx.build" "$W/$t/" || exit 2
  ( cd "$W/$t" && /usr/bin/gcc -O1 -w -s -D_GNU_SOURCE -pthread -DSLJIT_CONFIG_AUTO=1 -DSLJIT_SINGLE_THREADED=1 -o lmx lmx.c -latomic -lm ) || { echo "build $t failed"; exit 1; }
  echo "tool $t: COMMIT $(cat "$G/COMMIT" 2>/dev/null) lmx.c $(sha256sum "$G/lmx.c" | cut -c1-12) binary $(sha256sum "$W/$t/lmx" | cut -c1-12)"
done
mkdir -p "$W/src/empty" "$W/src/self" || exit 2
printf 'Main:\n    return: int\n    run:\n        return: 0\nMain\\run()\n' > "$W/src/empty/program.lm2"
printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$W/src/empty/recipe.lm2"
cp "$W/src/empty/recipe.lm2" "$W/src/self/recipe.lm2"
cp "$T232/lmx.lmx" "$W/src/self/program.lm2"
printf 'case\trun\ttool\tinstructions_G\twall_s\tuser_s\tpeak_KiB\texit\n' > "$OUTF"
one() {
  case_name=$1; run=$2; t=$3; shift 3
  d=$W/$t/$case_name.$run; mkdir -p "$d/out"
  ( cd "$d/out" && $P stat -x, -e instructions:u -o "$d/stat" /usr/bin/time -f "%e %U %M" -o "$d/time" "$W/$t/lmx" "$@" > "$d/run.out" 2>&1 ); rc=$?
  ins=$(awk -F, '/^[0-9]/ { printf "%.3f", $1 / 1e9 }' "$d/stat")
  set -- $(tail -n 1 "$d/time"); wall=$1; user=$2; peak=$3
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$case_name" "$run" "$t" "$ins" "$wall" "$user" "$peak" "$rc" | tee -a "$OUTF"
}
for run in 1 2 3; do
  one start "$run" 231
  one start "$run" 232
done
for run in 1 2 3; do
  one empty "$run" 231 "$W/src/empty/recipe.lm2" "$W/src/empty" "$W/src/empty/program.lm2" .
  one empty "$run" 232 "$W/src/empty/recipe.lm2" "$W/src/empty" "$W/src/empty/program.lm2" .
done
for run in 1 2 3; do
  one self "$run" 231 "$W/src/self/recipe.lm2" "$W/src/self" "$W/src/self/program.lm2" .
  one self "$run" 232 "$W/src/self/recipe.lm2" "$W/src/self" "$W/src/self/program.lm2" .
done
rm -rf "$W"
uptime
