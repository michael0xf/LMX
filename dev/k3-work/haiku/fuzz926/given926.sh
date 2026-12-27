#!/bin/sh
# given926.sh (haiku, 27 Dec 2026): the whole program 926 as Opus's run folder keeps it (p.lm2, p.unit, p.expect), through the roads c and gc
# of the 225 translator, by one.sh with FUZZ_GIVEN. It checks that the difference reproduces before any reduction or analysis.
# Result: /tmp/k3-haiku-analysis/given926/926 (verdict, the product folder under the long name, c.out, gc.out) in WSL. Run in the room.
# Usage: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
TOOL=/tmp/k3-opus-t225d/lmx
FUZZ_BUILD=/tmp/k3-opus-fuzz225d/build/fuzz
FUZZ_ROADS="c gc"
FUZZ_GIVEN=/tmp/k3-opus-fuzz225d/build/cloud-fable-1/run-2-900-30/926/p
OUT=/tmp/k3-haiku-analysis/given926
export TOOL FUZZ_BUILD FUZZ_ROADS FUZZ_GIVEN
mkdir -p "$OUT" || exit 2
cd /mnt/c/Nyasha_Planet/LMX/dev/k3-work/cloud-fable-1/fuzz || exit 2
sh one.sh 926 2 "$OUT" > "$OUT/one.log" 2>&1
echo "given926 exit $? at $(date '+%H:%M:%S')"
echo "verdict: $(cat "$OUT/926/verdict" 2>/dev/null)"
echo "diffcalls: $(tr '\n' ' ' < "$OUT/926/diffcalls" 2>/dev/null)"
