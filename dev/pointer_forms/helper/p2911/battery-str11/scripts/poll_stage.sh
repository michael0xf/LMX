#!/usr/bin/env bash
# battery-str11 poll: wait for the str11 stage to finish building.
# READY when BOTH files exist; TIMEOUT after 45 iterations x 60s.
G=/opt/apps/LMX/build2/opus-lw/stage-linux-str11/opus-linux-str11-graph02/graph_trans-prod.exe
S=/opt/apps/LMX/build2/opus-lw/linux-str11-selftests.out
i=0
while [ "$i" -lt 45 ]; do
  if [ -f "$G" ] && [ -f "$S" ]; then
    echo "READY after $i polls at $(date +%H:%M:%S)"
    ls -la "$G" "$S"
    exit 0
  fi
  i=$((i+1))
  sleep 60
done
echo "TIMEOUT after 45 polls at $(date +%H:%M:%S)"
ls -la /opt/apps/LMX/build2/opus-lw/stage-linux-str11/ 2>/dev/null
ls -la /opt/apps/LMX/build2/opus-lw/linux-str11* 2>/dev/null
exit 1
