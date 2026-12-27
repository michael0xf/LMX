#!/bin/sh
# control.sh (haiku, 27 December 2026): the planted control of the thread section. race.c must REPORT under ThreadSanitizer and clean.c must not;
# both run with ASLR off (setarch -R) and with the thread section's own flags (instrument.py: GCC + -fsanitize=thread, TSAN_OPTIONS as OPTIONS).
# Run in the room: ROOM_WHO=haiku bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/room_wsl_q.sh sh <this script>
set -u
C=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/haiku/night224/control
W=/tmp/k3-haiku-control
mkdir -p "$W" || exit 2
FLAGS="-O0 -g1 -fno-omit-frame-pointer -fno-pie -no-pie -fsanitize=thread"
for p in race clean; do
    if ! gcc $FLAGS -pthread -o "$W/$p" "$C/$p.c" > "$W/$p.cc" 2>&1; then
        echo "$p: gcc refused, see $W/$p.cc"
        continue
    fi
    ( cd "$W" && TSAN_OPTIONS='halt_on_error=0:exitcode=87:history_size=2' setarch x86_64 -R "./$p" > "$W/$p.out" 2> "$W/$p.err" ); rc=$?
    echo "$p: exit $rc; ThreadSanitizer reports $(grep -c 'WARNING: ThreadSanitizer' "$W/$p.err"); FATAL lines $(grep -c '^FATAL' "$W/$p.err")"
done
echo "control done at $(date '+%H:%M:%S')"
