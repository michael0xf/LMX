#!/bin/sh
# dev/k3-work/mac-haiku/catalogue/parity_test.sh [REFERENCE.sqlite] (mac-haiku, 25 December 2026): the two checks of parity.sh. (1) The
# reference against itself must be green (exit 0). (2) The reference against a copy with ONE value of one table changed (substitute.py)
# must be red (exit 1) and print that row. The copy goes to build/mac-haiku/catalogue/test/. Exit 0 when both hold, else 1 or 2.
set -u
[ -f tools/lmx_dev/catalogue.py ] || { echo "run it from the root of the checkout" >&2; exit 2; }
REF=${1:-build/mac-haiku/catalogue/reference/program/build.sqlite}
HERE=dev/k3-work/mac-haiku/catalogue
D=build/mac-haiku/catalogue/test
[ -f "$REF" ] || { echo "no reference database: $REF" >&2; exit 2; }
mkdir -p "$D" || exit 2
rm -f "$D/changed.sqlite"
sh "$HERE/parity.sh" "$REF" "$REF" > "$D/same.out" 2>&1
same=$?
python3 -B "$HERE/substitute.py" "$REF" "$D/changed.sqlite" > "$D/substitute.out" 2>&1 || { cat "$D/substitute.out"; exit 2; }
sh "$HERE/parity.sh" "$REF" "$D/changed.sqlite" > "$D/changed.out" 2>&1
changed=$?
echo "(1) the same file, twice: exit $same"
cat "$D/same.out"
echo "(2) $(cat "$D/substitute.out")"
echo "(2) the reference against the changed copy: exit $changed"
cat "$D/changed.out"
[ "$same" = 0 ] && [ "$changed" = 1 ] && echo "parity test: both hold" && exit 0
echo "parity test: FAILED (expected exit 0 then 1)" >&2
exit 1
