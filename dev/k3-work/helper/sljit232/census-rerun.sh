#!/bin/sh
# census-rerun.sh (helper, 29 December 2026): the four census cases that timed out (exit 124) in the census of the final tree, run alone on the same
# copy with the same tool and closure, one at a time (--jobs 1). Through room_wsl.sh.
set -u
TREE=/tmp/k3-helper-sljit232/census-tree
TOOL=/tmp/k3-coder-fast-s232p6/generations/tool-gcc/lmx
OUT=/tmp/k3-coder-helper-sljit232-rerun
test -x "$TOOL" || { echo "no tool"; exit 2; }
rm -rf "$OUT"
awk -F'\t' '$1=="t_endturn_deep"||$1=="t_keep_bare"||$1=="t_post_main_fails"||$1=="t_root_turns_three"' "$TREE/run_whole.tsv" > "$TREE/rerun-timeouts.tsv"
echo "rows: $(wc -l < "$TREE/rerun-timeouts.tsv")"
export LMX_CASE_CLOSURE="$TREE/run_whole_closure.sh"
cd "$TREE" || exit 2
LMX_CASE_WAY=short LMX_KEEP=0 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$TREE" "$TOOL" "$OUT" --jobs 1 --table "$TREE/rerun-timeouts.tsv" t_endturn_deep t_keep_bare t_post_main_fails t_root_turns_three
echo "rerun acceptance exit $?"
cat "$OUT/results.tsv" 2>/dev/null
echo "== rerun done"
