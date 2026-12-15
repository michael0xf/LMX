#!/bin/bash
# Only the tool of a set, rebuilt from the tree when nothing but tool sources changed (the kernel, the frontend and
# the graph producer stay those of the accepted set): the manifest of the tree by the accepted tool, written to
# selfbuild/inputs.sha256 and into the stage; verify repo and verify stage; build-self by the accepted tool, frontend
# and runtime under the machine lock. The stage is assembled before (d7_stage.py) with the changed files put in place.
#   bash tool_only.sh STAGE TAG ACC_DIR TOOL0 FE0 RT0_DIR
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
B=$CF/cold-candidate48/full48/g2/frontend
S=$1; TAG=$2; A=$3; T0=$4; FE0=$5; RT0=$6
PS="powershell -NoProfile -ExecutionPolicy Bypass -File $T/accept-tools/guarded_build.ps1"
mkdir -p $A
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
echo "lock taken $(date '+%H:%M:%S')"
cd $S || exit 2
"$T0" 0 entry 0 -- manifest $R/selfbuild/inputs.list $R/selfbuild $A/manifest.sha256 > $A/manifest.log 2>&1
echo "manifest exit $? | $(wc -l < $A/manifest.sha256) files, sha $(sha256sum $A/manifest.sha256 | cut -c1-8)"
cp $A/manifest.sha256 $R/selfbuild/inputs.sha256
cp $A/manifest.sha256 $S/inputs.sha256
"$T0" 0 entry 0 -- verify $A/manifest.sha256 $R/selfbuild > $A/verify-repo.log 2>&1
echo "verify repo exit $?"
"$T0" 0 entry 0 -- verify $A/manifest.sha256 $S > $A/verify-stage.log 2>&1
echo "verify stage exit $?"
$PS -Tool $T0 -Dir $S -Log $A/build-self.log -Out $A/build-self.guard -FloorMB 600 -ToolArgs "0 entry 0 -- build-self $R $S $B $FE0 $RT0/driver.o $TAG-tool01"
RC=$?
echo "build-self exit $RC | $(tail -n 1 $A/build-self.guard)"
rmdir $T/machine.lock.d
[ $RC = 0 ] || exit 1
echo "tool: $(sha256sum $S/$TAG-tool01/lmxtool-tool.exe | cut -c1-8) at $(date '+%H:%M:%S')"
