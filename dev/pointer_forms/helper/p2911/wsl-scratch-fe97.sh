#!/bin/bash
# helper, 6 Dec 2026. A scratch frontend for D-97 phase A (the Step 1 model): the stage copy
# with helper's three edited files in place, then build-frontend-host. Scratch only.
set -u
SRC=/opt/apps/LMX/build2/opus-lw/stage-linux-s5-25
TAG=opus-linux-s5-25
SEED=/opt/apps/LMX/build2/seed-build/seed-linux-cdb073d25c3e
R=/opt/apps/LMX
W=/opt/apps/LMX/build2/coder-probes/regstage97
S=$W/S
D=/mnt/c/Nyasha_Planet/LMX/build2/coder-probes
. "$SEED/seed.env" || exit 2
B=$LW_SEED_BASE
FE0=$LW_SEED_FE0
T2=$SRC/$TAG-tool01/lmxtool-tool.exe
rm -rf "$W"
mkdir -p "$S"
cp -a "$SRC/src" "$SRC/headers" "$SRC/tests" "$SRC/tools" "$S/"
cp -a "$SRC/inputs.sha256" "$SRC/inputs.list" "$S/" 2>/dev/null
cp -a "$SRC/$TAG-rt01" "$S/"
# helper's three edited files in place
cp "$D/d97c-patch/b/dev/leaf_writer/opus/l1/tree1c/src/l2src/l1_backend_emit.lm2" "$S/src/l2src/l1_backend_emit.lm2" || exit 3
cp "$D/d97a-patch/b/dev/pointer_forms/sonnet/src/l2src/l2_frontend_resolve.lm2" "$S/src/l2src/l2_frontend_resolve.lm2" 2>/dev/null || cp /mnt/c/Nyasha_Planet/LMX/build2/coder-probes/d97-patch/b/dev/pointer_forms/sonnet/src/l2src/l2_frontend_resolve.lm2 "$S/src/l2src/l2_frontend_resolve.lm2" || exit 3
cp "$D/d97e-patch/b/dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_graph.lm2" "$S/src/l2src/l2_frontend_graph.lm2" || exit 3
echo "the three files in place"
cd "$S" || exit 2
date '+frontend-host start %H:%M:%S'
"$T2" 0 entry 0 -- build-frontend-host "$R" "$S" "$B" "$FE0" "$SRC/$TAG-rt01" "$TAG-feh01" > "$W/feh01.log" 2>&1
rc=$?
date "+frontend-host exit $rc at %H:%M:%S"
tail -n 4 "$W/feh01.log" | cut -c1-200
grep -a -n "l2trans error" "$W/feh01.log" | head -n 6 | cut -c1-260
ls -la --time-style=+%H:%M "$S/$TAG-feh01/l2trans.exe" "$S/$TAG-feh01/l1trans.exe" 2>&1 | awk '{print $5, $6, $7, $8}'
[ $rc = 0 ] || exit $rc
echo "SCRATCH FRONTEND BUILT"
