#!/bin/bash
# run_one.sh (haiku): translate one program of this folder through the shared translator on a root; prints the exit and the words
set -u
ROOT=$1; TOOL=$2; FILE=$3
PD=$(cd "$(dirname "$0")" && pwd)
K3=$ROOT/lmx-dev/kernel-3
name=$(basename "$FILE" .lm2)
D=/tmp/k3-refusal-$name-$(date +%H%M%S)
mkdir -p "$D/src/product"
if ! sh "$ROOT/tools/lmx_dev/prepare_case.sh" "$K3" "$D/src" "$FILE" 'Case\run' > "$D/prep.out" 2>&1; then echo "$name PREPARE exit $?: $(head -n1 $D/prep.out | cut -c1-200)"; exit 0; fi
( cd "$D/src" && ulimit -v $((1212*1024)) && timeout 900 "$TOOL" "$D/src/recipe.lm2" "$D/src" "$D/src/program.lm2" "$D/src/product" ) > "$D/tool.out" 2> "$D/tool.err"
TE=$?
echo "$name TRANSLATE exit $TE: $(cat "$D/tool.out" "$D/tool.err" | grep -v '^[[:space:]]*$' | head -n 3 | tr '\n' ' ' | cut -c1-400) [$D]"
