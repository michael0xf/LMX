#!/bin/sh
# analyze926.sh FOLDER (haiku, 27 Dec 2026): the reduced program of a reduce926 run, FOLDER/final/0/product (lmx.c, lmx.build, lmx.lmx),
# built in variants, each run with the input of one.sh (-3: both copies answer) and its copy C answers compared with FOLDER/reduced.expect.
# Variants: gcc -O1 (the whole product at O1); -O1 -fwrapv (signed overflow is defined as wrap); -O1 -fno-strict-aliasing; -O0;
# -O1 -fsanitize=undefined (every undefined operation reported with its line of C); warnings of gcc -O1 -Wall -Wextra;
# clang -O1 -fsanitize=memory (MemorySanitizer, the night's clang, every read of an unset value reported).
# Folder: FOLDER/analysis. Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script> <FOLDER>
set -u
F="${1:?usage: analyze926.sh FOLDER}"
P="$F/final/0/product"
REPO=/mnt/c/Nyasha_Planet/LMX
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
OUT="$F/analysis"
mkdir -p "$OUT" || exit 2
. "$REPO/tools/lmx_dev/target_row.sh"
lmx_target "$P/lmx.build" "$ATOMIC"
BASE=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
OPT=$(printf '%s' "$BASE" | sed 's/-O[0-3sg]//g')
echo "switches as the tool wrote them: $CFLAGS"
echo "libraries: $LIBS"
check_c() { # the answers of the copy C in $1, against the expected answers of the reduced program
    awk 'NR == FNR { want[$1] = $2; next } $1 == "c" && ($2 in want) { n++; if ($3 == want[$2]) s++; else bad = bad " " $2 "=" $3 } END { printf "copy C right %d of %d; wrong:%s", s + 0, n + 0, bad }' "$F/reduced.expect" "$1"
}
build() { # <name> <compiler> <switches with the O level>
    name=$1; cc=$2; extra=$3
    if ! $cc $extra $OPT -o "$OUT/$name" "$P/lmx.c" $LIBS > "$OUT/$name.cc" 2>&1; then
        echo "$name: refused by $cc, see $OUT/$name.cc"
        return 1
    fi
    cp "$P/lmx.lmx" "$OUT/$name.lmx"
    return 0
}
run() { # <name>
    name=$1
    ( cd "$OUT" && echo -3 | timeout 120 "./$name" > "$OUT/$name.out" 2> "$OUT/$name.err" ); rc=$?
    echo "$name: exit $rc; $(check_c "$OUT/$name.out")"
}
build gcc_O1 gcc "-O1" && run gcc_O1
build gcc_O1_wrapv gcc "-O1 -fwrapv" && run gcc_O1_wrapv
build gcc_O1_noalias gcc "-O1 -fno-strict-aliasing" && run gcc_O1_noalias
build gcc_O0 gcc "-O0" && run gcc_O0
build gcc_O1_ubsan gcc "-O1 -g -fsanitize=undefined" && run gcc_O1_ubsan
echo "--- undefined operations reported by UBSan (the first 40 lines of the reports):"
grep 'runtime error' "$OUT/gcc_O1_ubsan.err" | head -n 40 | cut -c1-240
echo "--- warnings of gcc -O1 -Wall -Wextra (count and the first 30):"
gcc -O1 -Wall -Wextra $OPT -c "$P/lmx.c" -o "$OUT/warn.o" > "$OUT/warn.txt" 2>&1
echo "warnings: $(grep -c 'warning:' "$OUT/warn.txt")"
grep 'warning:' "$OUT/warn.txt" | head -n 30 | cut -c1-240
build clang_O1_msan /home/mtk/.local/opt/lmx-clang14/clang "-O1 -g -fno-omit-frame-pointer -fsanitize=memory" && run clang_O1_msan
echo "--- MemorySanitizer reports (the first 20 lines):"
head -n 20 "$OUT/clang_O1_msan.err" | cut -c1-240
echo "analyze926 done at $(date '+%H:%M:%S')"
