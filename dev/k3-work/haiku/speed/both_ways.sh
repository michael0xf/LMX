#!/bin/bash
# both_ways.sh (haiku, for speed, 23 December 2026). Every case of a table (default: tools/lmx_dev/acceptance_cases.tsv) is made
# twice with the same tool binary: the long way (the recipe prepare_case.sh writes: components kernel [test]) and the short way
# (no components:, `program: test` where the case has a test folder). lmx.c and lmx.lmx are compared byte for byte, with the exit
# codes. A refused case (exit not 0) is equal when the exit and the tool's own output are equal.
# Row check (speed, fable_pc's ruling): the short way prints `tool: text: <n> bytes taken as stored, <m> written`. For a case whose
# 4th column is `zero` n must be 0 (a full write, an old declaration settled); for any other case n must not be 0. A line that
# does not exist is reported as `-` and is not a failure yet.
#   bash both_ways.sh <checkout> <tool binary> <out folder> [--table FILE] [--only REGEX] [--jobs N]
#                     [--same-twice] [--differ CASE]
# A table line: case, test file (WSL path or a name under kernel-3/tests), entry, expect (zero, or anything else), note.
# --same-twice: the short recipe is the long one again (every case must be equal).
# --differ CASE: that case's short recipe names its product differently (must be reported as DIFF).
# The checkout is only read; each case works in <out folder>/<case>.
set -u
usage() { echo "usage: both_ways.sh <checkout> <tool binary> <out folder> [--table FILE] [--only REGEX] [--jobs N] [--same-twice] [--differ CASE]" >&2; exit 2; }
[ $# -ge 3 ] || usage
CO=$1; TOOL=$2; OUT=$3; shift 3
TABLE=
ONLY=.
JOBS=4
MODE=normal
DIFFER=
while [ $# -gt 0 ]; do
    case $1 in
        --table) TABLE=${2:?}; shift ;;
        --only) ONLY=${2:?}; shift ;;
        --jobs) JOBS=${2:?}; shift ;;
        --same-twice) MODE=same ;;
        --differ) DIFFER=${2:?}; shift ;;
        *) usage ;;
    esac
    shift
done
K3=$CO/lmx-dev/kernel-3
[ -n "$TABLE" ] || TABLE=$CO/tools/lmx_dev/acceptance_cases.tsv
[ -f "$TABLE" ] && [ -x "$TOOL" ] && [ -d "$K3/kernel" ] || { echo "no table, no tool or no kernel folder" >&2; exit 2; }
mkdir -p "$OUT" || exit 2

# the byte comparison of one file: same, DIFF or missing
cmpf() {
    if [ ! -f "$1" ] || [ ! -f "$2" ]; then echo missing
    elif cmp -s "$1" "$2"; then echo same
    else echo DIFF
    fi
}

# one way: the tool with the recipe of the folder, as run_family_tool.sh runs it
run_one() {
    local dd=$1
    mkdir -p "$dd/product"
    ( cd "$dd" && ulimit -v $((1212 * 1024)) && exec nice -n 19 timeout 1500 "$TOOL" "$dd/recipe.lm2" "$dd" "$dd/program.lm2" "$dd/product" ) > "$dd/tool.out" 2> "$dd/tool.err"
    echo $? > "$dd/exit"
}

