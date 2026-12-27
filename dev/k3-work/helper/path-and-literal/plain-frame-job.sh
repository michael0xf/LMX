#!/bin/sh
# plain-frame-job.sh (helper, 27 December 2026; item 9 of finder's sheets, the control without backquotes): one room job. A copy of the 226 commit
# (tar from the scratch folder), the program plain_frame.lm2 as a test with one acceptance row (expected 9 by exit code), run on TOOL (default the
# 226c tool) the short way. The repository is only read. Output in /tmp/k3-coder-plain.
set -u
TAR=$1
TOOL=${2:-/tmp/k3-opus-t226c/lmx}
SRC=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/path-and-literal
W=/tmp/k3-coder-plain
rm -rf "$W" && mkdir -p "$W/tree" || exit 2
tar -x -f "$TAR" -C "$W/tree" || exit 2
cp "$SRC/plain_frame.lm2" "$W/tree/lmx-dev/kernel-3/tests/plain_frame.lm2" || exit 2
printf 'plain_frame\tplain_frame.lm2\tProbe\\run\t9\tcontrol of item 9: a named frame with a literal body, no backquotes (expected 9)\n' > "$W/tree/dump.tsv"
export TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
export TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
export ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
cd "$W/tree" || exit 2
LMX_CASE_WAY=short timeout 900 sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$W/tree" "$TOOL" "$W/out" --jobs 1 --table "$W/tree/dump.tsv" plain_frame > "$W/acceptance.log" 2>&1
echo "acceptance rc=$?"
grep -v '^#' "$W/out/results.tsv" 2>/dev/null | cut -c1-240
echo "=== done"
