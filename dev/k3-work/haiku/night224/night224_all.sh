#!/bin/sh
# night224_all.sh (haiku, 26 Dec 2026; the order of Opus, 26 Dec): the whole night on kernel 224 by one script, so that nobody has to be awake (README night224).
# 1) the five-minute trial of the memory section (trial_once.sh), through the room: exit 75 (the gate closed) waits four minutes and tries again, with no limit, until 08:00;
# 2) a verdict of the trial starts the cycle (night224_run.sh) by itself. A verdict is a case file of the memory section whose status is not ERROR (ERROR is a failure of the build);
#    a traceback leaves no case file and starts nothing;
# 3) the morning report (morning224.py) is written to /tmp/k3-night224/MORNING.txt in every case, also when the trial gives no verdict.
# Mend 3: WATCH_CLANG is the MemorySanitizer clang of Ubuntu 14 unpacked without root. /tmp/k3-night224/STOP ends the run after the running check.
export WATCH_CLANG=/home/mtk/.local/opt/lmx-clang14/clang WATCH_FREE_MIB=2300 WATCH_DISK_MIB=780 ROOM_WHO=night-224
S=/tmp/k3-night224
ROOM=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh
END=$(date -d "$([ $(date +%-H) -ge 12 ] && echo tomorrow || echo today) 08:00" +%s)
LOG=$S/all.log
mkdir -p "$S" || exit 2
echo "night224_all start $(date '+%F %H:%M:%S'), end $(date -d @$END '+%F %H:%M:%S')" >> "$LOG"
N=0
for old in "$S"/trial-*; do
  [ -d "$old" ] || continue
  k=${old##*trial-}
  case "$k" in ''|*[!0-9]*) continue ;; esac
  [ "$k" -gt "$N" ] && N=$k
done
go=no
while [ "$(date +%s)" -lt "$END" ] && [ ! -e "$S/STOP" ]; do
  N=$((N + 1))
  bash "$ROOM" sh "$S/scripts/trial_once.sh" "$N" >> "$LOG" 2>&1
  rc=$?
  if [ "$rc" -eq 75 ]; then
    echo "trial $N: gate closed (75) at $(date '+%H:%M:%S'), next try in 4 min" >> "$LOG"
    sleep 240
    continue
  fi
  case_file="$S/trial-$N/memory/cases/@self.json"
  if [ -e "$case_file" ] && python3 -B -c 'import json,sys; sys.exit(0 if json.load(open(sys.argv[1], encoding="utf-8")).get("status") != "ERROR" else 1)' "$case_file"; then
    go=yes
    echo "trial $N: verdict (exit $rc) at $(date '+%H:%M:%S'); the cycle starts" >> "$LOG"
  else
    echo "trial $N: no verdict (exit $rc) at $(date '+%H:%M:%S'); the cycle does not start" >> "$LOG"
  fi
  break
done
if [ "$go" = yes ]; then
  sh "$S/scripts/night224_run.sh" >> "$LOG" 2>&1
fi
python3 -B "$S/scripts/morning224.py" "$S" > "$S/MORNING.txt" 2>&1
echo "night224_all end $(date '+%F %H:%M:%S')" >> "$LOG"
