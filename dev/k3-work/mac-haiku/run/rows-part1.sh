#!/bin/sh
# The two width programs of astra-1 (32 and 33 names) on the product of part one (dbe2d4eed9), 64 bits. From the repository root.
S=/private/tmp/claude-501/s/431164140249/scratchpad
K=$S/width-copy/lmx-dev/kernel-3
T=build/mac-haiku/width/gen/b/3/lmx
for n in 32 33; do
    out=build/mac-haiku/width/out-part1-wide$n
    python3 -B dev/k3-work/mac-haiku/block-l2/run_case_long.py "$K" "$T" "dev/k3-work/mac-haiku/width/rows/wide_$n.lm2" "Wide\\run" "$out" > "$out.log" 2>&1
    echo "wide $n (part one): $(grep -E 'program exit|refus|rror|REFUS' "$out.log" | tail -n 2 | tr '\n' ' ' | cut -c1-200)"
done
