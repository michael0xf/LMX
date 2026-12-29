#!/bin/sh
# native-rows.sh (haiku, 28 December 2026; opus: the NDK x86_64 build runs the five rows natively, so bionic's allocator and threads are judged
# without an emulator; the gcc -O1 reference runs the same rows; their C is compared byte for byte by compare-rows.sh x86ndk ref).
# Each tool has its text beside it under its own name with the ending .lmx. Through the WSL room only.
J=/tmp/k3-coder-haiku-android
W=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/android
T=/tmp/k3-haiku-deep33/tree
ROWS="return3_alone block_sum_if root_call_control form_sum field_0"
test -x "$J/x86_64/lmx-android-x86_64" && test -f "$J/x86_64/lmx-android-x86_64.lmx" || { echo "no NDK x86_64 tool with its text"; exit 2; }
test -x "$J/ref-gcc/lmx" && test -f "$J/ref-gcc/lmx.lmx" || { echo "no gcc reference with its text"; exit 2; }
test -d "$T/lmx-dev/kernel-3" || { echo "no tree $T"; exit 2; }
cd "$T" || exit 2
for tag in x86ndk ref; do
    if [ "$tag" = x86ndk ]; then TOOL=$J/x86_64/lmx-android-x86_64; else TOOL=$J/ref-gcc/lmx; fi
    O=/tmp/k3-coder-haiku-android-rows/$tag
    rm -rf "$O" "$O.log"
    mkdir -p "$(dirname "$O")" || exit 2
    s=$(date +%s)
    LMX_KEEP=1 LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$O" --jobs 1 --list $ROWS > "$O.log" 2>&1
    echo "$tag exit $? in $(( $(date +%s) - s )) s"
    cut -c1-200 "$O/results.tsv" 2>/dev/null
done
sh "$W/compare-rows.sh" x86ndk ref
echo "native rows done $(date '+%H:%M:%S')"
