#!/bin/bash
# probe2b_generation_diff.sh (haiku, 23 December 2026, for fifth and opus): what differs between generation 2 and generation 3 of probe 2,
# variant B (the kernel with the ToolBuild place outside immutable:). Reads the two generation folders of the run, prints the sizes, the number
# of differing lines of the C and of the text, the first differing lines of each, and the lines of the text that name the ToolBuild place.
# Usage: probe2b_generation_diff.sh <run folder (WSL path) of kernel_record_probe.sh B>
set -u
F=$1
G2=$F/gen2
G3=$F/gen3
echo "run folder: $F"
echo "sizes: lmx.c gen2 $(stat -c %s "$G2/lmx.c") gen3 $(stat -c %s "$G3/lmx.c"); lmx.lmx gen2 $(stat -c %s "$G2/lmx.lmx") gen3 $(stat -c %s "$G3/lmx.lmx")"
echo "lmx.c differing lines: $(diff "$G2/lmx.c" "$G3/lmx.c" | grep -c '^[<>]')"
diff "$G2/lmx.c" "$G3/lmx.c" | head -n 12 | cut -c1-220
echo "lmx.lmx differing lines: $(diff "$G2/lmx.lmx" "$G3/lmx.lmx" | grep -c '^[<>]')"
diff "$G2/lmx.lmx" "$G3/lmx.lmx" | head -n 12 | cut -c1-220
echo "lines of the text that name ToolBuild, gen2 then gen3:"
grep -n "ToolBuild" "$G2/lmx.lmx" | head -n 4 | cut -c1-200
echo "--"
grep -n "ToolBuild" "$G3/lmx.lmx" | head -n 4 | cut -c1-200
echo "stage lines in the text (gen2 / gen3):"
grep -n "stage" "$G2/lmx.lmx" | head -n 4 | cut -c1-160
echo "--"
grep -n "stage" "$G3/lmx.lmx" | head -n 4 | cut -c1-160
echo "(end)"
