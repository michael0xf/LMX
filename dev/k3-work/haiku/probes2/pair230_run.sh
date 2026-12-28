#!/bin/sh
# pair230_run.sh (haiku, 28 December 2026): the pair judge on the released 230 tool (sha 94cad373) over the star corpus of main
# (the corpus and the list of main's HEAD, from the judge archive), on a copy of the gen6 tree; the rows and the corpus of the share
# are NOT used. Its purpose: the per-case refusals of the star corpus before the fence change, to compare with gen5's.
set -u
ARCH=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/judge/main-head.tar
GEN=/tmp/k3-haiku-gen6/tree
TOOL=/home/mtk/k3-tool/lmx
T=/tmp/k3-haiku-pair230/tree
OUT=/tmp/k3-coder-haiku-pair230/out
test -x "$TOOL" || { echo "no 230 tool"; exit 2; }
test -f "$ARCH" || { echo "no archive"; exit 2; }
rm -rf /tmp/k3-haiku-pair230
mkdir -p "$T" || exit 2
tar cf - -C "$GEN" . | tar xf - -C "$T" || exit 2
tar xf "$ARCH" -C "$T" --wildcards 'tests/*' 'lmx-dev/kernel-3/tests/*' 'tools/lmx_dev/acceptance_cases.tsv' || { echo "overlay of main failed"; exit 2; }
rm -rf "$(dirname "$OUT")/out" "$OUT.log"
mkdir -p "$(dirname "$OUT")" || exit 2
cd "$T" || exit 2
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" "$OUT" --jobs 1 --list pair > "$OUT.log" 2>&1
echo "pair on 230 exit $?"
cut -f1,2 "$OUT/results.tsv" 2>/dev/null | cut -c1-200
echo "tool sha256: $(sha256sum "$TOOL" | cut -c1-64)"
echo "pair230 done $(date '+%H:%M:%S')"
