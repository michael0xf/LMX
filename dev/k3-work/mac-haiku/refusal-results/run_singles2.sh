#!/bin/sh
# dev/k3-work/mac-haiku/refusal-results/run_singles2.sh (mac-haiku, 23 December 2026, for mac-numbers): the four conversions and the two
# controls of the values-first cases, each ALONE (the batches named no refusal for them), in one window job, on the same tool and sources
# as run_batches2.sh: build/mac-numbers/g/3/lmx with LMX_KERNEL3=build/mac-numbers/g/sources. Outputs: build/mac-haiku/refusal2/single_<stem>/
# and single_<stem>.say; summarize.py reads them. From the root of the checkout:
#   sh dev/k3-work/mac-haiku/refusal-results/run_singles2.sh        (queues one window job and waits for it)
set -u
ROOT=$(pwd)
T=$ROOT/build/mac-numbers/g/3/lmx
S=$ROOT/build/mac-numbers/g/sources
RUN=$ROOT/dev/k3-work/mac-numbers/lmx-dev/libraries/numbers/tests/run.sh
R=$ROOT/dev/k3-work/mac-haiku/decimal-type/refused
OUT=$ROOT/build/mac-haiku/refusal2
CASES="refused_assign_int NumbersRefusedAssignInt
refused_assign_literal NumbersRefusedAssignLiteral
refused_decl_decimal_int NumbersRefusedDeclDecimalInt
refused_decl_decimal_literal NumbersRefusedDeclDecimalLiteral
control_pointer NumbersRefusedControlPointer
control_return NumbersRefusedControlReturn"

if [ "${1:-}" = "inner" ]; then
    echo "$CASES" | while read -r stem module; do
        rm -rf "$OUT/single_$stem"
        LMX_KERNEL3="$S" sh "$RUN" "$R/$stem.lm2" "$module" "$OUT/single_$stem" "$T" > "$OUT/single_$stem.say" 2>&1
        echo "$stem: exit $?"
    done
    exit 0
fi

[ -x "$T" ] && [ -d "$S/kernel" ] || { echo "the tool or its sources are not there" >&2; exit 2; }
mkdir -p "$OUT" || exit 2
python3 -B "$ROOT/dev/k3-work/texts/window/window.py" run --jobs 1 --minutes 20 --mib 400 \
    "mac-haiku: the four conversions and two controls alone (values-first)" -- sh "$ROOT/dev/k3-work/mac-haiku/refusal-results/run_singles2.sh" inner > "$OUT/singles2.log" 2>&1
echo "window job exit $?; log: $OUT/singles2.log"
