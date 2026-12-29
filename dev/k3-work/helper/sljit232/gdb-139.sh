#!/bin/sh
# gdb-139.sh (helper, 29 December 2026; sonnet's request): the two crashing cases of the clean base (k0: t_l1_text, t_walk_random_gen). The product's
# C (kept by case3) is rebuilt with gcc -O0 -g with the tool's own CFLAGS and the case's package flags (packages_apply on its sources.packages, as the
# acceptance does), and run the way the acceptance runs a product (cwd = the checkout, the LMX_KERNEL_TEST_* variables) under gdb in batch mode:
# the backtrace with symbols. Output: k0/<case>/g/gdb.txt. Through room_wsl.sh.
set -u
O=/tmp/k3-coder-helper-case3/k0
T=/tmp/k3-helper-case3/T0
TOOLDIR=/tmp/k3-coder-fast-h232base/generations/tool-gcc
HERE=$T/tools/lmx_dev
CHECKOUT=$T
TAB=$(printf '\t')
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
export HERE CHECKOUT TAB ATOMIC
cd "$T" || exit 2
. tools/lmx_dev/target_row.sh
. tools/lmx_dev/packages.sh
lmx_target "$TOOLDIR/lmx.build" "$ATOMIC" || { echo "lmx_target failed"; exit 2; }
BASE_CFLAGS=$CFLAGS
BASE_LIBS=$LIBS
BASE_CSOURCES=$LMX_CSOURCES
MODULES=$(cd "$T" && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
for c in t_l1_text t_walk_random_gen; do
    d=$O/$c
    rm -rf "$d/g"
    mkdir -p "$d/g/built" || continue
    CFLAGS=$BASE_CFLAGS
    LIBS=$BASE_LIBS
    LMX_CSOURCES=$BASE_CSOURCES
    packages_apply "$d/sources.packages" || { echo "$c: packages_apply failed"; continue; }
    gcc -std=gnu11 -O0 -g -w $CFLAGS -o "$d/g/lmx" "$d/product/lmx.c" $LMX_CSOURCES $LIBS > "$d/g/build.out" 2>&1
    if [ $? -ne 0 ]; then
        echo "$c: gcc -g build failed"
        tail -n 3 "$d/g/build.out"
        continue
    fi
    cp "$d/product/lmx.lmx" "$d/g/lmx.lmx"
    ( cd "$T" && env LMX_KERNEL_TEST_ROOT="$T" LMX_KERNEL_TEST_MODULES="$MODULES" LMX_KERNEL_TEST_CASE="$c" LMX_KERNEL_TEST_OUT="$d/g/built" timeout 300 gdb -batch -ex run -ex bt --args "$d/g/lmx" > "$d/g/gdb.txt" 2>&1 )
    echo "$c: gdb exit $?"
    grep -E '^#[0-9]|received signal|SIG' "$d/g/gdb.txt" | head -n 16 | cut -c1-240
done
echo "== gdb done"
