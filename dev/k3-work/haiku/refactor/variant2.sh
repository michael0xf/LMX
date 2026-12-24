#!/bin/bash
# variant2.sh (haiku, 24 December 2026): the second batch of the class (a) refactor: the base tree of base_setup.sh with my walk.lm2 (the five loops of the
# first batch and the two recursions state_slot_to_int base and place). Its generations; the C functions that differ from the ORIGINAL base (cumulative);
# then the acceptance of walk_check, physical, parser_set and pair by its product 2.
set -u
B=/tmp/k3-haiku-base195
V=/tmp/k3-haiku-var195b
W=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/lmx-dev/kernel-3/kernel/walk.lm2
R=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/refactor
if [ ! -d "$V" ]; then cp -a "$B" "$V" || exit 2; fi
cp "$W" "$V/lmx-dev/kernel-3/kernel/walk.lm2" || exit 2
printf 'base=81efd31f1\n' > "$V/.k3-work"
echo "variant2 tree ready: walk lines $(wc -l < "$V/lmx-dev/kernel-3/kernel/walk.lm2"), left calls $(grep -c 'state_grouped_to_ref_ref' "$V/lmx-dev/kernel-3/kernel/walk.lm2")"
sh "$V/tools/lmx_dev/generations_wsl.sh" "$V" /tmp/k3-haiku-gen-var195b
rc=$?
echo "VAR2-GEN-END $(date +%H:%M:%S) exit $rc"
python3 -I -B "$R/c_diff2.py" /tmp/k3-haiku-gen-base195/b/3/lmx.c /tmp/k3-haiku-gen-var195b/b/3/lmx.c
bash "$V/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$V" /tmp/k3-haiku-gen-var195b/b/3/lmx /tmp/k3-haiku-acc-var195b walk_check physical parser_set pair
echo "VAR2-END $(date +%H:%M:%S)"
