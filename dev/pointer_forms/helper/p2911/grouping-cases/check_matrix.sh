#!/bin/bash
# CODER-HELPER-S4-GROUPING-20261204-S4 — graph-check of the §4 matrix rows that have no receipt,
# on the Graph linux-s5-09 (three modes: interp, native, forced).
set -u
STAGE=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09
TOOL=$STAGE/opus-linux-s5-09-tool01/lmxtool-tool.exe
FE=$STAGE/opus-linux-s5-09-feh01/l2trans.exe
RT=$STAGE/opus-linux-s5-09-rt02
GRAPH=$STAGE/opus-linux-s5-09-graph02/graph_trans-prod.exe
REPO=/opt/apps/LMX
W=/home/mtk/grouping-cases
OUT=$W/check
EXP=$W/expected
mkdir -p "$OUT" "$EXP"
cd "$W" || exit 1

# ---------- expected AFTER bodies (values from the review doc §4; spelling from the captured print) ----------
cat > "$EXP/prec_subtract.txt" << 'EOF'
Observed:
    int: value 3
end: Observed
Trial:
    subtract: (:= (Observed \ value) ((8 - 3) - 2))
    shift_add: (:= (Observed \ value) (16 >> (1 + 1)))
    lt_eq: (:= (Observed \ value) ((2 < 3) = 1))
    bit_eq: (:= (Observed \ value) (1 & (2 = 0)))
    xor_and: (:= (Observed \ value) (4 ^ (1 & 3)))
    or_xor: (:= (Observed \ value) (1 | (2 ^ 3)))
    or_and: (:= (Observed \ value) (1 || (0 && 0)))
end: Trial
EOF
sed 's/int: value 3/int: value 4/' "$EXP/prec_subtract.txt" > "$EXP/prec_shift_add.txt"
sed 's/int: value 3/int: value 1/' "$EXP/prec_subtract.txt" > "$EXP/prec_lt_eq.txt"
sed 's/int: value 3/int: value 0/' "$EXP/prec_subtract.txt" > "$EXP/prec_bit_eq.txt"
sed 's/int: value 3/int: value 5/' "$EXP/prec_subtract.txt" > "$EXP/prec_xor_and.txt"
sed 's/int: value 3/int: value 1/' "$EXP/prec_subtract.txt" > "$EXP/prec_or_xor.txt"
sed 's/int: value 3/int: value 1/' "$EXP/prec_subtract.txt" > "$EXP/prec_or_and.txt"

cat > "$EXP/index_call_refused.txt" << 'EOF'
([]int: items [10 20 30])
Observed:
    int: value 0
    int: calls 0
end: Observed
fn: source () () int ((:= (Observed \ calls) ((Observed \ calls) + 1)) (return items))
Trial: (run (:= (Observed \ value) (- ((source) [] 1))))
EOF

awk '/GRAPH-AFTER-BEGIN/{f=1;next}/GRAPH-AFTER-END/{f=0}f' out/cap_syscompile_run_Probe_run.log > "$EXP/sys_probe.txt"
awk '/GRAPH-AFTER-BEGIN/{f=1;next}/GRAPH-AFTER-END/{f=0}f' out/cap_syscompile_run_Trial_run.log > "$EXP/sys_trial_refused.txt"
awk '/GRAPH-AFTER-BEGIN/{f=1;next}/GRAPH-AFTER-END/{f=0}f' out/cap_syscompile_run_PointerTrial_run.log > "$EXP/sys_pointer_trial_refused.txt"

run_check() { # NAME SOURCE EXPECTED_FILE EXPECTED_EXIT ANSWER ENTRY
  local name="$1" source="$2" exp="$3" exit_code="$4" answer="$5" entry="$6"
  echo "== graph-check $name"
  "$TOOL" 0 entry 0 -- graph-check "$REPO" "$STAGE" "$STAGE/opus-linux-s5-09-feh01" "$FE" "$RT" "$GRAPH" \
    "$OUT/$name" "$source" "$exp" "$exit_code" 1 "$answer" "$entry" 2>&1 | grep "GRAPH-CHECK"
}

# rows 7,8,10,11,12,13,14 — precedence matrix, doc expectation met in all three modes
run_check prec_subtract   "$W/precedence.lm3" "$EXP/prec_subtract.txt"   0 0 'Trial\subtract'
run_check prec_shift_add  "$W/precedence.lm3" "$EXP/prec_shift_add.txt"  0 0 'Trial\shift_add'
run_check prec_lt_eq      "$W/precedence.lm3" "$EXP/prec_lt_eq.txt"      0 0 'Trial\lt_eq'
run_check prec_bit_eq     "$W/precedence.lm3" "$EXP/prec_bit_eq.txt"     0 0 'Trial\bit_eq'
run_check prec_xor_and    "$W/precedence.lm3" "$EXP/prec_xor_and.txt"    0 0 'Trial\xor_and'
run_check prec_or_xor     "$W/precedence.lm3" "$EXP/prec_or_xor.txt"     0 0 'Trial\or_xor'
run_check prec_or_and     "$W/precedence.lm3" "$EXP/prec_or_and.txt"     0 0 'Trial\or_and'

# row 17 — doc expectation NOT met; the refusal recorded in all three modes (exit 1, unchanged state)
run_check index_call      "$W/index_call.lm3" "$EXP/index_call_refused.txt" 1 3 'Trial\run'

# row 3 — the builder refuses the whole graph (2) even for the independent entry
run_check incomplete_indep    "$W/incomplete.lm3" /dev/null 2 2 'Trial\independent'
run_check incomplete_numuse   "$W/incomplete.lm3" /dev/null 2 2 'Trial\numeric_use'

# section D — sys\compile: the accepted address contexts and the two refused compile probes
run_check sys_probe          "$W/sys-compile-arguments.lm3" "$EXP/sys_probe.txt" 0 0 'Probe\run'
run_check sys_pointer_probe  "$W/sys-compile-arguments.lm3" "$EXP/sys_probe.txt" 0 0 'PointerProbe\run'
run_check sys_trial          "$W/sys-compile-arguments.lm3" "$EXP/sys_trial_refused.txt" 1 3 'Trial\run'
run_check sys_pointer_trial  "$W/sys-compile-arguments.lm3" "$EXP/sys_pointer_trial_refused.txt" 1 3 'PointerTrial\run'
