#!/bin/sh
# mac-haiku, 28 December 2026: the letter rows of 231, second round (opus's points, fixed programs and expectations), on the generation with the second-round overlays (build/mac-haiku/letters-gen-overlay2), both roads. The programs of the tables are copied into that generation first.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
G=build/mac-haiku/letters-gen-overlay2
L=dev/k3-work/mac-haiku/letters-names
ACC=dev/k3-work/mac/mac_acceptance.sh
cp -f $L/programs/*.lm2 $G/sources/programs/ || exit 1
run() {
    road=$1; table=$2; out=$3
    echo "=== table $table, road $road, out $out"
    if [ -e "$out" ] || [ -e "$out.work" ]; then echo "out exists, skipped: $out"; return 0; fi
    env LMX_CASE_WAY="$road" sh "$ACC" "$G" "$out" --table "$table" --jobs 2
    echo "=== exit $? for $out"
}
run long  $L/ACCEPTANCE-ROWS.tsv              build/mac-haiku/ov2-letters-long
run long  $L/ACCEPTANCE-PAIR-ROWS.tsv         build/mac-haiku/ov2-pairs-long
run short $L/ACCEPTANCE-LETTER-ROWS.tsv       build/mac-haiku/ov2-letters-short
echo "=== all letter rows of the second round done"