# one case: prepare, make the short recipe, run both ways, compare, row check, write <out>/<case>/result
worker() {
    local case=$1 file=$2 entry=$3 expect=$4
    local D=$OUT/$case src
    rm -rf "$D"
    mkdir -p "$D/long" "$D/short" || return
    src=$file
    case $file in
        /*|[A-Za-z]:*) ;;
        *) src=$K3/tests/$file ;;
    esac
    if ! sh "$CO/tools/lmx_dev/prepare_case.sh" "$K3" "$D/long" "$src" "$entry" > "$D/prep.out" 2>&1; then
        echo "$case|not-prepared|-|-|-|-|-|$expect" > "$D/result"
        return
    fi
    cp -r "$D/long/." "$D/short/" || return
    if [ "$MODE" = same ]; then
        cp "$D/long/recipe.lm2" "$D/short/recipe.lm2"
    else
        local prog= product=lmx.c
        [ -d "$D/long/test" ] && prog=$'    program: test\n'
        [ "$case" = "$DIFFER" ] && product=lmx_b.c
        printf 'recipe:\n%s    product: "%s"\n    checks:\n' "$prog" "$product" > "$D/short/recipe.lm2"
    fi
    run_one "$D/long"
    run_one "$D/short"
    local le se cst=- lst=- verdict rown=- rowok
    le=$(cat "$D/long/exit"); se=$(cat "$D/short/exit")
    if [ "$le" = 0 ] && [ "$se" = 0 ]; then
        cst=$(cmpf "$D/long/product/lmx.c" "$D/short/product/lmx.c")
        lst=$(cmpf "$D/long/product/lmx.lmx" "$D/short/product/lmx.lmx")
        if [ "$cst" = same ] && [ "$lst" = same ]; then verdict=EQUAL; else verdict=DIFF; fi
    # the short way prints its row line (`tool: text: <n> bytes taken as stored`); it is not part of the refusal output compared here
    elif [ "$le" != 0 ] && [ "$le" = "$se" ] && cmp -s <(cat "$D/long/tool.out" "$D/long/tool.err" | grep -v 'bytes taken as stored') <(cat "$D/short/tool.out" "$D/short/tool.err" | grep -v 'bytes taken as stored'); then
        verdict=REFUSED-EQUAL
    else
        verdict=DIFF
    fi
    # the row check on the short way's line
    rown=$(grep -ho 'tool: text: [0-9][0-9]* bytes taken as stored' "$D/short/tool.out" "$D/short/tool.err" 2>/dev/null | head -n 1 | grep -o '[0-9][0-9]*' | head -n 1)
    [ -n "$rown" ] || rown=-
    if [ "$rown" != - ]; then
        if [ "$expect" = zero ]; then
            [ "$rown" = 0 ] && rowok=yes || rowok=no
        else
            [ "$rown" != 0 ] && rowok=yes || rowok=no
        fi
        [ "$rowok" = no ] && verdict=ROW-FAIL
    fi
    echo "$case|$verdict|$le|$se|$cst|$lst|$rown|$expect" > "$D/result"
}

list=$OUT/cases.lst
: > "$list"
while IFS=$'\t' read -r case file entry expect _; do
    case "$case" in ''|'#'*) continue ;; esac
    printf '%s\n' "$case" | grep -Eq -- "$ONLY" || continue
    [ "$expect" = zero ] || expect=nonzero
    printf '%s\t%s\t%s\t%s\n' "$case" "$file" "$entry" "$expect" >> "$list"
done < "$TABLE"

while IFS=$'\t' read -r c f e x; do
    while [ "$(jobs -rp | wc -l)" -ge "$JOBS" ]; do wait -n 2>/dev/null || sleep 1; done
    worker "$c" "$f" "$e" "$x" &
done < "$list"
wait

echo "case verdict long short c lmx n expect"
eq=0; rq=0; df=0; rf=0; other=0
while IFS=$'\t' read -r c f e x; do
    line=$(cat "$OUT/$c/result" 2>/dev/null || echo "$c|no-result|-|-|-|-|-|$x")
    IFS='|' read -r rc verdict le se cst lst rown expect <<< "$line"
    printf '%-34s %-14s long=%-4s short=%-4s c=%-8s lmx=%-8s n=%-6s expect=%s\n' "$rc" "$verdict" "$le" "$se" "$cst" "$lst" "$rown" "$expect"
    case $verdict in
        EQUAL) eq=$((eq + 1)) ;;
        REFUSED-EQUAL) rq=$((rq + 1)) ;;
        DIFF) df=$((df + 1)) ;;
        ROW-FAIL) rf=$((rf + 1)) ;;
        *) other=$((other + 1)) ;;
    esac
done < "$list"
echo "total $(wc -l < "$list") cases: EQUAL $eq, REFUSED-EQUAL $rq, DIFF $df, ROW-FAIL $rf, other $other"
