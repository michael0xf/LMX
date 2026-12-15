#!/usr/bin/env bash
set -euo pipefail

root=C:/Nyasha_Planet/LMX
job=$root/build2/sol-scope-audit-6mQIUJ7R
tree=$job/tree-joined-actual-writes
prior=$job/stage-required-actual-writes-components
stage=$job/stage-joined-actual-writes-components
logs=$job/joined-actual-writes-component-logs
base=$root/build2/codex_fix250generationchain01
lock=$base/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
bootstrap=$base/cold-candidate48/full48/g2/frontend
label=sol-expression-updates-20261203-220505
frontend=$root/build2/opus-lw/stage-$label/opus-$label-feh01/l2trans.exe
tool=$prior/required-actual-writes-tool01/lmxtool-tool.exe

cd "$root"
mkdir "$lock"
trap 'rmdir "$lock"' EXIT
mkdir "$logs"
python -I -B "$root/steps/handoff/coder-20261129/coder-tools-20261129/d7_stage.py" "$prior" "$stage" "$tree" \
  inputs.sha256 src/l2src/lmx_graph_run.lm2 > "$logs/stage.log"
"$tool" 0 entry 0 -- verify "$stage/inputs.sha256" "$stage" > "$logs/stage-check.log"
tail -n 2 "$logs/stage-check.log"
cd "$stage"

run() {
    local command=$1
    shift
    local log=$logs/$command.log
    if ! powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$root/dev/acceptance/guarded_build.ps1" \
        -Tool "$tool" -Dir "$stage" -Log "$log" -Out "$log.guard" -FloorMB 600 -ToolArgs "$*"; then
        echo "Component failed: $command"
        tail -n 8 "$log"
        return 1
    fi
    tail -n 1 "$log.guard"
}

run runtime 0 entry 0 -- build-runtime "$root" "$stage" "$bootstrap" "$frontend" joined-actual-writes-rt01
run graph 0 entry 0 -- build-graph "$root" "$stage" "$bootstrap" "$frontend" "$stage/joined-actual-writes-rt01" joined-actual-writes-graph01
sha256sum "$stage/joined-actual-writes-graph01/graph_trans-prod.exe"
