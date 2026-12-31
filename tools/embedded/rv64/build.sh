#!/usr/bin/env bash
# Experimental Compact SDK for riscv64-linux-musl on x86-64 Linux.
set -euo pipefail
export LC_ALL=C
ulimit -s 65536
here=$(cd "$(dirname "$0")" && pwd -P)
out=$(realpath -m "${1:?usage: build.sh OUTPUT_DIRECTORY}")
[[ ! -e "$out/LMX-Embedded" ]] || { echo "Output already exists" >&2; exit 2; }
source "$here/prepare.sh"

dest=$work/LMX-Embedded
mkdir "$dest"
source "$here/abi.sh" flat
source "$here/package.sh"
