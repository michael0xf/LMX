#!/bin/sh
# run_all.sh (helper, 29 December 2026; opus's order: 1 the base on 232, 2 the pair 231/232, one place of the room, alone): the two runs in turn, through
# room_wsl_q.sh (ROOM_WHO=helper). The pair is not disturbed by another run of mine: nothing else is queued while it runs.
set -u
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/pair231-232
sh "$D/base232.sh"
sh "$D/pair232.sh"
