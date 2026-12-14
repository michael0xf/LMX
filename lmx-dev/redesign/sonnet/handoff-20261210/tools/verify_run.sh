#!/usr/bin/env bash
# Explicit native probe of an already translated C file; not a kernel acceptance.
# Usage: verify_run.sh REPO OUT CASE
set -eu
lmx_task_repo=$(CDPATH= cd -- "$1" && pwd)
lmx_task_out=$(CDPATH= cd -- "$2" && pwd)
lmx_task_case=$3
lmx_task_cc=${CC:-cc}
lmx_task_tree=${LMX_KERNEL_TREE:-lmx-dev/kernel-3}
"$lmx_task_cc" -std=c99 -O0 -g0 -Wall -Wextra -Werror=implicit-function-declaration \
    -Wno-unused-function -Wno-unused-variable -Wno-unused-parameter -Wno-unused-but-set-variable \
    "$lmx_task_out/$lmx_task_case.c" -o "$lmx_task_out/$lmx_task_case.exe" -lm -lpthread \
    > "$lmx_task_out/$lmx_task_case.cc.log" 2>&1
lmx_task_modules=$(cd "$lmx_task_repo" && printf '%s\n' "$lmx_task_tree"/kernel/*.lm2 "$lmx_task_tree"/tests/*.lm2 | tr '\n' ';')
set +e
LMX_KERNEL_TEST_CASE=$lmx_task_case LMX_KERNEL_TEST_ROOT=$lmx_task_repo \
    LMX_KERNEL_TEST_MODULES=${lmx_task_modules%;} "$lmx_task_out/$lmx_task_case.exe" \
    > "$lmx_task_out/$lmx_task_case.out" 2>&1
lmx_task_result=$?
set -e
printf '%s native exit %s\n' "$lmx_task_case" "$lmx_task_result"
exit "$lmx_task_result"
