#!/bin/sh
# j_rerun.sh (haiku, 27 December 2026): the twenty seeds 930..949 over main again, with the j rule of Opus (27 December): the calls that have code
# are compared even when the program has a NOCODE elsewhere; a NOCODE call is counted apart. The translator (product 2 of main), the fuzz tools
# (/tmp/k3-j/fuzz) and FUZZ_AVOID=192 are those of main_jtest.sh. The sum says how many calls of j are compared. Run in the room:
#   ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
REPO=/mnt/c/Nyasha_Planet/LMX
J=/tmp/k3-j
FZ=$REPO/dev/k3-work/cloud-fable-1/fuzz
P2=$J/gens/b/3/lmx
[ -x "$P2" ] || { echo "no translator at $P2"; exit 2; }
sh -n "$FZ/one.sh" || { echo "one.sh does not parse"; exit 3; }
rm -rf "$J/run2"
cd "$FZ" || exit 2
TOOL=$P2 FUZZ_REPO=$REPO FUZZ_BUILD=$J/fuzz FUZZ_AVOID=192 JOBS=2 sh "$FZ/run.sh" 20 930 2 "$J/run2" > "$J/run2.log" 2>&1; rrc=$?
echo "run.sh exit $rrc (0 = none differs)"
tail -n 3 "$J/run2.log" | cut -c1-260
echo "verdicts: $(cat "$J"/run2/*/verdict 2>/dev/null | awk '{print $2}' | sort | uniq -c | tr -s ' ' | tr '\n' ' ')"
echo "nocode calls in the verdicts: $(cat "$J"/run2/*/verdict 2>/dev/null | sed -n 's/.*nocode=\([0-9]*\).*/\1/p' | awk '{s += $1} END {print s + 0}')"
echo "j_rerun done $(date '+%H:%M:%S')"
