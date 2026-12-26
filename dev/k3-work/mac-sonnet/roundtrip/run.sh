#!/bin/sh
# run.sh JUDGE ROOT LIST OUT: one process per file of LIST (paths relative to ROOT); OUT gets `path<tab>verdict<tab>code<tab>words`, the counts follow
set -u
J=$1; ROOT=$2; LIST=$3; OUT=$4; : > "$OUT"
while IFS= read -r f; do
    said=$(LMX_KERNEL_TEST_ROOT=$ROOT LMX_JUDGE_FILE=$f perl -e 'alarm 20; exec @ARGV' "$J" 2>&1); status=$?
    line=$(printf '%s\n' "$said" | grep '^JUDGE ' | tail -1)
    if [ -n "$line" ]; then
        printf '%s\t%s\t%s\t%s\n' "$f" "$(echo "$line" | awk '{print $2}')" "$(echo "$line" | awk '{print $3}')" "$(echo "$line" | cut -d' ' -f4- | cut -c1-200)" >> "$OUT"
    elif [ $status = 142 ]; then printf '%s\thang\t%s\t\n' "$f" "$status" >> "$OUT"
    else printf '%s\tcrash\t%s\t%s\n' "$f" "$status" "$(printf '%s' "$said" | tail -1 | cut -c1-200)" >> "$OUT"
    fi
done < "$LIST"
echo "files $(wc -l < "$OUT" | tr -d ' ')"; awk -F'\t' '{n[$2]++} END {for (k in n) print k, n[k]}' "$OUT" | sort -k2 -rn
