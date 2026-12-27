#!/bin/sh
# msan_product.sh PRODUCT EXPECT OUT (haiku, 27 Dec 2026): MemorySanitizer of the whole product, with the night's clang (Ubuntu 14) and -fPIE -pie
# (the first analysis failed without them: "can not mmap the shadow memory"). The copy C answers are compared with EXPECT and the reports are printed.
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script> PRODUCT EXPECT OUT
set -u
P="${1:?usage: msan_product.sh PRODUCT EXPECT OUT}"
EXP="${2:?the expected answers}"
OUT="${3:?the folder}"
REPO=/mnt/c/Nyasha_Planet/LMX
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
CLANG=/home/mtk/.local/opt/lmx-clang14/clang
mkdir -p "$OUT" || exit 2
. "$REPO/tools/lmx_dev/target_row.sh"
lmx_target "$P/lmx.build" "$ATOMIC"
BASE=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
OPT=$(printf '%s' "$BASE" | sed 's/-O[0-3sg]//g')
echo "switches as the tool wrote them: $CFLAGS"
if ! $CLANG -O1 -g -fno-omit-frame-pointer -fsanitize=memory -fPIE -pie $OPT -o "$OUT/msan" "$P/lmx.c" $LIBS > "$OUT/msan.cc" 2>&1; then
    echo "msan refused by clang, see $OUT/msan.cc"
    exit 1
fi
cp "$P/lmx.lmx" "$OUT/msan.lmx"
( cd "$OUT" && echo -3 | timeout 900 ./msan > "$OUT/msan.out" 2> "$OUT/msan.err" ); rc=$?
echo "msan: exit $rc; $(awk 'NR == FNR { want[$1] = $2; next } $1 == "c" && ($2 in want) { n++; if ($3 == want[$2]) s++; else bad = bad " " $2 "=" $3 } END { printf "copy C right %d of %d; wrong:%s", s + 0, n + 0, bad }' "$EXP" "$OUT/msan.out")"
echo "--- MemorySanitizer reports (count, then the first 60 lines):"
grep -c 'WARNING: MemorySanitizer' "$OUT/msan.err"
grep -A 12 'WARNING: MemorySanitizer' "$OUT/msan.err" | head -n 60 | cut -c1-240
echo "msan done at $(date '+%H:%M:%S')"
