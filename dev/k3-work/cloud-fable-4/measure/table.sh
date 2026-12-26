#!/bin/sh
# table.sh JOINED STEPS: the rows of steps.sh's joined.tsv gathered into the steps of a .steps file, as a Markdown table, then the sums by part.
set -u
awk -F'\t' '
    FNR == NR { if (FNR > 1) { ir[$1] = $3; ms[$1] = $5; rss[$1] = $7; all += $3; time += $5 } next }
    /^#/ || NF < 4 { next }
    { n++; i = 0; m = 0; for (r = $1; r <= $2; r++) { i += ir[r]; m += ms[r] }
      part[$3] += i; pm[$3] += m
      printf "| %d | %s | %s | %.1f | %.1f | %.1f | %.1f | %.1f |\n", n, $4, $3, i / 1000000, 100 * i / all, m, 100 * m / time, rss[$2] }
    END { printf "\n"
      split("T G N C -", order, " ")
      for (k = 1; k <= 5; k++) { p = order[k]; printf "| %s | %.0f | %.1f | %.0f | %.1f |\n", p, part[p] / 1000000, 100 * part[p] / all, pm[p], 100 * pm[p] / time }
      printf "| all | %.0f | 100 | %.0f | 100 |\n", all / 1000000, time }' "$1" "$2"
