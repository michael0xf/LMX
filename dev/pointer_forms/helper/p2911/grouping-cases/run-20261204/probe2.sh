#!/bin/bash
set -u
G=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe
cd /home/mtk/grouping-cases || exit 1
$G 0 entry 0 -- check idxA.lm3 2>&1 | head -2
echo "--- p0 of a minimal fn+call file:"
cat > idxB.lm3 << 'EOF'
fn: source () []int
    return: items
end: source
Trial:
    run:
        Observed\value := length(source())
    end: run
end: Trial
EOF
$G 0 entry 0 -- p0 idxB.lm3 nodes 2>&1 | head -25
echo "--- run idxB:"
$G 0 entry 0 -- run idxB.lm3 1 'Trial\run' 2>&1 | grep -E "answered|checks," | head -3
