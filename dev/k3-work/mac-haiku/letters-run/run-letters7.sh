#!/bin/sh
# run-letters7.sh (mac-haiku, 28 December 2026): the seventh round on the seventh generation (the group cell check of the rule takes
# the declaration and the record kinds): the three letter tables of the sixth round, the two boundary rows (for mac-opus), and the three
# repository rows with Cyrillic names. The outputs are build/mac-haiku/ov7-*.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
G=build/mac-haiku/letters-gen-overlay7
L=dev/k3-work/mac-haiku/letters-part
ACC=dev/k3-work/mac/mac_acceptance.sh
cp -f $L/programs/*.lm2 $G/sources/programs/ || exit 1
cp -f $L/tests/sys_names_roundtrip.lm2 $L/tests/sys_names_roundtrip_letter.lm2 $G/sources/tests/ || exit 1
run() {
    road=$1; table=$2; out=$3
    echo "=== table $table, road $road, out $out"
    if [ -e "$out" ] || [ -e "$out.work" ]; then echo "out exists, skipped: $out"; return 0; fi
    env LMX_CASE_WAY="$road" sh "$ACC" "$G" "$out" --table "$table" --jobs 2
    echo "=== exit $? for $out"
}
run long  $L/ACCEPTANCE-ROWS.tsv                 build/mac-haiku/ov7-letters-long
run long  $L/ACCEPTANCE-PAIR-ROWS.tsv            build/mac-haiku/ov7-pairs-long
run short $L/ACCEPTANCE-LETTER-ROWS.tsv          build/mac-haiku/ov7-letters-short
run long  $L/ACCEPTANCE-BOUNDARY-ROWS.tsv        build/mac-haiku/ov7-boundary-long
run short $L/ACCEPTANCE-BOUNDARY-LETTER-ROWS.tsv build/mac-haiku/ov7-boundary-short
run long  $L/ACCEPTANCE-CYRILLIC-ROWS.tsv        build/mac-haiku/ov7-cyrillic-long
run short $L/ACCEPTANCE-CYRILLIC-LETTER-ROWS.tsv build/mac-haiku/ov7-cyrillic-short
echo "=== letter rows of the seventh round done"
