#!/bin/sh
# layouts_control.sh (haiku, 27 December 2026): the control of the layouts section, one row by hand (layouts_control.py), with the night's copies
# of the scripts and the night's tool. The result: /tmp/k3-haiku-control/layouts (control.json) and layouts.log. Run in the room:
# ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
mkdir -p /tmp/k3-haiku-control || exit 2
cd /tmp/k3-night224/scripts || exit 2
python3 -B /mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/night224/layouts_control.py /tmp/k3-night224/root /tmp/k3-night224/tool/lmx /tmp/k3-haiku-control/layouts > /tmp/k3-haiku-control/layouts.log 2>&1
rc=$?
echo "layouts control exit $rc at $(date '+%H:%M:%S')"
tail -n 12 /tmp/k3-haiku-control/layouts.log | cut -c1-240
