#!/bin/sh
# The three width rows of part two on the base product (kernel 221, 64 bits), for the record of the expectations before the change. From the repository root.
K=build/mac-haiku/join221a/plain/root/lmx-dev/kernel-3
T=build/mac-haiku/join221a/plain/gen/b/3/lmx
for pair in "33 width_required_33" "65 width_required_65" "40 width_computed_40"; do
    set -- $pair
    out=build/mac-haiku/width/baseline-$1
    python3 -B dev/k3-work/mac-haiku/block-l2/run_case_long.py "$K" "$T" "dev/k3-work/mac-haiku/width/rows/$2.lm2" "Probe$1\\run" "$out" > "$out.log" 2>&1
    echo "$2 (base): $(grep -E 'program exit|refus|rror|REFUS' "$out.log" | tail -n 2 | tr '\n' ' ' | cut -c1-220)"
done
