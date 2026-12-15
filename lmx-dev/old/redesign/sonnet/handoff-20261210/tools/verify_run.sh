#!/bin/bash
# usage: verify_run.sh REPO OUT CASE — compile OUT/CASE.c and run the case against REPO
export PATH="/c/Qt/Tools/mingw1310_64/bin:$PATH"
REPO=$1
OUT=$2
case=$3
gcc -std=c99 -O0 -g0 -Wall -Wextra -Werror=implicit-function-declaration -Wno-unused-function -Wno-unused-variable -Wno-unused-parameter -Wno-unused-but-set-variable "$OUT/$case.c" -o "$OUT/$case.exe" -lm -lpthread > "$OUT/$case.gcc.log" 2>&1 || { echo "$case: gcc failed"; head -20 "$OUT/$case.gcc.log"; exit 1; }
cd "$OUT" || exit 1
# the modules of the draft, as the harness names them (kernel, then tests, each sorted)
MODULES=$(cd "$REPO" && ls lmx-dev/kernel-draft/kernel/*.lm2 lmx-dev/kernel-draft/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
start=$(date +%s%N)
LMX_KERNEL_TEST_CASE=$case LMX_KERNEL_TEST_ROOT=$REPO LMX_KERNEL_TEST_MODULES="$MODULES" "./$case.exe" > "$case.out" 2>&1
echo "$case exit $? in $(( ($(date +%s%N) - start) / 1000000 )) ms, warnings $(grep -c warning: "$case.gcc.log")"
head -2 "$case.out"
