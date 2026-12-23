#!/bin/bash
# classify.sh (haiku, 23 December 2026): every .lm2 under dev/k3-work/examples, translation only, one at a time, through the shared
# translator on a root of the shared commit. The case is prepared as prepare_case.sh does with no entry (a program with root code);
# a program with no root code is reported as not translatable (exit 20 of prepare_case). For each: the translation exit and the first
# refusal words, one line per program. The count of each refusal kind is made afterwards (classify_count.py).
# Usage: classify.sh <root> <shared translator> <out folder> <list file: one program path per line, Windows form>
set -u
ROOT=$1
TOOL=$2
OUT=$3
LIST=$4
K3=$ROOT/lmx-dev/kernel-3
mkdir -p "$OUT"
while IFS=$'\t' read -r win entry; do
    [ -n "$win" ] || continue
    name=$(echo "$win" | sed 's|.*examples[\\/]||; s|[\\/]|_|g; s|\.lm2$||')
    src=/mnt/c/$(echo "$win" | sed 's|^[A-Za-z]:[/\\]||; s|\\|/|g')
    D=$OUT/$name
    rm -rf "$D"
    mkdir -p "$D/src/product"
    sh "$ROOT/tools/lmx_dev/prepare_case.sh" "$K3" "$D/src" "$src" "$entry" > "$D/prep.out" 2>&1
    PE=$?
    if [ "$PE" -ne 0 ]; then
        echo "$name | PREPARE exit $PE | $(head -n 1 "$D/prep.out" | cut -c1-160)"
        continue
    fi
    ( cd "$D/src" && ulimit -v $((1212 * 1024)) && timeout 900 "$TOOL" "$D/src/recipe.lm2" "$D/src" "$D/src/program.lm2" "$D/src/product" ) > "$D/tool.out" 2> "$D/tool.err"
    TE=$?
    if [ "$TE" -eq 0 ]; then
        echo "$name | TRANSLATE 0"
    else
        echo "$name | TRANSLATE exit $TE | $(cat "$D/tool.out" "$D/tool.err" | grep -v '^[[:space:]]*$' | head -n 2 | tr '\n' ' ' | cut -c1-240)"
    fi
done < "$LIST"
echo CLASSIFY-DONE
