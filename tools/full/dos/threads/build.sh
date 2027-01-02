#!/bin/sh
# Build the three portable archives and their process-local DJGPP runtime.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
pkg="$root/third_party/lmx_c99_compact"
dos="$root/dev/k3-work/astra-web/x86/dos"
cc=${DOS_CC:-${CC:-i586-pc-msdosdjgpp-gcc}}
ar=${DOS_AR:-${AR:-$("$cc" -print-prog-name=ar)}}
mkdir -p "${1:?output directory}"
out=$(cd "$1" && pwd)
cd "$out"
set -- -std=gnu99 -march=i386 -Os -DLMX_DOS_FULL_THREADS=1 -I"$dos/threads"
# The scheduler and the GCC helper routines must never be instrumented.
"$cc" "$@" -Wall -Wextra -Werror -c "$dos/threads/threads.c" -o threads.o
"$cc" "$@" -Wall -Wextra -Werror -c "$dos/full/libs/compare.c" -o compare.o
archive() {
    archive_name=$1
    shift
    rm -f "$archive_name"
    "$ar" rcs "$archive_name" "$@"
}
archive libpthread.a threads.o compare.o

"$cc" "$@" -c "$pkg/vendor/tinycthread/source/tinycthread.c" -o tiny.o
archive liblmx_sys_tinycthread.a tiny.o
"$cc" "$@" -c "$pkg/vendor/klib/lmx/kthread_posix.c" -o kthread.o
archive liblmx_klib_threads.a kthread.o

# Apply the same hash-checked C99 and CAS corrections as the host view.
bundles="$pkg/extensions/bundles_extra"
"${CMAKE:-cmake}" -DLMX_BUNDLES_VENDOR_DIR="$pkg/vendor" -P "$bundles/prepare_bundles.cmake"
# Select the GNU atomic branch for DJGPP. Keep the upstream sources intact.
grep -Fqx '#if !(defined(__linux__) || defined(__APPLE__) || defined(__ANDROID__))' generated/cute_sync.h
sed -i -e '/^#if !(defined(__linux__) || defined(__APPLE__) || defined(__ANDROID__))/s/__ANDROID__)/__ANDROID__) || defined(__DJGPP__)/' \
       -e 's/(cute_thread_id_t)thread;/(cute_thread_id_t)(uintptr_t)thread;/g' \
       -e 's/(cute_thread_id_t)pthread_self();/(cute_thread_id_t)(uintptr_t)pthread_self();/g' generated/cute_sync.h
"$cc" "$@" -include "$dos/threads/cute.h" -Igenerated -c "$bundles/src/cute_sync.c" -o cute.o
archive liblmx_cute_sync.a cute.o

python3 -B "$here/gb.py"
"$cc" "$@" -Igenerated -I"$pkg/vendor/gb" -c "$bundles/src/gb.c" -o gb.o
archive liblmx_bundle_gb.a gb.o
