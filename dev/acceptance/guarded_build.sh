#!/usr/bin/env bash
# One build step under a memory watchdog: the POSIX twin of guarded_build.ps1.
# The .ps1 samples the free Windows commit; this script samples MemAvailable from /proc/meminfo (Linux, WSL).
# Usage:
#   bash guarded_build.sh -Tool <executable> -Dir <working dir> -Log <log file> -Out <report>
#                         [-FloorMB <n>] -ToolArgs "<arguments after the executable, one string>"
# -FloorMB defaults to 500. ToolArgs is split on blanks into words and is never evaluated.
# GUARD_START_MARGIN_MB (default 300): the free memory must stay this far above the floor to start.
# Report (Out): a start line, the lowest free memory and when, then one of
#   "exit CODE at HH:MM:SS; minutes M.M" as the last line (read by quick_s5.py), exit CODE;
#   "STOPPED-BY-WATCHDOG at HH:MM:SS: ..." exit 2;
#   "NOT-STARTED: ..." exit 3 (the tool was not started).
# Exit 64 means a usage error.

usage() {
    echo "usage: bash guarded_build.sh -Tool EXE -Dir DIR -Log FILE -Out FILE [-FloorMB N] [-ToolArgs \"ARGS\"]" >&2
    exit 64
}

TOOL=
DIR=
LOG=
OUT=
TOOLARGS=
FLOOR=500
while [ $# -gt 0 ]; do
    [ $# -ge 2 ] || usage
    case "$1" in
        -Tool) TOOL=$2 ;;
        -Dir) DIR=$2 ;;
        -Log) LOG=$2 ;;
        -Out) OUT=$2 ;;
        -FloorMB) FLOOR=$2 ;;
        -ToolArgs) TOOLARGS=$2 ;;
        *) usage ;;
    esac
    shift 2
done

[ -n "$TOOL" ] && [ -n "$DIR" ] && [ -n "$LOG" ] && [ -n "$OUT" ] || usage
case $FLOOR in
    ''|*[!0-9]*) echo "guarded_build.sh: -FloorMB must be a whole number of MB" >&2; exit 64 ;;
esac
START_MARGIN=${GUARD_START_MARGIN_MB:-300}
case $START_MARGIN in
    ''|*[!0-9]*) echo "guarded_build.sh: GUARD_START_MARGIN_MB must be a whole number of MB" >&2; exit 64 ;;
esac

now_hms() { date +%H:%M:%S; }

now_epoch() { date +%s; }

free_mb() { awk '/^MemAvailable:/ { print int($2 / 1024) }' /proc/meminfo; }

# A zombie has already exited, but kill -0 still succeeds on it until it is reaped, so check the state.
alive() {
    local st
    st=$(ps -o stat= -p "$1" 2>/dev/null)
    st=${st//[[:space:]]/}
    [ -n "$st" ] && [ "${st#Z}" = "$st" ]
}

start_free=$(free_mb)
if [ -z "$start_free" ]; then
    echo "guarded_build.sh: MemAvailable not found in /proc/meminfo" >&2
    exit 1
fi
started_at=$(now_hms)
started_epoch=$(now_epoch)
printf 'start %s; free memory %s MB; floor %s MB\n' "$started_at" "$start_free" "$FLOOR" > "$OUT"
if [ "$start_free" -lt $((FLOOR + START_MARGIN)) ]; then
    echo "NOT-STARTED: free memory is already near the floor" >> "$OUT"
    exit 3
fi

# The tool runs in its own session and process group, so the whole tree can be killed by group.
# The inner shell records its PID (the group id, since setsid made it a group leader) before it execs the tool.
read -r -a ARGS <<< "$TOOLARGS"
PIDFILE=$(mktemp "${TMPDIR:-/tmp}/guarded_build.XXXXXX") || exit 1
setsid -w bash -c 'echo $$ > "$1"; cd "$2" && shift 2 && exec "$@"' guarded "$PIDFILE" "$DIR" "$TOOL" "${ARGS[@]}" \
    > "$LOG" 2> "$LOG.err" &
pid=$!
while [ ! -s "$PIDFILE" ] && alive "$pid"; do
    sleep 0.05
done
pgid=$pid
if [ -s "$PIDFILE" ]; then
    read -r pgid < "$PIDFILE"
fi
rm -f "$PIDFILE"

low=$start_free
low_at=$started_at
stopped=0
while alive "$pid"; do
    sleep 0.5
    free=$(free_mb)
    [ -n "$free" ] || continue
    if [ "$free" -lt "$low" ]; then
        low=$free
        low_at=$(now_hms)
    fi
    if [ "$free" -lt "$FLOOR" ]; then
        stopped=1
        kill -KILL -- "-$pgid" 2>/dev/null
        break
    fi
done

# Reap the process; wait also returns the exit code, which is kept for the report.
wait "$pid"
rc=$?
ended_at=$(now_hms)
ended_epoch=$(now_epoch)

printf 'lowest free memory %s MB at %s; used by the build at its peak about %s MB\n' \
    "$low" "$low_at" "$((start_free - low))" >> "$OUT"
if [ "$stopped" -eq 1 ]; then
    printf 'STOPPED-BY-WATCHDOG at %s: free memory fell under %s MB\n' "$ended_at" "$FLOOR" >> "$OUT"
    exit 2
fi
minutes=$(awk -v s="$started_epoch" -v e="$ended_epoch" 'BEGIN { printf "%.1f", (e - s) / 60 }')
printf 'exit %s at %s; minutes %s\n' "$rc" "$ended_at" "$minutes" >> "$OUT"
exit "$rc"
