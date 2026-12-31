#!/usr/bin/env bash
set -eu
args=()
for arg; do
    case "$arg" in -latomic|*/libatomic.so|*/libatomic.so.*) continue ;; esac
    args+=("$arg")
done
exec "${ZIG_RV:-zig}" cc -target riscv64-linux-musl \
    -mcpu=baseline_rv64+m+a+f+d+c+zicsr+zifencei -mabi=lp64d "${args[@]}"
