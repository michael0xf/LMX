#!/bin/sh
# words33_s.sh (haiku, 28 December 2026): the 33 rows of sljit_* and translate_* (the words run of 230) on Sonnet's export of
# be5e0b91d with apply_words.py (build_base230_s.sh: the export is checked against the git blobs of that commit first), by the released
# tool /home/mtk/k3-tool/lmx, two rows at a time, through the WSL room (ROOM_WHO=haiku room_wsl.sh sh <this script>).
# Sonnet's request for the acceptance share of 231. Output: $OUT/results.tsv; the summary line is printed at the end.
set -u
T=/tmp/k3-haiku-base230-s/tree
TOOL=/home/mtk/k3-tool/lmx
OUT=/tmp/k3-coder-haiku-words33-s/out
test -f "$T/lmx-dev/kernel-3/tests/sljit_emit.lm2" || { echo "no tree $T (run build_base230_s.sh first)"; exit 2; }
test -f "$T/tools/lmx_dev/acceptance_cases.tsv" || { echo "no acceptance table in $T"; exit 2; }
test -x "$TOOL" || { echo "no released tool $TOOL"; exit 2; }
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
NAMES="sljit_addresses sljit_bool sljit_c_calls sljit_c_wrappers sljit_call_index sljit_calls sljit_carried sljit_decimal sljit_fields sljit_int sljit_loop_stop sljit_many sljit_named sljit_native sljit_number sljit_places sljit_pointers sljit_procedures sljit_said sljit_sizes sljit_unit_ops sljit_wide sljit_widths translate_answer translate_asked translate_bodies translate_not_ready translate_numbers translate_own_initial translate_said translate_said_number translate_same_path translate_spelled"
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list $NAMES > "$OUT.log" 2>&1
rc=$?
echo "acceptance exit $rc in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-160
pass=$(cut -f2 "$OUT/results.tsv" 2>/dev/null | grep -c "^PASS")
echo "words33 summary: PASS $pass of $(echo $NAMES | wc -w) on the export of be5e0b91d with apply_words.py, tool $TOOL, exit $rc"
echo "words33 done $(date '+%H:%M:%S')"
