#!/bin/bash
# judge_list.sh BASE_TOOL NEW_TOOL ROWS OUT   (haiku, 28 December 2026: the graph judge in LIST MODE, by opus's order)
#
# One tree (JUDGE_TREE, an extracted checkout), the same programs, two tools, ONE start of each tool for the whole list, as the
# acceptance's list road does it (tools/lmx_dev/acceptance_by_tool_wsl.sh with LMX_LIST=1 LMX_CASE_WAY=short): every row is prepared
# by prepare_case.sh (judge_prepare_row.sh), each tool then translates the list of its products (`TOOL LIST 900 1`), and the answers are
# read from its `case NAME exit CODE` lines and its NAME.words. Nothing is compiled and no product is started: those are the acceptance's.
# The products' lmx.c is compared from its third line on (line 2 is the stamp, whose last hash is the tool's own text), lmx.lmx whole;
# and the strict comparison, the stamp included. A refusal must give the same exit code and the same words.
#
# OUT/result.txt: `same N of M` (the body and the text identical, refusals the same), the strict count, the rows that differ;
# OUT/judge.tsv: one line a row; OUT/skipped.tsv: the rows not judged and why; OUT/*.list.mem: the peak memory of each list start.
#
# Environment: JUDGE_TREE (required), JOBS (preparations at a time, default 4). Through the WSL room:
#   ROOM_WHO=haiku bash tools/lmx_dev/room_wsl.sh env JUDGE_TREE=... bash dev/k3-work/haiku/graph-judge/judge_list.sh BASE NEW ROWS OUT
set -u
[ $# -eq 4 ] || { echo "usage: judge_list.sh BASE_TOOL NEW_TOOL ROWS OUT   (ROWS: a file of row names, or default)" >&2; exit 2; }
BT0=$1
NT0=$2
ROWS=$3
OUT=$4
JOBS=${JOBS:-4}
JUDGE_DIR=$(cd "$(dirname "$0")" && pwd)
TREE=${JUDGE_TREE:-}
[ -n "$TREE" ] && [ -f "$TREE/tools/lmx_dev/acceptance_cases.tsv" ] || { echo "set JUDGE_TREE to an extracted checkout (tree_from_git.sh makes one)" >&2; exit 2; }
TIME=/usr/bin/time
ULIM=$((1212 * 1024))
for t in "$BT0" "$NT0"; do [ -x "$t" ] || { echo "no tool $t" >&2; exit 2; }; done
[ -x "$TIME" ] || { echo "no GNU time" >&2; exit 2; }
case "$JOBS" in ''|*[!0-9]*) echo "JOBS must be a number" >&2; exit 2 ;; esac
TREE=$(cd "$TREE" && pwd)
TABLE=$TREE/tools/lmx_dev/acceptance_cases.tsv
LMXDEV=$TREE/tools/lmx_dev
export HERE=$LMXDEV
mkdir -p "$OUT" || exit 2
OUT=$(cd "$OUT" && pwd)
W=$OUT/rows
rm -rf "$W" "$OUT/lines" "$OUT/prepare" "$OUT/tools" "$OUT/judge.tsv" "$OUT/skipped.tsv" "$OUT/result.txt" "$OUT/base.list" "$OUT/new.list" "$OUT/base.list.out" "$OUT/new.list.out" "$OUT/base.list.err" "$OUT/new.list.err" "$OUT/base.list.mem" "$OUT/new.list.mem" "$OUT/base.list.rc" "$OUT/new.list.rc"
mkdir -p "$W" "$OUT/prepare" "$OUT/lines" "$OUT/tools/base" "$OUT/tools/new" || exit 2

# the tools, copied with their neighbours: a rebuild during the run changes nothing
for side in base new; do
    src=$BT0; [ $side = new ] && src=$NT0
    cp "$src" "$OUT/tools/$side/lmx" || exit 2
    for extra in lmx.lmx lmx.build; do [ -f "$(dirname "$src")/$extra" ] && cp "$(dirname "$src")/$extra" "$OUT/tools/$side/$extra"; done
