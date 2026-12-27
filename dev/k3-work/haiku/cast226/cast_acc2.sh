#!/bin/sh
# cast_acc2.sh (haiku, 27 December 2026): the two cast rows (ACCEPTANCE-ROWS.tsv, note `packages: check;`) through the acceptance on the two
# copies of cast_acc.sh, with ONE change, for the test only: in each copy, check.defines names ./pty (the folder of check_pty.h, which the
# package's declaration does not name: it has only `default.include=cjson`). The copies are mine (/tmp/k3-cast-acc); the repository's
# check.defines is not changed. Expected by Opus: on 225 cast_direct fails in TinyCC, cast_place answers 0; on 226 both 0. Run in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
A=/tmp/k3-cast-acc
REPO=/mnt/c/Nyasha_Planet/LMX
for t in t225 t226; do
  f=$A/$t/lmx-dev/libraries/check/check.defines
  grep -q '^default.include=./pty$' "$f" || printf 'default.include=./pty\n' >> "$f"
done
echo "defines (225 copy): $(tr '\n' ' ' < $A/t225/lmx-dev/libraries/check/check.defines)"
bash $REPO/tools/lmx_dev/acceptance_by_tool_wsl.sh $A/t225 /tmp/k3-haiku-225-tool/lmx /tmp/k3-coder-haiku-cast225b --table $A/cast_rows.tsv cast_direct cast_place > $A/acc225b.log 2>&1
echo "225 acceptance exit $? at $(date '+%H:%M:%S')"
bash $REPO/tools/lmx_dev/acceptance_by_tool_wsl.sh $A/t226 /tmp/k3-opus-t226/lmx /tmp/k3-coder-haiku-cast226b --table $A/cast_rows.tsv cast_direct cast_place > $A/acc226b.log 2>&1
echo "226 acceptance exit $? at $(date '+%H:%M:%S')"
echo "--- 225:"; grep -E '^cast_|===' $A/acc225b.log | tail -n 6 | cut -c1-240
echo "--- 226:"; grep -E '^cast_|===' $A/acc226b.log | tail -n 6 | cut -c1-240
echo "cast_acc2 done $(date '+%H:%M:%S')"
