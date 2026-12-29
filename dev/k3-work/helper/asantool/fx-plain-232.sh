#!/bin/sh
# fx-plain-232.sh (helper, 29 December 2026): the fx row of tree 232 by acceptance with the PLAIN tool (b/3/lmx, no ASan), to tell whether the TinyCC
# error of the product (lmx.c:192825, assignment from an incompatible pointer type) belongs to the tool or to the ASan build. The copy of tree 232 of
# the asantool run is used; the table is the fx row of that run. Its folder is new (the acceptance refuses an existing one).
set -u
TREE=/tmp/k3-coder-helper-asantool-232/tree
OUT=/tmp/k3-coder-helper-asantool-232/acc-fx-plain-tool
rm -rf "$OUT"
cd "$TREE" || exit 2
LMX_CASE_WAY=short LMX_KEEP=0 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$TREE" /tmp/k3-coder-fast-t232o/generations/b/3/lmx "$OUT" --jobs 1 --table /tmp/k3-coder-helper-asantool-232/fx-row.tsv fx_library_foldl_catch_all > "$OUT.out" 2>&1
echo "fx row, plain tool 232: exit $?"
cat "$OUT/results.tsv" 2>/dev/null | cut -c1-220
echo "== fx plain done"
