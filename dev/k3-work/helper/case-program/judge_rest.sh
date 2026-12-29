#!/bin/sh
# judge_rest.sh (helper, 26 December 2026): the rows of the acceptance table that the first run of judge_v2.sh did not reach (the first run
# stopped at its room limit after row 786 of 1145; its list is the table without comments). The rest are judged by the same judge
# (tools/lm3/case/judge_prepare.sh, unchanged) with the same product v2, in a table of their own (rest-table.tsv) and a tag of its own.
#   In WSL, through the room:
#   MSYS_NO_PATHCONV=1 timeout 1500 wsl.exe -d Ubuntu --exec sh -c "export ROOM_WHO=helper; bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/case-program/judge_rest.sh"
set -u
OUT=/tmp/helper-case-program/judge
REPO=/mnt/c/Nyasha_Planet/LMX
DONE=$(wc -l < "$OUT/rows-helper-v2.tsv")
tail -n +$((DONE + 1)) "$OUT/list-helper-v2.tsv" > "$OUT/rest-table.tsv" || exit 2
echo "rows done by the first run: $DONE; rows in the rest table: $(wc -l < "$OUT/rest-table.tsv")"
TABLE=$OUT/rest-table.tsv
CHECKOUT=/tmp/k3-tree-opus-j221
LMX_PREPARE=/tmp/helper-case-program/bin/v2
export TABLE CHECKOUT OUT LMX_PREPARE REPO
bash "$REPO/tools/lm3/case/judge_prepare.sh" helper-v2-rest all
echo "judge exit $?"
