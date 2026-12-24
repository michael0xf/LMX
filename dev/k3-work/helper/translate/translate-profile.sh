#!/bin/sh
# helper, 24 December 2026: the profile of the WHOLE translation of the kernel by the tool of join187 (its generation 2, b/3), as the
# generations run it: the kernel's recipe, the kernel's sources, its tool program; the tool walks every method (its C beside the binary is
# not the kernel's, so no ready C). Two runs: (1) under the sampler (5 ms of CPU, the sampler's build of the tool's C with symbols), GNU time
# for the user, system, elapsed seconds and the greatest resident set, then the self shares and the callers (analyze.py); (2) the calls of the
# same translation (the counting build, instrument_counts.py, address randomization off), the total and the greatest by calls.
# Then the product's C is compared with the tool's own C (a fixed point: the same text means the translation gives the tool back).
set -u
TREE=${TREE:-/tmp/k3-tree-opus-j187/lmx-dev/kernel-3}
TOOLC=${TOOLC:-/tmp/k3-coder-fast-j187/generations/b/3/lmx.c}
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/sampler
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCLIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
OUT=${OUT:-/tmp/k3-helper-translate}
# the frames of a sample: 12 (the program counter and eleven return addresses), so that a caller of the address table is named even
# where the table is reached through find, row find, lookup and slot lookup (four frames hide it)
export SAMPLER_DEPTH=${SAMPLER_DEPTH:-12}
export PYTHONDONTWRITEBYTECODE=1
rm -rf "$OUT" && mkdir -p "$OUT/sampler" "$OUT/run" "$OUT/count" || exit 2

sh "$H/build.sh" "$OUT/sampler" "$TOOLC" > "$OUT/build.out" 2>&1 || { echo "build failed, see $OUT/build.out"; exit 2; }
echo "build: $(tail -n 1 "$OUT/build.out")"
# the tool reads its own graph beside it, under its name with .lmx (the text of its generation 2 product, as the generations keep it)
cp "$(dirname "$TOOLC")/lmx.lmx" "$OUT/sampler/lmx_g.lmx" || { echo "no graph text beside the tool"; exit 2; }
echo "load before: $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB" > "$OUT/times.txt"

# (1) the translation under the sampler
(cd "$OUT/run" && LD_PRELOAD="$OUT/sampler/libsampler.so" SAMPLER_OUT="$OUT/samples.bin" \
    /usr/bin/time -f "%e %U %S %M %R" -o "$OUT/time.txt" timeout 1200 "$OUT/sampler/lmx_g" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$OUT/run" > "$OUT/run.out" 2> "$OUT/run.err")
echo "translation under the sampler: exit $? ; GNU time wall user sys maxrss_KiB minflt: $(tail -n 1 "$OUT/time.txt")" >> "$OUT/times.txt"
echo "load after: $(cut -d' ' -f1-3 /proc/loadavg) free $(free -m | awk '/Mem:/{print $7}') MiB" >> "$OUT/times.txt"
echo "samples: $(( $(wc -c < "$OUT/samples.bin") / 32 ))"
python3 "$H/analyze.py" "$OUT/sampler/lmx_g" "$OUT/samples.bin" 200 > "$OUT/profile.txt" 2>&1
echo "profile: $OUT/profile.txt"
# for speed: the own and the inclusive (within three callers) share of the two functions speed asked about
python3 /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/translate/inclusive.py "$OUT/sampler/lmx_g" "$OUT/samples.bin" Printer_arena_place_field Graph_cell_asked_fill > "$OUT/inclusive.txt" 2>&1
# the callers of the address table, by name (the table's samples, the first caller above it and above its entry)
python3 /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/translate/address-callers.py "$OUT/sampler/lmx_g" "$OUT/samples.bin" 12 > "$OUT/address-callers.txt" 2>&1

# the product of the sampled translation against the tool's own C (fixed point?)
echo "product: $(wc -c < "$OUT/run/lmx.c" 2>/dev/null) bytes, second line: $(sed -n 2p "$OUT/run/lmx.c" 2>/dev/null | cut -c1-90)"
echo "the tool's own C:  $(wc -c < "$TOOLC") bytes, second line: $(sed -n 2p "$TOOLC" | cut -c1-90)"
cmp -s "$OUT/run/lmx.c" "$TOOLC" && echo "fixed point: the product is byte for byte the tool's C" || echo "not a fixed point: the product differs from the tool's C"

# (2) the calls of the same translation: the counting build of the tool's C, no address randomization
python3 "$H/instrument_counts.py" "$TOOLC" "$OUT/count/c.c" > "$OUT/count/instrument.out" 2>&1 || { echo "instrument failed"; exit 2; }
"$TCC" -B"$TCCLIB" -pthread -o "$OUT/count/lmx_count" "$OUT/count/c.c" "$ATOMIC" 2> "$OUT/count/tcc.txt" || { echo "tcc failed"; exit 2; }
cp "$(dirname "$TOOLC")/lmx.lmx" "$OUT/count/lmx_count.lmx" || { echo "no graph text for the counting build"; exit 2; }
mkdir -p "$OUT/count/run" && cd "$OUT/count/run" && CT_OUT="$OUT/count/counts.txt" setarch x86_64 -R timeout 1200 "$OUT/count/lmx_count" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$OUT/count/run" > "$OUT/count/run.out" 2> "$OUT/count/run.err"
echo "counting run exit $?"
awk 'NR>1 && NF==2 {s+=$1} END {print "total calls " s+0}' "$OUT/count/counts.txt"
awk 'NR>1 && NF==2' "$OUT/count/counts.txt" | sort -rn | head -n 20 | awk '{n=$2; sub(/^l_/,"",n); sub(/_[0-9a-f]+$/,"",n); printf "  %s %s\n", $1, substr(n,1,70)}'
# what the address table would cost if a record's name were asked once per node (an estimate; see addr-estimate.py)
python3 /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/translate/addr-estimate.py "$OUT/profile.txt" "$OUT/count/counts.txt" > "$OUT/estimate.txt" 2>&1
echo "translate-done"
