#!/bin/bash
# Run the lead's speed probe (tests/dyn/k3n_probe.lm2 of the stage, gsp_check; PROBE names the source, default
# k3n_probe6.lm2 = four bodies with a line every 2000 calls) by `suite` on a runtime, under the machine lock: the probe
# file is copied into the stage, run, and removed with its generated unit files.
#   bash k5_probe.sh STAGE_DIR TOOL FE RT_DIR TAG
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
TMP=C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble
A=$TMP/k5-accept01
S=$1; TOOL=$2; FE=$3; RT=$4; TAG=$5
OUT=$A/$TAG
[ -e $OUT ] && { echo "$TAG exists"; exit 2; }
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "$TAG: lock taken at $(date '+%H:%M:%S')"
printf 'machine\tdyn/k3n_probe.lm2\t7\tnf\tgsp_check\n' > $S/tests/k5-probe.tsv
cp "$TMP/${PROBE:-k3n_probe6.lm2}" $S/tests/dyn/k3n_probe.lm2
cd $S
"$TOOL" 0 entry 0 -- suite $S/tests/k5-probe.tsv C:/Nyasha_Planet/LMX $S $CF/cold-candidate48/full48/g2/frontend "$FE" $RT/driver.o $OUT $RT/driver-observe.o > $A/$TAG.log 2>&1
RC=$?
rm -f $S/tests/k5-probe.tsv $S/tests/dyn/k3n_probe.lm2 $S/src/l2src/lmx_unit_gsp_check_k3n_probe.* $S/src/l2src/l2_unit_gsp_check_k3n_probe.*
rmdir $T/machine.lock.d
echo "suite exit $RC"
grep -E '^(SUITE|FAIL) ' $A/$TAG.log | cut -c1-220 | head
f=$OUT/k3n_probe-native/run-root0.log
[ -s "$f" ] && grep -E "half|ticks, names" "$f" | cut -c1-200
grep -n "error" $OUT/k3n_probe-machine/*.L2.log 2>/dev/null | cut -c1-300 | head -3
