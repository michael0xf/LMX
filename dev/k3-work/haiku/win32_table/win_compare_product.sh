#!/bin/bash
# win_compare_product.sh (haiku, 23 December 2026, for opus): the C and the text of a case translated on Windows against the Linux product of the
# acceptance of the same case (the j156 run). Prints the sizes, whether the C and the text are identical, the number of differing lines, and the first
# differing lines of each, with their line numbers.
# Usage: win_compare_product.sh <Linux product folder (WSL path)> <Windows product folder (WSL path)>
set -u
L=$1
W=$2
echo "Linux product: $L"
echo "Windows product: $W"
echo "sizes: lmx.c Linux $(stat -c %s "$L/lmx.c") Windows $(stat -c %s "$W/lmx.c"); lmx.lmx Linux $(stat -c %s "$L/lmx.lmx") Windows $(stat -c %s "$W/lmx.lmx")"
if cmp -s "$L/lmx.c" "$W/lmx.c"; then echo "lmx.c: identical"; else echo "lmx.c: differs, differing lines $(diff "$L/lmx.c" "$W/lmx.c" | grep -c '^[<>]')"; diff "$L/lmx.c" "$W/lmx.c" | head -n 8 | cut -c1-200; fi
if cmp -s "$L/lmx.lmx" "$W/lmx.lmx"; then echo "lmx.lmx: identical"; else echo "lmx.lmx: differs, differing lines $(diff "$L/lmx.lmx" "$W/lmx.lmx" | grep -c '^[<>]')"; diff "$L/lmx.lmx" "$W/lmx.lmx" | head -n 8 | cut -c1-200; fi
echo "(end)"
