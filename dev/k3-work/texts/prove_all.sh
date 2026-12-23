#!/bin/sh
# prove_all.sh NAME: prove.sh NAME, then the whole acceptance on that build; only the reds are kept
cd "$(git rev-parse --show-toplevel)" || exit 2; B=build/texts; N=$1
sh dev/k3-work/texts/prove.sh "$N" || exit 1
[ -x "$B/$N/gen/3/lmx" ] || exit 1
rm -rf "${B:?}/${N:?}.acc" "${B:?}/${N:?}.acc.work"
python3 dev/k3-work/texts/window/window.py run --jobs 3 --minutes 30 "texts: the whole acceptance, $N" -- sh dev/k3-work/texts/texts_acceptance.sh "$B/$N/gen" "$B/$N.acc" --jobs 3 --table tools/lmx_dev/acceptance_cases.tsv > "$B/$N.acc.out" 2>&1
grep '|' "$B/$N.acc.out" | grep -v PASS | cut -c1-200; tail -2 "$B/$N.acc.out" | cut -c1-220
