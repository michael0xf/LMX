#!/bin/bash
# opus, 2026-11-29 (LMX-A4-WIDE-RECOVERY-20261129-02, LMX-A4-WIDE-SOURCES-IN-DEV-20261129-04): a copy of coder's script
# from steps/handoff/coder-20261129/coder-tools-20261129/, changed only in the paths of the removed infrastructure.
# The wide check of the stage border (G1/G2): whole source-built generations by the tool's own bootstrap, the variant
# A of Sol (CODER-G1G2-PROCEDURE-20261125-01-PRELIM). G0 (the accepted tool with the accepted frontend) builds G1;
# the tool of G1 with the frontend of G1 builds G2 -- `bootstrap quick`: every generation whole (runtime with the
# kernel's modules and headers, frontend, tool) and the smoke list on each. The fixed-point comparisons (the tool's
# same / exe-same and pe_mask_cmp.py) are g12_compare.sh; the unchanged full list and the graph set of the fixtures run
# on G2 separately (g12_full.sh): the full list holds known red rows and a generation of `bootstrap full` must pass it.
# The command runs under the memory watchdog; the machine lock is held from start to end.
# Usage: bash g12_generations.sh STAGE SMOKE_LIST ACC_DIR TOOL0 FE0
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
PS="powershell -NoProfile -ExecutionPolicy Bypass -File C:/Nyasha_Planet/LMX/dev/acceptance/guarded_build.ps1"
S=$1; SMOKE=$2; A=$3; T0=$4; FE0=$5; LABEL=selfhost
LOCK=$T/machine.lock.d
if [ ! -x "$T0" ] || [ ! -x "$FE0" ] || [ ! -d "$S/src" ] || [ ! -f "$SMOKE" ] || [ -e "$S/$LABEL" ]; then
  echo "G12-REFUSED: an argument is missing or the label exists in the stage"; exit 5
fi
if mkdir "$LOCK" 2>/dev/null; then echo "g12 generations $$, $(date '+%H:%M:%S')" > "$A.lock.txt"; else
  echo "G12-REFUSED: machine.lock.d exists (another producer holds the machine)"; exit 4
fi
mkdir -p $A
cd $S || exit 2
echo "bootstrap-quick start $(date '+%H:%M:%S')"
$PS -Tool $T0 -Dir $S -Log $A/bootstrap-quick.log -Out $A/bootstrap-quick.guard -FloorMB 600 -ToolArgs "0 entry 0 -- bootstrap quick $R $S $B $FE0 $LABEL $SMOKE"
RC=$?
rm -f "$A.lock.txt"
rmdir "$LOCK" 2>/dev/null
echo "bootstrap-quick exit $RC | $(tail -n 1 $A/bootstrap-quick.guard)"
grep -a -E '^(BOOTSTRAP|GENERATION|SUITE)' $A/bootstrap-quick.log | cut -c1-200
echo "G12-GENERATIONS exit $RC at $(date '+%H:%M:%S')"
exit $RC
