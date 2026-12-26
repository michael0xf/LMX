#!/bin/sh
# The three R10 rows and the two letter meters, one by one through the case runner (the long way, run_case_long.py) on product 2 of a
# generation (the tool), each through the memory window. Each row must print `program exit: 0` (0 = every case of it is right); the meter
# prints the same, its peak memory is read by hand with /usr/bin/time -l on the case's binary (see the log for its folder).
#   sh dev/k3-work/mac-haiku/leak222/check_r10.sh KERNEL TOOL OUTPREFIX
# Run from the root of the checkout. KERNEL is a kernel-3 folder (its tests take the case), TOOL is product 2, OUTPREFIX a path prefix.
set -u
[ "$#" = 3 ] || { echo "usage: sh $0 KERNEL TOOL OUTPREFIX" >&2; exit 2; }
K=$1
T=$2
O=$3
D=dev/k3-work/mac-haiku
R=$D/leak222

case_run() {
    name=$1
    src=$2
    entry=$3
    python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes ${MIN:-5} --mib 400 "mac-haiku: R10 check $name" -- python3 -B "$D/block-l2/run_case_long.py" "$K" "$T" "$src" "$entry" "$O-$name" > "$O-$name.log" 2>&1
    echo "$name: $(grep -E '^program exit' "$O-$name.log" | tail -n 1)"
}

case_run row1 "$R/rows/r10_row1_piece_twice.lm2" 'PieceRow1\run'
case_run row2 "$R/rows/r10_row2_inner_run.lm2" 'PieceRow2\run'
case_run row3 "$R/rows/r10_row3_every_exit.lm2" 'PieceRow3\run'
case_run meter200 "$R/meter/meter_200.lm2" 'PieceMeter\run'
case_run meter2000 "$R/meter/meter_2000.lm2" 'PieceMeter\run'
