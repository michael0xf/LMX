#!/bin/sh
# run_profile.sh (helper, 23 December 2026): the profile of the current tool on main-own.tar by the sampler (one window, Haiku's GO):
# build (the sampler, the -g build of the tool's C, the selftest), the selftest, ONE translation under the sampler, the check of
# the product sha (ca42506e50c5a03e: the input and the tool of the count of the first field share), and the naming of the samples.
# Run folder: /tmp/k3-helper-profile in WSL (not in the checkout).
set -u
HERE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/sampler
OUT=${OUT:-/tmp/k3-helper-profile}
TOOL_C=${TOOL_C:-/tmp/k3-helper-fast-main-fields/generations/a/2/lmx.c}
SRC=${SRC:-/tmp/k3-helper-time/tree/lmx-dev/kernel-3}
rm -rf "$OUT"
mkdir -p "$OUT/out"

sh "$HERE/build.sh" "$OUT/sampler" "$TOOL_C" > "$OUT/build.out" 2>&1 || { echo "STOP: build failed, see $OUT/build.out"; exit 2; }
echo "build: $(tail -n 1 "$OUT/build.out")"

LD_PRELOAD="$OUT/sampler/libsampler.so" SAMPLER_OUT="$OUT/selftest.bin" "$OUT/sampler/selftest" > "$OUT/selftest.out" 2>&1 || true
echo "selftest samples: $(( $(wc -c < "$OUT/selftest.bin") / 32 ))"
python3 "$HERE/analyze.py" "$OUT/sampler/selftest" "$OUT/selftest.bin" 3 > "$OUT/selftest.profile" 2>&1
echo "selftest top: $(sed -n '2,3p' "$OUT/selftest.profile" | tr -d '\r' | tr '\n' ' ' | cut -c1-200)"

echo "start: load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB"
(
    ulimit -v 1241088
    export LD_PRELOAD="$OUT/sampler/libsampler.so"
    export SAMPLER_OUT="$OUT/samples.bin"
    exec /usr/bin/time -f "%e %U %S %M %R" -o "$OUT/time.txt" timeout 1800 "$OUT/sampler/lmx_g" "$SRC/recipe.lm2" "$SRC" "$SRC/tool-program.lm2" "$OUT/out" > "$OUT/run.out" 2> "$OUT/run.err"
)
code=$?
echo "translation exit $code; GNU time wall user sys maxrss_KiB minflt: $(tail -n 1 "$OUT/time.txt")"
echo "end: load $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB"
echo "product sha $(sha256sum "$OUT/out/lmx.c" | cut -c1-16) bytes $(wc -c < "$OUT/out/lmx.c")"
echo "samples: $(( $(wc -c < "$OUT/samples.bin") / 32 ))"
python3 "$HERE/analyze.py" "$OUT/sampler/lmx_g" "$OUT/samples.bin" 20 > "$OUT/profile.txt" 2>&1
echo "profile: $OUT/profile.txt"
