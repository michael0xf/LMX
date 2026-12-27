#!/bin/sh
# last_tool_set.sh TOOL (haiku, 27 December 2026; Opus's last-tool set): on the tool given (the last tool of 226), the three class-A rows, the ten sample
# rows of the 445 (first row of each chunk list), run by the books' check.py as the books run them (statements, then operators), and the ten catch copies
# of the W rows (run_wcatch.py, the DIRECT root). Environment as the books' runs (CC, ATOMIC, JOBS 1). Results in /tmp/k3-last226/. Run in the room.
set -u
TOOL=$1
R=/mnt/c/Nyasha_Planet/LMX
B=$R/dev/k3-work/astra-web/books
O=/tmp/k3-last226
mkdir -p "$O" || exit 2
export CC=/tmp/k3-haiku-otherwise/shims/cc ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 JOBS=1 TOOL="$TOOL"
cd "$R" || exit 2
python3 -B "$B/check.py" s2353/02a.lm2 s2353/02b.lm2 s2370/03a.lm2 g0011/01a.lm2 g0577/02b.lm2 g1225/01a.lm2 s0618/06a.lm2 s1349/01a.lm2 s2148/01a.lm2 s3097/01a.lm2 > "$O/statements.tsv" 2> "$O/statements.err"
echo "statements exit $?" >> "$O/log.txt"
python3 -B "$B/check.py" --operators b0039/01a.lm2 o-call0100/01b.lm2 > "$O/operators.tsv" 2> "$O/operators.err"
echo "operators exit $?" >> "$O/log.txt"
python3 -B "$R/dev/k3-work/haiku/w-catch/run_wcatch.py" > "$O/wcatch.tsv" 2> "$O/wcatch.err"
echo "wcatch exit $? $(date '+%H:%M:%S')" >> "$O/log.txt"
