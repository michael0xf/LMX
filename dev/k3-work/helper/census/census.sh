#!/bin/sh
# census.sh TOOL TREE OUT [names…] [--write-last]   (WSL; helper, 27 December 2026: sonnet's task, the census of sys.translate in one command, run by
# opus before each release)
#   TOOL   the lmx binary (e.g. /home/mtk/k3-tool/lmx)
#   TREE   a tree with lmx-dev, tools, third_party and html (the main checkout: only read)
#   OUT    a folder under /tmp/k3-coder-… (the acceptance's rule for its out folder)
#   names  the cases of the census's table (t_NAME); none: all of them (the 159 written from the sample.txt of this folder)
# 27 December 2026: REFUSED on a tree whose acceptance unsets LMX_CASE_CLOSURE or lacks tools/lmx_dev/case_closure.py (the merge of 26 December, the
# tree of 610f32d9d): the closure hook is not read there, so the classes would not be the census's. Until the harnesses get a closure of the program's kind,
# the census runs only on a tree before that merge.
# Steps: 1) a copy of TREE's lmx-dev, tools, third_party in OUT/tree, the t_*.lm2 of an earlier census removed from its tests, and TREE's html/*.md
#        beside it (without them doc_examples answers 2);
#        2) run_whole.py (this folder) writes the harness of every name of sample.txt that is a case of the table, and the table run_whole.tsv;
#        3) the acceptance by the tool over that table (or the given names), with the closure hook of run_whole (LMX_CASE_CLOSURE);
#        4) sum.py's outcomes (dev/k3-work/cloud-opus/census/sum.py, a copy here), and OUT/table.tsv: name, class, refusal form;
#        5) census_table.py compares with last.tsv (this folder): the changed classes, the new and the missing names; exit 1 if a case is WRONG or
#           fewer cases are right. --write-last rewrites last.tsv from this table.
set -u
HERE=$(cd "$(dirname "$0")" && pwd) || exit 2
TOOL=${1:?census: TOOL}
TREE=${2:?census: TREE}
OUT=${3:?census: OUT}
shift 3
WRITE_LAST=0
NAMES=""
for a in "$@"; do
    case "$a" in
        --write-last) WRITE_LAST=1 ;;
        *) NAMES="$NAMES $a" ;;
    esac
done
# with names, the run is a subset: it is compared with those names only, and it never writes last.tsv (27 December, sonnet)
SUBSET=0
if [ -n "$NAMES" ]; then SUBSET=1; fi
if [ "$WRITE_LAST" = 1 ] && [ "$SUBSET" = 1 ]; then
    echo "census: --write-last is refused with names: only a census of all the cases writes last.tsv (run it without names)" >&2
    exit 2
fi
case "$OUT" in
    /tmp/k3-coder-*) ;;
    *) echo "census: OUT must be under /tmp/k3-coder-* (the acceptance's rule)" >&2; exit 2 ;;
esac
for d in lmx-dev tools third_party html; do
    [ -d "$TREE/$d" ] || { echo "census: no $TREE/$d" >&2; exit 2; }
done
[ -x "$TOOL" ] || { echo "census: no tool $TOOL" >&2; exit 2; }
# the census's closure is the hook of LMX_CASE_CLOSURE (run_whole_closure.sh, which calls tools/lmx_dev/case_closure.py). After the merge of 26 December the
# acceptance unsets LMX_CASE_CLOSURE for every preparation (one way) and case_closure.py is retired: on such a tree this census would measure the
# program's own closure, not its own. It refuses before any copy is made (27 December, helper; sonnet's census-gate has the same hook).
if grep -q 'env -u LMX_CASE_CLOSURE' "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" 2> /dev/null || [ ! -f "$TREE/tools/lmx_dev/case_closure.py" ]; then
    echo "census: refused: the preparation of $TREE does not read LMX_CASE_CLOSURE (the acceptance unsets it; case_closure.py is retired), so this census would measure the program's own closure; no copy was made" >&2
    exit 2
fi
T="$OUT/tree"
rm -rf "$T" "$OUT/results"
mkdir -p "$T/html" || exit 2

echo "=== 1) copy of the tree: lmx-dev, tools, third_party; html/*.md"
for d in lmx-dev tools third_party; do
    cp -r "$TREE/$d" "$T/" || { echo "census: the copy of $d failed" >&2; exit 2; }
done
rm -f "$T"/lmx-dev/kernel-3/tests/t_*.lm2
cp "$TREE"/html/*.md "$T/html/" || { echo "census: no html/*.md in $TREE" >&2; exit 2; }

echo "=== 2) the harnesses of the sample ($(wc -l < "$HERE/sample.txt") names)"
python3 -B "$HERE/run_whole.py" "$T" /tmp/k3-sonnet-census-corpus "$HERE/sample.txt" || { echo "census: run_whole.py failed" >&2; exit 2; }
if [ -z "$NAMES" ]; then
    NAMES=$(grep -v '^#' "$T/run_whole.tsv" | cut -f1 | tr '\n' ' ')
fi
echo "cases to run: $(echo $NAMES | wc -w)"

echo "=== 3) the acceptance by the tool: $TOOL"
export LMX_CASE_CLOSURE="$T/run_whole_closure.sh"
cd "$T" || exit 2
LMX_KEEP=0 LMX_CASE_WAY=short timeout 7200 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT/results" --jobs 3 --table "$T/run_whole.tsv" $NAMES > "$OUT/acceptance.log" 2>&1
echo "acceptance exit $? (its log: $OUT/acceptance.log)"

echo "=== 4) outcomes (sum.py) and the table"
python3 -B "$HERE/sum.py" "$OUT/results"
FLAGS=""
if [ "$SUBSET" = 1 ]; then FLAGS="--subset"; fi
if [ "$WRITE_LAST" = 1 ]; then FLAGS="$FLAGS --write-last"; fi
python3 -B "$HERE/census_table.py" "$OUT/results" "$OUT/table.tsv" "$HERE/last.tsv" $FLAGS
rc=$?
echo "=== census exit $rc"
exit $rc
