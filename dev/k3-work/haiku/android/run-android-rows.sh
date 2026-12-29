#!/bin/sh
# run-android-rows.sh (haiku, 28 December 2026; opus: the Android trial, step 3, the five rows). Five small rows of the table (return3_alone,
# block_sum_if, root_call_control, form_sum, field_0), run by the Android binary under qemu-aarch64 (the wrapper qemu-tool/lmx), and the same five by the
# gcc -O1 reference of the same seed C (ref-gcc/lmx with its text beside it). Each is one acceptance with LMX_KEEP=1 (the products are kept). The tree is a copy
# of the 230 tree (/tmp/k3-haiku-deep33/tree: complete, with apply_levels). Runs through the WSL room (room_wsl.sh) only.
ROWS="return3_alone block_sum_if root_call_control form_sum field_0"
T=/tmp/k3-haiku-deep33/tree
W=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/android
QEMU_TOOL=/tmp/k3-coder-haiku-android/qemu-tool/lmx
X86_TOOL=/tmp/k3-coder-haiku-android/ref-gcc/lmx
python3 -I -B "$W/patch-no-ulimit.py" "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" || { echo "no-ulimit patch failed"; exit 2; }
sh "$W/checks-and-ref.sh" || { echo "texts and reference failed"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
test -x "$QEMU_TOOL" && test -f "$(dirname "$QEMU_TOOL")/lmx.lmx" || { echo "no qemu tool with its text: $QEMU_TOOL"; exit 2; }
test -x "$X86_TOOL" && test -f "$(dirname "$X86_TOOL")/lmx.lmx" || { echo "no x86 tool with its text: $X86_TOOL"; exit 2; }
cd "$T" || { echo "no cd"; exit 2; }
for tag in qemu ref; do
    if [ "$tag" = qemu ]; then TOOL=$QEMU_TOOL; else TOOL=$X86_TOOL; fi
    O=/tmp/k3-coder-haiku-android-rows/$tag
    rm -rf "$O" "$O.log"
    mkdir -p "$(dirname "$O")" || { echo "mkdir failed"; exit 2; }
    start=$(date +%s)
    LMX_KEEP=1 LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$O" --jobs 1 --list $ROWS > "$O.log" 2>&1
    echo "$tag exit $? in $(( $(date +%s) - start )) s"
    cut -c1-220 "$O/results.tsv" 2>/dev/null
done
echo "android rows done $(date '+%H:%M:%S')"
