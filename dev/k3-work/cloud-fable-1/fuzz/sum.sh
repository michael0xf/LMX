#!/bin/sh
# sum.sh <step> <out folder> : the sum of a run of run.sh, also of one that was stopped: how many programs agreed, what the translator
# refused (counted by its words), the answers of every road, the known faults of the compiler, the refusals of the interpreter and of
# sys.translate by their words, and every program that differs. Exit: 0 no program differs; 1 some do.
set -u
STEP=${1:?usage: sum.sh <step> <out folder>}
OUT=${2:?the out folder of run.sh}
ls "$OUT" | grep '^[0-9][0-9]*$' | sort -n | while read -r d; do cat "$OUT/$d/verdict" 2> /dev/null; done > "$OUT/verdicts.txt"
total=$(wc -l < "$OUT/verdicts.txt")
same=$(grep -c '^[0-9]* SAME' "$OUT/verdicts.txt")
diff=$(grep -c '^[0-9]* DIFF' "$OUT/verdicts.txt")
refused=$(grep -c '^[0-9]* REFUSED' "$OUT/verdicts.txt")
nogen=$(grep -c '^[0-9]* NOGEN' "$OUT/verdicts.txt")
echo "=== step $STEP, seeds $(head -n 1 "$OUT/verdicts.txt" | cut -d' ' -f1) .. $(tail -n 1 "$OUT/verdicts.txt" | cut -d' ' -f1): $total programs; $same agree on every road; $diff differ; $refused refused by the translator; $nogen not generated"
awk '$2 == "SAME" || $2 == "DIFF" { for (f = 3; f <= NF; f++) { if (split($f, kv, "=") != 2) continue; if (kv[1] == "calls") calls += kv[2]; else if (kv[1] == "nocode") nocode += kv[2]; else if (kv[1] == "skipped") skipped += kv[2]; else if (split(kv[2], sn, "/") == 2) { s[kv[1]] += sn[1]; n[kv[1]] += sn[2] } } }
     END { printf "calls of the root: %d;", calls; m = split("c i gc gi j", order, " "); for (k = 1; k <= m; k++) { r = order[k]; if (r in n) printf " %s %d of %d agree;", r, s[r], n[r] } printf " SLJIT built no code for %d calls, and the road skipped %d calls after such a call\n", nocode, skipped; if (n["j"] + 0 == 0) printf "j compared 0 of %d: this road is not checked\n", calls; else printf "j compared %d of %d calls, agree %d\n", n["j"], calls, s["j"] }' "$OUT/verdicts.txt"
if [ "$refused" != 0 ]; then
    echo "--- what the translator refused, by its words:"
    sed -n 's/^[0-9]* REFUSED //p' "$OUT/verdicts.txt" | sort | uniq -c | sort -rn | head -n 40
fi
kn=$(grep -c 'known=' "$OUT/verdicts.txt")
[ "$kn" = 0 ] || echo "--- $kn of the programs that agree show a known fault of the pinned TinyCC on the road c (known_tcc.sed): $(grep 'known=' "$OUT/verdicts.txt" | cut -d' ' -f1 | tr '\n' ' ')"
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
