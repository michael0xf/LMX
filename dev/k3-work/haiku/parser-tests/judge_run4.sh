#!/bin/sh
# judge_run4.sh (haiku, 28 December 2026): the parser judges and the pair judge on the tool built from the gen6 tree, that is, the
# gen5 tree with the reader of this folder (lmx-dev/kernel-3/kernel/reader.lm2: the refusal 27 and the length refusal 23 of the sign
# `#` taken out, which no fence reaches). The tool is the generation-3 product of the fast check of that tree (tools/lmx_dev/fast_check_wsl.sh).
# The tree is the gen6 tree with this folder's changes laid over it: the converted samples (tests/), the references and programs
# and the converted pair corpus with its list of kinds (lmx-dev/kernel-3/tests/). The acceptance table is main's HEAD's.
# Through the WSL room: ROOM_WHO=haiku bash tools/lmx_dev/room_wsl.sh sh <this script>.
set -u
ARCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/judge/main-head.tar
GEN=/tmp/k3-haiku-gen6/tree
TOOL=${TOOL:-/tmp/k3-coder-fast-haiku-gen6/generations/b/3/lmx}
SHARE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/parser-tests
NAMES="parser_stream parser_set printer parser_random reader_check writer_marks atoms_in_graph hostile_texts pair"
T=/tmp/k3-haiku-judge4/tree
test -x "$TOOL" || { echo "no gen6 tool $TOOL"; exit 2; }
test -f "$ARCH" || { echo "no archive $ARCH"; exit 2; }
test -f "$GEN/lmx-dev/kernel-3/kernel/reader.lm2" || { echo "no gen6 tree $GEN"; exit 2; }
test -f "$SHARE/lmx-dev/kernel-3/kernel/reader.lm2" || { echo "no reader in $SHARE"; exit 2; }
cmp -s "$GEN/lmx-dev/kernel-3/kernel/reader.lm2" "$SHARE/lmx-dev/kernel-3/kernel/reader.lm2" || { echo "gen6 reader differs from the share reader"; exit 2; }
rm -rf /tmp/k3-haiku-judge4
mkdir -p "$T" || exit 2
tar cf - -C "$GEN" . | tar xf - -C "$T" || { echo "copy of gen6 failed"; exit 2; }
tar xf "$ARCH" -C "$T" --wildcards 'tests/*' 'lmx-dev/kernel-3/tests/*' 'tools/lmx_dev/acceptance_cases.tsv' || { echo "overlay of main failed"; exit 2; }
cp -r "$SHARE/tests/." "$T/tests/" || exit 2
cp -r "$SHARE/lmx-dev/kernel-3/tests/." "$T/lmx-dev/kernel-3/tests/" || exit 2
OUT=/tmp/k3-coder-haiku-judge4/out
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list $NAMES > "$OUT.log" 2>&1
echo "judges gen6 exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-260
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
echo "judges gen6 done $(date '+%H:%M:%S')"
