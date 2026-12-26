#!/bin/bash
# run.sh (cloud-sonnet-3): builds and measures every pair programs/<name>.lm2 and programs/<name>.c, and the copies of the
# product's lmx.c with a place cut out (cut.sh).
#
#   bash dev/k3-work/cloud-sonnet-3/run.sh [name …]          (from anywhere; all pairs by default)
#
# TOOL=<lmx>     the translator; without it one is built from seed/linux by tools/build_from_seed.sh into $OUT/seed
# OUT=<folder>   the products and the figures; /tmp/cloud-sonnet-3 by default, never in git
# RUNS=<n>       timed runs of each binary, 7 by default; the runs of all binaries of a pair go in turn
# CC_LIST        compilers, "gcc clang" by default; both sides of a pair take the same compiler and -O2
# CUTS           the cuts (cut.sh), "budget storage budget+storage budget+restrict fields budget+cells stack
#                budget+storage+stack" by default;
#                CUTS= for none. A cut that leaves the C as it was, or as an earlier cut left it, is not built
# INSTR=0        no callgrind
# JOBS=<n>       builds and callgrind runs side by side, the number of processors by default. The timed runs go one by one,
#                after everything else: run it on a quiet machine
# All pairs take about four hours on four processors, most of it callgrind. numtext and sha256 as translated keep 1.3 to
# 3.3 GB each (and more under callgrind): below 32 GB of memory count them with JOBS=2.
#
# Figures: $OUT/figures.tsv, one line for a pair, a compiler and a variant (c, l2 as written, or the cut): seconds are CPU
# time (user + system), median, least and greatest of $RUNS; instructions are callgrind's; both ratios are to the C of the
# pair built by the same compiler; peak_kb is the greatest resident set of one more run (GNU time, `-` without it). A
# binary whose output or exit differs from the C's is said and left out: a wrong answer matters more than any speed.
set -u
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../.." && pwd)
OUT=${OUT:-/tmp/cloud-sonnet-3}
RUNS=${RUNS:-7}
CC_LIST=${CC_LIST:-gcc clang}
CUTS=${CUTS-budget storage budget+storage budget+restrict fields budget+cells stack budget+storage+stack}
INSTR=${INSTR:-1}
JOBS=${JOBS:-$(nproc)}
names=$*
[ -n "$names" ] || names=$(cd "$here/programs" && ls ./*.lm2 | sed 's|^\./||; s|\.lm2$||')
mkdir -p "$OUT"
if [ -z "${TOOL:-}" ]; then
    TOOL=$OUT/seed/2/lmx
    if [ ! -x "$TOOL" ]; then
        ( cd "$root" && CC="gcc -O1" sh tools/build_from_seed.sh seed/linux src "$OUT/seed" ) > "$OUT/seed.log" 2>&1 ||
            { echo "the translator was not built: $OUT/seed.log" >&2; exit 2; }
    fi
fi
[ -x "$TOOL" ] || { echo "no translator: $TOOL" >&2; exit 2; }

# the switches and libraries of a program with no targets in its recipe (tools/lmx_dev/target_row.sh), and -lm for both sides
L2FLAGS="-pthread -D_GNU_SOURCE"
L2LIBS="-latomic -lm"
[ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ] && L2LIBS="/usr/lib/x86_64-linux-gnu/libatomic.so.1 -lm"

# ---- translate, cut, and list what is to be built
: > "$OUT/builds"
bad=0
for name in $names; do
    d=$OUT/$name
    rm -rf "$d"; mkdir -p "$d/src" "$d/product"
    cp "$here/programs/$name.lm2" "$d/src/program.lm2"
    printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$d/src/recipe.lm2"
    if ! "$TOOL" "$d/src/recipe.lm2" "$d/src" "$d/src/program.lm2" "$d/product" > "$d/tool.log" 2>&1; then
        echo "$name: not translated: $d/tool.log"; bad=1; continue
    fi
    variants=l2
    cp "$d/product/lmx.c" "$d/l2.c"
    for how in $CUTS; do
        sh "$here/cut.sh" "$how" "$d/product/lmx.c" "$d/$how.c" || { bad=1; continue; }
        same=0
        for v in $variants; do cmp -s "$d/$how.c" "$d/$v.c" && same=1; done
        [ "$same" = 1 ] && rm -f "$d/$how.c" || variants="$variants $how"
    done
    echo "$variants" > "$d/variants"
    for cc in $CC_LIST; do
        command -v "$cc" > /dev/null || continue
        mkdir -p "$d/$cc"
        echo "$cc -O2 -o $d/$cc/c $here/programs/$name.c -lm > $d/$cc/c.log 2>&1" >> "$OUT/builds"
        for v in $variants; do
            cp "$d/product/lmx.lmx" "$d/$cc/$v.lmx"
            echo "$cc -O2 $L2FLAGS -o $d/$cc/$v $d/$v.c $L2LIBS > $d/$cc/$v.log 2>&1" >> "$OUT/builds"
        done
    done
done
tr '\n' '\0' < "$OUT/builds" | xargs -0 -r -P "$JOBS" -n 1 sh -c

# ---- the answers: every binary against the C of its compiler
: > "$OUT/counts"
for name in $names; do
    d=$OUT/$name
    [ -f "$d/variants" ] || continue
    for cc in $CC_LIST; do
        [ -d "$d/$cc" ] || continue
        [ -x "$d/$cc/c" ] || { echo "$name ($cc): the C did not compile: $d/$cc/c.log"; bad=1; continue; }
        "$d/$cc/c" > "$d/$cc/c.out"; ce=$?
        good=c
        for v in $(cat "$d/variants"); do
            [ -x "$d/$cc/$v" ] || { echo "$name ($cc, $v): the C of L2 did not compile: $d/$cc/$v.log"; bad=1; continue; }
            "$d/$cc/$v" > "$d/$cc/$v.out" 2> "$d/$cc/$v.err"; e=$?
            if [ "$e" != "$ce" ] || ! cmp -s "$d/$cc/c.out" "$d/$cc/$v.out"; then
                echo "$name ($cc, $v): WRONG ANSWER: C exit $ce, L2 exit $e"; head -3 "$d/$cc/c.out" "$d/$cc/$v.out" "$d/$cc/$v.err"; bad=1; continue
            fi
            good="$good $v"
        done
        echo "$good" > "$d/$cc/good"
        for v in $good; do echo "$d/$cc/$v" >> "$OUT/counts"; done
    done
done

# ---- instructions, side by side: a count does not depend on the neighbours
if [ "$INSTR" = 1 ] && command -v valgrind > /dev/null; then
    xargs -r -P "$JOBS" -I BIN sh -c 'valgrind --tool=callgrind --callgrind-out-file=BIN.callgrind BIN > /dev/null 2> BIN.callgrind.log' < "$OUT/counts"
fi

# ---- times, one run at a time
# CPU seconds of one run, user and system
cpu() {
    local t TIMEFORMAT='%3U %3S'
    t=$( { time "$1" > /dev/null 2> /dev/null; } 2>&1 )
    echo "$t" | awk '{printf "%.3f", $1 + $2}'
}
# median, least and greatest of the numbers given
spread() {
    printf '%s\n' "$@" | sort -g | awk '{v[NR] = $1} END {m = NR % 2 ? v[(NR + 1) / 2] : (v[NR / 2] + v[NR / 2 + 1]) / 2; printf "%.3f %.3f %.3f", m, v[1], v[NR]}'
}
peak() {
    [ -x /usr/bin/time ] || { echo -; return; }
    /usr/bin/time -f %M -o "$1.peak" "$1" > /dev/null 2> /dev/null
    tail -n 1 "$1.peak"
}
ratio() { awk -v a="$1" -v b="$2" 'BEGIN {if (b > 0) printf "%.2f", a / b; else print "-"}'; }
counted() {
    [ -f "$1.callgrind" ] && awk '/^(summary|totals):/ {n = $2; exit} END {print n + 0}' "$1.callgrind" || echo 0
}

figures=$OUT/figures.tsv
printf 'program\tcompiler\tvariant\tseconds\tleast\tgreatest\ttime_ratio\tinstructions\tinstr_ratio\tpeak_kb\n' > "$figures"
for name in $names; do
    d=$OUT/$name
    for cc in $CC_LIST; do
        [ -f "$d/$cc/good" ] || continue
        good=$(cat "$d/$cc/good")
        rm -f "$d/$cc"/*.times
        for _ in $(seq "$RUNS"); do
            for v in $good; do cpu "$d/$cc/$v" >> "$d/$cc/$v.times"; echo >> "$d/$cc/$v.times"; done
        done
        read -r cm clo chi <<< "$(spread $(cat "$d/$cc/c.times"))"
        ci=$(counted "$d/$cc/c")
        for v in $good; do
            read -r m lo hi <<< "$(spread $(cat "$d/$cc/$v.times"))"
            n=$(counted "$d/$cc/$v")
            printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$name" "$cc" "$v" "$m" "$lo" "$hi" "$(ratio "$m" "$cm")" "$n" "$(ratio "$n" "$ci")" "$(peak "$d/$cc/$v")" >> "$figures"
            tail -n 1 "$figures"
        done
    done
done
echo "figures: $figures"
exit $bad
