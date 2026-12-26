#!/bin/bash
# cuts.sh (cloud-sonnet-3): after run.sh, the same figures for copies of each product's lmx.c with a place cut out (cut.sh).
#
#   bash dev/k3-work/cloud-sonnet-3/cuts.sh [name …]        OUT, RUNS, CC_LIST, INSTR as in run.sh
#   CUTS="budget storage budget+storage budget+restrict"    the cuts, each a copy of its own
#
# $OUT/cuts.tsv: program, compiler, cut, seconds (median of RUNS), their ratio to the C of the pair, instructions and their
# ratio to the C. The line `none` is the product as the translator wrote it. A copy whose answer differs from the C is said
# and left out.
set -u
here=$(cd "$(dirname "$0")" && pwd)
OUT=${OUT:-/tmp/cloud-sonnet-3}
RUNS=${RUNS:-7}
CC_LIST=${CC_LIST:-gcc clang}
INSTR=${INSTR:-1}
CUTS=${CUTS:-budget storage budget+storage budget+restrict}
names=$*
[ -n "$names" ] || names=$(cd "$here/programs" && ls ./*.lm2 | sed 's|^\./||; s|\.lm2$||')
L2FLAGS="-pthread -D_GNU_SOURCE"
L2LIBS="-latomic -lm"
[ -f /usr/lib/x86_64-linux-gnu/libatomic.so.1 ] && L2LIBS="/usr/lib/x86_64-linux-gnu/libatomic.so.1 -lm"
cpu() {
    local t TIMEFORMAT='%3U %3S'
    t=$( { time "$1" > /dev/null 2> /dev/null; } 2>&1 )
    echo "$t" | awk '{printf "%.3f", $1 + $2}'
}
median() { printf '%s\n' "$@" | sort -g | awk '{v[NR] = $1} END {printf "%.3f", NR % 2 ? v[(NR + 1) / 2] : (v[NR / 2] + v[NR / 2 + 1]) / 2}'; }
instructions() {
    valgrind --tool=callgrind --callgrind-out-file="$1.callgrind" "$1" > /dev/null 2> "$1.callgrind.log" || { echo 0; return; }
    awk '/^(summary|totals):/ {print $2; exit}' "$1.callgrind"
}
ratio() { awk -v a="$1" -v b="$2" 'BEGIN {if (b > 0) printf "%.2f", a / b; else print "-"}'; }

table=$OUT/cuts.tsv
printf 'program\tcompiler\tcut\tseconds\ttime_ratio\tinstructions\tinstr_ratio\n' > "$table"
for name in $names; do
    d=$OUT/$name
    [ -f "$d/product/lmx.c" ] || { echo "$name: run.sh has not made it"; continue; }
    for cc in $CC_LIST; do
        [ -x "$d/$cc/c" ] && [ -x "$d/$cc/l2" ] || continue
        bins=("$d/$cc/l2"); labels=(none)
        for how in $CUTS; do
            b=$d/$cc/cut-$how
            sh "$here/cut.sh" "$how" "$d/product/lmx.c" "$b.c" || continue
            cp "$d/product/lmx.lmx" "$b.lmx"
            $cc -O2 $L2FLAGS -o "$b" "$b.c" $L2LIBS > "$b.log" 2>&1 || { echo "$name $cc $how: did not compile: $b.log"; continue; }
            "$b" > "$b.out"; be=$?
            "$d/$cc/c" > "$d/$cc/c.out"; ce=$?
            if [ "$be" != "$ce" ] || ! cmp -s "$b.out" "$d/$cc/c.out"; then
                echo "$name $cc $how: another answer (exit $be, C $ce)"; continue
            fi
            bins+=("$b"); labels+=("$how")
        done
        declare -a runs=()
        c_runs=()
        for _ in $(seq "$RUNS"); do
            c_runs+=("$(cpu "$d/$cc/c")")
            for i in "${!bins[@]}"; do runs[$i]="${runs[$i]:-} $(cpu "${bins[$i]}")"; done
        done
        cm=$(median "${c_runs[@]}")
        ci=0
        [ "$INSTR" = 1 ] && ci=$(instructions "$d/$cc/c")
        for i in "${!bins[@]}"; do
            m=$(median ${runs[$i]})
            li=0
            [ "$INSTR" = 1 ] && li=$(instructions "${bins[$i]}")
            printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$name" "$cc" "${labels[$i]}" "$m" "$(ratio "$m" "$cm")" "$li" "$(ratio "$li" "$ci")" >> "$table"
            tail -n 1 "$table"
        done
    done
done
echo "cuts: $table"
