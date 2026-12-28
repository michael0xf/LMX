#!/bin/sh
# RUN.sh (mac-haiku, 28 December 2026): immutable_interp.lm2 (rule 9.3.2) built and run by the tool, once. Not run yet.
#   sh RUN.sh <ИНСТРУМЕНТ> <ДЕРЕВО>
#   ИНСТРУМЕНТ: the tool's lmx binary (as mac_acceptance.sh runs it: <GEN>/3/lmx).
#   ДЕРЕВО: the tool's tree folder in the layout of a mac_acceptance.sh GEN folder: 3/lmx and sources/tests.
# The tree is copied (cp -R) to build/mac-haiku/immutable-interp; the tree itself is not changed. The copy gets the
# tool as 3/lmx and the case next to call_interp.lm2 in sources/tests; then mac_acceptance.sh runs this one case
# (its usage: GEN folder, out folder not there yet, case name). Prints one line: "RESULT 0" or "RESULT FAIL ...".
set -u
[ $# -eq 2 ] || { echo "usage: sh RUN.sh <tool lmx> <tree folder>" >&2; exit 2; }
HERE=$(cd "$(dirname "$0")" && pwd) || exit 2
ROOT=$(cd "$HERE/../../../../.." && pwd) || exit 2
TOOL=$1
TREE=$2
[ -f "$TOOL" ] && [ -x "$TOOL" ] || { echo "NOT BUILT: the tool is not an executable file: $TOOL"; exit 1; }
[ -d "$TREE/sources/tests" ] || { echo "NOT BUILT: the tree has no sources/tests: $TREE"; exit 1; }
[ -f "$ROOT/dev/k3-work/mac/mac_acceptance.sh" ] || { echo "NOT BUILT: no mac_acceptance.sh under $ROOT"; exit 1; }
TOOL=$(cd "$(dirname "$TOOL")" && pwd)/$(basename "$TOOL")
TREE=$(cd "$TREE" && pwd)
DST=$ROOT/build/mac-haiku/immutable-interp
OUT=$ROOT/build/mac-haiku/immutable-interp-out
LOG=$ROOT/build/mac-haiku/immutable-interp.log
cd "$ROOT" || exit 2
rm -rf "$DST" "$OUT" "$OUT.work" "$LOG"
mkdir -p "$ROOT/build/mac-haiku" || exit 2
cp -R "$TREE" "$DST" || { echo "NOT BUILT: the tree could not be copied to $DST"; exit 1; }
mkdir -p "$DST/3" && cp "$TOOL" "$DST/3/lmx" || { echo "NOT BUILT: the tool could not be put in $DST/3"; exit 1; }
cp "$HERE/immutable_interp.lm2" "$DST/sources/tests/" || { echo "NOT BUILT: the case could not be put in $DST/sources/tests"; exit 1; }
sh dev/k3-work/mac/mac_acceptance.sh "$DST" "$OUT" immutable_interp > "$LOG" 2>&1
rc=$?
if [ "$rc" -eq 0 ] && grep -q PASS "$OUT"/*/result.tsv 2> /dev/null; then
    echo "RESULT 0"
else
    v=$(cat "$OUT"/*/result.tsv 2> /dev/null | head -n 1 | cut -c1-240)
    echo "RESULT FAIL (acceptance exit $rc): ${v:-no result.tsv, the log is $LOG}"
fi
