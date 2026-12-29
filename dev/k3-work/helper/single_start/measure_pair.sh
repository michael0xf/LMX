#!/bin/sh
# measure_pair.sh (helper, 26 December 2026): the eight-place measure of both roads, one pass after another, under the load of the moment.
# Opus, 26 December: if the load does not fall under 8 by itself, measure both roads one after another under the same load and say so; the ratio
# is the result, not the seconds. So this does not wait for quiet (wait_quiet.sh stays for the ordinary case). Four passes, single, list,
# single, list, so a drift of the load shows. Each pass goes through the room (run_measure.sh, places 8). The load is written before and after
# each pass; the .measure and .stream files of each pass are copied with the pass number, since run_measure.sh overwrites them. WSL only.
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/single_start
ROOM=/mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh
RUNS=/tmp/k3-coder-lm3list-runs
for pass in 1 2; do
    for road in single list; do
        echo "pass $pass $road 8: load before $(cut -d' ' -f1-3 /proc/loadavg) on $(nproc) CPUs; $(free -m | awk 'NR==2{print "available " $7 " MiB"}')"
        bash "$ROOM" sh "$D/run_measure.sh" "$road" 8
        echo "pass $pass $road 8: load after $(cut -d' ' -f1-3 /proc/loadavg)"
        cp "$RUNS/$road-8.measure" "$RUNS/$road-8-pass$pass.measure" 2> /dev/null
        cp "$RUNS/$road-8.stream" "$RUNS/$road-8-pass$pass.stream" 2> /dev/null
        echo "pass $pass $road 8: measure $(grep -h '^measure:' "$RUNS/$road-8-pass$pass.measure" 2> /dev/null | cut -c1-200)"
    done
done
echo "measure_pair done"
