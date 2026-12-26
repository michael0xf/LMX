#!/bin/sh
# The author's example verbatim, with its self-check (example_probe.lm2), through the product tool of the patched kernel,
# at -O0 and at -O2. Usage from the repository root:
#   sh dev/k3-work/mac-haiku/block-l2/final_example.sh TOOL KERNEL NEW_OUTDIR
# TOOL        the product-2 tool of the kernel that holds the patch (nested-rows, field-call, then the L2 patch)
# KERNEL      that kernel-3 folder (recipe.lm2, tool-program.lm2, kernel/, tests/); the case copies the program into its tests/
# NEW_OUTDIR  a NEW folder under build/mac-haiku/ (generated output); each level also writes NEW_OUTDIR-O0.log and NEW_OUTDIR-O2.log
# Exit 0 only when both levels end with "program exit: 0", that is, SqrtExampleClient\run gave 3.0 and NegativeClient\run gave -1.0.
set -eu
[ "$#" = 3 ] && [ ! -e "$3" ] || { echo "usage: sh $0 TOOL KERNEL NEW_OUTDIR" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
cd "$root"
status=0
for opt in -O0 -O2; do
    out="$3"
    log="$3-$(echo "$opt" | tr -d -)".log
    if [ "$opt" = "-O2" ]; then out="$3-O2"; else out="$3-O0"; fi
    LMX_OPT="$opt" python3 -B dev/k3-work/mac-haiku/interp-check-220/run_case.py "$2" "$1" "$here/example_probe.lm2" "ProbeExample\\run" "$out" > "$log" 2>&1 || status=1
    echo "== $opt"
    cat "$log"
    grep -q '^program exit: 0$' "$log" || status=1
done
exit $status
