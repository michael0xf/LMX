#!/bin/sh
# lm3-probe.sh PROGRAM (haiku, 27 Dec 2026): one program on the patched LM3 product /tmp/k3-haiku-lm3b/OUT2 (built by lm3-patch.sh); no build here.
# Prints the exit code and the first line of stdout. Run through room_wsl_q.sh, one program per job.
P=$1
OUT2=/tmp/k3-haiku-lm3b/OUT2
[ -n "$P" ] && [ -x "$OUT2" ] || { echo "usage: lm3-probe.sh PROGRAM (needs $OUT2)"; exit 2; }
b=$(basename "$P" .lm2)
printf '%s\n' "$P" | "$OUT2" > "/tmp/k3-haiku-lm3b/$b.out" 2>&1
echo "$b exit $?"
head -n 2 "/tmp/k3-haiku-lm3b/$b.out" | tr -d '\r'
echo "lm3-probe done: $b"
