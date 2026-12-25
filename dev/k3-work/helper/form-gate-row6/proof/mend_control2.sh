#!/bin/bash
# helper, 24 December 2026: the second control of the S1 proof. The mend shortens the text by 4 bytes and changes no code; the two arena-end
# constants of the C follow the text's size. This control removes 4 bytes from a comment (the graph does not change), so its text has the same
# length as the mended one. If its lmx.c equals the mended lmx.c apart from line 2 (the text stamp), the mend changes nothing else.
set -u
S=/tmp/k3-coder-helper-ai/tree
C=/tmp/k3-coder-helper-ai-ctrl2
F=lmx-dev/kernel-3/kernel/interpreter_numbers.lm2
L=$(grep -n -m1 '^#' "$S/$F" | cut -d: -f1)
[ -n "$L" ] || { echo "no comment line in the file"; exit 3; }
echo "== the comment line $L: $(sed -n "${L}p" "$S/$F" | cut -c1-100)"
rm -rf "$C"
cp -r "$S" "$C" || exit 2
sed -i "${L}s/....\$//" "$C/$F" || exit 2
echo "== the change: $(diff "$S/$F" "$C/$F" | grep -c '^[<>]') lines, text bytes $(wc -c < "$S/$F") -> $(wc -c < "$C/$F")"
cd "$C" || exit 2
rm -rf /tmp/k3-coder-helper-ai-ctrl2-run
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$C" /tmp/k3-coder-fast-helper-ai/generations/b/3/lmx /tmp/k3-coder-helper-ai-ctrl2-run --jobs 1 ai_message
echo "control2 acceptance exit $?"
E=/tmp/k3-coder-helper-ai-ctrl2-run/ai_message/product/lmx.c
M=/tmp/k3-coder-helper-ai-mend-run/ai_message/product/lmx.c
echo "== control2 lmx.c $(wc -c < "$E") bytes; mend lmx.c $(wc -c < "$M") bytes"
echo "== all differing lines, control2 against mend:"
diff "$E" "$M" | grep "^[<>]" | cut -c1-160 | head -n 10
if cmp -s <(sed 2d "$E") <(sed 2d "$M"); then echo "== control2 vs mend, all lines but line 2: same"; else echo "== control2 vs mend, all lines but line 2: differ"; fi
