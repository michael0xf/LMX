#!/bin/sh
# run.sh <programs> <first seed> <step of START.md> [<out folder>] : the tool in one command.
# It makes <programs> random programs (seeds <first seed>, +1, ...), sends each through every road (one.sh) and prints the sum:
# how many agreed, what the translator refused (counted by its words), how many calls SLJIT built no code for, and every program that differs.
# Environment: JOBS how many programs run at once (default: the processors); the variables of one.sh.
# Exit: 0 no program differs; 1 some do (their folders stay in the out folder, with every output); 2 a wrong call or no build.
set -u
N=${1:?usage: run.sh <programs> <first seed> <step> [<out folder>]}
FIRST=${2:?the first seed}
STEP=${3:?the step}
HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/../../../.." && pwd)
OUT=${4:-$REPO/build/cloud-fable-1/run-$STEP-$FIRST-$N}
B=${FUZZ_BUILD:-$REPO/build/cloud-fable-1/fuzz}
[ -x "$B/gen/lmx" ] && [ -x "$B/jit/lmx" ] || sh "$HERE/build.sh" "$B" || exit 2
mkdir -p "$OUT" || exit 2
# a run takes its own copy of the worker and of the built programs, so that a change of the tool while it runs does not reach it
# (26 December: a run of a thousand lost 921 programs to an edit of one.sh)
rm -rf "$OUT/tool" && mkdir -p "$OUT/tool" && cp "$HERE/one.sh" "$OUT/tool/one.sh" && cp -r "$B/gen" "$B/jit" "$OUT/tool/" || exit 2
export FUZZ_BUILD=$OUT/tool FUZZ_REPO=$REPO
JOBS=${JOBS:-$(nproc 2> /dev/null || echo 2)}
i=0
while [ "$i" -lt "$N" ]; do echo $((FIRST + i)); i=$((i + 1)); done | xargs -P "$JOBS" -I{} sh "$OUT/tool/one.sh" {} "$STEP" "$OUT"
cat "$OUT"/[0-9]*/verdict > "$OUT/verdicts.txt"
total=$(wc -l < "$OUT/verdicts.txt")
same=$(grep -c '^[0-9]* SAME' "$OUT/verdicts.txt")
diff=$(grep -c '^[0-9]* DIFF' "$OUT/verdicts.txt")
refused=$(grep -c '^[0-9]* REFUSED' "$OUT/verdicts.txt")
nogen=$(grep -c '^[0-9]* NOGEN' "$OUT/verdicts.txt")
echo "=== step $STEP, seeds $FIRST .. $((FIRST + N - 1)): $total programs; $same agree on every road; $diff differ; $refused refused by the translator; $nogen not generated"
awk '$2 == "SAME" || $2 == "DIFF" { for (f = 3; f <= NF; f++) { if (split($f, kv, "=") != 2) continue; if (kv[1] == "calls") calls += kv[2]; else if (kv[1] == "nocode") nocode += kv[2]; else if (split(kv[2], sn, "/") == 2) { s[kv[1]] += sn[1]; n[kv[1]] += sn[2] } } }
     END { printf "calls of the root: %d;", calls; m = split("c i gc gi j", order, " "); for (k = 1; k <= m; k++) { r = order[k]; if (r in n) printf " %s %d of %d agree;", r, s[r], n[r] } printf " SLJIT built no code for %d calls\n", nocode }' "$OUT/verdicts.txt"
if [ "$refused" != 0 ]; then
    echo "--- what the translator refused, by its words:"
    sed -n 's/^[0-9]* REFUSED //p' "$OUT/verdicts.txt" | sort | uniq -c | sort -rn | head -n 40
fi
ir=$(grep -c 'irefused=' "$OUT/verdicts.txt")
if [ "$ir" != 0 ]; then
    echo "--- what the interpreter refused (a letter that was not carried out), by its words:"
    sed -n 's/.*irefused=\(.*\)$/\1/p' "$OUT/verdicts.txt" | sort | uniq -c | sort -rn | head -n 40
fi
jr=$(grep -c 'jrefused=' "$OUT/verdicts.txt")
if [ "$jr" != 0 ]; then
    echo "--- what sys.translate refused while running, by its words:"
    sed -n 's/.*jrefused=\(.*\)$/\1/p' "$OUT/verdicts.txt" | sed 's/ irefused=.*//' | sort | uniq -c | sort -rn | head -n 40
fi
if [ "$diff" != 0 ]; then
    echo "--- the programs that differ:"
    grep '^[0-9]* DIFF' "$OUT/verdicts.txt" | head -n 60
    exit 1
fi
exit 0
