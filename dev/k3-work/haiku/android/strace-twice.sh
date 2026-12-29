#!/bin/sh
# strace-twice.sh (haiku, 28 December 2026; opus: the tool's start under qemu is traced for 60 s, twice, ten seconds apart. Do the mmap addresses and
# lengths grow (slow reading of the text: how many bytes a second), or is it the same call again? Through the WSL room only.
J=/tmp/k3-coder-haiku-android
D=$J/strace
Q=/home/mtk/.local/opt/qemu/usr/bin/qemu-aarch64-static
mkdir -p "$D" || exit 2
test -x "$Q" && test -f "$J/lmx-android.lmx" || { echo "no emulator or no text beside the binary"; exit 2; }
timeout 75 "$Q" -strace "$J/lmx-android" > "$D/run1.out" 2> "$D/run1.log" < /dev/null
echo "run 1 exit $?; lines $(wc -l < "$D/run1.log")"
sleep 10
timeout 75 "$Q" -strace "$J/lmx-android" > "$D/run2.out" 2> "$D/run2.log" < /dev/null
echo "run 2 exit $?; lines $(wc -l < "$D/run2.log")"
for r in run1 run2; do
    echo "$r mmap calls: $(grep -c 'mmap' "$D/$r.log")"
    echo "$r first mmap: $(grep -m1 'mmap' "$D/$r.log" | cut -c1-150)"
    echo "$r last mmap: $(grep 'mmap' "$D/$r.log" | tail -n 1 | cut -c1-150)"
    echo "$r distinct read calls: $(grep -c '^read\|read(' "$D/$r.log")"
done
echo "run 1 lines with calls: $(head -n 3 "$D/run1.log" | cut -c1-120 | tr '\n' ' ')"
echo "strace done $(date '+%H:%M:%S')"
