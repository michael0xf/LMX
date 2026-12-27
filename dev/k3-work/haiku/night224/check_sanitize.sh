#!/bin/sh
# check_sanitize.sh (haiku, 27 December 2026): the checks before the cycle restarts, in the order of Opus.
# 1) the night's own copies get the new night.py, night224_run.sh and mend_sanitize.py (version 2);
# 2) the planted control of the thread section (control.sh): race.c must REPORT, clean.c must not;
# 3) two_threads run by hand through the instrument with ASLR off, into /tmp/k3-haiku-control/two_threads;
# 4) the control of the layouts section (layouts_control.sh): one row, the allocator of each layout seen in /proc/<pid>/maps.
# The layouts section sets LD_PRELOAD on purpose (seeds 57, 89: jemalloc; 145: tbbmalloc): nothing here removes it.
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
R=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/night224
S=/tmp/k3-night224/scripts
cp "$R/night.py" "$S/night.py" && cp "$R/night224_run.sh" "$S/night224_run.sh" && cp "$R/mend_sanitize.py" "$S/mend_sanitize.py" || { echo "copy failed"; exit 2; }
python3 -B "$S/mend_sanitize.py" "$S" || { echo "mend failed"; exit 3; }
sh "$R/control.sh"
W=/tmp/k3-haiku-control/two_threads
rm -rf "$W"; mkdir -p "$W" || exit 2
WATCH_NO_ASLR=1 WATCH_CLANG=/home/mtk/.local/opt/lmx-clang14/clang WATCH_FREE_MIB=2300 WATCH_DISK_MIB=780 \
    python3 -B "$S/instrument.py" --root /tmp/k3-night224/root --tool /tmp/k3-night224/tool/lmx --out "$W" --mode thread two_threads \
    > "$W.log" 2>&1
echo "two_threads by hand: exit $? at $(date '+%H:%M:%S')"
echo "--- its status:"
python3 -B -c "import json,sys; d=json.load(open(sys.argv[1])); print(d.get('status'), d.get('result'), d.get('diagnostics'))" "$W/cases/two_threads.json" 2>&1 | cut -c1-400
echo "--- FATAL lines in its logs: $(grep -rl '^FATAL' "$W" 2>/dev/null | wc -l) file(s)"
sh "$R/layouts_control.sh"
echo "check_sanitize done at $(date '+%H:%M:%S')"
