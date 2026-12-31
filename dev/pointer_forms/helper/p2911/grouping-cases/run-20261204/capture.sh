#!/bin/bash
# CODER-HELPER-S4-GROUPING-20261204-S4 — capture runs on the Graph linux-s5-09.
# Working files stay under /home/mtk/grouping-cases; receipts are copied back to the repo dir.
set -u
G=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe
STAGE=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09
TOOL=$STAGE/opus-linux-s5-09-tool01/lmxtool-tool.exe
FE=$STAGE/opus-linux-s5-09-feh01/l2trans.exe
RT=$STAGE/opus-linux-s5-09-rt02
REPO=/opt/apps/LMX
W=/home/mtk/grouping-cases
OUT=$W/out
mkdir -p "$W" "$OUT"
cd "$W" || exit 1

# ---------- sources ----------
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

cat > index_call.lm3 << 'EOF'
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
        Observed\value := -source()[1]
    end: run
end: Trial
EOF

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

cp /mnt/c/Nyasha_Planet/LMX/steps/witnesses/expression-grouping-20261203/sys-compile-arguments.lm3 "$W/sys-compile-arguments.lm3"

# ---------- capture: direct runs (BEFORE/AFTER prints) ----------
for e in sub shift_add lt_eq bit_eq xor_and or_xor or_and; do
  "$G" 0 entry 0 -- run precedence.lm3 1 "Trial\\$e" > "$OUT/cap_precedence_$e.log" 2>&1
  echo "== precedence Trial\\$e exit=$?"
done
"$G" 0 entry 0 -- run index_call.lm3 1 "Trial\\run" > "$OUT/cap_index_call.log" 2>&1
echo "== index_call exit=$?"
for e in independent numeric_use; do
  "$G" 0 entry 0 -- run incomplete.lm3 1 "Trial\\$e" > "$OUT/cap_incomplete_$e.log" 2>&1
  echo "== incomplete Trial\\$e exit=$?"
done
"$G" 0 entry 0 -- check incomplete.lm3 > "$OUT/cap_incomplete_check.log" 2>&1
echo "== incomplete check exit=$?"

# ---------- capture: sys-compile phases ----------
"$G" 0 entry 0 -- p0 sys-compile-arguments.lm3 nodes > "$OUT/cap_syscompile_p0.log" 2>&1
echo "== syscompile p0 exit=$?"
"$G" 0 entry 0 -- check sys-compile-arguments.lm3 > "$OUT/cap_syscompile_check.log" 2>&1
echo "== syscompile check exit=$?"
for e in "Probe\\run" "PointerProbe\\run" "Trial\\run" "PointerTrial\\run"; do
  tag=$(echo "$e" | tr '\\\\' '_')
  "$G" 0 entry 0 -- run sys-compile-arguments.lm3 1 "$e" > "$OUT/cap_syscompile_run_$tag.log" 2>&1
  echo "== syscompile run $e exit=$?"
done
