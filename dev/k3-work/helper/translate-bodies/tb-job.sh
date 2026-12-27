#!/bin/sh
# tb-job.sh (helper, 27 December 2026; sonnet's and opus's request for 04:45): the row translate_bodies on 226 with the test's method changed from
# Arena\arena_address\held_address (the product holds it now, the interpreter calls it) to GraphTool\structure_kind\number: a method of the kernel
# the product lacks (its group GraphTool has no native row), whose body calls Types\arena_to_ref_lmx\structure, a method the product has. The copy of
# the joint tree is made in /tmp (the joint tree itself is only read); my test goes over the copy's test; the row is run by the tool of 226, the short way.
set -u
J=/tmp/k3-tree-opus-j226
TOOL=/tmp/k3-opus-t226/lmx
W=/tmp/k3-coder-tb
MINE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/translate-bodies/translate_bodies.lm2
if [ ! -x "$TOOL" ] || [ ! -f "$J/tools/lmx_dev/acceptance_by_tool_wsl.sh" ] || [ ! -f "$MINE" ]; then echo "missing the tool, the joint tree or my test"; exit 2; fi
rm -rf "$W"
mkdir -p "$W" || exit 2
cp -a "$J" "$W/tree" || { echo "copy failed"; exit 2; }
cp "$MINE" "$W/tree/lmx-dev/kernel-3/tests/translate_bodies.lm2" || { echo "could not put my test over the copy"; exit 2; }
echo "my test over the copy: $(sha256sum "$W/tree/lmx-dev/kernel-3/tests/translate_bodies.lm2" | cut -c1-16)"
cd "$W/tree" || exit 2
LMX_CASE_WAY=short timeout 3600 sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$W/tree" "$TOOL" "$W/out" --jobs 1 translate_bodies > "$W/acceptance.log" 2>&1
echo "acceptance rc=$?"
grep -v '^#' "$W/out/results.tsv" 2>/dev/null | cut -c1-240
echo "--- the test's own words (run.out, last lines):"
tail -n 4 "$W/out/translate_bodies/run.out" 2>/dev/null | cut -c1-200
echo "=== done"
