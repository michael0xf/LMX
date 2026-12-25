#!/bin/bash
# helper, 24 December 2026: the control of the S1 proof. The tool writes the C of a changed kernel by walking every method, so the mended
# copy must be compared with a copy changed in another way that takes the same walk: here a comment at the end of interpreter_numbers.lm2.
# If the comment copy and the mended copy give the same lmx.c apart from line 2 (the text stamp), the mend keeps the C on the same path.
set -u
S=/tmp/k3-coder-helper-ai/tree
C=/tmp/k3-coder-helper-ai-ctrl
F=lmx-dev/kernel-3/kernel/interpreter_numbers.lm2
rm -rf "$C"
cp -r "$S" "$C" || exit 2
printf '# proof control (helper, 24 December 2026): a comment at the end; the text of the graph is the same, the tool still walks a changed kernel\n' >> "$C/$F"
cd "$C" || exit 2
rm -rf /tmp/k3-coder-helper-ai-ctrl-run
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$C" /tmp/k3-coder-fast-helper-ai/generations/b/3/lmx /tmp/k3-coder-helper-ai-ctrl-run --jobs 1 ai_message
echo "control acceptance exit $?"
E=/tmp/k3-coder-helper-ai-ctrl-run/ai_message/product/lmx.c
M=/tmp/k3-coder-helper-ai-mend-run/ai_message/product/lmx.c
B=/tmp/k3-coder-helper-ai-run1/ai_message/product/lmx.c
echo "== control: lmx.c $(wc -c < "$E") bytes; the tool said: $(tail -n 1 /tmp/k3-coder-helper-ai-ctrl-run/ai_message/tool.out | cut -c1-120)"
echo "== control's tool lines: $(grep -c 'walked\|not the program' /tmp/k3-coder-helper-ai-ctrl-run/ai_message/tool.out) walk lines"
if cmp -s <(sed 2d "$E") <(sed 2d "$M"); then echo "== control vs mend, all lines but line 2: same"; else echo "== control vs mend, all lines but line 2: differ ($(diff "$E" "$M" | grep -c '^[<>]') lines)"; fi
if cmp -s <(sed 2d "$E") <(sed 2d "$B"); then echo "== control vs before, all lines but line 2: same"; else echo "== control vs before, all lines but line 2: differ ($(diff "$E" "$B" | grep -c '^[<>]') lines)"; fi
echo "== bytes: before $(wc -c < "$B"), mend $(wc -c < "$M"), control $(wc -c < "$E")"
