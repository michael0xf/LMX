#!/bin/bash
set -euo pipefail
root=C:/Nyasha_Planet/LMX
job=$root/build2/sol-scope-audit-6mQIUJ7R
tree=$job/tree-required-actual-writes
stage=$job/stage-required-actual-writes-components
logs=$job/required-actual-writes-component-logs
base=$root/build2/codex_fix250generationchain01
lock=$base/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/machine.lock.d
bootstrap=$base/cold-candidate48/full48/g2/frontend
seed=$root/build2/opus-s3/stage-s3-01
seed_tool=$seed/opus-s301-tool01/lmxtool-tool.exe
seed_runtime=$root/build2/opus-s2/stage-s2k04/opus-s2k04-rt02
pinned_name=sol-expression-updates-20261203-220505
pinned=$root/build2/opus-lw/stage-$pinned_name/opus-$pinned_name
frontend=$pinned-feh01/l2trans.exe
cd "$root"
mkdir "$lock"
trap 'rmdir "$lock"' EXIT
mkdir "$logs"
mapfile -t paths < <(cd "$tree" && find . -type f | sed 's#^./##' | LC_ALL=C sort)
python -I -B "$root/steps/handoff/coder-20261129/coder-tools-20261129/d7_stage.py" "$seed" "$stage" "$tree" "${paths[@]}" > "$logs/stage.log"
"$seed_tool" 0 entry 0 -- verify "$stage/inputs.sha256" "$stage" > "$logs/stage-check.log"
tail -n 2 "$logs/stage-check.log"
cd "$stage"

step() {
    local tool=$1
    local phase=$2
    shift 2
    local arguments="$*"
    local log=$logs/$phase.log
    if ! powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$root/dev/acceptance/guarded_build.ps1" \
        -Tool "$tool" -Dir "$stage" -Log "$log" -Out "$log.guard" -FloorMB 600 -ToolArgs "$arguments"; then
        echo "Component failed: $phase"
        tail -n 12 "$log"
        tail -n 8 "$log.err"
        return 1
    fi
    echo "$phase | $(tail -n 1 "$log.guard")"
}

step "$seed_tool" build-self 0 entry 0 -- build-self "$root" "$stage" "$bootstrap" "$frontend" "$seed_runtime/driver.o" required-actual-writes-tool01
tool=$stage/required-actual-writes-tool01/lmxtool-tool.exe
step "$tool" build-runtime 0 entry 0 -- build-runtime "$root" "$stage" "$bootstrap" "$frontend" required-actual-writes-rt01
runtime=$stage/required-actual-writes-rt01
step "$tool" build-graph 0 entry 0 -- build-graph "$root" "$stage" "$bootstrap" "$frontend" "$runtime" required-actual-writes-graph01
sha256sum "$stage/required-actual-writes-graph01/graph_trans-prod.exe"

