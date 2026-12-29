#!/bin/sh
# hunt227_way.sh (haiku, 27 Dec 2026): why the first flake runs answered 0 instead of the refusal 15. Two findings from the candidate tree's acceptance
# runner (tools/lmx_dev/acceptance_by_tool_wsl.sh): (1) a row whose note says `start: compact;` gets `start: compact` written under `recipe:` in its
# recipe, which the harness did not do; (2) the runner prepares with the long way (LMX_CASE_WAY unset) and its own LMX_PREPARE program, while the
# harness used the short way. This script runs the row once per way, each with the start line, and prints the time, the recipe, the tool's exit and
# its words. Output: way/short and way/long. Usage in the room: ROOM_WHO=haiku bash .../room_wsl_q.sh sh hunt227_way.sh
set -u
H=/tmp/k3-haiku-flake
CK=/tmp/k3-tree-opus-j227c
FILE=$CK/lmx-dev/kernel-3/tests/../programs/start_asking.lm2
PREP=$CK/tools/lmx_dev/prepare_case.sh
TOOL=/tmp/k3-coder-fast-j227c/generations/tool-gcc/lmx
OUT=$H/way
rm -rf "$OUT"
mkdir -p "$OUT" || exit 2
for way in short long; do
  W=$OUT/$way
  mkdir -p "$W/product" || exit 2
  t0=$(date +%s)
  if [ "$way" = short ]; then LMX_CASE_WAY=short; export LMX_CASE_WAY; else unset LMX_CASE_WAY; fi
  env -u LMX_CASE_CLOSURE LMX_DEV_TOOLS="$CK/tools/lmx_dev" sh "$PREP" "$CK/lmx-dev/kernel-3" "$W/sources" "$FILE" > "$W/prep.out" 2>&1
  prc=$?
  echo "== $way: prepare exit $prc in $(( $(date +%s) - t0 )) s; prepare says: $(head -n 1 "$W/prep.out" | cut -c1-160)"
  if [ "$prc" != 0 ]; then continue; fi
  sed -i 's/^recipe:$/recipe:\n    start: compact/' "$W/sources/recipe.lm2"
  echo "== $way recipe:"; head -n 12 "$W/sources/recipe.lm2" | cut -c1-160
  ( cd "$W" && ulimit -v 1241088 && exec timeout 1500 "$TOOL" "$W/sources/recipe.lm2" "$W/sources" "$W/sources/program.lm2" "$W/product" ) > "$W/tool.out" 2> "$W/tool.err" < /dev/null
  rc=$?
  echo "== $way tool exit $rc in $(( $(date +%s) - t0 )) s; words: $(cat "$W/tool.out" "$W/tool.err" | grep -v '^[[:space:]]*$' | paste -sd'|' - | cut -c1-500)"
done
echo "way check done $(date '+%H:%M:%S')"
