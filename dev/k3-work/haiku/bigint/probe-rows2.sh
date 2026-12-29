#!/bin/sh
# probe-rows2.sh (haiku, 28 December 2026; coder's request: the smallest program whose translated C does not compile). The copy of coder's tree
# of the first probe, with the new probe programs v3 (fixed), v4 (bigint post) and v5 (bigint direct); the letters row with its packages note.
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/bigint
SRC=/tmp/k3-haiku-probe/tree
TOOL=/tmp/k3-coder-bil/gens/tool-gcc/lmx
OUT=/tmp/k3-coder-haiku-probe2/out
P=$SRC/lmx-dev/kernel-3/programs
cp "$S/probe-failure_payload_v3_small.lm2" "$S/probe-failure_payload_v4_bigint.lm2" "$S/probe-failure_payload_v5_bigint_direct.lm2" "$P/" || exit 2
cp "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/coder/kernel-3/programs/letters_bigint_failure.lm2" "$P/probe-letters_failure_packages.lm2" || exit 2
grep -v "^probe_v3_small\|^letters_failure_now" "$SRC/tools/lmx_dev/acceptance_cases.tsv" > "$SRC/tools/lmx_dev/acceptance_cases.tmp" && mv "$SRC/tools/lmx_dev/acceptance_cases.tmp" "$SRC/tools/lmx_dev/acceptance_cases.tsv"
printf '%s\t%s\t%s\t%s\t%s\n' probe_v3_small ../programs/probe-failure_payload_v3_small.lm2 "Probe\\run" 7 "probe v3 fixed" probe_v4_bigint ../programs/probe-failure_payload_v4_bigint.lm2 - 0 "packages: number; probe v4: bigint payload with post" probe_v5_bigint_direct ../programs/probe-failure_payload_v5_bigint_direct.lm2 - 0 "packages: number; probe v5: bigint payload, direct call" letters_failure_packages ../programs/probe-letters_failure_packages.lm2 - 0 "packages: number; coder's failure row" >> "$SRC/tools/lmx_dev/acceptance_cases.tsv"
rm -rf "$OUT" "$OUT.log"; mkdir -p "$(dirname "$OUT")" || exit 2
cd "$SRC" || exit 2
LMX_KEEP=1 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$SRC" "$TOOL" "$OUT" --jobs 1 --list probe_v3_small probe_v4_bigint probe_v5_bigint_direct letters_failure_packages > "$OUT.log" 2>&1
echo "probe2 acceptance exit $?"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-200
for c in probe_v4_bigint probe_v5_bigint_direct letters_failure_packages; do f="$OUT/$c/product/lmx.c"; echo "== $c: lines with the pointer of KernelLmx set to an empty string: $(grep -c 'KernelLmx \* [a-z_0-9]* = ""' "$f" 2>/dev/null)"; grep -n 'KernelLmx \* [a-z_0-9]* = ""' "$f" 2>/dev/null | head -n 2 | cut -c1-200; done
echo "probe2 done $(date '+%H:%M:%S')"
