#!/bin/sh
# join_count.sh (helper, 23 December 2026): fifth's counts of the pages per join, one product at a time, in WSL:
# BEFORE (pairfix product, root /tmp/k3-fifth-whole) and AFTER (joincases product, root /tmp/k3-fifth-join): for each, the plain run
# (its output is the reference), and the counting run (join_patch.py: CT_JOIN per splice call, the page entries written by
# pages_chunk_enter during it, and the donor's page count); then my sampler on the AFTER product, and its top stacks.
# Outputs: run/join/ (git-ignored): result.txt, joins-before.txt, joins-after.txt, totals-*.txt, profile-after.txt.
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
BEFORE=/tmp/k3-coder-fifth-pairfix/printer/product
AFTER=/tmp/k3-coder-fifth-joincases/printer/product
ROOT_B=/tmp/k3-fifth-whole
ROOT_A=/tmp/k3-fifth-join
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W=/tmp/k3-helper-join
OUTD=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/run/join
rm -rf "$W"; mkdir -p "$W" "$OUTD"
RES=$OUTD/result.txt
: > "$RES"
say() { echo "$*" >> "$RES"; }

modules() { (cd "$1" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//'); }

# run_case BINARY ROOT OUTDIR: the printer case; prints the exit code
run_case() {
  mkdir -p "$3/built"
  ( cd "$2" && ulimit -v 1241088 && env LMX_KERNEL_TEST_ROOT="$2" LMX_KERNEL_TEST_MODULES="$(modules "$2")" LMX_KERNEL_TEST_CASE=printer LMX_KERNEL_TEST_OUT="$3/built" /usr/bin/time -f "%e %U %S %M" -o "$3/time.txt" timeout 300 "$1" > "$3/run.out" 2> "$3/run.err" < /dev/null )
  echo $?
}

say "start $(date +%H:%M:%S) load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk 'NR==2{print $7}') MiB"
for pass in before after; do
  if [ "$pass" = before ]; then P=$BEFORE; R=$ROOT_B; else P=$AFTER; R=$ROOT_A; fi
  mkdir -p "$W/$pass/plain" "$W/$pass/count"
  cp "$P/lmx" "$W/$pass/plain/lmx"; cp "$P/lmx.lmx" "$W/$pass/plain/lmx.lmx"
  rc=$(run_case "$W/$pass/plain/lmx" "$R" "$W/$pass/plain/case"); say "$pass plain exit $rc; wall user sys maxRSS_KiB: $(cat "$W/$pass/plain/case/time.txt" 2>/dev/null)"
  if ! python3 "$HERE/printer/join_patch.py" "$P/lmx.c" "$W/$pass/count/lmx.c" > "$W/$pass/count/patch.out" 2>&1; then
    say "$pass PATCH FAILED: $(tr '\n' ' ' < "$W/$pass/count/patch.out" | cut -c1-200)"; exit 1
  fi
  if ! "$TCC" -B"$TL" -pthread -D_GNU_SOURCE -o "$W/$pass/count/lmx" "$W/$pass/count/lmx.c" "$AT" > "$W/$pass/count/build.out" 2>&1; then
    say "$pass COUNT BUILD FAILED: $(head -c 300 "$W/$pass/count/build.out" | tr '\n' ' ')"; exit 1
  fi
  cp "$P/lmx.lmx" "$W/$pass/count/lmx.lmx"
  rc=$(run_case "$W/$pass/count/lmx" "$R" "$W/$pass/count/case"); say "$pass count run exit $rc; wall user sys maxRSS_KiB: $(cat "$W/$pass/count/case/time.txt" 2>/dev/null)"
  say "$pass count output equal to the plain output: $(cmp -s "$W/$pass/count/case/run.out" "$W/$pass/plain/case/run.out" && echo yes || echo NO)"
  grep '^CT_JOIN' "$W/$pass/count/case/run.err" > "$OUTD/joins-$pass.txt"
  awk '/^CT_JOIN/ {n++; e += $2; c += $3; d += $4; if ($4 > m) m = $4} END {printf "joins %d; page entries written %d (mean %.1f per join); pages_chunk_enter calls %d; donor page count total %d (mean %.1f per join, max %d)\n", n, e, (n ? e / n : 0), c, d, (n ? d / n : 0), m}' "$OUTD/joins-$pass.txt" > "$OUTD/totals-$pass.txt"
  say "$pass: $(cat "$OUTD/totals-$pass.txt")"
done

# the sampler on the AFTER product
mkdir -p "$W/sampler" "$W/prof/built"
if ! sh "$HERE/sampler/build.sh" "$W/sampler" "$AFTER/lmx.c" > "$W/sampler/build.out" 2>&1; then
  say "SAMPLER BUILD FAILED: $(tail -c 300 "$W/sampler/build.out" | tr '\n' ' ')"; exit 1
fi
cp "$AFTER/lmx.lmx" "$W/sampler/lmx_g.lmx"
( cd "$ROOT_A" && ulimit -v 1241088 && env LD_PRELOAD="$W/sampler/libsampler.so" SAMPLER_OUT="$W/samples-after.bin" LMX_KERNEL_TEST_ROOT="$ROOT_A" LMX_KERNEL_TEST_MODULES="$(modules "$ROOT_A")" LMX_KERNEL_TEST_CASE=printer LMX_KERNEL_TEST_OUT="$W/prof/built" timeout 300 "$W/sampler/lmx_g" > "$W/prof/run.out" 2> "$W/prof/run.err" < /dev/null )
say "sampled run (AFTER) exit $?; samples: $(( $(wc -c < "$W/samples-after.bin" 2>/dev/null || echo 0) / 32 ))"
python3 "$HERE/sampler/analyze.py" "$W/sampler/lmx_g" "$W/samples-after.bin" 25 > "$OUTD/profile-after.txt" 2>&1
say "profile written: $OUTD/profile-after.txt"
say "end $(date +%H:%M:%S)"
