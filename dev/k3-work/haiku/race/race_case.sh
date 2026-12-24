#!/bin/bash
# race_case.sh CHECKOUT ACCEPTANCE CASE ROUNDS OUT (haiku, 24 December 2026): one case of race_wsl.sh, inside one place of the WSL room.
# ROUNDS rounds; each round runs RACE_WIDTH (8) copies of the case's ready product side by side. Each copy has its own folder OUT/CASE/rR-I
# (LMX_KERNEL_TEST_OUT, run.out, run.err) and writes its exit to rR-I/exit. The environment and limits are those of one run of a case in
# acceptance_by_tool_wsl.sh: the run in CHECKOUT, LMX_KERNEL_TEST_ROOT, _MODULES, _CASE and _OUT, ulimit -v 1212 MiB, timeout 120 s; a copy
# starts only while at least RACE_MEM_MIB (1200) MiB are available (the driver's rule for its own starts).
set -u
CK=$1; ACC=$2; C=$3; ROUNDS=$4; OUT=$5
W=${RACE_WIDTH:-8}; TO=${RACE_TIMEOUT:-120}; FREE=${RACE_MEM_MIB:-1200}; ULIM=$(( ${RACE_MEM_LIMIT_MIB:-1212} * 1024 ))
PROD=$ACC/$C/product/lmx
D=$OUT/$C
mkdir -p "$D" || exit 2
MODULES=$(cd "$CK" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
for r in $(seq 1 "$ROUNDS"); do
  for i in $(seq 1 "$W"); do
    while [ "$(awk '/^MemAvailable/ {print int($2/1024)}' /proc/meminfo)" -lt "$FREE" ]; do sleep 0.3; done
    RUN=$D/r$r-$i
    mkdir -p "$RUN/built" || exit 2
    ( cd "$CK" && ulimit -v "$ULIM" && env LMX_KERNEL_TEST_ROOT="$CK" LMX_KERNEL_TEST_MODULES="$MODULES" LMX_KERNEL_TEST_CASE="$C" LMX_KERNEL_TEST_OUT="$RUN/built" timeout "$TO" "$PROD" > "$RUN/run.out" 2> "$RUN/run.err"; echo $? > "$RUN/exit" ) &
  done
  wait
done
echo "CASE-END $C"
