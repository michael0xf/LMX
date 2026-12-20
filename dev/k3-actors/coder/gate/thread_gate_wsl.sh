#!/bin/sh
# The WSL side of the native gate of a kernel change (thread_gate.py starts it): compile one translated case by the pinned
# TinyCC with the flags of the kernel natives, or run a built case once.
# Usage (inside the VM):
#   sh thread_gate_wsl.sh compile <output.c in the VM> <binary in the VM> <log in the VM>
#   sh thread_gate_wsl.sh run     <binary in the VM> <test root in the VM> <output in the VM> [KEY=VALUE ...]
set -u
if [ $# -lt 1 ]; then
    echo "usage: thread_gate_wsl.sh compile <c> <binary> <log> | run <binary> <test root> <output>" >&2
    exit 2
fi
TCC=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc
TCC_LIBDIR=/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc
ATOMIC=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0
what="$1"
case "$what" in
compile)
    ulimit -v 2097152
    timeout 300 "$TCC" -o "$3" "$2" -B"$TCC_LIBDIR" -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1 -pthread "$ATOMIC" 2> "$4"
    code=$?
    echo "compile exit $code"
    exit $code
    ;;
run)
    cd /tmp
    ulimit -v 2097152
    root="$3" out="$4" binary="$2"
    shift 4
    timeout 300 env LMX_KERNEL_TEST_ROOT="$root" "$@" stdbuf -oL "$binary" > "$out" 2>&1
    code=$?
    echo "run exit $code"
    exit 0
    ;;
*)
    echo "usage: thread_gate_wsl.sh compile <c> <binary> <log> | run <binary> <test root> <output>" >&2
    exit 2
    ;;
esac
