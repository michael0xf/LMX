#!/bin/bash
# judge_list.sh BASE_TOOL NEW_TOOL ROWS OUT   (haiku, 28 December 2026: the graph judge in LIST MODE, by opus's order)
#
# One tree (JUDGE_TREE, an extracted checkout), the same programs, two tools, ONE start of each tool for the whole list, the list
# road of the acceptance (tools/lmx_dev/acceptance_by_tool_wsl.sh): the list is started with LMX_LIST=1 LMX_CASE_WAY=short, as the
# acceptance does (without them every case refuses at once: exit 10, 28 December 2026). Every row is prepared by prepare_case.sh
# (judge_prepare_row.sh); each tool then translates the list of its products (`TOOL LIST 900 1`), and the answers are read from its
# `case NAME exit CODE` lines and its NAME.words. Nothing is compiled and no product is started: those are the acceptance's.
#
# The comparison (opus, 28 December 2026): a product's C = the kernel's methods (from the graph its tool carries) + the program's own.
# For two products of one row that both translate, own_methods.py compares the program's own part only: its functions, the entries of
# its tables of names, its other lines and its groups of lmx.lmx, each beyond its own tool; the names without the hash; the kernel's
# own differences (kernel bodies, kernel groups, the size of the kernel) are printed apart. A row is own-equal (the program's own part is
# identical in both tools), or own-differs (its causes are in judge.tsv: numbers only, called names, lines, groups).
# A row that both tools refuse with the same exit code is refused-both: not judged, never equal; the note of the table says whether
# the refusal is the row's own. A row that only one tool refuses is differs.
#
# OUT/result.txt: the counts; OUT/judge.tsv: one line a row (compare, both exit codes, detail); OUT/own-differs.tsv: the own-differs rows
# with their causes; OUT/skipped.tsv: the rows not judged and why; OUT/*.list.mem: the peak memory of each list start.
# KEEP_ROWS=1 keeps the folders of the rows (products included): a small run only; by default the products of every judged row go.
#
# Environment: JUDGE_TREE (required), JOBS (preparations at a time, default 4). Through the WSL room (inside WSL, with wsl.exe):
#   ROOM_WHO=haiku bash tools/lmx_dev/room_wsl_q.sh env JUDGE_TREE=... JOBS=2 bash dev/k3-work/haiku/graph-judge/judge_list.sh BASE NEW ROWS OUT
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
rm -rf "$W" "$OUT/lines" "$OUT/prepare" "$OUT/tools" "$OUT/turned" "$OUT/judge.tsv" "$OUT/own-differs.tsv" "$OUT/skipped.tsv" "$OUT/result.txt" "$OUT/base.list" "$OUT/new.list" "$OUT/base.list.out" "$OUT/new.list.out" "$OUT/base.list.err" "$OUT/new.list.err" "$OUT/base.list.mem" "$OUT/new.list.mem" "$OUT/base.list.rc" "$OUT/new.list.rc"
mkdir -p "$W" "$OUT/prepare" "$OUT/lines" "$OUT/tools" || exit 2

# the tools are run where they stand: a copy beside another folder loses what the tool reads beside itself (the copy gave exit 10 on
# every case, the original translates; 28 December 2026). Their sha-256 is kept here, so the run says which binaries it judged.
BT=$BT0
NT=$NT0
sha256sum "$BT0" "$NT0" > "$OUT/tools/sha256.txt"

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
    ( cd "$OUT" && ulimit -v "$ULIM" && "$TIME" -f %M -o "$OUT/$side.list.mem" timeout 7200 env LMX_LIST=1 LMX_CASE_WAY=short "$tool" "$OUT/$side.list" 900 1 > "$OUT/$side.list.out" 2> "$OUT/$side.list.err" )
    echo $? > "$OUT/$side.list.rc"
    echo "$side: list start exit $(cat "$OUT/$side.list.rc") peak KiB $(tail -n 1 "$OUT/$side.list.mem" 2> /dev/null)"
    while IFS= read -r name; do
        [ -n "$name" ] || continue
        [ -f "$W/$name/$name.words" ] && mv "$W/$name/$name.words" "$W/$name/$side.words"
    done < "$ROWS"
done

