#!/bin/sh
# dev/k3-work/mac-haiku/refusal-results/run_batches2.sh (mac-haiku, 23 December 2026, for mac-numbers): the refusal cases after the
# values-first rewrite, run on mac-numbers' tool build/mac-numbers/g/3/lmx with its own sources build/mac-numbers/g/sources (the same
# build; LMX_KERNEL3 names the sources, as mac-numbers' run.sh takes them). One window job at a time; each run's output goes to
# build/mac-haiku/refusal2/<name>.say, the outputs are removed by hand after they are read.
#   sh dev/k3-work/mac-haiku/refusal-results/run_batches2.sh check      (the check batch and its three single runs)
#   sh dev/k3-work/mac-haiku/refusal-results/run_batches2.sh batches    (the three batches of the other 52 programs)
set -u
ROOT=$(pwd)
T=$ROOT/build/mac-numbers/g/3/lmx
S=$ROOT/build/mac-numbers/g/sources
RUN=$ROOT/dev/k3-work/mac-numbers/lmx-dev/libraries/numbers/tests/run.sh
W=$ROOT/dev/k3-work/mac-haiku/refusal-results/batches2
R=$ROOT/dev/k3-work/mac-haiku/decimal-type/refused
OUT=$ROOT/build/mac-haiku/refusal2
[ -x "$T" ] && [ -d "$S/kernel" ] || { echo "the tool or its sources are not there" >&2; exit 2; }
mkdir -p "$OUT" || exit 2

job() {  # <label> <test file> <module> <output name>
    rm -rf "$OUT/$4"
    python3 -B "$ROOT/dev/k3-work/texts/window/window.py" run --jobs 1 --minutes 5 --mib 300 "mac-haiku: refusal2 $1" -- \
        env LMX_KERNEL3="$S" sh "$RUN" "$2" "$3" "$OUT/$4" "$T" > "$OUT/$4.say" 2>&1
    echo "$1: window exit $?"
}

case "${1:-}" in
check)
    job check "$W/check.lm2" DriverRefusalCheck check_batch
    job single_refused_add "$R/refused_add.lm2" NumbersRefusedAdd single_refused_add
    job single_control_assign "$R/control_assign.lm2" NumbersRefusedControlAssign single_control_assign
    job single_refused_if_decimal "$R/refused_if_decimal.lm2" NumbersRefusedIfDecimal single_refused_if_decimal
    ;;
batches)
    job batch1 "$W/batch1.lm2" DriverRefusal1 batch1
    job batch2 "$W/batch2.lm2" DriverRefusal2 batch2
    job batch3 "$W/batch3.lm2" DriverRefusal3 batch3
    ;;
*)
    echo "usage: run_batches2.sh check|batches" >&2
    exit 2
    ;;
esac
echo done
