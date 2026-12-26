#!/bin/sh
# assemble.sh : COUNT.tsv from count/*.tsv, one row per file. A checked run (count/10, 08, zero, check) wins over the walk; a file
# that needs LMX_Fn_Receivers (INVENTORY.tsv, column 6) is marked «ждёт FxKernel», and where it was not run its row says so.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE" || exit 2
{
    printf 'file\tcases\texpected\texpected_source\ttcc\tgcc\tinterpreter\toutcome\trefusals\n'
    awk -F '\t' -v OFS='\t' '
        FILENAME == "INVENTORY.tsv" { if (FNR > 1) { order[++n] = $1; lib[$1] = ($6 != "-" && $1 !~ /shared\/107_dirty_flag/); exp_[$1] = $7; src[$1] = $8 }; next }
        !($1 in row) { row[$1] = $0 }
        END {
            for (i = 1; i <= n; i++) {
                f = order[i]
                if (f in row) {
                    if (lib[f]) { m = split(row[f], c, "\t"); c[8] = "ждёт FxKernel"; row[f] = c[1]; for (j = 2; j <= m; j++) row[f] = row[f] OFS c[j] }
                    print row[f]
                } else print f, "-", exp_[f], src[f], "не запускалось", "не запускалось", "не запускалось", (lib[f] ? "ждёт FxKernel" : "не запускалось"), "-"
            }
        }
    ' INVENTORY.tsv $(for g in 10 08 zero check walk; do [ -f count/$g.tsv ] && echo count/$g.tsv; done)
} > COUNT.tsv
wc -l < COUNT.tsv
