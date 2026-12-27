#!/bin/bash
# cast_acc.sh (haiku, 27 December 2026): the two cast rows (ACCEPTANCE-ROWS.tsv here, with its note `packages: check;`) through the project's
# acceptance by the tool, tools/lmx_dev/acceptance_by_tool_wsl.sh, as Opus asked (27 December): the note gives the row its package and its
# include path; run_one is not used. On the 225 tool: cast_direct must fail in TinyCC, cast_place must answer 0. On 226 (the tree
# /tmp/k3-tree-opus-j226, copied, never written into; the tool /tmp/k3-opus-t226/lmx): both 0. The programs sit in the copy's
# lmx-dev/kernel-3/programs/ (a row's file is read under the checkout's tests/, as ../programs/x.lm2 says). Run in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh bash <this script>
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
CAST=$REPO/dev/k3-work/haiku/cast226
A=/tmp/k3-cast-acc
rm -rf "$A"; mkdir -p "$A" || exit 2

# the table: the two rows, their notes unchanged; the program column reads ../programs/<case>.lm2 under the checkout's tests/
awk -F'\t' 'BEGIN { OFS = "\t" } $1 == "cast_direct" || $1 == "cast_place" { $2 = "../programs/" $1 ".lm2"; print }' "$CAST/ACCEPTANCE-ROWS.tsv" > "$A/cast_rows.tsv"
echo "table rows: $(wc -l < "$A/cast_rows.tsv")"
cut -f1,2,3,4 "$A/cast_rows.tsv"

# (1) the 225 checkout: the release's flat kernel (677f60eed) with its libraries and tools, and the two programs
mkdir -p "$A/t225" || exit 2
( cd "$REPO" && git -c safe.directory='*' archive 677f60eed lmx-dev/kernel-3 lmx-dev/libraries tools third_party seed ) | tar -x -C "$A/t225" || { echo "225 archive failed"; exit 2; }
mkdir -p "$A/t225/lmx-dev/kernel-3/programs" && cp "$CAST/programs/cast_direct.lm2" "$CAST/programs/cast_place.lm2" "$A/t225/lmx-dev/kernel-3/programs/" || exit 2

# (2) the 226 checkout: a copy of the tree Opus named, never written into
cp -r /tmp/k3-tree-opus-j226 "$A/t226" || { echo "226 copy failed"; exit 2; }
mkdir -p "$A/t226/lmx-dev/kernel-3/programs" && cp "$CAST/programs/cast_direct.lm2" "$CAST/programs/cast_place.lm2" "$A/t226/lmx-dev/kernel-3/programs/" || exit 2

# the acceptance by the tool, with the table of the two rows (the out folders stand under /tmp/k3-coder-*)
bash "$REPO/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$A/t225" /tmp/k3-haiku-225-tool/lmx /tmp/k3-coder-haiku-cast225 --table "$A/cast_rows.tsv" cast_direct cast_place > "$A/acc225.log" 2>&1
echo "225 acceptance exit $? at $(date '+%H:%M:%S')"
tail -n 6 "$A/acc225.log" | cut -c1-240

bash "$REPO/tools/lmx_dev/acceptance_by_tool_wsl.sh" "$A/t226" /tmp/k3-opus-t226/lmx /tmp/k3-coder-haiku-cast226 --table "$A/cast_rows.tsv" cast_direct cast_place > "$A/acc226.log" 2>&1
echo "226 acceptance exit $? at $(date '+%H:%M:%S')"
tail -n 6 "$A/acc226.log" | cut -c1-240
echo "cast_acc done $(date '+%H:%M:%S')"
