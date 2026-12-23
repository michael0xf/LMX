#!/bin/bash
# probe2b_generation_detail.sh (haiku, 23 December 2026, for fifth and opus): the detail behind probe2b_generation_diff.sh. Classifies the differing
# lines of the two generations' C (prototype lines against other lines), prints the first differing non-prototype lines, and shows the text of the
# ToolBuild block with the value of its place (the source says 0; a value 1 would come from the run).
# Usage: probe2b_generation_detail.sh <run folder (WSL path) of kernel_record_probe.sh B>
set -u
F=$1
G2=$F/gen2
G3=$F/gen3
diff "$G2/lmx.c" "$G3/lmx.c" | grep '^[<>]' > "$F/gen-diff.txt"
echo "differing lines in total: $(wc -l < "$F/gen-diff.txt")"
echo "of them prototype lines (/*@ prototype or a static prototype ending in ');'): $(grep -c 'prototype\|^[<>] static .*);$' "$F/gen-diff.txt")"
echo "of them other lines: $(grep -v 'prototype\|^[<>] static .*);$' "$F/gen-diff.txt" | wc -l)"
echo "first other lines (gen2 '<', gen3 '>'):"
grep -v 'prototype\|^[<>] static .*);$' "$F/gen-diff.txt" | head -n 10 | cut -c1-200
echo "the ToolBuild block in the text of gen3 (26497 to 26512):"
awk 'NR>=26497 && NR<=26512 {printf "%d|%s\n", NR, substr($0,1,150)}' "$G3/lmx.lmx"
echo "the same block in the text of gen2 is identical: $(cmp -s "$G2/lmx.lmx" "$G3/lmx.lmx" && echo yes || echo no)"
echo "(end)"
