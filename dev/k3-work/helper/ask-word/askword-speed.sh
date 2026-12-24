#!/bin/sh
# helper, 24 December 2026: the calls of the whole kernel's translation before and after Speed's walk.go change (dev/k3-work/speed/fill/
# kernel-3/kernel/walk.lm2, two hunks against e4e8f102). The tool of the changed kernel is made by the stand tool (generation 1), then built
# as a counting build (sampler/instrument_counts.py, TinyCC) and translates the same input as the base count: the base kernel-3 tree.
# Address randomization is off (setarch -R). The base counts are in count-base (askword-count.sh).
set -u
R=/tmp/k3-helper-askword
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
STAND=/home/mtk/k3-tool/lmx
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCLIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
SPEED=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/fill/kernel-3/kernel/walk.lm2
TREE=$R/base/lmx-dev/kernel-3
RES=$R/speed-result.txt
rm -rf "$R/speed" "$R/out-speed" "$R/count-speed"
rm -f "$RES"
mkdir -p "$R/speed" "$R/out-speed" "$R/count-speed/run"
cp -r "$R/base/lmx-dev" "$R/speed/" || exit 2
cp "$SPEED" "$R/speed/lmx-dev/kernel-3/kernel/walk.lm2" || exit 2
K=$R/speed/lmx-dev/kernel-3
"$STAND" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$R/out-speed" > "$R/out-speed/translate.out" 2>&1
echo "speed tool: translate exit $? ; C $(wc -c < "$R/out-speed/lmx.c" 2>/dev/null) bytes" >> "$RES"
D=$R/count-speed
python3 "$H/sampler/instrument_counts.py" "$R/out-speed/lmx.c" "$D/c.c" > "$D/instrument.out" 2>&1 || { echo "speed: instrument failed" >> "$RES"; exit 0; }
"$TCC" -B"$TCCLIB" -pthread -o "$D/lmx_count" "$D/c.c" "$ATOMIC" 2> "$D/tcc.txt" || { echo "speed: tcc failed" >> "$RES"; exit 0; }
cp "$R/out-speed/lmx.lmx" "$D/lmx_count.lmx" || { echo "speed: no graph text" >> "$RES"; exit 0; }
(cd "$D/run" && CT_OUT="$D/counts.txt" setarch x86_64 -R timeout 1500 "$D/lmx_count" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$D/run" > "$D/run.out" 2>&1)
echo "speed: counting run exit $?" >> "$RES"
echo "speed: total calls $(awk 'NR>1 && NF==2 {s+=$1} END {print s+0}' "$D/counts.txt")" >> "$RES"
echo "speed: Names_arena_slot_lookup $(awk 'NR>1 && NF==2 && $2 ~ /Names_arena_slot_lookup_/ {s+=$1} END {print s+0}' "$D/counts.txt")" >> "$RES"
echo "speed: Names_arena_address_lookup $(awk 'NR>1 && NF==2 && $2 ~ /Names_arena_address_lookup_/ {s+=$1} END {print s+0}' "$D/counts.txt")" >> "$RES"
echo "askword-speed done" >> "$RES"
