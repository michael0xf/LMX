#!/bin/sh
# probe-rows.sh (haiku, 28 December 2026; coder's request: the smallest program whose translated C does not compile, the tool of coder's tree, the kernel not changed)
# A fresh copy of coder's tree, the probe programs in its programs folder, and their rows in the copy's acceptance table; acceptance with LMX_KEEP=1 keeps the products.
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/bigint
SRC=/tmp/k3-coder-bil/tree
T=/tmp/k3-haiku-probe/tree
TOOL=/tmp/k3-coder-bil/gens/tool-gcc/lmx
OUT=/tmp/k3-coder-haiku-probe/out
test -x "$TOOL" && test -f "$(dirname "$TOOL")/lmx.lmx" || { echo "no tool with its text"; exit 2; }
rm -rf "$T"; mkdir -p "$T" || exit 2
tar cf - -C "$SRC" . | tar xf - -C "$T" || exit 2
mkdir -p "$T/lmx-dev/kernel-3/programs" || exit 2
cp "$S"/probe-failure_payload_v1_int.lm2 "$S"/probe-failure_payload_v2_direct.lm2 "$S"/probe-failure_payload_v3_small.lm2 "$T/lmx-dev/kernel-3/programs/" || exit 2
cp "$S/../../coder/kernel-3/programs/letters_bigint_failure.lm2" "$T/lmx-dev/kernel-3/programs/probe-letters_bigint_failure_now.lm2" || exit 2
printf '%s\t%s\t%s\t%s\t%s\n' probe_v1_int ../programs/probe-failure_payload_v1_int.lm2 - 0 "probe v1: int payload, post, catch" probe_v2_direct ../programs/probe-failure_payload_v2_direct.lm2 - 0 "probe v2: no post" probe_v3_small ../programs/probe-failure_payload_v3_small.lm2 "Probe\\run" 0 "probe v3: smallest" letters_failure_now ../programs/probe-letters_bigint_failure_now.lm2 - 0 "coder's current failure row" >> "$T/tools/lmx_dev/acceptance_cases.tsv"
rm -rf "$OUT" "$OUT.log"; mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
LMX_KEEP=1 bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --list probe_v1_int probe_v2_direct probe_v3_small letters_failure_now > "$OUT.log" 2>&1
echo "probe acceptance exit $?"
cut -c1-220 "$OUT/results.tsv" 2>/dev/null
for c in probe_v1_int probe_v2_direct probe_v3_small letters_failure_now; do f=$(ls "$OUT/$c/product/lmx.c" 2>/dev/null); echo "== $c: C lines with the empty-string pointer: $(grep -c '= "";' "$f" 2>/dev/null)"; grep -n '= "";' "$f" 2>/dev/null | head -n 2 | cut -c1-200; done
echo "probe rows done $(date '+%H:%M:%S')"