done
BT=$OUT/tools/base/lmx
NT=$OUT/tools/new/lmx
sha256sum "$BT0" "$NT0" "$BT" "$NT" > "$OUT/tools/sha256.txt"

if [ "$ROWS" = default ]; then
    ROWS=$OUT/rows-default.txt
    awk -F '\t' 'NF >= 4 && $1 != "" && $1 !~ /^#/ {print $1}' "$TABLE" > "$OUT/all-names.txt"
    n=$(wc -l < "$OUT/all-names.txt")
    awk -v n="$n" '{a[NR] = $0} END {for (i = 0; i < 200 && int(i * n / 200) < n; i++) print a[int(i * n / 200) + 1]}' "$OUT/all-names.txt" > "$OUT/spread.txt"
    awk -F '\t' 'NF >= 4 && $1 != "" && tolower($1) ~ /collection|checkpoint|thread|letters|import|fromlmx|tolmx|merge|copy/ {print $1}' "$TABLE" > "$OUT/named.txt"
    cat "$OUT/spread.txt" "$OUT/named.txt" | awk '!seen[$0]++' > "$ROWS"
fi
case "$ROWS" in /*) ;; *) ROWS=$(pwd)/$ROWS ;; esac
[ -f "$ROWS" ] || { echo "no rows file $ROWS" >&2; exit 2; }

# the prepare program of the table, built by the base tool as the acceptance builds it
PK=$(sh "$LMXDEV/prepare_program.sh" "$BT" 2> "$OUT/prepare/prepare-program.note") || { echo "no prepare program: $(tail -n 1 "$OUT/prepare/prepare-program.note")" >&2; exit 2; }
[ -x "$PK" ] || { echo "no prepare program at $PK" >&2; exit 2; }
PP=$OUT/prepare/prepare-program
cp "$PK" "$PP" && cp "$PK.lmx" "$PP.lmx" || exit 2
export OUT W TREE TABLE LMXDEV PP

# prepare every row, JOBS at a time
xargs -P "$JOBS" -I{} bash "$JUDGE_DIR/judge_prepare_row.sh" {} < "$ROWS"

# one list per side, one start of its tool for the whole list
for side in base new; do
    if [ $side = base ]; then tool=$BT; else tool=$NT; fi
    : > "$OUT/$side.list"
    while IFS= read -r name; do
        [ -n "$name" ] || continue
        [ -f "$OUT/lines/$name.prep" ] || continue
        R=$W/$name
        mkdir -p "$R/$side/product" || exit 2
        printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$R/sources/recipe.lm2" "$R/sources" "$R/sources/program.lm2" "$R/$side/product" >> "$OUT/$side.list"
    done < "$ROWS"
    echo "$side: list of $(wc -l < "$OUT/$side.list") rows"
    ( cd "$OUT" && ulimit -v "$ULIM" && "$TIME" -f %M -o "$OUT/$side.list.mem" timeout 7200 "$tool" "$OUT/$side.list" 900 1 > "$OUT/$side.list.out" 2> "$OUT/$side.list.err" )
    echo $? > "$OUT/$side.list.rc"
    echo "$side: list start exit $(cat "$OUT/$side.list.rc") peak KiB $(tail -n 1 "$OUT/$side.list.mem" 2> /dev/null)"
    while IFS= read -r name; do
        [ -n "$name" ] || continue
        [ -f "$W/$name/$name.words" ] && mv "$W/$name/$name.words" "$W/$name/$side.words"
    done < "$ROWS"
done

# the comparison, row by row, in the order of ROWS
firstline() { cmp "$1" "$2" 2> /dev/null | sed -n 's/.*line \([0-9][0-9]*\)$/\1/p'; }
printf 'row\tcompare\tbase_code\tnew_code\tdetail\n' > "$OUT/judge.tsv"
: > "$OUT/skipped.tsv"
while IFS= read -r name; do
    [ -n "$name" ] || continue
    if [ -f "$OUT/lines/$name.skip" ]; then cat "$OUT/lines/$name.skip" >> "$OUT/skipped.tsv"; continue; fi
    if [ ! -f "$OUT/lines/$name.prep" ]; then printf '%s\tnot prepared\n' "$name" >> "$OUT/skipped.tsv"; continue; fi
    R=$W/$name
    bc=$(awk -v n="$name" '$1 == "case" && $2 == n && $3 == "exit" { print $4; exit }' "$OUT/base.list.out")
    nc=$(awk -v n="$name" '$1 == "case" && $2 == n && $3 == "exit" { print $4; exit }' "$OUT/new.list.out")
    detail=
    if [ -z "$bc" ] || [ -z "$nc" ]; then
        cmpres=differs; detail="no answer (base ${bc:-none}, new ${nc:-none})"
    elif [ "$bc" = 0 ] && [ "$nc" = 0 ]; then
        bcf=$R/base/product/lmx.c; ncf=$R/new/product/lmx.c
        bt=$R/base/product/lmx.lmx; nt=$R/new/product/lmx.lmx
        cstrict=no; cbody=no; tsame=no
        if [ -f "$bcf" ] && [ -f "$ncf" ]; then
            cmp -s "$bcf" "$ncf" && cstrict=yes
            tail -n +3 "$bcf" > "$R/base.c.body"; tail -n +3 "$ncf" > "$R/new.c.body"
            cmp -s "$R/base.c.body" "$R/new.c.body" && cbody=yes
        fi
        if [ -f "$bt" ] && [ -f "$nt" ] && cmp -s "$bt" "$nt"; then tsame=yes; fi
        if [ "$cbody" = yes ] && [ "$tsame" = yes ]; then
            if [ "$cstrict" = yes ]; then cmpres=same; else cmpres=same-except-stamp; fi
        else
            cmpres=differs
            [ "$cbody" = no ] && detail="C line $(( $(firstline "$R/base.c.body" "$R/new.c.body") + 2 ))"
            [ "$tsame" = no ] && detail="$detail text line $(firstline "$bt" "$nt")"
        fi
        rm -f "$R/base.c.body" "$R/new.c.body"
    elif [ "$bc" != 0 ] && [ "$nc" != 0 ]; then
        if [ "$bc" = "$nc" ] && { { [ ! -f "$R/base.words" ] && [ ! -f "$R/new.words" ]; } || cmp -s "$R/base.words" "$R/new.words"; }; then
            cmpres=same-refusal
        else
            cmpres=differs; detail="refusal: exit $bc and $nc, or other words"
        fi
    else
        cmpres=differs; detail="only one refuses: base exit $bc, new exit $nc"
    fi
    printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$cmpres" "${bc:--}" "${nc:--}" "$detail" >> "$OUT/judge.tsv"
    case "$cmpres" in same|same-refusal) rm -rf "$R" ;; esac
done < "$ROWS"

M=$(awk -F '\t' 'NR > 1 {m++} END {print m + 0}' "$OUT/judge.tsv")
NBODY=$(awk -F '\t' 'NR > 1 && ($2 == "same" || $2 == "same-except-stamp" || $2 == "same-refusal") {n++} END {print n + 0}' "$OUT/judge.tsv")
NSTRICT=$(awk -F '\t' 'NR > 1 && ($2 == "same" || $2 == "same-refusal") {n++} END {print n + 0}' "$OUT/judge.tsv")
NSTAMP=$(awk -F '\t' 'NR > 1 && $2 == "same-except-stamp" {n++} END {print n + 0}' "$OUT/judge.tsv")
{
    echo "same body $NBODY of $M"
    echo "strict (the stamp line included): $NSTRICT of $M; the stamp alone differs in $NSTAMP of the body-same rows"
    awk -F '\t' 'NR > 1 && $2 == "differs" {print "differs: " $1 " (" $5 ")"}' "$OUT/judge.tsv"
    echo "not judged: $(wc -l < "$OUT/skipped.tsv") (see skipped.tsv)"
    echo "base: $BT0 ($(sha256sum "$BT0" | cut -c1-16)), new: $NT0 ($(sha256sum "$NT0" | cut -c1-16)); tree: $TREE; list starts: base exit $(cat "$OUT/base.list.rc" 2> /dev/null), new exit $(cat "$OUT/new.list.rc" 2> /dev/null)"
} > "$OUT/result.txt"
cat "$OUT/result.txt"
