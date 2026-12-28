#!/bin/sh
# run-decl.sh (haiku, 28 Dec 2026; opus: the declaration with a ready literal value is read as its value; test on the join229 working tree, read only,
# with the patched interpreter.lm2 of apply_decl_value.py in its copy, the two rows of decl_rows.tsv, the ready tool of 229, the list road).
# WSL /tmp only. Run through room_wsl_q.sh only.
S=/mnt/c/Nyasha_Planet/worktrees/join229
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/decl-value
P=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/uncalled/declv/lmx-dev/kernel-3/kernel/interpreter.lm2
TOOL=/tmp/k3-opus-tool229b/lmx
D=/tmp/k3-haiku-decl
T=$D/tree
OUT=/tmp/k3-coder-decl
TAB=$(printf '\t')
rm -rf "$D" "$OUT"
mkdir -p "$T" || exit 2
test -x "$TOOL" || { echo "no tool at $TOOL"; exit 2; }
test -f "$P" || { echo "no patched interpreter at $P"; exit 2; }
for d in lmx-dev tools seed third_party; do
    cp -r "$S/$d" "$T/" || { echo "copy of $d failed"; exit 2; }
done
cp "$P" "$T/lmx-dev/kernel-3/kernel/interpreter.lm2" || { echo "copy of the patched interpreter failed"; exit 2; }
cp "$H/decl_gives.lm2" "$T/lmx-dev/kernel-3/tests/decl_gives.lm2" || exit 2
cp "$H/decl_s3215.lm2" "$T/lmx-dev/kernel-3/tests/decl_s3215.lm2" || exit 2
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
while IFS= read -r line; do
    n=${line%%$TAB*}; rest=${line#*$TAB}; e=${rest%%$TAB*}; en=${rest#*$TAB}
    printf '%s\t%s\t%s\t%s\t%s\n' "$n" "$n.lm2" "$en" "$e" 'declaration value, 28 Dec' >> "$C"
done < "$H/decl_rows.tsv"
LMX_CASE_WAY=long sh "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --jobs 1 --list decl_s3215 decl_gives > "$OUT.log" 2>&1
echo "runner exit $?"
find "$OUT" -name results.tsv -exec cut -c1-240 {} \; 2>/dev/null
for f in $(grep -rl "a named block\|PASS\|FAIL" "$OUT" 2>/dev/null | grep -v "[.]lm2$" | head -n 4); do
    echo "-- $f"
    head -n 6 "$f" | cut -c1-240
done
echo "run-decl done $(date +%H:%M:%S)"
