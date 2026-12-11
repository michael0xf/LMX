#!/bin/bash
set -u
G=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe
cd /home/mtk/grouping-cases || exit 1
echo "--- full diagnostic of incomplete.lm3:"
$G 0 entry 0 -- check incomplete.lm3 2>&1 | head -8
cat > s1only.lm3 << 'EOF'
S1: 3 +
S2: 5
Observed:
    int: value 0
Trial:
    independent:
        Observed\value := 42
    end: independent
end: Trial
EOF
echo "--- s1only check:"
$G 0 entry 0 -- check s1only.lm3 2>&1 | head -5
echo "--- s1only p0:"
$G 0 entry 0 -- p0 s1only.lm3 nodes 2>&1 | head -14
