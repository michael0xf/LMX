#!/bin/sh
# compare_tools.sh TOOL_A TOOL_B UNITS OUT (haiku, 29 December 2026): translates every unit of UNITS with tool A and with tool B and lists the
# C files that differ. Runs INSIDE WSL (the tools are WSL paths); the tools are parameters, nothing is fixed here.
#
# UNITS: a text file, one unit per line: NAME<TAB>COMMAND. COMMAND is a shell command run by `sh -c` in WSL with two variables set:
#   TOOL  the tool of this run (TOOL_A or TOOL_B);
#   OUT   a fresh folder for this unit and this tool (OUT/A/NAME or OUT/B/NAME), the only place a unit writes.
# The command must leave the translated C of the unit at $OUT/lmx.c (the product of the translator). A line with '#' at the start is a comment.
#
# OUT (the folder of this comparison, a path in WSL): report.tsv gets NAME, the exit of the A run, the exit of the B run, and the state:
#   same       both C files exist and are byte-equal;
#   DIFFERENT  both exist and differ (cmp -l names the first byte);
#   ONE-SIDE   only one tool produced a C file;
#   NO-C       neither did.
# The differing names are listed at the end, with the two paths of their C files. Nothing else is removed or changed.
#
# Usage: sh compare_tools.sh TOOL_A TOOL_B UNITS OUT
set -u
A=${1:-}
B=${2:-}
UNITS=${3:-}
OUT=${4:-}
if [ -z "$A" ] || [ -z "$B" ] || [ -z "$UNITS" ] || [ -z "$OUT" ]; then
    echo "usage: sh compare_tools.sh TOOL_A TOOL_B UNITS OUT" >&2
    exit 2
fi
[ -x "$A" ] || { echo "tool A is not executable: $A" >&2; exit 2; }
[ -x "$B" ] || { echo "tool B is not executable: $B" >&2; exit 2; }
[ -f "$UNITS" ] || { echo "no units file: $UNITS" >&2; exit 2; }
mkdir -p "$OUT" || exit 2
echo "tool A: $A $(sha256sum "$A" | cut -c1-64)"
echo "tool B: $B $(sha256sum "$B" | cut -c1-64)"
printf 'name\trc_A\trc_B\tstate\n' > "$OUT/report.tsv"
TAB=$(printf '\t')
n=0
while IFS="$TAB" read -r name cmd; do
    case "$name" in ''|'#'*) continue ;; esac
    n=$((n + 1))
    for tag in A B; do
        if [ "$tag" = A ]; then tool=$A; else tool=$B; fi
        dir="$OUT/$tag/$name"
        rm -rf "$dir"
        mkdir -p "$dir" || exit 2
        ( TOOL="$tool" OUT="$dir" sh -c "$cmd" ) > "$dir/run.log" 2>&1
        echo "$?" > "$dir/rc"
    done
    ca="$OUT/A/$name/lmx.c"
    cb="$OUT/B/$name/lmx.c"
    if [ -s "$ca" ] && [ -s "$cb" ]; then
        if cmp -s "$ca" "$cb"; then state=same; else state=DIFFERENT; fi
    elif [ -s "$ca" ] || [ -s "$cb" ]; then
        state=ONE-SIDE
    else
        state=NO-C
    fi
    printf '%s\t%s\t%s\t%s\n' "$name" "$(cat "$OUT/A/$name/rc")" "$(cat "$OUT/B/$name/rc")" "$state" >> "$OUT/report.tsv"
    echo "$name: $state"
done < "$UNITS"
echo "units: $n"
echo "differing C files:"
awk -F "$TAB" 'NR > 1 && $4 == "DIFFERENT" { print "  " $1 "   A: " "'"$OUT"'" "/A/" $1 "/lmx.c   B: " "'"$OUT"'" "/B/" $1 "/lmx.c" }' "$OUT/report.tsv"
echo "not comparable (ONE-SIDE or NO-C):"
awk -F "$TAB" 'NR > 1 && ($4 == "ONE-SIDE" || $4 == "NO-C") { print "  " $1 "   " $4 }' "$OUT/report.tsv"
echo "compare end"
