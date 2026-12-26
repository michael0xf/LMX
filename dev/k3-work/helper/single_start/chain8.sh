#!/bin/sh
# chain8.sh (helper, 26 December 2026): the two measured passes at the acceptance's places, 8 (opus, 26 December: no N=5 alone): the single road
# first and then the list road. Each pass starts only when wait_quiet.sh says the machine is quiet (no whole-table run in the room, load under
# half the CPUs, at least 3000 MiB available), and goes through the room queue. WSL only. Nothing is measured beside the whole table.
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/single_start
ROOM=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh
for road in single list; do
    if ! sh "$D/wait_quiet.sh"; then
        echo "chain8: not quiet in time, $road 8 is not run"
        exit 1
    fi
    bash "$ROOM" sh "$D/run_measure.sh" "$road" 8
done
echo "chain8 done"