# the comparison, row by row, in the order of ROWS
printf 'row\tcompare\tbase_code\tnew_code\tbase_mode\tnew_mode\tdetail\n' > "$OUT/judge.tsv"
: > "$OUT/skipped.tsv"
# the start of a product, from its own call of the kernel's turn in the program's R0 (opus, 28 December 2026): compact = the first
# operand is 0 (a start by the program's own text); whole = a path into the kernel's graph; none = the product has no such call
mode_of() {
    # the call's name carries the hash; the first operand may hold commas (a path into the graph): the text up to the last ', thread);'
    line=$(grep -m1 'turns = l_Stub_again_turn_[0-9a-f]*(' "$1/lmx.c" 2> /dev/null)
    [ -n "$line" ] || { echo none; return; }
    op=$(printf '%s\n' "$line" | sed -n 's/.*turns = l_Stub_again_turn_[0-9a-f]*(\(.*\), thread);.*/\1/p')
    if [ -z "$op" ]; then echo unparsed; elif [ "$op" = 0 ]; then echo compact; else echo whole; fi
}
while IFS= read -r name; do
    [ -n "$name" ] || continue
    if [ -f "$OUT/lines/$name.skip" ]; then cat "$OUT/lines/$name.skip" >> "$OUT/skipped.tsv"; continue; fi
    if [ ! -f "$OUT/lines/$name.prep" ]; then printf '%s\tnot prepared\n' "$name" >> "$OUT/skipped.tsv"; continue; fi
    R=$W/$name
    bc=$(awk -v n="$name" '$1 == "case" && $2 == n && $3 == "exit" { print $4; exit }' "$OUT/base.list.out")
    nc=$(awk -v n="$name" '$1 == "case" && $2 == n && $3 == "exit" { print $4; exit }' "$OUT/new.list.out")
    detail=
    bm=-; nm=-
    if [ "$bc" = 0 ] && [ "$nc" = 0 ] && [ -f "$R/base/product/lmx.c" ] && [ -f "$R/new/product/lmx.c" ]; then
        bm=$(mode_of "$R/base/product"); nm=$(mode_of "$R/new/product")
    fi
    if [ -z "$bc" ] || [ -z "$nc" ]; then
        cmpres=differs; detail="no answer (base ${bc:-none}, new ${nc:-none})"
    elif [ "$bc" = 0 ] && [ "$nc" = 0 ]; then
        # the program's own part of the two products, beyond their own tools (own_methods.py, beside this script; not a part of the product)
        if [ -f "$R/base/product/lmx.c" ] && [ -f "$R/new/product/lmx.c" ]; then
            own=$(python3 -I "$JUDGE_DIR/own_methods.py" "$R/base/product" "$R/new/product" "$(dirname "$BT0")" "$(dirname "$NT0")" 2>&1 | tr '\t' ' ' | tr -d '\r')
        else
            own="own-differs: a product is missing"
        fi
        case "$own" in
            own-equal-but-indexes*) cmpres=own-equal-but-indexes ;;
            own-equal:*) cmpres=own-equal ;;
            *) cmpres=own-differs ;;
        esac
        detail="$own"
    elif [ "$bc" != 0 ] && [ "$nc" != 0 ]; then
        # a refusal of both is never equal (opus, 28 December 2026): counted apart; the table's note says whether it is the row's own
        note=$(awk -F '\t' -v n="$name" '$1 == n {print $5; exit}' "$TABLE" | tr '\t' ' ' | tr -d '\r' | cut -c1-120)
        if [ "$bc" = "$nc" ]; then
            cmpres=refused-both
            detail="both refuse with exit $bc; table note: [$note]"
            case "$note" in *[Rr]efus*) detail="$detail; the row's own refusal by the table" ;; esac
        else
            cmpres=differs; detail="refusal: exit $bc and $nc"
        fi
    else
        cmpres=differs; detail="only one refuses: base exit $bc, new exit $nc"
    fi
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$name" "$cmpres" "${bc:--}" "${nc:--}" "$bm" "$nm" "$detail" >> "$OUT/judge.tsv"
    # the folders go as they are judged, except with KEEP_ROWS=1 and except the rows whose start turned (compact against whole): their
    # products stay for the reading of the kernel's method that made the start (opus, 28 December 2026)
    turned=no
    case "$bm-$nm" in compact-whole|whole-compact) turned=yes ;; esac
    if [ "$turned" = yes ]; then
        mkdir -p "$OUT/turned/$name" && cp "$R/base/product/lmx.c" "$OUT/turned/$name/base.lmx.c" 2> /dev/null && cp "$R/new/product/lmx.c" "$OUT/turned/$name/new.lmx.c" 2> /dev/null
    fi
    case "$cmpres" in
        own-equal|own-equal-but-indexes) [ "${KEEP_ROWS:-0}" = 1 ] || [ "$turned" = yes ] || rm -rf "$R" ;;
        own-differs|differs) [ "${KEEP_ROWS:-0}" = 1 ] || rm -f "$R/base/product/lmx.c" "$R/new/product/lmx.c" "$R/base/product/lmx.lmx" "$R/new/product/lmx.lmx" ;;
    esac
