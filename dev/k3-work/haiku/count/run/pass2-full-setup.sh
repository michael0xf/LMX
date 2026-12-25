#!/bin/bash
# pass2-full-setup.sh (haiku, 24 December 2026): the full pass 2 of the count of f15eab394 (all 675 rows, one process per row, 20 s per row as in pass 1,
# so the hang rows stay comparable; their 300 s rerun is item 4). The harness is the one of pass2-v4-check.sh: LMX_LIBRARIES, the platforms of the arena,
# the loop of turns by Stub\again\turn, the exit of a turn that ended with success, the marks of the tool's read cleared, and the tree's html/.
# It makes a base of its own (links to the generation and to the version 4 wrapper) and prints nothing else: the lanes are started by the caller.
set -u
BASE=/tmp/k3-haiku-count-f15eab394
P2F=/tmp/k3-haiku-count-f15-pass2
test -e "$BASE/wrapper4/product/acceptance-run" || { echo "no version 4 wrapper"; exit 2; }
test ! -e "$P2F" || { echo "exists $P2F"; exit 2; }
mkdir -p "$P2F/wrapper" "$P2F/full/tables" || exit 2
ln -s "$BASE/wrapper4/product" "$P2F/wrapper/product" || exit 2
ln -s "$BASE/gen" "$P2F/gen" || exit 2
cp "$BASE/population.tsv" "$BASE/kernel-id" "$P2F/" || exit 2
touch "$P2F/pop-all"
echo "pass 2 base ready: $P2F ($(awk -F'\t' '$1 !~ /^#/' "$P2F/population.tsv" | wc -l) rows)"
