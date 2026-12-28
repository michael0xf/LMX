#!/bin/sh
# judge_run3.sh (haiku, 28 December 2026): the parser judges that read tests/parser, on the gen5 tool, over the tree of gen5 with
# this folder's changes laid over it: the converted samples (tests/), the references and programs (lmx-dev/kernel-3/tests/) and the
# reader with the unreachable refusal 27 taken out (lmx-dev/kernel-3/kernel/reader.lm2). The acceptance table is main's HEAD's.
# Through the WSL room: ROOM_WHO=haiku bash tools/lmx_dev/room_wsl.sh sh <this script>.
set -u
ARCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/judge/main-head.tar
GEN5=/tmp/k3-haiku-fence-gen5/tree
TOOL=/tmp/k3-haiku-fence-gen5/out/b/3/lmx
SHARE=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/parser-tests
NAMES="parser_stream parser_set printer parser_random reader_check writer_marks atoms_in_graph hostile_texts pair"
T=/tmp/k3-haiku-judge3/tree
test -x "$TOOL" || { echo "no gen5 tool $TOOL"; exit 2; }
test -f "$ARCH" || { echo "no archive $ARCH"; exit 2; }
test -f "$SHARE/lmx-dev/kernel-3/kernel/reader.lm2" || { echo "no reader in $SHARE"; exit 2; }
rm -rf /tmp/k3-haiku-judge3
mkdir -p "$T" || exit 2
cp -a "$GEN5/." "$T/" || { echo "copy of gen5 failed"; exit 2; }
tar xf "$ARCH" -C "$T" --wildcards 'tests/*' 'lmx-dev/kernel-3/tests/*' 'tools/lmx_dev/acceptance_cases.tsv' || { echo "overlay of main failed"; exit 2; }
cp -r "$SHARE/tests/." "$T/tests/" || exit 2
cp -r "$SHARE/lmx-dev/kernel-3/tests/." "$T/lmx-dev/kernel-3/tests/" || exit 2
cp "$SHARE/lmx-dev/kernel-3/kernel/reader.lm2" "$T/lmx-dev/kernel-3/kernel/reader.lm2" || exit 2
OUT=/tmp/k3-coder-haiku-judge3/out
rm -rf "$OUT" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
s=$(date +%s)
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 2 --list $NAMES > "$OUT.log" 2>&1
echo "judges gen5all exit $? in $(( $(date +%s) - s )) s"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-260
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
echo "judges gen5all done $(date '+%H:%M:%S')"
