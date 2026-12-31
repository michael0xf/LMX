#!/usr/bin/env bash
# Linux/WSL. Build the NT binaries or package existing pairs in a fresh directory.
set -eu
x=$(cd "$(dirname "$0")/../x86" && pwd)
dir=$(realpath -m "${1:?new directory}")
mkdir "$dir"
ulimit -s 65536
if [[ -n ${NT_PAIRS:-} ]]; then
    build=$(realpath "$NT_PAIRS")
else
    build=$dir/build
    sh "$x/core.sh" "$build"
    export CC=${NT_CC:-i686-w64-mingw32-gcc-win32}
    sh "$x/panels/generate.sh" "$build/host/lmx" "$build/panel-src"
    for kind in gui terminal; do
        NT_FRONTEND=$kind sh "$x/nt/build.sh" "$build/panel-src/lmx.c" "$build/$kind"
    done
    sh "$x/generate-checks.sh" "$build/host/lmx" "$build/test-src"
    sh "$x/nt/build.sh" "$build/test-src/lmx.c" "$build/test"
    sh "$x/nt/smoke.sh" "$build/test/smoke.exe" "$build/terminal/check.exe"
fi
set -- "$build/gui" "$build/test"
if [[ -d $build/terminal ]]; then set -- "$@" "$build/terminal"; fi
sh "$x/nt/vm.sh" create "$dir/vm" "$@"
if [[ -n ${FREEDOS_BOOT:-} ]]; then
    sh "$x/nt/vm.sh" probe "$dir/vm"
fi
# Do not transfer the empty 2 GiB OS disk. nt4.cmd creates it locally.
mkdir "$dir/windows"
cp "$dir/vm/lmx.raw" "$dir/windows/"
cp "$x/nt/nt4.cmd" "$dir/windows/"
echo "Copy $dir/windows to a Windows host with QEMU. Run nt4.cmd with a bootable NT4 x86 ISO."
