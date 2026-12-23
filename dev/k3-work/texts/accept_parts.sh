#!/bin/sh
# accept_parts.sh NAME [PARTS=4]: the whole acceptance on the build build/texts/NAME in parts that run at the same time, each with 2 places of its own
# asked of window.py (a part waits for its places, so the machine is never given more than its 8). Every case of the table is in exactly one part.
cd "$(git rev-parse --show-toplevel)" || exit 2; B=$PWD/build/texts; N=${1:?}; P=${2:-4}; T=$B/$N.table.tsv
# the table of main, with my rows in place of those of the same name and after them the new ones
awk -F'\t' 'NR==FNR{if($0 !~ /^#/ && NF){r[$1]=$0; k[++n]=$1} next} /^#/{print; next} ($1 in r){print r[$1]; d[$1]=1; next} {print} END{for(i=1;i<=n;i++) if(!(k[i] in d)) print r[k[i]]}' dev/k3-work/texts/ACCEPTANCE-ROWS.tsv tools/lmx_dev/acceptance_cases.tsv > "$T"
[ -x "$B/$N/gen/3/lmx" ] || { echo "no build $N"; exit 2; }
while python3 dev/k3-work/texts/window/window.py list | grep 'texts: acceptance of' | grep -qv "of $N,"; do sleep 10; done
i=0
while [ $i -lt $P ]; do
    O="$B/$N.part$i"; rm -rf "${B:?}/${N:?}.part$i" "${B:?}/${N:?}.part$i.work"
    C=$(grep -v '^#' $T | cut -f1 | awk -v p=$P -v i=$i 'NF && n++ % p == i')
    python3 dev/k3-work/texts/window/window.py run --jobs 2 --minutes 12 "texts: acceptance of $N, part $((i+1)) of $P" -- sh dev/k3-work/texts/texts_acceptance.sh "$B/$N/gen" "$O" --jobs 2 --table $T $C > "$O.out" 2>&1 &
    i=$((i+1))
done
wait
echo "cases in the table: $(grep -v '^#' $T | awk 'NF' | wc -l | tr -d ' '); passed: $(cat "$B/$N".part?.out | grep '|' | grep -c PASS)"
cat "$B/$N".part?.out | grep '|' | grep -v PASS | cut -c1-220
grep -h '===\|window: over' "$B/$N".part?.out | cut -c1-200