done < "$ROWS"

# the judged rows: the records with a verdict (a detail with a line break adds physical lines; the skipped rows have none)
M=$(awk -F '\t' 'NR > 1 && $2 != "" {m++} END {print m + 0}' "$OUT/judge.tsv")
NOWN=$(awk -F '\t' 'NR > 1 && $2 == "own-equal" {n++} END {print n + 0}' "$OUT/judge.tsv")
NDIF=$(awk -F '\t' 'NR > 1 && $2 == "own-differs" {n++} END {print n + 0}' "$OUT/judge.tsv")
NREF=$(awk -F '\t' 'NR > 1 && $2 == "refused-both" {n++} END {print n + 0}' "$OUT/judge.tsv")
NEQI=$(awk -F '\t' 'NR > 1 && $2 == "own-equal-but-indexes" {n++} END {print n + 0}' "$OUT/judge.tsv")
NREFOWN=$(awk -F '\t' 'NR > 1 && $2 == "refused-both" && $7 ~ /own refusal by the table/ {n++} END {print n + 0}' "$OUT/judge.tsv")
NONE=$(awk -F '\t' 'NR > 1 && $2 == "differs" {n++} END {print n + 0}' "$OUT/judge.tsv")
awk -F '\t' 'NR > 1 && $2 == "own-differs" {print $1 "\t" $7}' "$OUT/judge.tsv" > "$OUT/own-differs.tsv"
TB=$(awk -F '\t' 'NR > 1 && $5 == "compact" && $6 == "whole" {print $1}' "$OUT/judge.tsv" | tr '\n' ' ')
TR=$(awk -F '\t' 'NR > 1 && $5 == "whole" && $6 == "compact" {print $1}' "$OUT/judge.tsv" | tr '\n' ' ')
NTB=$(awk -F '\t' 'NR > 1 && $5 == "compact" && $6 == "whole" {n++} END {print n + 0}' "$OUT/judge.tsv")
NTR=$(awk -F '\t' 'NR > 1 && $5 == "whole" && $6 == "compact" {n++} END {print n + 0}' "$OUT/judge.tsv")
{
    echo "own-equal (the program's own methods, table entries, lines and groups identical in both tools): $NOWN of $M rows"
    echo "own-equal-but-indexes (only numbers differ in the program's own bodies: the kernel's indexes): $NEQI of $M rows"
    echo "own-differs: $NDIF of $M rows (their causes in own-differs.tsv: numbers only, called names, lines, groups)"
    echo "refused by both: $NREF of $M rows (the table's own refusal: $NREFOWN; the others are refused by both for a reason to be read)"
    echo "one side refuses or gives no answer: $NONE of $M rows"
    echo "start by mode, base (j231b) against new (tg5): turned compact to whole: $NTB rows [$TB]; turned whole to compact: $NTR rows [$TR]"
    echo "modes in judge.tsv: columns base_mode and new_mode (compact, whole, none)"
    echo "not judged (packages and libraries, skipped.tsv): $(wc -l < "$OUT/skipped.tsv")"
    echo "base: $BT0 ($(sha256sum "$BT0" | cut -c1-16)), new: $NT0 ($(sha256sum "$NT0" | cut -c1-16)); tree: $TREE; list starts: base exit $(cat "$OUT/base.list.rc" 2> /dev/null), new exit $(cat "$OUT/new.list.rc" 2> /dev/null)"
} > "$OUT/result.txt"
cat "$OUT/result.txt"
