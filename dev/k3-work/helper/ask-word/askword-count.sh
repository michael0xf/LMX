#!/bin/sh
# helper, 24 December 2026: the calls of the walk change, counted. Each tool (the base's and the changed kernel's, their C from the translation
# check) is built as a counting build (sampler/instrument_counts.py, TinyCC) and translates the same input: the base kernel-3 tree. Address
# randomization is off (setarch -R), so the counts are deterministic. Totals and the calls of Names_arena_slot_lookup are printed.
set -u
R=/tmp/k3-helper-askword
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCCLIB=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
TREE=$R/base/lmx-dev/kernel-3
RES=$R/count-result.txt
rm -f "$RES"
for T in base mod; do
    D=$R/count-$T
    rm -rf "$D"
    mkdir -p "$D/run"
    python3 "$H/sampler/instrument_counts.py" "$R/out-$T/lmx.c" "$D/c.c" > "$D/instrument.out" 2>&1 || { echo "$T: instrument failed" >> "$RES"; continue; }
    "$TCC" -B"$TCCLIB" -pthread -o "$D/lmx_count" "$D/c.c" "$ATOMIC" 2> "$D/tcc.txt" || { echo "$T: tcc failed" >> "$RES"; continue; }
    cp "$R/out-$T/lmx.lmx" "$D/lmx_count.lmx" || { echo "$T: no graph text" >> "$RES"; continue; }
    (cd "$D/run" && CT_OUT="$D/counts.txt" setarch x86_64 -R timeout 1500 "$D/lmx_count" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$D/run" > "$D/run.out" 2>&1)
    echo "$T: counting run exit $?" >> "$RES"
    echo "$T: total calls $(awk 'NR>1 && NF==2 {s+=$1} END {print s+0}' "$D/counts.txt")" >> "$RES"
    echo "$T: Names_arena_slot_lookup $(awk 'NR>1 && NF==2 && $2 ~ /Names_arena_slot_lookup_/ {s+=$1} END {print s+0}' "$D/counts.txt")" >> "$RES"
    echo "$T: Names_arena_address_lookup $(awk 'NR>1 && NF==2 && $2 ~ /Names_arena_address_lookup_/ {s+=$1} END {print s+0}' "$D/counts.txt")" >> "$RES"
    echo "$T: walk state_step_modified_to_int calls $(awk 'NR>1 && NF==2 && $2 ~ /state_step_modified_to_int/ {s+=$1} END {print s+0}' "$D/counts.txt")" >> "$RES"
done
echo "askword-count done" >> "$RES"
