#!/bin/sh
# The two else-after-L2 probes on the product of 223 (part two + apply_223.py), 64 bits. From the repository root.
S=/private/tmp/claude-501/s/431164140249/scratchpad
K=$S/else223-copy/lmx-dev/kernel-3
T=build/mac-haiku/else223/gen/b/3/lmx
out=build/mac-haiku/else223/out-program
python3 -B dev/k3-work/mac-haiku/block-l2/run_case_long.py "$K" "$T" "dev/k3-work/mac-haiku/else223/rows/else_after_l2_program.lm2" "Probe\\run" "$out" > "$out.log" 2>&1
echo "program road (translator): $(grep -E 'program exit|refus|rror|REFUS|not written' "$out.log" | tail -n 3 | tr '\n' ' ' | cut -c1-260)"
out=build/mac-haiku/else223/out-text
python3 -B dev/k3-work/mac-haiku/block-l2/run_case_long.py "$K" "$T" "dev/k3-work/mac-haiku/else223/rows/else_after_l2_text.lm2" "ElseProbe\\run" "$out" > "$out.log" 2>&1
echo "text road (interpreter): $(grep -E 'program exit|refus|rror|REFUS|not written|not interpreted' "$out.log" | tail -n 3 | tr '\n' ' ' | cut -c1-260)"
