#!/bin/sh
# count.sh <tasks.tsv> <out folder of run.sh> : the rows of COUNT.tsv for the files of these cases, on the standard output:
#   file, cases, expected answer, where it is written, TinyCC, gcc -O1, interpreter, outcome, refusals (`words @ method [whose]`)
# A file of several cases (a shared part) gets one row; its cases are named. The first file of a case is the example itself.
# book.tsv beside this script (file TAB words) overrides the outcome of a file whose text the current book does not allow.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
TASKS=$1; OUT=$2
awk -F '\t' -v OFS='\t' -v out="$OUT" -v here="$HERE" '
    FILENAME == here "/INVENTORY.tsv" { expected[$1] = $7; source[$1] = $8; next }
    FILENAME == here "/book.tsv" { if ($0 !~ /^#/) book[$1] = $2; next }
    /^#/ { next }
    {
        id = $1; n = split($3, parts, " ")
        for (i = 1; i <= n; i++) {
            if (!(parts[i] in seen)) { seen[parts[i]] = 1; order[++files] = parts[i] }
            cases[parts[i]] = cases[parts[i]] (cases[parts[i]] == "" ? "" : " ") id
            if (i == 1) main[parts[i]] = id
        }
    }
    function ok(a) { return a == "0" || index(a, "0 | Tool: ") == 1 }
    function number(a) { return a ~ /^[0-9]+($| \| |: )/ }
    function short(a) { sub(/ \| Tool: .*/, "", a); return length(a) > 260 ? substr(a, 1, 257) "..." : a }
    END {
        for (k = 1; k <= files; k++) {
            f = order[k]; split(cases[f], ids, " "); id = (f in main) ? main[f] : ids[1]
            a = ""; r = ""; file = out "/" id "/answer"
            if ((getline a < file) <= 0) a = id "\tне прогнано\tне прогнано\tне прогнано"
            close(file); split(a, x, "\t")
            file = out "/" id "/refusals.tsv"
            while ((getline line < file) > 0) { split(line, y, "\t"); r = r (r == "" ? "" : " ;; ") y[1] " @ " y[2] " [" y[3] "]" }
            close(file)
            if (ok(x[2]) && ok(x[3]) && ok(x[4])) verdict = "верно"
            else if (number(x[2]) || number(x[3]) || number(x[4])) verdict = "ответ другой или не на всех дорогах"
            else if (r ~ /not written|not interpreted/ || x[4] ~ /not written|not interpreted/) verdict = "отказ: ещё не записано"
            else verdict = "не запускается: другая причина"
            if (f in book) verdict = "отказ: пример против книги (" book[f] ")"
            e = expected[f]; if (e == "") e = "-"
            shown = id; for (j = 1; j in ids; j++) if (ids[j] != id) shown = shown " " ids[j]
            print f, shown, e, source[f], short(x[2]), short(x[3]), short(x[4]), verdict, (r == "" ? "-" : r)
        }
    }
' "$HERE/INVENTORY.tsv" "$([ -f "$HERE/book.tsv" ] && echo "$HERE/book.tsv" || echo /dev/null)" "$TASKS"
