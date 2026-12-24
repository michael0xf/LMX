#!/bin/sh
# some_cases.sh NAME PARTS case ...: the named cases of the table (main's, with my rows) on the build build/texts/NAME, in PARTS that run at the same time, 2 places each
cd "$(git rev-parse --show-toplevel)" || exit 2; B=$PWD/build/texts; N=${1:?}; P=${2:?}; shift 2; T=$B/$N.some.tsv
awk -F'\t' 'NR==FNR{if($0 !~ /^#/ && NF){r[$1]=$0; k[++n]=$1} next} /^#/{print; next} ($1 in r){print r[$1]; d[$1]=1; next} {print} END{for(i=1;i<=n;i++) if(!(k[i] in d)) print r[k[i]]}' "${TEXTS_FOLDER:-dev/k3-work/texts}/ACCEPTANCE-ROWS.tsv" tools/lmx_dev/acceptance_cases.tsv > "$T"
set -- $(printf '%s\n' "$@" | awk '!s[$0]++')
for c in "$@"; do cut -f1 "$T" | grep -qx "$c" || { echo "no case $c"; exit 2; }; done
i=0
while [ $i -lt $P ]; do
    O="$B/$N.some$i"; rm -rf "${B:?}/${N:?}.some$i" "${B:?}/${N:?}.some$i.work"
    C=$(printf '%s\n' "$@" | awk -v p=$P -v i=$i 'n++ % p == i')
    python3 dev/k3-work/texts/window/window.py run --jobs 2 --minutes 5 "texts: cases of $N, part $((i+1)) of $P" -- sh dev/k3-work/texts/texts_acceptance.sh "$B/$N/gen" "$O" --jobs 2 --table "$T" $C > "$O.out" 2>&1 &
    i=$((i+1))
done
wait
echo "asked: $#; passed: $(cat "$B/$N".some?.out | grep '|' | grep -c PASS)"
cat "$B/$N".some?.out | grep '|' | grep -v PASS | cut -c1-220
