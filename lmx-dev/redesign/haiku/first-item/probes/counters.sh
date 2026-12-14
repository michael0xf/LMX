#!/usr/bin/env bash
# Counters of Fable's calls probe per commit: the translator output of calls.lm2 and measure_c.py on it.
# usage, from the repository root: bash lmx-dev/redesign/haiku/first-item/probes/counters.sh OUTDIR COMMIT...
# Each commit is exported (lmx-dev/bootstrap only) into OUTDIR/COMMIT; nothing in the repository changes.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
repo="$(pwd)"
out="$1"
shift
for c in "$@"; do
    d="$out/$c"
    rm -rf "$d"
    mkdir -p "$d"
    git archive --format=tar "$c" lmx-dev/bootstrap | tar -x -C "$d"
    cp "$repo/lmx-dev/review/fable-20261207/calls.lm2" "$d/calls.lm2"
    (
        cd "$d"
        python -B "$here/emit_abi.py" . calls.lm2 'Probe\caller\run' calls.c > emit.log 2>&1
        python -B "$repo/lmx-dev/review/fable-20261207/measure_c.py" calls.c > measure.txt 2>&1
    )
    echo "== $c"
    grep -E 'lm_find\(|lm_bound\(|get_\* calls|owner address|native_\* resolver|lm_gate_enter|by-name TYPE' "$d/measure.txt"
done
