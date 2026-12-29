#!/bin/sh
# wait_quiet.sh (helper, 26 December 2026): waits until the machine is quiet enough for a five-place measured pass, then exits 0.
# Quiet means (opus, 26 December: under load do not measure, and the whole table of 224 runs beside): no acceptance run and no fast check
# or generation build anywhere in WSL (counted by their command lines), the room's whole place free, the one-minute load below half the
# number of CPUs, and at least 3000 MiB available. It checks every 60 s and gives up after 240 checks (exit 1). WSL only.
i=0
load=0
avail=0
busy=0
while [ $i -lt 240 ]; do
    room=$(bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh --status 2> /dev/null | grep '^whole')
    load=$(cut -d' ' -f1 /proc/loadavg)
    cpus=$(nproc)
    avail=$(free -m | awk 'NR==2{print $7}')
    busy=$(ps -eo args | grep -c '[a]cceptance_by_tool_wsl.sh\|[f]ast_check_wsl.sh\|[g]enerations_wsl.sh')
    if [ "$busy" = 0 ] && echo "$room" | grep -q 'whole free' && awk -v l="$load" -v c="$cpus" 'BEGIN{exit !(l < c / 2)}' && [ "$avail" -ge 3000 ]; then
        echo "quiet at $(date +%H:%M:%S): $room; load $load on $cpus CPUs; available $avail MiB"
        exit 0
    fi
    i=$((i + 1))
    sleep 60
done
echo "not quiet after 240 checks: $room; load $load on $(nproc) CPUs; available $avail MiB"
exit 1
