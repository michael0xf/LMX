#!/usr/bin/env bash
set -euo pipefail

root=C:/Nyasha_Planet/LMX
job=$root/build2/sol-scope-audit-6mQIUJ7R
tree=$job/tree-declaration-expression-release
label=$1
reference=$2
prior=$root/build2/opus-lw/stage-$reference
stage=$root/build2/opus-lw/stage-$label
logs=$root/build2/opus-lw/$label
base=$root/build2/codex_fix250generationchain01
lock=$base/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
bootstrap=$base/cold-candidate48/full48/g2/frontend
tool=$prior/opus-$reference-tool01/lmxtool-tool.exe
frontend=$prior/opus-$reference-feh01/l2trans.exe
runtime=$prior/opus-$reference-rt02
tag=opus-$label

cd "$root"
mkdir "$lock"
trap 'rmdir "$lock"' EXIT
mkdir "$logs"
python -I -B "$root/steps/handoff/coder-20261129/coder-tools-20261129/d7_stage.py" "$prior" "$stage" "$tree" \
  inputs.sha256 src/l2src/l2_graph_tool.lm2 > "$logs/stage.log"
"$tool" 0 entry 0 -- verify "$stage/inputs.sha256" "$stage" > "$logs/verify-stage.log"
tail -n 1 "$logs/verify-stage.log"
sha256sum "$tool" "$frontend" "$runtime/driver.o" "$runtime/driver-observe.o" > "$logs/reused-components.sha256"

cd "$stage"
if ! powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$root/dev/acceptance/guarded_build.ps1" \
  -Tool "$tool" -Dir "$stage" -Log "$logs/build-graph02.log" -Out "$logs/build-graph02.log.guard" -FloorMB 600 \
  -ToolArgs "0 entry 0 -- build-graph $root $stage $bootstrap $frontend $runtime $tag-graph02"; then
    tail -n 8 "$logs/build-graph02.log"
    exit 3
fi
tail -n 1 "$logs/build-graph02.log.guard"
sha256sum "$stage/$tag-graph02/graph_trans-prod.exe"
