#!/bin/bash
# The manifest of the repository tree computed by the chain's tool, written to selfbuild/inputs.sha256; the changed
# files of the tree copied into the stage; verify repo and verify stage against it. The chain's products are not rebuilt.
#   bash d7_manifest.sh STAGE TAG ACC_DIR FILES    (FILES: stage-relative paths, space separated)
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=$CF/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121
R=C:/Nyasha_Planet/LMX
S=$1; TAG=$2; A=$3; shift 3
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
mkdir -p $A
while ! mkdir $T/machine.lock.d 2>/dev/null; do sleep 10; done
cd $S || exit 2
"$TOOL" 0 entry 0 -- manifest $R/selfbuild/inputs.list $R/selfbuild $A/manifest-final.sha256 > $A/manifest-final.log 2>&1
echo "manifest exit $? | $(wc -l < $A/manifest-final.sha256) files, sha $(sha256sum $A/manifest-final.sha256 | cut -c1-8); tree inputs.sha256 before $(sha256sum $R/selfbuild/inputs.sha256 | cut -c1-8)"
cp $A/manifest-final.sha256 $R/selfbuild/inputs.sha256
cp $A/manifest-final.sha256 $S/inputs.sha256
for f in "$@"; do cp $R/selfbuild/$f $S/$f; echo "put in stage: $f $(sha256sum $S/$f | cut -c1-12)"; done
"$TOOL" 0 entry 0 -- verify $A/manifest-final.sha256 $R/selfbuild > $A/verify-repo-final.log 2>&1
echo "verify repo exit $? | $(tail -n 1 $A/verify-repo-final.log | cut -c1-100)"
"$TOOL" 0 entry 0 -- verify $A/manifest-final.sha256 $S > $A/verify-stage-final.log 2>&1
echo "verify stage exit $? | $(tail -n 1 $A/verify-stage-final.log | cut -c1-100)"
echo "products: tool $(sha256sum $TOOL | cut -c1-8) frontend $(sha256sum $S/$TAG-feh01/l2trans.exe | cut -c1-8) runtime $(sha256sum $S/$TAG-rt02/driver.o | cut -c1-8) / $(sha256sum $S/$TAG-rt02/driver-observe.o | cut -c1-8) graph $(sha256sum $S/$TAG-graph02/graph_trans-prod.exe | cut -c1-8)"
rmdir $T/machine.lock.d
