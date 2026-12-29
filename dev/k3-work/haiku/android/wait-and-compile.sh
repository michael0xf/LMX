#!/bin/sh
# wait-and-compile.sh (haiku, 28 Dec 2026; opus: the Android compile starts after the load is below 14, as the Haiku rule for WSL runs says;
# the wait is outside the room, so no place is held while waiting; the room then gives the place in its order, behind the marks check).
i=0
while [ "$i" -lt 120 ]; do
    L=$(awk '{print int($1)}' /proc/loadavg)
    if [ "$L" -lt 14 ]; then break; fi
    i=$((i + 1))
    sleep 60
done
echo "load gate passed after $i minutes: load $(cut -d' ' -f1 /proc/loadavg) at $(date '+%H:%M:%S')"
ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/android/compile-android.sh
echo "wait-and-compile exit $?"
