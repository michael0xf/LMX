#!/bin/sh
# The three debug cases of the row-2 place (the field of a group with a bare input, and the nested run called directly), on product 2 of the
# run92 generations (no R10 in it), the long way; each goes through the memory window with 5 minutes (short runs fit between long ones).
#   sh dev/k3-work/mac-haiku/leak222/debug/run_debug.sh
# Run from the root of the checkout. The programs are in this folder; the results are in build/mac-haiku/leak222/r10/dbg-NAME.log.
set -u
K=build/mac-haiku/block-l2/run92/kern
T=build/mac-haiku/block-l2/run92/gen/b/3/lmx
D=dev/k3-work/mac-haiku/leak222/debug
O=build/mac-haiku/leak222/r10
for n in field_plain field_with_input nested_direct; do
    if [ "$n" = nested_direct ]; then
        entry='PieceRow2\run'
    else
        entry='Probe\run'
    fi
    python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 5 --mib 400 "mac-haiku: debug $n" -- python3 -B dev/k3-work/mac-haiku/block-l2/run_case_long.py "$K" "$T" "$D/$n.lm2" "$entry" "$O/dbg-$n" > "$O/dbg-$n.log" 2>&1
    echo "$n: $(grep '^program exit' "$O/dbg-$n.log" | tail -n 1)"
done
