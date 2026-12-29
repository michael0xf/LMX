#!/bin/sh
# bil-rows.sh (haiku, 28 December 2026; coder's request: the two bigint programs letters_bigint_fields and letters_bigint_failure, rows with the note
# `packages: number;`, acceptance by coder's tool /tmp/k3-coder-bil/gens/tool-gcc/lmx on a copy of coder's tree /tmp/k3-coder-bil/tree; the tree is only read).
# The programs are copied into the copy's programs folder; their rows are taken from coder's bigintletter-rows.tsv into the copy's acceptance table.
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work
SRC=/tmp/k3-coder-bil/tree
T=/tmp/k3-haiku-bil/tree
TOOL=/tmp/k3-coder-bil/gens/tool-gcc/lmx
OUT=/tmp/k3-coder-haiku-bil/out
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no coder tool with its text: $TOOL"; exit 2; }
test -d "$SRC/lmx-dev/kernel-3" || { echo "no coder tree $SRC"; exit 2; }
rm -rf "$T"
mkdir -p "$T" || exit 2
tar cf - -C "$SRC" . | tar xf - -C "$T" || { echo "copy failed"; exit 2; }
mkdir -p "$T/lmx-dev/kernel-3/programs" || exit 2
cp "$S/coder/kernel-3/programs/letters_bigint_fields.lm2" "$S/coder/kernel-3/programs/letters_bigint_failure.lm2" "$T/lmx-dev/kernel-3/programs/" || exit 2
for n in letters_bigint_fields letters_bigint_failure; do
    if ! grep -q "^$n	" "$T/tools/lmx_dev/acceptance_cases.tsv"; then
        grep "^$n	" "$S/coder/bigintletter-rows.tsv" >> "$T/tools/lmx_dev/acceptance_cases.tsv" || { echo "no row $n in coder's table"; exit 2; }
    fi
done
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --list letters_bigint_fields letters_bigint_failure > "$OUT.log" 2>&1
echo "acceptance exit $? in $(( $(date +%s) - s )) s"
cut -c1-240 "$OUT/results.tsv" 2>/dev/null
echo "bigint rows done $(date '+%H:%M:%S')"
