#!/bin/bash
# CODER-HELPER-S4-GROUPING-20261204-S4 — row 17 sub-shapes: index over a place base vs a call-result base.
set -u
G=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe
cd /home/mtk/grouping-cases || exit 1
cat > idx1.lm3 << 'EOF'
[]int: items [10 20 30]
Observed:
    int: value 0
    int: calls 0
fn: source () []int
    Observed\calls := Observed\calls + 1
    return: items
end: source
Trial:
    run:
        Observed\value := source()[1]
    end: run
end: Trial
EOF
cat > idx2.lm3 << 'EOF'
[]int: items [10 20 30]
Observed:
    int: value 0
Trial:
    run:
        Observed\value := -items[1]
    end: run
end: Trial
EOF
echo "--- idx1 (call result as index base):"
$G 0 entry 0 -- run idx1.lm3 1 'Trial\run' 2>&1 | grep -E "answered|value|checks,"
echo "--- idx2 (place base, unary minus over index):"
$G 0 entry 0 -- run idx2.lm3 1 'Trial\run' 2>&1 | grep -E "answered|value|Trial:|checks,"
