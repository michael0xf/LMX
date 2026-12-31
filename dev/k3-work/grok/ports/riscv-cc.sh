#!/bin/sh
# Zig wrapper for Linux RV64. Drop the host x86-64 libatomic that lmx.build
# adds on this WSL machine; Zig supplies the RV64 atomic helpers itself.
set -eu
args=
for arg in "$@"; do
    case $arg in
        -latomic|*libatomic*) continue ;;
    esac
    args="$args $arg"
done
# shellcheck disable=SC2086
exec /home/mtk/.local/opt/zig-0.15.2/zig cc -target riscv64-linux-musl \
    -mcpu=baseline_rv64+m+a+f+d+c+zicsr+zifencei -mabi=lp64d $args
