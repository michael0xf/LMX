#!/bin/sh
# helper, 24 December 2026: the proof of the S1 mend of interpreter_numbers.lm2 (the two literal lists: pairs :[26]@char and wholes :[28]@char
# become :[]@char, the count is the list's own). The acceptance product of ai_message on the unmended tree (run1) is compared with the one on
# the mended copy; the lines that differ are listed, the text stamp (line 2, the graph text) is expected to differ and is named.
set -u
S=/tmp/k3-coder-helper-ai/tree
M=/tmp/k3-coder-helper-ai-mend
F=lmx-dev/kernel-3/kernel/interpreter_numbers.lm2
echo "== the two declarations before the mend:"
grep -n "pairs :\[26\]@char \[\|wholes :\[28\]@char \[" "$S/$F" | cut -c1-120
rm -rf "$M"
cp -r "$S" "$M" || exit 2
sed -i 's/pairs :\[26\]@char \[/pairs :[]@char [/; s/wholes :\[28\]@char \[/wholes :[]@char [/' "$M/$F"
echo "== the change in the copy:"
diff "$S/$F" "$M/$F" | cut -c1-120
cd "$M" || exit 2
rm -rf /tmp/k3-coder-helper-ai-mend-run
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$M" /tmp/k3-coder-fast-helper-ai/generations/b/3/lmx /tmp/k3-coder-helper-ai-mend-run --jobs 1 ai_message
echo "mend acceptance exit $?"
B=/tmp/k3-coder-helper-ai-run1/ai_message/product/lmx.c
A=/tmp/k3-coder-helper-ai-mend-run/ai_message/product/lmx.c
echo "== lmx.c bytes: before $(wc -c < "$B"), after $(wc -c < "$A")"
echo "== differing lines: $(diff "$B" "$A" | grep -c '^[<>]')"
diff "$B" "$A" | cut -c1-200 | head -n 16
echo "== identical apart from line 2 (the text stamp):"
if cmp -s <(sed 2d "$B") <(sed 2d "$A"); then echo "yes"; else echo "no"; fi
