#!/bin/sh
# copy step: read copies of the daily's files into the helper's folder; the daily folder and its run folder are only read
W=/tmp/k3-coder-daily.OAcKIA
R=/home/mtk/lmx-daily/20261224-111001
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/daily-fp
mkdir -p "$F/evidence/daily-run" "$F/evidence/laid1" "$F/evidence/laid2" "$F/harness/laid2" "$F/harness/laid3" || exit 2
cp "$W/laid1/lmx.c" "$F/evidence/laid1/lmx.c" || exit 2
cp "$W/laid1/lmx.build" "$F/evidence/laid1/lmx.build" || exit 2
cp "$W/laid2/lmx.c" "$F/evidence/laid2/lmx.c" || exit 2
cp "$W/laid2/lmx.build" "$F/evidence/laid2/lmx.build" || exit 2
cp "$W/laid2/lmx.lmx" "$F/harness/laid2/lmx.lmx" || exit 2
cp "$W/tree/tools/lmx_dev/target_row.sh" "$F/evidence/target_row.sh" || exit 2
cp "$R/page.md" "$R/gate.log" "$R/laid1.log" "$R/laid2.log" "$R/layout.log" "$R/generations.log" "$R/calls.log" "$R/clean.log" "$F/evidence/daily-run/" || exit 2
cp -r "$W/src" "$F/harness/src" || exit 2
echo "== copies are byte-identical to the daily's files (cmp prints nothing when equal)"
cmp "$W/laid1/lmx.c" "$F/evidence/laid1/lmx.c" && echo "laid1/lmx.c copy: same"
cmp "$W/laid2/lmx.c" "$F/evidence/laid2/lmx.c" && echo "laid2/lmx.c copy: same"
cmp "$W/laid2/lmx.lmx" "$F/harness/laid2/lmx.lmx" && echo "laid2/lmx.lmx copy: same"
cmp "$W/laid1/lmx.build" "$F/evidence/laid1/lmx.build" && echo "laid1/lmx.build copy: same"
cmp "$W/laid2/lmx.build" "$F/evidence/laid2/lmx.build" && echo "laid2/lmx.build copy: same"
echo "== sha256 of the copies"
sha256sum "$F/evidence/laid1/lmx.c" "$F/evidence/laid2/lmx.c" "$F/harness/laid2/lmx.lmx"
echo "== gate.log of the run"
cat "$R/gate.log" | cut -c1-300
echo "== laid1.log and laid2.log of the run (full)"
cat "$R/laid1.log" | cut -c1-300
echo "--"
cat "$R/laid2.log" | cut -c1-300
echo "== done"
