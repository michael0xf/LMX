#!/bin/sh
# The share check of kernel 222 with my parts (generation b/3 of 80b4601155 with width parts one and two and else after L2):
# my own rows first (with their written expectations), then the 62 refused_* rows and 40 neighbours through the Mac acceptance. From the repository root.
set -u
S=/private/tmp/claude-501/s/431164140249/scratchpad
K=$S/k222-gen/lmx-dev/kernel-3
T=build/mac-haiku/k222/gen/b/3/lmx
OWN=build/mac-haiku/k222/own
mkdir -p "$OWN"
own() {
    out=$OWN/$1
    python3 -B dev/k3-work/mac-haiku/block-l2/run_case_long.py "$K" "$T" "$2" "$3" "$out" > "$out.log" 2>&1
    echo "$1 [expect $4]: $(grep -E 'program exit|refus|rror|REFUS|not written' "$out.log" | tail -n 2 | tr '\n' ' ' | cut -c1-240)"
}
own wide_33 dev/k3-work/mac-haiku/width/rows/wide_33.lm2 'Wide\run' 0
own wide_32 dev/k3-work/mac-haiku/width/rows/wide_32.lm2 'Wide\run' 0
own required_33 dev/k3-work/mac-haiku/width/rows/width_required_33.lm2 'Probe33\run' 16
own required_65 dev/k3-work/mac-haiku/width/rows/width_required_65.lm2 'Probe65\run' refused-words
own computed_40 dev/k3-work/mac-haiku/width/rows/width_computed_40.lm2 'Probe40\run' 6
own else_program dev/k3-work/mac-haiku/else223/rows/else_after_l2_program.lm2 'Probe\run' refused-words
own else_text dev/k3-work/mac-haiku/else223/rows/else_after_l2_text.lm2 'ElseProbe\run' refused-words
own zero_too_big dev/k3-work/mac-haiku/i386-224/rows/zero_extent_too_big.lm2 'ZeroTooBig\run' 0
own zero_fits dev/k3-work/mac-haiku/i386-224/rows/zero_extent_fits.lm2 'ZeroFits\run' 0
sh dev/k3-work/mac/mac_acceptance.sh build/mac-haiku/k222/mac-gen build/mac-haiku/k222/acc --jobs 2 $(cat build/mac-haiku/k222/cases.txt)
echo "acceptance exit: $?"
