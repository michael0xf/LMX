#!/bin/sh
# count.sh <tasks.tsv> <out folder of run.sh> : the rows of COUNT.tsv for the files of these cases, on the standard output:
#   file, cases (the one whose answers the row shows first), expected answer, where it is written, TinyCC, gcc -O1, interpreter,
#   outcome, refusals (`words @ method [whose]`)
# A case with the wrapper `walk:` is only translated and built: its answer is not checked, and the two other roads are `-`.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
TASKS=$1; OUT=$2
awk -F '\t' -v OFS='\t' -v out="$OUT" -v here="$HERE" '
    FILENAME == here "/INVENTORY.tsv" { expected[$1] = $7; source[$1] = $8; next }
    /^#/ { next }
    {
        id = $1; n = split($3, parts, " "); if ($2 == "walk:") walk[id] = 1
        for (i = 1; i <= n; i++) {
            if (!(parts[i] in seen)) { seen[parts[i]] = 1; order[++files] = parts[i] }
            cases[parts[i]] = cases[parts[i]] (cases[parts[i]] == "" ? "" : " ") id
            if (i == 1) main[parts[i]] = id
        }
    }
    function ok(a) { return a == "0" || index(a, "0 | Tool: ") == 1 }
    function number(a) { return a ~ /^[0-9]+($| \| |: )/ }
    function short(a) { sub(/ \| Tool: .*/, "", a); return length(a) > 260 ? substr(a, 1, 257) "..." : a }
    function verdict(id, t, g, i, r,   all) {
        all = t " " g " " i " " r
        if (walk[id]) {
            if (ok(t)) return "переводится и собирается, ответ не проверен"
            if (t ~ /^TinyCC/) return "C переводчика не собирается"
        } else {
            if (ok(t) && ok(g) && ok(i)) return "верно"
            if (t ~ /^TinyCC/) return ok(i) ? "C переводчика не собирается, интерпретатор верно" : "C переводчика не собирается"
            if (ok(t) && ok(g)) return "переводчик верно, интерпретатор отказывает"
            if (ok(i)) return "интерпретатор верно, переводчик отказывает"
            if (number(t) || number(g) || number(i)) return "ответ другой"
        }
        if (all ~ /not written|not interpreted/) return "отказ: ещё не записано"
        return "не запускается: другая причина"
    }
    END {
        for (k = 1; k <= files; k++) {
            f = order[k]; m = split(cases[f], ids, " "); id = (f in main) ? main[f] : ids[1]
            a = ""; r = ""; file = out "/" id "/answer"
            if ((getline a < file) <= 0) a = id "\tне прогнано\tне прогнано\tне прогнано"
            close(file); split(a, x, "\t")
            file = out "/" id "/refusals.tsv"
            while ((getline line < file) > 0) { split(line, y, "\t"); r = r (r == "" ? "" : " ;; ") y[1] " @ " y[2] " [" y[3] "]" }
            close(file)
            shown = id; for (j = 1; j <= m; j++) if (ids[j] != id) shown = shown " " ids[j]
            e = expected[f]; if (e == "") e = "-"
            print f, shown, e, source[f], short(x[2]), short(x[3]), short(x[4]), verdict(id, x[2], x[3], x[4], r), (r == "" ? "-" : r)
        }
    }
' "$HERE/INVENTORY.tsv" "$TASKS"
