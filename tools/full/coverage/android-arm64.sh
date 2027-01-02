#!/usr/bin/env bash
# Ubuntu runner: qemu-user, e2fsprogs, android-sdk-libsparse-utils, Android SDK.
# Run --prepare once before time-limited clients. Then pass an absolute client
# filename and arguments, or a directory followed by the client and arguments.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
root=$(realpath -m "${ANDROID_ARM64_ROOT:-${RUNNER_TEMP:?set RUNNER_TEMP or ANDROID_ARM64_ROOT}/android-arm64}")
if [[ ! -s "$root/system/bin/linker64" || ! -s "$root/search" ]]; then
    mkdir -p "$(dirname "$root")"
    flock "$root.lock" python3 -B "$here/android-arm64-image.py" "$root" >&2
fi
if [[ ${1:-} == --prepare ]]; then exit 0; fi
if [[ ${1:-} == --runner ]]; then shift; fi
if [[ -d ${1:-} ]]; then cd "$1"; shift; fi
program=$(realpath "${1:?expected ARM64 Android program}")
shift
system=$(cat "$root/search")
# Keep app libraries separate from the system image. The loader supplied by
# Android resolves the whole ELF chain, including the real graphics/audio APIs.
search="$(dirname "$program"):$PWD${ANDROID_ARM64_LIBS:+:$ANDROID_ARM64_LIBS}:$system"
exec "${QEMU_AARCH64:-qemu-aarch64}" -L "$root" -E "LD_LIBRARY_PATH=$search" \
    "$program" "$@"
