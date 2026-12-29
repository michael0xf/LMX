#!/bin/sh
# hunt227_prepcheck.sh (haiku, 27 Dec 2026): the preparer's two calls for the row start_compact_asks, with the runner's environment and the long way:
# A: three arguments (no entry), as the way check did; B: four arguments with `-` as the entry, as the flake harness did. The recipe of each is
# printed, the start line of the note is added to both as the runner adds it, and the candidate tool runs on each. Output in /tmp/k3-haiku-flake/prepcheck.
set -u
CK=/tmp/k3-tree-opus-j227c
FILE=$CK/lmx-dev/kernel-3/tests/../programs/start_asking.lm2
PREP=$CK/tools/lmx_dev/prepare_case.sh
TOOL=/tmp/k3-coder-fast-j227c/generations/tool-gcc/lmx
OUT=/tmp/k3-haiku-flake/prepcheck
rm -rf "$OUT"
mkdir -p "$OUT" || exit 2
unset LMX_CASE_WAY
for v in A B; do
  W=$OUT/$v
  mkdir -p "$W/product"
  if [ "$v" = A ]; then
    env -u LMX_CASE_CLOSURE LMX_DEV_TOOLS="$CK/tools/lmx_dev" sh "$PREP" "$CK/lmx-dev/kernel-3" "$W/sources" "$FILE" > "$W/prep.out" 2>&1 < /dev/null
  else
    env -u LMX_CASE_CLOSURE LMX_DEV_TOOLS="$CK/tools/lmx_dev" sh "$PREP" "$CK/lmx-dev/kernel-3" "$W/sources" "$FILE" "-" > "$W/prep.out" 2>&1 < /dev/null
  fi
  echo "== $v: prepare exit $?"
  echo "== $v recipe before the start line:"; cat "$W/sources/recipe.lm2"
  sed -i 's/^recipe:$/recipe:\n    start: compact/' "$W/sources/recipe.lm2"
  ( cd "$W" && ulimit -v 1241088 && exec timeout 900 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2> "$W/tool.err" < /dev/null
  echo "== $v tool exit $? ; words: $(cat "$W/tool.out" "$W/tool.err" | grep -v '^[[:space:]]*$' | paste -sd'|' - | cut -c1-300)"
done
echo "prepcheck done $(date '+%H:%M:%S')"
