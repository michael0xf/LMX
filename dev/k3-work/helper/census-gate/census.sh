#!/bin/sh
# census.sh TOOL TREE OUT [names…]   (helper, 28 December 2026; a copy of sonnet's dev/k3-work/sonnet/census-gate/census.sh, changed by sonnet's task:
#   (а) the names are EVERY row of the acceptance table whose file is in ../programs/ and whose expected answer is a number (names_from_table.py),
#       not the sample of 159; names given on the command line replace them (a probe);
#   (б) the judging is three outcomes, from the case's own result and its run.out (census_md.py): the same answer (PASS), a refusal with its words,
#       WRONG (the entry's answer, SLJIT-OTHER, and the answer the row expects);
#   (в) the work goes in chunks (CENSUS_CHUNK names, default 100): each chunk has its own folder and its acceptance, and a chunk whose folder has done
#       is not run again, so an interrupted run goes on from its next chunk; CENSUS_JOBS (default 2) jobs of one chunk; one place of the room;
#   (г) the result is OUT/census.md: the words of refusal by count (the most first), then the WRONG answers, then every program.
# TREE: a tree with lmx-dev, tools, third_party and html (only read: the census works on a copy in OUT/tree). OUT: a folder under /tmp/k3-coder-*.
# Run through tools/lmx_dev/room_wsl.sh only. Sonnet's steps 1, 2 and 3 are kept as they were (the copy, the preparation program, run_whole.py).
set -u
HERE=$(cd "$(dirname "$0")" && pwd) || exit 2
TOOL=${1:?census: TOOL}
TREE=${2:?census: TREE}
OUT=${3:?census: OUT}
shift 3
CHUNK=${CENSUS_CHUNK:-100}
JOBS=${CENSUS_JOBS:-2}
case "$OUT" in
    /tmp/k3-coder-*) ;;
    *) echo "census: OUT must be under /tmp/k3-coder-* (the acceptance's rule)" >&2; exit 2 ;;
esac
for d in lmx-dev tools third_party html; do
    [ -d "$TREE/$d" ] || { echo "census: no $TREE/$d" >&2; exit 2; }
done
[ -x "$TOOL" ] || { echo "census: no tool $TOOL" >&2; exit 2; }
if [ -f "$TREE/tools/lmx_dev/case_closure.py" ]; then
    echo "census: refused: $TREE still has tools/lmx_dev/case_closure.py (before the merge of 26 December)" >&2
    exit 2
fi
mkdir -p "$OUT" || exit 2
T="$OUT/tree"

echo "=== 1) copy of the tree, the preparation program (once; a run that goes on keeps them)"
if [ ! -f "$OUT/tree.ready" ]; then
    rm -rf "$T"
    mkdir -p "$T/html" || exit 2
    for d in lmx-dev tools third_party; do
        cp -r "$TREE/$d" "$T/" || { echo "census: the copy of $d failed" >&2; exit 2; }
    done
    rm -f "$T"/lmx-dev/kernel-3/tests/t_*.lm2
    cp "$TREE"/html/*.md "$T/html/" || { echo "census: no html/*.md in $TREE" >&2; exit 2; }
    PROG=$(cd "$T" && sh tools/lmx_dev/prepare_program.sh "$TOOL" 2> "$OUT/prepare_program.err") || { echo "census: no preparation program (words: $OUT/prepare_program.err)" >&2; exit 2; }
    printf '%s\n' "$PROG" > "$OUT/prog.txt"
    touch "$OUT/tree.ready"
fi
PROG=$(cat "$OUT/prog.txt")
echo "preparation program: $PROG"

echo "=== 2) the names"
if [ "$#" -gt 0 ]; then
    printf '%s\n' "$@" > "$OUT/names.txt"
    echo "names: $# given on the command line (a probe)"
else
    python3 -B "$HERE/names_from_table.py" "$TREE" > "$OUT/names.txt" || { echo "census: names_from_table.py failed" >&2; exit 2; }
    echo "names: $(wc -l < "$OUT/names.txt" | tr -d ' ') from the acceptance table"
fi
rm -f "$OUT"/chunk-[0-9][0-9][0-9]
split -l "$CHUNK" -d -a 3 "$OUT/names.txt" "$OUT/chunk-"

echo "=== 3) the chunks: run_whole.py writes the harnesses of the chunk, the acceptance runs them"
for F in "$OUT"/chunk-[0-9][0-9][0-9]; do
    C=$(basename "$F")
    D="$OUT/$C.d"
    mkdir -p "$D" || exit 2
    if [ -f "$D/done" ]; then
        echo "$C: done before"
        continue
    fi
    python3 -B "$HERE/run_whole.py" "$T" /tmp/k3-sonnet-census-corpus "$F" "$PROG" > "$D/run_whole.out" 2>&1 || { echo "$C: run_whole.py failed (words: $D/run_whole.out)"; continue; }
    # the rows of run_whole.tsv are named t_NAME (the harness of each name): the acceptance is given those names
    CHUNK_NAMES=$(sed 's/^/t_/' "$F" | tr '\n' ' ')
    cp "$T/run_whole.tsv" "$D/run_whole.tsv" 2>/dev/null
    (cd "$T" && LMX_CASE_WAY=short timeout 7200 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$D/results" --jobs "$JOBS" --table "$T/run_whole.tsv" $CHUNK_NAMES > "$D/acceptance.log" 2>&1)
    echo "$C: acceptance exit $? ($(wc -l < "$F" | tr -d ' ') names)"
    touch "$D/done"
done

echo "=== 4) the markdown of the census"
python3 -B "$HERE/census_md.py" "$OUT" "$TREE" "$TOOL" > "$OUT/census.md" 2> "$OUT/census_md.err" || { echo "census: census_md.py failed (words: $OUT/census_md.err)"; exit 2; }
echo "census: $OUT/census.md"
echo "=== census done"
