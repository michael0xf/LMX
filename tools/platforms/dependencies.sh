#!/usr/bin/env bash
# Ubuntu 24.04 x86-64, run as root.
set -eu
packages=(build-essential binutils curl ca-certificates unzip zip bzip2 python3 openssl cmake ninja-build bison flex m4 perl pkg-config patch)
case ${1:-all} in
    linux|linux-sdk|windows|windows-sdk|nt4|freedos|all) ;;
    *) exit 2 ;;
esac
case ${1:-all} in linux|linux-sdk|all) packages+=(gfortran musl-tools linux-libc-dev fonts-dejavu-core) ;; esac
case ${1:-all} in windows|windows-sdk|all) packages+=(gcc-mingw-w64-x86-64-posix gcc-mingw-w64-x86-64-win32 binutils-mingw-w64-x86-64 mingw-w64-x86-64-dev) ;; esac
case ${1:-all} in nt4|all) packages+=(gcc-mingw-w64-i686-win32 binutils-mingw-w64-i686 mingw-w64-i686-dev) ;; esac
case ${1:-all} in freedos|all) packages+=(nasm dosbox mtools qemu-system-x86 seabios) ;; esac
apt-get update
apt-get install -y --no-install-recommends "${packages[@]}"
