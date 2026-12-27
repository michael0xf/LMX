#!/bin/sh
# run_steps.sh (mac-haiku, 27 December 2026; arguments since 27 December, for the pass on the released kernel 226): the step-by-name
# matrix, both roads. Usage, from the repository root, through the memory window (python3 -I dev/k3-work/texts/window/window.py run ...):
#   sh dev/k3-work/mac-haiku/step-by-name-227/run_steps.sh KERNEL TOOL RUNNER LABEL [NAMES]
# KERNEL: a writable copy of the kernel folder (the translator writes its cases into it); TOOL: the translator, its companion files
# (TOOL.c, TOOL.lmx, lmx.build) beside it; RUNNER: the LM3 runner built from that kernel; LABEL names the output folder.
# Rows: build/mac-haiku/step-by-name-LABEL/ROWS-LABEL.tsv. NAMES: a comma-separated list; default: every program of EXPECTED.tsv.
set -u
if [ "$#" -lt 4 ]; then
    echo "usage: run_steps.sh KERNEL TOOL RUNNER LABEL [NAMES]" >&2
    exit 2
fi
kernel=$1
tool=$2
runner=$3
label=$4
names=${5:-}
out=build/mac-haiku/step-by-name-$label
mkdir -p "$out"
if [ -n "$names" ]; then
    python3 -B dev/k3-work/mac-haiku/step-by-name-227/run_steps.py "$kernel" "$tool" "$runner" "$names" > "$out/ROWS-$label.tsv" 2> "$out/rows-$label.log"
else
    python3 -B dev/k3-work/mac-haiku/step-by-name-227/run_steps.py "$kernel" "$tool" "$runner" > "$out/ROWS-$label.tsv" 2> "$out/rows-$label.log"
fi
echo "rows exit $?"
echo "all done"
