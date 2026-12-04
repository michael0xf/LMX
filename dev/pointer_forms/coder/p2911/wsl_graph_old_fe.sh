#!/bin/bash
# coder, 4 December 2026. Build the Graph tool of a candidate stage with ANOTHER frontend for the parser modules:
# the parser sources of the candidate (new P0) translated by the accepted frontend, linked with the candidate's own
# runtime. It gives a graph_trans-prod.exe whose `-- p0` answers with the NEW parser -- the way to see the tree the
# new parser makes before the candidate's own frontend can translate the parser's source (linux-str03).
#   bash wsl_graph_old_fe.sh LABEL FRONTEND_LABEL NEW_TAG
# The stage stage-LABEL must hold opus-LABEL-rt02 and opus-LABEL-tool01; the output goes to opus-NEW_TAG (it must not
# exist). Under the machine lock and the memory guard, like a recipe of lw_build.sh. Nothing else is changed.
set -u
REPO=/opt/apps/LMX
LABEL=$1
FE_LABEL=$2
TAGNEW=$3
. /opt/apps/LMX/build2/seed-build/seed-linux-07ca67a80e5d/seed.env
LOCK=$REPO/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
S=$REPO/build2/opus-lw/stage-$LABEL
FE_BUNDLE_SRC=$REPO/build2/opus-lw/stage-$FE_LABEL/opus-$FE_LABEL-feh01
# The recipe reads the frontend's companion (the backend bundle) next to the executable it is given, inside the
# stage: the bundle of the other stage is copied into this stage under its own tag.
FE_BUNDLE=$S/opus-$LABEL-feold
FE=$FE_BUNDLE/l2trans.exe
TOOL=$S/opus-$LABEL-tool01/lmxtool-tool.exe
if [ ! -d "$S/opus-$LABEL-rt02" ] || [ ! -x "$FE_BUNDLE_SRC/l2trans.exe" ] || [ ! -x "$TOOL" ] || [ -e "$S/opus-$TAGNEW" ]
then
  echo "PRECONDITION FAILED: stage, runtime, tool, frontend or the output tag"
  exit 2
fi
if [ ! -e "$FE_BUNDLE" ]
then
  cp -r "$FE_BUNDLE_SRC" "$FE_BUNDLE" || exit 2
fi
mkdir "$LOCK" 2>/dev/null || { echo "LOCK HELD: another producer holds the machine"; exit 3; }
trap 'rmdir "$LOCK" 2>/dev/null' EXIT
cd "$S" || exit 2
LOG=$REPO/build2/coder-probes/graph-$TAGNEW.log
echo "stage $S | frontend $FE | headers $LW_SEED_B"
# As lw_build.sh, the runtime and the output are absolute paths inside the stage.
bash "$REPO/dev/acceptance/guarded_build.sh" -Tool "$TOOL" -Dir "$S" -Log "$LOG" -Out "$LOG.guard" -FloorMB 600 \
  -ToolArgs "0 entry 0 -- build-graph $REPO $S $LW_SEED_B $FE $S/opus-$LABEL-rt02 $S/opus-$TAGNEW"
rc=$?
echo "build-graph rc $rc | $(tail -n 1 "$LOG.guard" 2>/dev/null)"
if [ -e "$S/opus-$TAGNEW/graph_trans-prod.exe" ]
then
  sha256sum "$S/opus-$TAGNEW/graph_trans-prod.exe" | cut -c1-16
else
  grep -a -E "error|FAIL" "$LOG" | head -n 6 | cut -c1-220
fi
exit $rc
