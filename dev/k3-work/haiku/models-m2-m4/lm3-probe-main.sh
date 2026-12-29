#!/bin/sh
# lm3-probe-main.sh PROGRAM (haiku, 27 Dec 2026): one program on the LM3 product built from main (/tmp/k3-haiku-main/OUT3 by lm3-main.sh); no build.
# Prints the exit code and the first lines of stdout. Run through room_wsl_q.sh, one program per job.
P=$1
OUT3=/tmp/k3-haiku-main/OUT3
[ -n "$P" ] && [ -x "$OUT3" ] || { echo "usage: lm3-probe-main.sh PROGRAM (needs $OUT3)"; exit 2; }
b=$(basename "$P" .lm2)
printf '%s\n' "$P" | "$OUT3" > "/tmp/k3-haiku-main/$b.out" 2>&1
echo "$b exit $?"
head -n 2 "/tmp/k3-haiku-main/$b.out" | tr -d '\r'
echo "lm3-probe-main done: $b"
