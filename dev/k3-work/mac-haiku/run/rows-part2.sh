#!/bin/sh
# The three rows of part two (0eb1237d17) on its product, 64 bits. From the repository root.
S=/private/tmp/claude-501/s/431164140249/scratchpad
K=$S/width2-copy/lmx-dev/kernel-3
T=build/mac-haiku/width2/gen/b/3/lmx
for pair in "33 width_required_33" "65 width_required_65" "40 width_computed_40"; do
    set -- $pair
    out=build/mac-haiku/width2/out-$1
    python3 -B dev/k3-work/mac-haiku/block-l2/run_case_long.py "$K" "$T" "dev/k3-work/mac-haiku/width/rows/$2.lm2" "Probe$1\\run" "$out" > "$out.log" 2>&1
    echo "$2 (part two): $(grep -E 'program exit|refus|rror|REFUS' "$out.log" | tail -n 2 | tr '\n' ' ' | cut -c1-220)"
done
