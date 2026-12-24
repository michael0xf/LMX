#!/bin/bash
# cast_check.sh (haiku, 24 December 2026): the four cast cases of cast-cases/ checked by the acceptance driver on a copy of main befda36a8 (the test
# files and the rows are added to the copy only); the tool is product 2 of befda36a8 (TinyCC). Output: /tmp/k3-coder-haiku-cast (results.tsv).
set -u
SRC=/tmp/k3-haiku-tree-befda36a8
CK=/tmp/k3-haiku-cast-tree
C=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/cast-cases
TOOL=/tmp/k3-haiku-gen-befda36a8/b/3/lmx
OUT=/tmp/k3-coder-haiku-cast
if [ ! -d "$CK" ]; then cp -a "$SRC" "$CK" || exit 2; fi
for f in cast_paren cast_noparen cast_block_return cast_block_assign; do cp "$C/$f.lm2" "$CK/lmx-dev/kernel-3/tests/$f.lm2" || exit 2; done
if ! grep -q '^cast_paren' "$CK/tools/lmx_dev/acceptance_cases.tsv"; then cat "$C/rows.tsv" >> "$CK/tools/lmx_dev/acceptance_cases.tsv"; fi
bash "$CK/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$CK" "$TOOL" "$OUT" cast_paren cast_noparen cast_block_return cast_block_assign
echo "CAST-END $(date +%H:%M:%S)"
