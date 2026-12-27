#!/bin/sh
# census.sh TOOL TREE OUT [names…] [--write-last]   (WSL; helper, 27 December 2026: sonnet's task, the census of sys.translate in one command, run by
# The gate of a release (opus, 27 December): the copy of record, taken from dev/k3-work/helper/census; last.tsv beside is the table of the last release, by names.
# opus before each release)
#   TOOL   the lmx binary (e.g. /home/mtk/k3-tool/lmx)
#   TREE   a tree with lmx-dev, tools, third_party and html (the main checkout: only read). The census runs on a tree AFTER the merge of 26 December:
#          a tree that still has tools/lmx_dev/case_closure.py is refused (opus, 27 December)
#   OUT    a folder under /tmp/k3-coder-… (the acceptance's rule for its out folder)
#   names  the cases of the census's table (t_NAME); none: all of them (the 159 written from the sample.txt of this folder)
# Steps: 1) a copy of TREE's lmx-dev, tools, third_party in OUT/tree, the t_*.lm2 of an earlier census removed from its tests, and TREE's html/*.md
#        beside it (without them doc_examples answers 2);
#        2) the preparation program of the copy (tools/lmx_dev/prepare_program.sh with TOOL), then run_whole.py (this folder) writes the harness of every
#        name of sample.txt that is a case of the table: its first line `# with:` names the files of the original's closure, which the program gives
#        (no hook, no LMX_CASE_CLOSURE: the common path, as any test's);
#        3) the acceptance by the tool over that table (or the given names);
#        4) sum.py's outcomes (dev/k3-work/cloud-opus/census/sum.py, a copy here), and OUT/table.tsv: name, class, refusal form (census_table.py: a case the
#           preparation refused by itself is «not prepared», never among wrong and never among no code);
#        5) census_table.py compares with last.tsv (this folder): the changed classes, the new and the missing names; exit 1 if a case is WRONG or
#           fewer cases are right. --write-last rewrites last.tsv from this table (a run without names only).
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
# the census runs on a tree after the merge of 26 December: the program's closure is what the harnesses take (their first line); a tree that still has
# the retired case_closure.py is refused before any copy is made (opus, 27 December)
if [ -f "$TREE/tools/lmx_dev/case_closure.py" ]; then
    echo "census: refused: $TREE still has tools/lmx_dev/case_closure.py (before the merge of 26 December); the census runs on a tree after the merge" >&2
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

echo "=== 2) the preparation program of the copy, and the harnesses of the sample ($(wc -l < "$HERE/sample.txt") names)"
PROG=$(cd "$T" && sh tools/lmx_dev/prepare_program.sh "$TOOL" 2> "$OUT/prepare_program.err") || { echo "census: no preparation program (its words: $OUT/prepare_program.err)" >&2; exit 2; }
echo "preparation program: $PROG"
python3 -B "$HERE/run_whole.py" "$T" /tmp/k3-sonnet-census-corpus "$HERE/sample.txt" "$PROG" || { echo "census: run_whole.py failed" >&2; exit 2; }
if [ -z "$NAMES" ]; then
    NAMES=$(grep -v '^#' "$T/run_whole.tsv" | cut -f1 | tr '\n' ' ')
fi
echo "cases to run: $(echo $NAMES | wc -w)"

echo "=== 3) the acceptance by the tool: $TOOL"
cd "$T" || exit 2
LMX_KEEP=0 LMX_CASE_WAY=short timeout 7200 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT/results" --jobs ${CENSUS_JOBS:-3} --table "$T/run_whole.tsv" $NAMES > "$OUT/acceptance.log" 2>&1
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
