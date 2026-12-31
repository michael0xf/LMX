#!/bin/bash
set -u
G=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe
cd /home/mtk/grouping-cases || exit 1
cat > precedence.lm3 << 'EOF'
Observed:
    int: value 0
Trial:
    sub:
        Observed\value := 8 - 3 - 2
    end: sub
    shift_add:
        Observed\value := 16 >> 1 + 1
    end: shift_add
    lt_eq:
        Observed\value := 2 < 3 = 1
    end: lt_eq
    bit_eq:
        Observed\value := 1 & 2 = 0
    end: bit_eq
    xor_and:
        Observed\value := 4 ^ 1 & 3
    end: xor_and
    or_xor:
        Observed\value := 1 | 2 ^ 3
    end: or_xor
    or_and:
        Observed\value := 1 || 0 && 0
    end: or_and
end: Trial
EOF
for e in sub shift_add lt_eq bit_eq xor_and or_xor or_and; do
  printf '== Trial\\%s: ' "$e"
  $G 0 entry 0 -- run precedence.lm3 1 "Trial\\$e" 2>&1 | awk '/GRAPH-AFTER-BEGIN/{f=1;next}/GRAPH-AFTER-END/{f=0}f&&/value/{print "AFTER " $0} /^graph: run answered/{print "ANSWER " $0} /checks, 0 roots/{print "DRIVER " $0}' | tr '\n' ' '
  echo
done
