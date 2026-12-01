#!/bin/bash
# Run the lead's probe (tests/dyn/k3n_probe.lm2 of the stage, gsp_check) by `suite` on a runtime: the probe file is
# copied into the stage, run, and removed with its generated unit files.
#   bash k3n_probe.sh STAGE_DIR TOOL TOOL_FE RT_DIR TAG
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
A=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/k3n-accept01
S=$1; TOOL=$2; FE=$3; RT=$4; TAG=$5
OUT=$A/$TAG
if ! mkdir $T/machine.lock.d 2>/dev/null; then echo "LOCKED"; exit 4; fi
printf 'machine\tdyn/k3n_probe.lm2\t7\tnf\tgsp_check\n' > $S/tests/k3n-probe.tsv
cp "$A/${PROBE:-k3n_probe.lm2}" $S/tests/dyn/k3n_probe.lm2
rm -rf $OUT
cd $S
"$TOOL" 0 entry 0 -- suite $S/tests/k3n-probe.tsv C:/Nyasha_Planet/LMX $S $CF/cold-candidate48/full48/g2/frontend "$FE" $RT/driver.o $OUT $RT/driver-observe.o > $A/$TAG.log 2>&1
RC=$?
rm -f $S/tests/k3n-probe.tsv $S/tests/dyn/k3n_probe.lm2 $S/src/l2src/lmx_unit_gsp_check_k3n_probe.* $S/src/l2src/l2_unit_gsp_check_k3n_probe.*
rmdir $T/machine.lock.d
echo "suite exit $RC"
grep -E '^(SUITE|PASS|FAIL) |l2trans' $A/$TAG.log | cut -c1-220 | head
for v in native forced; do f=$OUT/k3n_probe-$v/run-root0.log; [ -s "$f" ] && { echo "--- $v"; grep -E "start:|interface|call |half" "$f"; }; done
