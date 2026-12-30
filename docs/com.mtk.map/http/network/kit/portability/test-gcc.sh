#!/bin/sh
# Check the release compiler selection and replay a small ARM64 readelf sample.
# The script runs on Linux x86-64 without a Windows or ARM64 compiler.
set -eu
[ "$#" = 1 ] || { echo 'usage: sh test-gcc.sh TOOL' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
. "$here/../release-gcc.sh"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
tool=$(realpath "$1")
export HOSTCC=${HOSTCC:-gcc} LMX_VERSION=compiler-test
unset LMX_DB_CLIENTS LMX_DB_CC LMX_KIT_WINDOW RELEASE_TARGET LMX_NO_GRAPHICS SDL_RUNTIME
require_release_gcc "$HOSTCC"
# Reuse GCC as a fixture to simulate the compatibility macros of other frontends.
printf '%s\n' '#!/bin/sh' 'exec gcc -D__TINYC__=927 "$@"' >"$work/frontend"
chmod +x "$work/frontend"
reject_release() {
    expected=$1
    shift
    if env "$@" sh "$here/../release.sh" "$tool" "$work/out" >"$work/result" 2>&1; then
        echo 'Accepted an invalid release profile.' >&2
        exit 1
    fi
    [ ! -e "$work/out" ]
    grep -Fq "$expected" "$work/result" || { cat "$work/result" >&2; exit 1; }
}
reject_release 'require GCC' HOSTCC="$work/frontend"
reject_release 'require GCC' LMX_DB_CC="$work/frontend"
if [ "$(uname -s)" = Linux ] && [ "$(uname -m)" != x86_64 ]; then
    reject_release 'require GCC' LMX_KIT_WINDOW=1 SDL_CC="$work/frontend"
fi
if [ "$(uname -m)" = x86_64 ]; then
    reject_release 'LMX_DB_CLIENTS=0 explicitly' RELEASE_TARGET=arm64
    reject_release 'require GCC' RELEASE_TARGET=linux MUSL_CC="$work/frontend"
    reject_release 'requires musl-gcc' RELEASE_TARGET=linux MUSL_CC="$HOSTCC"
    reject_release 'require GCC' RELEASE_TARGET=win WINDOWS_CC="$work/frontend"
    reject_release 'Expected MinGW-w64 x64 GCC' RELEASE_TARGET=win LMX_DB_CC="$HOSTCC"
    # Simulate just the target probe. Stop at the missing runtime before compiling.
    printf '%s\n' '#!/bin/sh' 'if [ "$1" = -dumpmachine ]; then echo x86_64-w64-mingw32; exit; fi' \
        'exec gcc "$@"' >"$work/mingw"
    chmod +x "$work/mingw"
    reject_release 'Set SDL_RUNTIME' RELEASE_TARGET=win LMX_KIT_WINDOW=1 WINDOWS_CC="$work/mingw"
    reject_release 'require GCC' RELEASE_TARGET=win LMX_DB_CLIENTS=0 WINDOWS_CC="$work/frontend"
fi
sh "$here/build.sh" "$tool" "$work/guard"
cat >"$work/readelf" <<'OBJECT'
#!/bin/sh
printf '%s\n' " 0x01 (NEEDED) Shared library: [$LIBRARY]" \
    " 1: 0 0 FUNC GLOBAL DEFAULT UND $SYMBOL (2)"
OBJECT
chmod 755 "$work/readelf"
export PATH="$work:$PATH"
inspect() {
    LIBRARY=$1 SYMBOL=$2 sh "$here/inspect.sh" "$work/guard/driver/product/lmx" arm64-gnu "$work"
}
reject_import() {
    if inspect "$1" "$2" >"$work/result" 2>&1; then
        echo "Unexpectedly accepted $1 or $2" >&2
        exit 1
    fi
    grep -Fq "Forbidden dependency in mix: $3" "$work/result" || { cat "$work/result" >&2; exit 1; }
}
inspect libc.so.6 memcpy@GLIBC_2.17
inspect libc.so.6 __stack_chk_guard@GLIBC_2.17
reject_import libc.so.6 __poll_chk@GLIBC_2.17 __poll_chk@GLIBC_2.17
inspect ld-linux-aarch64.so.1 __libc_start_main@GLIBC_2.34
reject_import libc.so.6 memcpy@GLIBC_2.14 memcpy@GLIBC_2.14
reject_import libc.so.6 memcpy@GLIBC_2.38 memcpy@GLIBC_2.38
reject_import libc.so.6 recv@GLIBC_2.17 recv@GLIBC_2.17
reject_import ld-linux-x86-64.so.2 malloc@GLIBC_2.17 ld-linux-x86-64.so.2
echo 'PASS GCC release profiles and ARM64 glibc import policy.'
