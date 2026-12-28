#!/bin/sh
# count_graph_inputs.sh FILE (haiku, 27 Dec 2026; opus: «kernel methods that take the graph»). Prints how many DEFINITIONS of the C carry the hidden
# input `KernelLmx * lm0_graph`: a line that begins with `static` and has that parameter, and does not end with `;` (a prototype does).
# The same function is inside generations_wsl.sh (graph_inputs). Read-only: prints one number.
[ -f "$1" ] || { echo "usage: sh count_graph_inputs.sh FILE.c" >&2; exit 2; }
grep -E '^static .*KernelLmx \* lm0_graph' "$1" | grep -v ';[[:space:]]*$' | wc -l | tr -d ' '
