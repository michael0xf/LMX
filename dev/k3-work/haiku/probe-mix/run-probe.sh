#!/bin/sh
# run-probe.sh (haiku, 28 Dec 2026; opus's probe: the three programs of rank 16 through gives, the words of each refusal, and the kinds of the
# cells of Record in s3215/01a). A WSL-local copy of the working tree of join229 (read only: lmx-dev, tools, seed, third_party), the probe file of
# this folder in its tests, one row in its table, and one case by the ready tool of 229 (/tmp/k3-opus-tool229b/lmx), the list road. WSL /tmp only.
# Run through room_wsl_q.sh only.
S=/mnt/c/Nyasha_Planet/worktrees/join229
H=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/probe-mix
TOOL=/tmp/k3-opus-tool229b/lmx
D=/tmp/k3-haiku-probe
T=$D/tree
OUT=/tmp/k3-coder-probe
rm -rf "$D" "$OUT"
mkdir -p "$T" || exit 2
test -x "$TOOL" || { echo "no tool at $TOOL"; exit 2; }
for d in lmx-dev tools seed third_party; do
    cp -r "$S/$d" "$T/" || { echo "copy of $d failed"; exit 2; }
done
cp "$H/probe_mix.lm2" "$T/lmx-dev/kernel-3/tests/probe_mix.lm2" || { echo "copy of the probe failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
printf '%s\t%s\t%s\t%s\t%s\n' probe_mix probe_mix.lm2 'ProbeMix\run' 77 'probe, 28 Dec' >> "$C"
LMX_CASE_WAY=long sh "$T/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$T" "$TOOL" "$OUT" --jobs 1 --list probe_mix > "$OUT.log" 2>&1
echo "runner exit $?"
find "$OUT" -name results.tsv -exec cut -c1-240 {} \; 2>/dev/null
echo "== probe output (every line the case printed):"
grep -rh "==\|root cell\|  slot \|Record\|refused\|a group\|written\|is not\|interpret" "$OUT" 2>/dev/null | head -n 120 | cut -c1-240
echo "run-probe done $(date +%H:%M:%S)"
