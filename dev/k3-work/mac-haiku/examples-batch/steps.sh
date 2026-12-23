#!/bin/sh
# dev/k3-work/mac-haiku/examples-batch/steps.sh (examples batch, 23 December 2026): the steps of one window job for a batch. The first
# step is one attempt of the batch's driver (run_batch.sh; `-` for none); the second, the single runs of the programs the batch left
# for them (dev/k3-work/examples/run_examples.sh; its lines are appended to build/examples/rerun-batch/<label>/singles.out).
#   LMX_TOOL=<the tool folder, absolute> sh steps.sh <label> <attempt or -> [<name> ...]
set -u
LABEL=$1
ATTEMPT=$2
shift 2
ROOT=$(cd "$(dirname "$0")/../../../.." && pwd)
BASE=$ROOT/build/examples/rerun-batch/$LABEL
cd "$ROOT" || exit 2
if [ "$ATTEMPT" != "-" ]; then
    A=$BASE/a$ATTEMPT
    sh "$ROOT/dev/k3-work/mac-haiku/examples-batch/run_batch.sh" "$A/work" "$A/src" "DriverBatch${LABEL}_a$ATTEMPT.lm2" "DriverBatch${LABEL}\\run"
fi
if [ $# -gt 0 ]; then
    sh "$ROOT/dev/k3-work/examples/run_examples.sh" "$BASE/singles" "$@" >> "$BASE/singles.out" 2>&1
fi
echo "steps done"
