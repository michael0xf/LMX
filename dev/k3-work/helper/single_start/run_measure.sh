#!/bin/sh
# run_measure.sh ROAD PLACES (helper, 26 December 2026): one measured run of the 23 prepared cases by run_list.py. ROAD is list (one start
# of the tool with the whole list) or single (one start per case). PLACES: 1, 2 or 5. The products go to
# /tmp/k3-coder-lm3list-runs/ROAD-PLACES/<case>/product; the case lines go to ROAD-PLACES.stream; the measure line and the wall time go to
# ROAD-PLACES.measure. It runs in WSL, through the room (room_wsl_q.sh). The inputs are the folders the acceptance prepared (run_prep.sh).
set -u
ROAD=${1:?road: list or single}
PLACES=${2:?places: 1, 2 or 5}
case "$ROAD" in list|single) ;; *) echo "run_measure: road is list or single" >&2; exit 2 ;; esac
case "$PLACES" in 1|2|5|8) ;; *) echo "run_measure: places is 1, 2, 5 or 8" >&2; exit 2 ;; esac
PREP=/tmp/k3-coder-lm3list-prep
RUNS=/tmp/k3-coder-lm3list-runs
TOOL=/tmp/k3-coder-fast-listR/generations/b/3/lmx
DRV=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/single_start
TAG=$ROAD-$PLACES
mkdir -p "$RUNS/$TAG" || exit 2
python3 "$DRV/make_list.py" "$PREP" "$RUNS/$TAG" "$RUNS/$TAG.list" || { echo "run_measure: the list is not complete" >&2; exit 2; }
export LMX_CASE_START=$ROAD
export LMX_LIBRARIES=/tmp/listmain/third_party/lmx_c99_compact/vendor
cd "$RUNS/$TAG" || exit 2
echo "start: load $(cut -d' ' -f1-3 /proc/loadavg); tool runs of every agent now: $(ps -eo args | grep -c '[r]ecipe.lm2'); $(free -m | awk 'NR==2{print "used " $3 " MiB, available " $7 " MiB"}')" >> "$RUNS/$TAG.measure"
start=$(date +%s)
python3 "$DRV/run_list.py" "$RUNS/$TAG.list" "$TOOL" 900 "$PLACES" > "$RUNS/$TAG.stream" 2> "$RUNS/$TAG.measure"
code=$?
end=$(date +%s)
echo "run $TAG: driver exit $code, shell wall $((end - start)) s, load $(cut -d' ' -f1-3 /proc/loadavg)" >> "$RUNS/$TAG.measure"
echo "run $TAG done: driver exit $code"
