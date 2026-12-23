#!/bin/sh
# printer_count.sh (helper, 23 December 2026): the printer case of fifth's products, in WSL, one process at a time:
# (1) the times of the slow product (step 2: /tmp/k3-coder-fifth-pairfix) and the fast one (/tmp/k3-coder-fifth-mem-before), as built,
#     each with its own test root (slow: /tmp/k3-fifth-whole, fast: /tmp/k3-fifth-mem-before), GNU time: wall, user, sys, max RSS;
# (2) a COUNTING build of the slow product's C (count_patch.py: one CT_COPY line per copy of a graph into the service's donor
#     arena, with its bytes and chunks; one CT_WRITTEN line per call of ParserService\arena_structure\written), its run, and the counts;
# (3) my sampler (sampler/build.sh + LD_PRELOAD) on a -g build of the slow product's C, and the top stacks (sampler/analyze.py).
# Outputs: run/printer/ (git-ignored): result.txt, counts.txt, profile.txt; the working folder is /tmp/k3-helper-printer.
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
PAIR=/tmp/k3-coder-fifth-pairfix/printer/product
FAST=/tmp/k3-coder-fifth-mem-before/printer/product
ROOT_SLOW=/tmp/k3-fifth-whole
ROOT_FAST=/tmp/k3-fifth-mem-before
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TL=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
AT=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
W=/tmp/k3-helper-printer
OUTD=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/run/printer
rm -rf "$W"; mkdir -p "$W" "$OUTD"
RES=$OUTD/result.txt
: > "$RES"
say() { echo "$*" >> "$RES"; }

modules() { (cd "$1" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//'); }

# run_case BINARY ROOT OUTDIR: the product runs the printer case; its exit code is printed
run_case() {
  mkdir -p "$3/built"
  ( cd "$2" && ulimit -v 1241088 && env LMX_KERNEL_TEST_ROOT="$2" LMX_KERNEL_TEST_MODULES="$(modules "$2")" LMX_KERNEL_TEST_CASE=printer LMX_KERNEL_TEST_OUT="$3/built" /usr/bin/time -f "%e %U %S %M" -o "$3/time.txt" timeout 300 "$1" > "$3/run.out" 2> "$3/run.err" )
  echo $?
}

say "start $(date +%H:%M:%S) load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk 'NR==2{print $7}') MiB"

# (1) plain products
mkdir -p "$W/slow" "$W/fast"
cp "$PAIR/lmx" "$W/slow/lmx"; cp "$PAIR/lmx.lmx" "$W/slow/lmx.lmx"
cp "$FAST/lmx" "$W/fast/lmx"; cp "$FAST/lmx.lmx" "$W/fast/lmx.lmx"
rc=$(run_case "$W/slow/lmx" "$ROOT_SLOW" "$W/slow/case"); say "(1) slow plain exit $rc; wall user sys maxRSS_KiB: $(cat "$W/slow/case/time.txt" 2>/dev/null)"
rc=$(run_case "$W/fast/lmx" "$ROOT_FAST" "$W/fast/case"); say "(1) fast plain exit $rc; wall user sys maxRSS_KiB: $(cat "$W/fast/case/time.txt" 2>/dev/null)"
say "(1) output slow: $(head -c 200 "$W/slow/case/run.out" | tr '\n' ' ')"
say "(1) output fast: $(head -c 200 "$W/fast/case/run.out" | tr '\n' ' ')"

# (2) counting build of the slow product's C
mkdir -p "$W/count"
if ! python3 "$HERE/printer/count_patch.py" "$PAIR/lmx.c" "$W/count/lmx.c" > "$W/count/patch.out" 2>&1; then
  say "(2) PATCH FAILED: $(cat "$W/count/patch.out" | tr '\n' ' ')"; exit 1
fi
say "(2) $(cat "$W/count/patch.out")"
if ! "$TCC" -B"$TL" -pthread -D_GNU_SOURCE -o "$W/count/lmx" "$W/count/lmx.c" "$AT" > "$W/count/build.out" 2>&1; then
  say "(2) COUNT BUILD FAILED: $(head -c 300 "$W/count/build.out" | tr '\n' ' ')"; exit 1
fi
cp "$PAIR/lmx.lmx" "$W/count/lmx.lmx"
rc=$(run_case "$W/count/lmx" "$ROOT_SLOW" "$W/count/case"); say "(2) count run exit $rc; wall user sys maxRSS_KiB: $(cat "$W/count/case/time.txt" 2>/dev/null)"
say "(2) count output equal to the plain slow output: $(cmp -s "$W/count/case/run.out" "$W/slow/case/run.out" && echo yes || echo NO)"
grep '^CT_COPY' "$W/count/case/run.err" > "$OUTD/copies.txt"
grep -c '^CT_WRITTEN' "$W/count/case/run.err" > "$OUTD/written_calls.txt"
awk '/^CT_COPY/ {n++; b += $2; c += $3; if ($2 > m) m = $2} END {printf "copies %d, bytes total %d, bytes per copy mean %.1f, max %d, chunks total %d\n", n, b, (n ? b / n : 0), m, c}' "$OUTD/copies.txt" > "$OUTD/counts.txt"
say "(2) $(cat "$OUTD/counts.txt")"
say "(2) written calls: $(cat "$OUTD/written_calls.txt")"

# (3) sampler on a -g build of the slow product's C
mkdir -p "$W/sampler" "$W/prof/built"
if ! sh "$HERE/sampler/build.sh" "$W/sampler" "$PAIR/lmx.c" > "$W/sampler/build.out" 2>&1; then
  say "(3) SAMPLER BUILD FAILED: $(tail -c 300 "$W/sampler/build.out" | tr '\n' ' ')"; exit 1
fi
cp "$PAIR/lmx.lmx" "$W/sampler/lmx_g.lmx"
( cd "$ROOT_SLOW" && ulimit -v 1241088 && env LD_PRELOAD="$W/sampler/libsampler.so" SAMPLER_OUT="$W/samples.bin" LMX_KERNEL_TEST_ROOT="$ROOT_SLOW" LMX_KERNEL_TEST_MODULES="$(modules "$ROOT_SLOW")" LMX_KERNEL_TEST_CASE=printer LMX_KERNEL_TEST_OUT="$W/prof/built" timeout 300 "$W/sampler/lmx_g" > "$W/prof/run.out" 2> "$W/prof/run.err" )
say "(3) sampled run exit $?; samples: $(( $(wc -c < "$W/samples.bin" 2>/dev/null || echo 0) / 32 ))"
python3 "$HERE/sampler/analyze.py" "$W/sampler/lmx_g" "$W/samples.bin" 25 > "$OUTD/profile.txt" 2>&1
say "(3) profile written: $OUTD/profile.txt"
say "end $(date +%H:%M:%S)"
