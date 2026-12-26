#!/bin/sh
# Leak blocks and peak memory of one meter binary (a case's binary, its program text beside it), each run through the memory window.
#   sh dev/k3-work/mac-haiku/leak222/measure222.sh <BINARY> <LABEL, a path prefix that is not there yet>
# Writes LABEL.leaks.txt (the line `N leaks for M total leaked bytes`), LABEL.time.txt (the peak lines of /usr/bin/time -l) and
# LABEL.exit (the program's exit). Exit 0 when the program exited 0.
set -u
[ "$#" = 2 ] || { echo "usage: sh $0 BINARY LABEL" >&2; exit 2; }
BIN=$1
LABEL=$2
case "$LABEL" in /*) ;; *) LABEL="$PWD/$LABEL" ;; esac
[ -x "$BIN" ] || { echo "no binary $BIN" >&2; exit 2; }
[ ! -e "$LABEL.exit" ] || { echo "exists: $LABEL.exit" >&2; exit 2; }
BDIR=$(cd "$(dirname "$BIN")" && pwd)
BNAME=$(basename "$BIN")
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 30 --mib 400 "mac-haiku: leaks and peak of $LABEL" -- sh -c "cd '$BDIR' && /usr/bin/leaks --atExit -- './$BNAME' > '$LABEL.leaks.raw' 2>&1; echo \$? > '$LABEL.leaks.exit'; /usr/bin/time -l './$BNAME' > '$LABEL.time.out' 2> '$LABEL.time.txt'; echo \$? > '$LABEL.exit'"
code=$?
grep -E 'leaks for|Process [0-9]+:' "$LABEL.leaks.raw" 2>/dev/null | tail -n 2 > "$LABEL.leaks.txt"
grep -E 'maximum resident set size|peak memory footprint' "$LABEL.time.txt" 2>/dev/null > "$LABEL.peak.txt"
echo "window exit: $code; program exit: $(cat "$LABEL.exit" 2>/dev/null)"
cat "$LABEL.leaks.txt" "$LABEL.peak.txt" 2>/dev/null
exit $code
