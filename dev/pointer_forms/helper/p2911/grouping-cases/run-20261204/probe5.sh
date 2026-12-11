#!/bin/bash
set -u
G=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe
cd /home/mtk/grouping-cases || exit 1
cat > incomplete.lm3 << 'EOF'
S1: 3 +
S2: 5
Observed:
    int: value 0
Trial:
    independent:
        Observed\value := 42
    end: independent
    numeric_use:
        Observed\value := 1 + 2 + S1 S2 + 4
    end: numeric_use
end: Trial
EOF
echo "--- check:"; $G 0 entry 0 -- check incomplete.lm3 2>&1 | head -3
echo "--- independent:"; $G 0 entry 0 -- run incomplete.lm3 1 'Trial\independent' 2>&1 | grep -E "answered|value|checks," | head -4
echo "--- numeric_use:"; $G 0 entry 0 -- run incomplete.lm3 1 'Trial\numeric_use' 2>&1 | grep -E "answered|value|numeric_use:|checks," | head -5
