#!/bin/sh
# order926.sh (haiku, 27 Dec 2026): the order experiment for program 926 (order926.py). Two copies of the whole product's C, the calls of
# v0 in method C4 in the two orders, each built with gcc -O0 with the product's own switches and run with the input of one.sh (-3, both copies);
# the answers of calls 8 and 9 are printed. Folder: /tmp/k3-haiku-analysis/order926 (WSL). Run in the room (ROOM_WHO=haiku).
set -u
PROD=$(ls -d /tmp/k3-haiku-analysis/given926/926/a_folder*/product 2>/dev/null | head -n 1)
[ -n "$PROD" ] && [ -f "$PROD/lmx.c" ] || { echo "no product C under given926"; exit 2; }
OUT=/tmp/k3-haiku-analysis/order926
mkdir -p "$OUT" || exit 2
REPO=/mnt/c/Nyasha_Planet/LMX
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
. "$REPO/tools/lmx_dev/target_row.sh"
lmx_target "$PROD/lmx.build" "$ATOMIC"
OPT=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
python3 -I -B "$REPO/dev/k3-work/haiku/fuzz926/order926.py" "$PROD/lmx.c" "$OUT/left.c" "$OUT/right.c" || exit 3
for v in left right; do
    if ! gcc -O0 $OPT -o "$OUT/$v" "$OUT/$v.c" $LIBS > "$OUT/$v.cc" 2>&1; then
        echo "$v: gcc refused, see $OUT/$v.cc"
        continue
    fi
    cp "$PROD/lmx.lmx" "$OUT/$v.lmx"
    ( cd "$OUT" && echo -3 | timeout 120 "./$v" > "$OUT/$v.out" 2> "$OUT/$v.err" ); rc=$?
    echo "$v: exit $rc; calls 8 and 9: $(grep -E '^c (8|9) ' "$OUT/$v.out" | tr '\n' ' ')"
done
echo "expected (TinyCC and the interpreter): c 8 -1143293095, c 9 -1006155847; gcc -O0 of the product as it is: c 8 793367638, c 9 930504886"
echo "order926 done at $(date '+%H:%M:%S')"
