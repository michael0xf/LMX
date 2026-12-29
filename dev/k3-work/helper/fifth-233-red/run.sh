#!/bin/sh
# run.sh (helper, 29 December 2026; fifth's request, for opus): the nine red rows of 233D, run a second time on both tools, through the room.
# The tools: 233D (fifth's /tmp/k3-fifth-v233g/b/3/lmx) and the 232 release tool ($HOME/k3-tool/lmx). The tree is fifth's /tmp/k3-fifth-v233, not touched;
# its default table is tools/lmx_dev/acceptance_cases.tsv. LMX_KEEP=1 and LMX_CASE_WAY=short as fifth wrote; --jobs 3. Each tool's output folder is
# /tmp/k3-coder-helper-fifth-233-red-<tag>. At the end: one line per row and tool: the verdict, then the first words of its tool.err and run.err (verbatim, cut).
set -u
TREE=/tmp/k3-fifth-v233
ROWS="interpreter_whole aimed_computed_address_letter aimed_late_translate_letter aimed_late_translate_run assign_fixed assign_method_between assign_nested_words assign_swap_field result_array_pointer"
export LMX_KEEP=1 LMX_CASE_WAY=short
[ -d "$TREE" ] || { echo "no tree $TREE"; exit 2; }
for pair in 233D:/tmp/k3-fifth-v233g/b/3/lmx 232:$HOME/k3-tool/lmx; do
  tag=${pair%%:*}
  tool=${pair#*:}
  OUT=/tmp/k3-coder-helper-fifth-233-red-$tag
  if [ -e "$OUT" ]; then echo "out exists, not run: $OUT"; continue; fi
  echo "== tool $tag: $tool"
  bash "$TREE/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$TREE" "$tool" "$OUT" --jobs 3 $ROWS
  echo "== harness exit $? for $tag"
done
echo "== per row and tool (verdict; first words of tool.err and run.err):"
for c in $ROWS; do
  for tag in 233D 232; do
    OUT=/tmp/k3-coder-helper-fifth-233-red-$tag
    v=$(cut -f2 "$OUT/$c/result.tsv" 2>/dev/null | head -n 1)
    e=$(head -c 160 "$OUT/$c/tool.err" 2>/dev/null | tr '\n\t' '  ')
    r=$(head -c 160 "$OUT/$c/run.err" 2>/dev/null | tr '\n\t' '  ')
    echo "$c	$tag	${v:-none}	tool.err: ${e:--}	run.err: ${r:--}"
  done
done
echo "== red rows done $(date +%H:%M:%S)"
