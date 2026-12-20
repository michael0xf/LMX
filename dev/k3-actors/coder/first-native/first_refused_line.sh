#!/bin/sh
# A probe, not a gate: the first line of an LMX text that the one Reader's checker binary refuses, found by halves (the binary names no
# place: it says `producer: kernel-3 reader` for a text it reads and `producer: kernel-3 P0 (the reader does not write this form yet)`
# for a text it refuses; a prefix of the text is refused from the first refused line on, so the smallest refused prefix ends at it).
# Seconds, a few MB; no window. A line is the END of the smallest refused prefix: the form refused may begin some lines above it.
# Usage: sh first_refused_line.sh <a text, a path in the VM>
set -u
F="$1"
W=/tmp/reader_list
CHECKER=/opt/apps/lmx-syntax/syntax_check_kernel3
[ -f "$F" ] || { echo "no text: $F" >&2; exit 2; }
mkdir -p "$W"
N=$(wc -l < "$F")
# whether the Reader reads the first k lines of the text
reads() {
    head -n "$1" "$F" > "$W/prefix.l1"
    LMX_SYNTAX_FILE="$W/prefix.l1" "$CHECKER" > "$W/prefix.out" 2>&1
    grep -q "producer: kernel-3 reader" "$W/prefix.out"
}
if reads "$N"; then
    echo "the Reader reads the whole text: $N lines"
    exit 0
fi
lo=1
hi="$N"
while [ "$lo" -lt "$hi" ]
do
    mid=$(( (lo + hi) / 2 ))
    if reads "$mid"; then lo=$(( mid + 1 )); else hi=$mid; fi
done
echo "the smallest refused prefix has $lo lines of $N (the Reader reads $(head -n $(( lo - 1 )) "$F" | wc -l) lines before it)"
echo "--- the last 6 lines of that prefix, with their numbers:"
tail -n 6 "$W/prefix.l1" | awk -v n="$lo" '{ printf "%d: %s\n", n - 6 + NR, substr($0, 1, 200) }'
