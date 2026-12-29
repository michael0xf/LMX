#!/bin/sh
# run-proof-string.sh (haiku, 28 Dec 2026; opus: the string proof, one minute). Three programs: s :@char "ab" with nothing behind it, with a comment,
# with a Mix mark; each returns (cast: (int) s[0]) = 97. Run by the first product of the last marks check (its builder then took string_mark as a mark)
# and by the standing tool 229. The copy of the first product is taken first, because the next marks check removes its folder. Runs through room_wsl_q.sh only.
P=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/proof-string
SRC=/tmp/k3-haiku-marks-check/tree
D=/tmp/k3-haiku-proof
T=$D/tree
TOOL229=/tmp/k3-opus-tool229b/lmx
rm -rf "$D"
mkdir -p "$T" || exit 2
test -f /tmp/k3-coder-fast-haiku-marks/generations/a/1/lmx || { echo "no first product of the last marks check"; exit 2; }
mkdir -p "$D/tool1" && cp -r /tmp/k3-coder-fast-haiku-marks/generations/a/1/. "$D/tool1/" || { echo "copy of the first product failed"; exit 2; }
test -f "$TOOL229" || { echo "no standing tool 229"; exit 2; }
for d in lmx-dev tools seed third_party; do
    cp -r "$SRC/$d" "$T/" || { echo "copy of $d failed"; exit 2; }
done
mkdir -p "$T/lmx-dev/kernel-3/tests" || exit 2
cp "$P"/proof_*.lm2 "$T/lmx-dev/kernel-3/tests/" || { echo "copy of the programs failed"; exit 2; }
C="$T/tools/lmx_dev/acceptance_cases.tsv"
[ "$(tail -c1 "$C" | wc -l)" = 0 ] && printf '\n' >> "$C"
cat "$P/proof_rows.tsv" >> "$C"
cd "$T" || exit 2
for tool in "$D/tool1/lmx" "$TOOL229"; do
    tag=$(basename "$(dirname "$tool")")
    [ "$tool" = "$TOOL229" ] && tag=std229
    [ "$tool" = "$D/tool1/lmx" ] && tag=product1
    rm -rf "/tmp/k3-coder-proof-$tag"
    LMX_CASE_WAY=long sh tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$tool" "/tmp/k3-coder-proof-$tag" --jobs 1 --list proof_plain proof_comment proof_mark > "$D/run-$tag.log" 2>&1
    echo "tool $tag exit $?"
    cut -c1-200 "/tmp/k3-coder-proof-$tag/results.tsv" 2>/dev/null
done
echo "string proof done $(date '+%H:%M:%S')"
