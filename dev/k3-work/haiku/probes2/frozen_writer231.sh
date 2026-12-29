#!/bin/sh
# frozen_writer231.sh (haiku, 28 December 2026): writer_marks on the WHOLE frozen checkout (refs/opus/frozen231, cb65c958f), with the
# two 231 tools (j231b and fifth's) one after the other: does the red (exit 4) come with a 231 tool? Output under /tmp/k3-coder-haiku-fw231.
set -u
T=/tmp/k3-haiku-frozen231/tree
test -f "$T/lmx-dev/kernel-3/tests/writer_marks.lm2" || { echo "no frozen tree"; exit 2; }
for tag in j231b fifth; do
    case $tag in
        j231b) TOOL=/tmp/k3-coder-fast-j231b/generations/b/3/lmx ;;
        fifth) TOOL=/tmp/k3-fifth-ntg/b/3/lmx ;;
    esac
    test -x "$TOOL" || { echo "no $tag tool"; continue; }
    OUT=/tmp/k3-coder-haiku-fw231/$tag/out
    rm -rf "/tmp/k3-coder-haiku-fw231/$tag" && mkdir -p "/tmp/k3-coder-haiku-fw231/$tag" || exit 2
    cd "$T" || exit 2
    s=$(date +%s)
    bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --list writer_marks > "$OUT.log" 2>&1
    echo "== $tag: exit $? in $(( $(date +%s) - s )) s: $(cut -f2 "$OUT/results.tsv" 2>/dev/null | cut -c1-200)"
    grep -h "writer_marks:\|^different\|^unread\|^refused" "$OUT"/*/run.err "$OUT"/*/*.err 2>/dev/null | head -n 12 | cut -c1-240
    echo "   tool sha256: $(sha256sum "$TOOL" | cut -c1-16)"
done
echo "frozen writer231 done $(date '+%H:%M:%S')"
