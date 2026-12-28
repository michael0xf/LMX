#!/bin/sh
# mac-haiku, 28 December 2026: the letter rows of 231 on the generation with the letter-check overlays (GENERATIONS EQUAL, build/mac-haiku/letters-gen-overlay), both roads, in turn.
cd /Users/mtk0xf/nyahska_planet/git/LMX || exit 1
GEN=build/mac-haiku/letters-gen-overlay
ACC=dev/k3-work/mac/mac_acceptance.sh
run() {
    road=$1; table=$2; out=$3
    echo "=== table $table, road $road, out $out"
    if [ -e "$out" ] || [ -e "$out.work" ]; then echo "out exists, skipped: $out"; return 0; fi
    env LMX_CASE_WAY="$road" sh "$ACC" "$GEN" "$out" --table "$table" --jobs 2
    echo "=== exit $? for $out"
}
run long  dev/k3-work/mac-haiku/letters-names/ACCEPTANCE-ROWS.tsv        build/mac-haiku/ov-letters-long
run long  dev/k3-work/mac-haiku/letters-names/ACCEPTANCE-PAIR-ROWS.tsv   build/mac-haiku/ov-pairs-long
run short dev/k3-work/mac-haiku/letters-names/ACCEPTANCE-LETTER-ROWS.tsv build/mac-haiku/ov-letters-short
echo "=== letter tables done"
