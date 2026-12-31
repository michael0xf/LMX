#!/bin/bash
set -u
G=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe
cd /home/mtk/grouping-cases || exit 1
cat > syscheck_vs_compile.lm3 << 'EOF'
Case:
    keep:
        int: marker 17
        Observed\called := 1
    end: keep
end: Case
Observed:
    @: issues ()
    int: count 0
Trial:
    run:
        Observed\issues := sys\check(@Case\keep)
        Observed\count := length(Observed\issues)
    end: run
end: Trial
EOF
echo "--- sys\\check run (contrast):"
$G 0 entry 0 -- run syscheck_vs_compile.lm3 1 'Trial\run' 2>&1 | grep -E "answered|count|issues|checks,"
echo "--- bad member sys\\nosuch:"
sed 's/sys\\check(@Case\\keep)/sys\\nosuch(@Case\\keep)/' syscheck_vs_compile.lm3 > sysbad.lm3
$G 0 entry 0 -- run sysbad.lm3 1 'Trial\run' 2>&1 | grep -E "answered|checks," | head -3
