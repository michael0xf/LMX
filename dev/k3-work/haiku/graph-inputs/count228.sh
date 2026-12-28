#!/bin/sh
# count228.sh (haiku, 28 Dec 2026; opus: «try it on /tmp/k3-coder-fast-j228c/generations/b/3/lmx.c, 48 expected by his count; tell me if yours is
# another and why»). Read-only in WSL: the definitions counted by the function of generations_wsl.sh (graph_inputs), the same count in the C of the
# standing tool, and the parts of the count that explain a difference: the lines with `lm0_graph`, the prototypes among them, and the definitions
# that are not `static`. Run through room_wsl_q.sh only.
J=/tmp/k3-coder-fast-j228c/generations/b/3/lmx.c
TOOL=/home/mtk/k3-tool/lmx.c
graph_inputs() { grep -E '^static .*KernelLmx \* lm0_graph' "$1" | grep -v ';[[:space:]]*$' | wc -l | tr -d ' '; }
echo "== 228 (generation 3 of j228c):"
if [ -f "$J" ]; then
    echo "definitions counted (the function of generations_wsl.sh): $(graph_inputs "$J")"
    echo "lines with lm0_graph in all: $(grep -c 'lm0_graph' "$J")"
    echo "  of them static lines with KernelLmx * lm0_graph: $(grep -cE '^static .*KernelLmx \* lm0_graph' "$J")"
    echo "  of them prototypes (end with ;): $(grep -E '^static .*KernelLmx \* lm0_graph' "$J" | grep -c ';[[:space:]]*$')"
    echo "  lm0_graph lines that are not static: $(grep 'lm0_graph' "$J" | grep -vc '^static ')"
    echo "  non-static lines of the form KernelLmx * lm0_graph (a definition without static): $(grep -vE '^static ' "$J" | grep -cE 'KernelLmx \* lm0_graph')"
    echo "  definitions with lm0_graph among the other parameters (not first): $(grep -E '^static .*KernelLmx \* lm0_graph' "$J" | grep -v ';[[:space:]]*$' | grep -cvE '^static [^(]*\(KernelLmx \* lm0_graph')"
else
    echo "no file: $J"
fi
echo "== the tool that stands (/home/mtk/k3-tool/lmx.c):"
if [ -f "$TOOL" ]; then
    echo "definitions counted: $(graph_inputs "$TOOL")"
else
    echo "no file: $TOOL"
fi
echo "== the C of j228c's own tool build, if there (its generation 2):"
G2=/tmp/k3-coder-fast-j228c/generations/b/2/lmx.c
[ -f "$G2" ] && echo "definitions counted: $(graph_inputs "$G2")" || echo "no file: $G2"
echo "count228 done"
