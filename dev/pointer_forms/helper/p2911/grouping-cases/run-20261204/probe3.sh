#!/bin/bash
set -u
G=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe
cd /home/mtk/grouping-cases || exit 1
cat > idxC.lm3 << 'EOF'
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
        source()
        Observed\value := 5
    end: run
end: Trial
EOF
echo "--- idxC (call as statement):"
$G 0 entry 0 -- run idxC.lm3 1 'Trial\run' 2>&1 | grep -E "answered|value|calls|checks,"
cat > idxD.lm3 << 'EOF'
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
        Observed\value := length(items)
        Observed\calls := 7
    end: run
end: Trial
EOF
echo "--- idxD (length of the root array):"
$G 0 entry 0 -- run idxD.lm3 1 'Trial\run' 2>&1 | grep -E "answered|value|calls|checks,"
