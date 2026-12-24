#!/bin/bash
# base_setup.sh (haiku, 24 December 2026): the base tree of the class (a) refactor, in WSL: main's tree (tools, seed, third_party, libraries, tests) with the
# kernel folder of join195's working copy laid over it (its walk.lm2 carries the grouping method); then the generations of that base (its C is the baseline).
set -u
B=/tmp/k3-haiku-base195
if [ ! -d "$B" ]; then cp -a /tmp/k3-haiku-tree-befda36a8 "$B" || exit 2; fi
cp -a /mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/j195-snap2/lmx-dev/kernel-3/. "$B/lmx-dev/kernel-3/" || exit 2
printf 'base=81efd31f1\n' > "$B/.k3-work"
echo "base tree ready: kernel files $(ls "$B/lmx-dev/kernel-3/kernel" | wc -l), walk lines $(wc -l < "$B/lmx-dev/kernel-3/kernel/walk.lm2"), method lines $(grep -c state_grouped_to_ref_ref "$B/lmx-dev/kernel-3/kernel/walk.lm2")"
sh "$B/tools/lmx_dev/generations_wsl.sh" "$B" /tmp/k3-haiku-gen-base195
rc=$?
echo "GEN-END $(date +%H:%M:%S) exit $rc"
# the variant: the base tree with the refactor's walk.lm2 (dev/k3-work/haiku/lmx-dev/kernel-3/kernel/walk.lm2); its generations; the C functions that
# differ from the base's product 2; then the acceptance of walk_check, physical, parser_set and pair by product 2 of the variant
V=/tmp/k3-haiku-var195
W=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/lmx-dev/kernel-3/kernel/walk.lm2
if [ ! -d "$V" ]; then cp -a "$B" "$V" || exit 2; fi
cp "$W" "$V/lmx-dev/kernel-3/kernel/walk.lm2" || exit 2
printf 'base=81efd31f1\n' > "$V/.k3-work"
sh "$V/tools/lmx_dev/generations_wsl.sh" "$V" /tmp/k3-haiku-gen-var195
rc2=$?
echo "VAR-GEN-END $(date +%H:%M:%S) exit $rc2"
python3 -I -B /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/refactor/c_diff.py /tmp/k3-haiku-gen-base195/b/3/lmx.c /tmp/k3-haiku-gen-var195/b/3/lmx.c
bash "$V/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$V" /tmp/k3-haiku-gen-var195/b/3/lmx /tmp/k3-coder-haiku-var195 walk_check physical parser_set pair
echo "VAR-END $(date +%H:%M:%S)"
