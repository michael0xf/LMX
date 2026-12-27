#!/bin/sh
# night225_run.sh (haiku, 27 Dec 2026): the cycle on the 225 release (commit 1fcb5aa30): night.py again and again until 08:00, each check through the room.
# The same loop as night224_run.sh, with the 225 folders. Exit 75 (the quiet gate closed, or the cycle's lock held) waits four minutes and tries
# again without a limit; an error (exit above 1) or a series under two minutes ends the cycle; /tmp/k3-night225/STOP ends it after the running check.
# 27 December (Opus): the sanitized runs (thread, memory, address) go with ASLR off; the memory section also with an unlimited stack (mend_stack.py).
export WATCH_CLANG=/home/mtk/.local/opt/lmx-clang14/clang WATCH_FREE_MIB=2300 WATCH_DISK_MIB=780
export WATCH_NO_ASLR=1
S=/tmp/k3-night225
OUT=$S/nights
END=$(date -d "$([ $(date +%-H) -ge 12 ] && echo tomorrow || echo today) 08:00" +%s)
mkdir -p "$OUT" || exit 2
cd "$S/scripts" || exit 2
echo "cycle start $(date '+%F %H:%M:%S'), end $(date -d @$END '+%F %H:%M:%S')"
while [ "$(date +%s)" -lt "$END" ] && [ ! -e "$S/STOP" ]; do
  M=$(( (END - $(date +%s)) / 60 ))
  [ "$M" -gt 60 ] && M=60
  [ "$M" -lt 1 ] && break
  S0=$(date +%s)
  python3 -B "$S/scripts/night.py" --root "$S/root" --tool "$S/tool/lmx" --gaps "$S/gaps.so" --out "$OUT/night-$(date +%F-%H%M%S)" --cursor "$OUT/cursor.json" --minutes "$M"
  rc=$?
  if [ "$rc" -eq 75 ]; then
    echo "gate or lock: 75 at $(date '+%H:%M:%S'), next try in 4 min"
    sleep 240
    continue
  fi
  E=$(( $(date +%s) - S0 ))
  if [ "$rc" -gt 1 ] || [ "$E" -lt 120 ]; then
    echo "cycle ends: exit $rc after $E s at $(date '+%H:%M:%S')"
    break
  fi
  echo "series ends: exit $rc after $E s at $(date '+%H:%M:%S')"
done
echo "cycle finished at $(date '+%H:%M:%S')"
