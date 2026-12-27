#!/bin/sh
# b-rows.sh (helper, 27 December 2026; opus's item 3): the rows with no borrowed file, by the tool of 226 (/tmp/k3-opus-t226/lmx). The joint tree
# /tmp/k3-tree-opus-j226 is only READ here (its table is running): each group works on its own real copy (cp -a, not links), and the borrowed
# file of the group is removed from that copy only. Expected, from the joint table: 0 for each row.
#   B1: group_pointer, group_occurrence, group_occurrence_written, typed_head_group, group_pointer_sljit without field_later_signed.lm2
#   B2: include_package_own without bare_other.lm2
#   B3: root_bare_pointer without context_forward.lm2 and const_binding.lm2
set -u
# the short way, as the publication runs its table (opus, 27 December): every acceptance below takes it
export LMX_CASE_WAY=short
J=/tmp/k3-tree-opus-j226
TOOL=/tmp/k3-opus-t226/lmx
W=/tmp/k3-coder-b226
if [ ! -x "$TOOL" ]; then echo "no tool $TOOL"; exit 2; fi
if [ ! -f "$J/tools/lmx_dev/acceptance_by_tool_wsl.sh" ]; then echo "no joint tree $J"; exit 2; fi
rm -rf "$W"
mkdir -p "$W" || exit 2
for g in B1 B2 B3; do
    cp -a "$J" "$W/$g-tree" || { echo "copy for $g failed"; exit 2; }
done
T1="$W/B1-tree"
T2="$W/B2-tree"
T3="$W/B3-tree"
rm -f "$T1/lmx-dev/kernel-3/tests/field_later_signed.lm2"
rm -f "$T2/lmx-dev/kernel-3/tests/bare_other.lm2"
rm -f "$T3/lmx-dev/kernel-3/tests/context_forward.lm2" "$T3/lmx-dev/kernel-3/tests/const_binding.lm2"
echo "=== B1 (no field_later_signed.lm2)"
(cd "$T1" && sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T1" "$TOOL" "$W/B1" --jobs 2 group_pointer group_occurrence group_occurrence_written typed_head_group group_pointer_sljit > "$W/B1.log" 2>&1)
echo "B1 rc=$?"
echo "=== B2 (no bare_other.lm2)"
(cd "$T2" && sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T2" "$TOOL" "$W/B2" include_package_own > "$W/B2.log" 2>&1)
echo "B2 rc=$?"
echo "=== B3 (no context_forward.lm2, no const_binding.lm2)"
(cd "$T3" && sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T3" "$TOOL" "$W/B3" root_bare_pointer > "$W/B3.log" 2>&1)
echo "B3 rc=$?"
echo "=== results"
for g in B1 B2 B3; do
    echo "--- $g"
    grep -v '^#' "$W/$g/results.tsv" 2>/dev/null | cut -c1-200
done
echo "=== done"
