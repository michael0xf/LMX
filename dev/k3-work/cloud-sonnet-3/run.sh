#!/bin/bash
# run.sh (cloud-sonnet-3): builds and measures every pair programs/<name>.lm2 and programs/<name>.c.
#
#   bash dev/k3-work/cloud-sonnet-3/run.sh [name …]          (from anywhere; all pairs by default)
#
# TOOL=<lmx>     the translator; without it one is built from seed/linux by tools/build_from_seed.sh into $OUT/seed
# OUT=<folder>   the products and the figures; /tmp/cloud-sonnet-3 by default, never in git
# RUNS=<n>       timed runs of each binary, 7 by default; the runs of the four binaries of a pair go in turn
# CC_LIST        compilers, "gcc clang" by default; both sides of a pair take the same compiler and -O2
# INSTR=0        no callgrind (instructions are counted by valgrind --tool=callgrind, one run of each binary)
#
# Figures: $OUT/figures.tsv, one line for a pair and a compiler: seconds are CPU time (user + system) of the child,
# median, least and greatest of $RUNS; instructions are callgrind's. A pair whose two outputs or exits differ is said
# and gets no figures: that is a wrong answer and matters more than any speed.
set -u
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../.." && pwd)
OUT=${OUT:-/tmp/cloud-sonnet-3}
RUNS=${RUNS:-7}
CC_LIST=${CC_LIST:-gcc clang}
INSTR=${INSTR:-1}
names=$*
if [ -z "$names" ]; then
    names=$(cd "$here/programs" && ls ./*.lm2 | sed 's|^\./||; s|\.lm2$||')
fi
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

# CPU seconds of one run, user and system; the output goes to a file
cpu() {
    local t TIMEFORMAT='%3U %3S'
    t=$( { time "$1" > "$2" 2> /dev/null; } 2>&1 )
    echo "$t" | awk '{printf "%.3f", $1 + $2}'
}
# median, least and greatest of the numbers given
spread() {
    printf '%s\n' "$@" | sort -g | awk '{v[NR] = $1} END {m = NR % 2 ? v[(NR + 1) / 2] : (v[NR / 2] + v[NR / 2 + 1]) / 2; printf "%.3f %.3f %.3f", m, v[1], v[NR]}'
}
instructions() {
    local file=$1.callgrind
    valgrind --tool=callgrind --callgrind-out-file="$file" "$1" > /dev/null 2> "$file.log" || { echo 0; return; }
    awk '/^(summary|totals):/ {print $2; exit}' "$file"
}

figures=$OUT/figures.tsv
printf 'program\tcompiler\tc_s\tc_min\tc_max\tl2_s\tl2_min\tl2_max\ttime_ratio\tc_instr\tl2_instr\tinstr_ratio\n' > "$figures"
bad=0
for name in $names; do
    d=$OUT/$name
    rm -rf "$d"; mkdir -p "$d/src" "$d/product"
    cp "$here/programs/$name.lm2" "$d/src/program.lm2"
    printf 'recipe:\n    product: "lmx.c"\n    checks:\n' > "$d/src/recipe.lm2"
    if ! "$TOOL" "$d/src/recipe.lm2" "$d/src" "$d/src/program.lm2" "$d/product" > "$d/tool.log" 2>&1; then
        echo "$name: not translated: $d/tool.log"; bad=1; continue
    fi
    for cc in $CC_LIST; do
        command -v "$cc" > /dev/null || continue
        mkdir -p "$d/$cc"
        cp "$d/product/lmx.lmx" "$d/$cc/l2.lmx"
        $cc -O2 $L2FLAGS -o "$d/$cc/l2" "$d/product/lmx.c" $L2LIBS > "$d/$cc/l2.log" 2>&1 || { echo "$name: the C of L2 did not compile ($cc): $d/$cc/l2.log"; bad=1; continue; }
        $cc -O2 -o "$d/$cc/c" "$here/programs/$name.c" -lm > "$d/$cc/c.log" 2>&1 || { echo "$name: the C did not compile ($cc): $d/$cc/c.log"; bad=1; continue; }
        "$d/$cc/c" > "$d/$cc/c.out"; ce=$?
        "$d/$cc/l2" > "$d/$cc/l2.out"; le=$?
        if [ "$ce" != "$le" ] || ! cmp -s "$d/$cc/c.out" "$d/$cc/l2.out"; then
            echo "$name ($cc): WRONG ANSWER: C exit $ce, L2 exit $le"; head -3 "$d/$cc/c.out" "$d/$cc/l2.out"; bad=1; continue
        fi
    done
    for cc in $CC_LIST; do
        [ -x "$d/$cc/l2" ] && [ -x "$d/$cc/c" ] && cmp -s "$d/$cc/c.out" "$d/$cc/l2.out" || continue
        c_runs=(); l_runs=()
        for _ in $(seq "$RUNS"); do
            c_runs+=("$(cpu "$d/$cc/c" /dev/null)")
            l_runs+=("$(cpu "$d/$cc/l2" /dev/null)")
        done
        read -r cm clo chi <<< "$(spread "${c_runs[@]}")"
        read -r lm llo lhi <<< "$(spread "${l_runs[@]}")"
        ci=0; li=0
        if [ "$INSTR" = 1 ] && command -v valgrind > /dev/null; then
            ci=$(instructions "$d/$cc/c")
            li=$(instructions "$d/$cc/l2")
        fi
        tr=$(awk -v a="$lm" -v b="$cm" 'BEGIN {if (b > 0) printf "%.2f", a / b; else print "-"}')
        ir=$(awk -v a="$li" -v b="$ci" 'BEGIN {if (b > 0) printf "%.2f", a / b; else print "-"}')
        printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$name" "$cc" "$cm" "$clo" "$chi" "$lm" "$llo" "$lhi" "$tr" "$ci" "$li" "$ir" >> "$figures"
        tail -n 1 "$figures"
    done
done
echo "figures: $figures"
exit $bad
