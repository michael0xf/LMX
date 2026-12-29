#!/bin/sh
# diagnose-start.sh (haiku, 28 December 2026; opus: what the tool does without arguments. On Linux first (the x86 copy of the k3-tool, its text beside it),
# then the Android binary under qemu-aarch64 for five minutes; if it is still silent, the same run with -strace: the last calls of the system).
# stdin is /dev/null in every run: a tool that reads a line from stdin must not wait for the room. Runs through the WSL room (room_wsl.sh) only.
D=/tmp/k3-coder-haiku-android/diag
mkdir -p "$D" || { echo "no diag folder"; exit 2; }
cd "$D" || { echo "no cd"; exit 2; }
s=$(date +%s)
timeout 120 /tmp/k3-coder-haiku-android/x86/lmx > x86.out 2> x86.err < /dev/null
rc=$?
echo "x86 k3-tool, no arguments: exit $rc after $(( $(date +%s) - s )) s; stdout $(wc -c < x86.out) bytes; stderr $(wc -c < x86.err) bytes"
head -c 400 x86.out | tr -d '\r'
head -c 400 x86.err | tr -d '\r'
s=$(date +%s)
timeout 300 /home/mtk/.local/opt/qemu/usr/bin/qemu-aarch64-static /tmp/k3-coder-haiku-android/lmx-android > qemu.out 2> qemu.err < /dev/null
rc=$?
echo "android under qemu, no arguments: exit $rc after $(( $(date +%s) - s )) s; stdout $(wc -c < qemu.out) bytes; stderr $(wc -c < qemu.err) bytes"
head -c 400 qemu.out | tr -d '\r'
head -c 400 qemu.err | tr -d '\r'
if [ ! -s qemu.out ] && [ ! -s qemu.err ]; then
    s=$(date +%s)
    timeout 60 /home/mtk/.local/opt/qemu/usr/bin/qemu-aarch64-static -strace /tmp/k3-coder-haiku-android/lmx-android > strace.out 2> strace.err < /dev/null
    echo "android under qemu with -strace: exit $? after $(( $(date +%s) - s )) s; strace lines $(wc -l < strace.err)"
    tail -n 12 strace.err | cut -c1-200 | tr -d '\r'
fi
echo "diagnose start done $(date '+%H:%M:%S')"
