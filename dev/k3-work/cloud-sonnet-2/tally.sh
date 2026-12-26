#!/bin/sh
# tally.sh : for each row of causes.tsv, how many programs (cases) of COUNT.tsv wait on these words, and how many of them in the
# example's own text. A case counts once, by its own row (the case whose answers a row shows stands first in the row).
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
awk -F '\t' '
    FILENAME ~ /causes\.tsv$/ { if ($0 !~ /^#/) { road[++n] = $1; re[n] = $2; prog[n] = $3 }; next }
    FNR == 1 { next }
    {
        split($2, c, " "); id = c[1]
        if (id in seen) next
        seen[id] = 1; total++
        for (i = 1; i <= n; i++) {
            if (road[i] == "I") { if ($7 ~ re[i]) hit[i]++; continue }
            m = split($9, part, " ;; "); any = 0; own = 0
            for (j = 1; j <= m; j++) if (part[j] ~ re[i]) { any = 1; if (part[j] ~ /\[example\]$/) own = 1 }
            # a refusal of the translator that the interpreter road alone meets at its own translation
            if ($7 ~ /^Tool / && $7 ~ re[i]) any = 1
            hit[i] += any; ex[i] += own
        }
    }
    END {
        printf "cases\t%d\n", total
        for (i = 1; i <= n; i++) printf "%s\t%d\t%d\t%s\t%s\n", road[i], hit[i], ex[i], prog[i], re[i]
    }
' "$HERE/causes.tsv" "$HERE/COUNT.tsv" | { IFS= read -r first; echo "$first"; sort -t "$(printf '\t')" -k1,1r -k2,2nr; }
