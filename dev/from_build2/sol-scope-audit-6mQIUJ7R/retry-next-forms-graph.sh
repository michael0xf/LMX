#!/usr/bin/env bash
set -euo pipefail

root=C:/Nyasha_Planet/LMX
job=$root/build2/sol-scope-audit-6mQIUJ7R
original=$job/tree-next-forms-signed
overlay=$job/overlay-next-forms-graph-retry
tree=$job/tree-next-forms-graph-retry
stage=$job/stage-next-forms-graph-retry-runtime-headers
prior=$job/stage-next-expression-forms-components
base=$root/build2/codex_fix250generationchain01
lock=$base/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
frontend_label=sol-expression-operators-20261203-211259
frontend=$root/build2/opus-lw/stage-$frontend_label/opus-$frontend_label-feh01/l2trans.exe
log=$job/next-forms-graph-retry-runtime-headers.log
cd "$root"

mkdir "$lock"
trap 'rmdir "$lock"' EXIT
python -I -B "$root/steps/handoff/coder-20261129/coder-tools-20261129/d7_stage.py" "$prior" "$stage" "$tree" \
    inputs.sha256 src/l2src/l2_graph_build.lm2 > "$job/next-forms-graph-retry-runtime-headers-stage.log"
tool=$prior/next-forms-tool01/lmxtool-tool.exe
runtime=$prior/next-forms-rt01
"$tool" 0 entry 0 -- verify "$stage/inputs.sha256" "$stage" | tail -n 2
cd "$stage"
arguments="0 entry 0 -- build-graph $root $stage $base/cold-candidate48/full48/g2/frontend $frontend $runtime next-forms-graph02"
if ! powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$root/dev/acceptance/guarded_build.ps1" \
    -Tool "$tool" -Dir "$stage" -Log "$log" -Out "$log.guard" -FloorMB 600 -ToolArgs "$arguments"; then
    tail -n 7 "$log"
    exit 1
fi
tail -n 1 "$log.guard"
sha256sum "$stage/next-forms-graph02/graph_trans-prod.exe"
