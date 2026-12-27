#!/bin/sh
# analyze_product.sh PRODUCT EXPECT OUT (haiku, 27 Dec 2026): a product folder of the tool (lmx.c, lmx.build, lmx.lmx) built in variants.
# Each variant runs with the input of one.sh (-3: both copies answer) and its copy C answers are compared with EXPECT (lines: call expected).
# Variants: gc_pragma (the gc road as one.sh builds it: -O0, the program's methods by a pragma at O1); gcc_O1 (the whole product at -O1);
# gcc_O1_wrapv (signed overflow defined as wrap); gcc_O1_noalias (-fno-strict-aliasing); gcc_O0; ubsan (-O1 -fsanitize=undefined: every
# undefined operation reported with its line of C); warnings (gcc -O1 -Wall -Wextra); msan (clang -O1 -fsanitize=memory: every read of an unset value).
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script> PRODUCT EXPECT OUT
set -u
P="${1:?usage: analyze_product.sh PRODUCT EXPECT OUT}"
EXP="${2:?the expected answers}"
OUT="${3:?the folder}"
REPO=/mnt/c/Nyasha_Planet/LMX
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1
mkdir -p "$OUT" || exit 2
. "$REPO/tools/lmx_dev/target_row.sh"
lmx_target "$P/lmx.build" "$ATOMIC"
BASE=$(printf '%s' "$CFLAGS" | sed 's/ -Werror//g')
OPT=$(printf '%s' "$BASE" | sed 's/-O[0-3sg]//g')
echo "switches as the tool wrote them: $CFLAGS"
echo "libraries: $LIBS"
check_c() {
    awk 'NR == FNR { want[$1] = $2; next } $1 == "c" && ($2 in want) { n++; if ($3 == want[$2]) s++; else bad = bad " " $2 "=" $3 } END { printf "copy C right %d of %d; wrong:%s", s + 0, n + 0, bad }' "$EXP" "$1"
}
build() { # <name> <compiler> <switches, with the O level>
    name=$1; cc=$2; extra=$3
    if ! $cc $extra $OPT -o "$OUT/$name" "$P/lmx.c" $LIBS > "$OUT/$name.cc" 2>&1; then
        echo "$name: refused by $cc, see $OUT/$name.cc"
        return 1
    fi
    cp "$P/lmx.lmx" "$OUT/$name.lmx"
    return 0
}
build_pragma() {
    awk '!done && /^ ?static .*l_lm_program__[A-Za-z0-9_]*\(.*\)$/ { print "#pragma GCC optimize (\"O1\")"; done = 1 } { print }' "$P/lmx.c" > "$OUT/lmxg.c"
    if ! gcc -O0 $OPT -o "$OUT/gc_pragma" "$OUT/lmxg.c" $LIBS > "$OUT/gc_pragma.cc" 2>&1; then
        echo "gc_pragma: refused by gcc, see $OUT/gc_pragma.cc"
        return 1
    fi
    cp "$P/lmx.lmx" "$OUT/gc_pragma.lmx"
    return 0
}
run() { # <name>
    name=$1
    ( cd "$OUT" && echo -3 | timeout 120 "./$name" > "$OUT/$name.out" 2> "$OUT/$name.err" ); rc=$?
    echo "$name: exit $rc; $(check_c "$OUT/$name.out")"
}
build_pragma && run gc_pragma
build gcc_O1 gcc "-O1" && run gcc_O1
build gcc_O1_wrapv gcc "-O1 -fwrapv" && run gcc_O1_wrapv
build gcc_O1_noalias gcc "-O1 -fno-strict-aliasing" && run gcc_O1_noalias
build gcc_O0 gcc "-O0" && run gcc_O0
build ubsan gcc "-O1 -g -fsanitize=undefined" && run ubsan
echo "--- undefined operations reported by UBSan (count, then the first 60):"
grep -c 'runtime error' "$OUT/ubsan.err"
grep 'runtime error' "$OUT/ubsan.err" | head -n 60 | cut -c1-240
echo "--- warnings of gcc -O1 -Wall -Wextra (count, then the first 30):"
gcc -O1 -Wall -Wextra $OPT -c "$P/lmx.c" -o "$OUT/warn.o" > "$OUT/warn.txt" 2>&1
grep -c 'warning:' "$OUT/warn.txt"
grep 'warning:' "$OUT/warn.txt" | head -n 30 | cut -c1-240
build msan /home/mtk/.local/opt/lmx-clang14/clang "-O1 -g -fno-omit-frame-pointer -fsanitize=memory" && run msan
echo "--- MemorySanitizer reports (the first 40 lines):"
head -n 40 "$OUT/msan.err" | cut -c1-240
echo "analyze_product done at $(date '+%H:%M:%S')"
