#!/bin/sh
# The WSL side of the proof that the move of the walk changed nothing: compile the translated test program of the walk and
# run it over every module of the kernel, once before the move and once after. Started by shadow_gate.py.
# Usage (inside the VM):
#   sh shadow_run_wsl.sh compile <output.c in the VM> <binary in the VM> <log in the VM>
#   sh shadow_run_wsl.sh run <binary in the VM> <test root in the VM> <output in the VM>
set -u
if [ $# -lt 1 ]; then
    echo "usage: shadow_run_wsl.sh compile <c> <binary> <log> | run <binary> <test root> <output>" >&2
    exit 2
fi
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
case "$1" in
compile)
    ulimit -v 2097152
    timeout 300 "$TCC" -o "$3" "$2" -B"$TCC_LIBDIR" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -pthread "$ATOMIC" 2> "$4"
    code=$?
    echo "compile exit $code"
    exit $code
    ;;
run)
    cd /tmp
    # every module of the kernel, the name of each relative to the test root, joined by `;`, as the test reads them
    LIST=$(cd "$3" && ls lmx-dev/kernel-3/kernel/*.lm2 | tr '\n' ';' | sed 's/;$//')
    ulimit -v 2097152
    timeout 900 env LMX_KERNEL_TEST_ROOT="$3" LMX_KERNEL_TEST_MODULES="$LIST" /usr/bin/time -f "seconds %e, greatest resident set %M KiB" \
        stdbuf -oL "$2" > "$4" 2>&1
    code=$?
    echo "run exit $code"
    exit 0
    ;;
*)
    echo "usage: shadow_run_wsl.sh compile <c> <binary> <log> | run <binary> <test root> <output>" >&2
    exit 2
    ;;
esac
