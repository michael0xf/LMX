#!/bin/sh
# Static target for DJGPP and Watt-32. All generated and patched files
# stay outside the checked-in vendor tree.
set -eu
[ "$#" = 2 ] || { echo "usage: build.sh OUT_DIR WATT_DIR" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../../../../.." && pwd)
vendor=${LMX_LIBRARIES:-$root/third_party/lmx_c99_compact/vendor}
native=$root/docs/com.mtk.map/lmx_commander/native
https=$root/lmx-dev/libraries/install/https
app=$native/../../http/app
mkdir -p "$1"
out=$(cd "$1" && pwd)
watt=$(cd "$2" && pwd)
cc=${DOS_CC:-i586-pc-msdosdjgpp-gcc}
test -s "$watt/lib/libwatt.a" && test -s "$watt/inc/sys/djgpp.err" ||
    { echo 'Run watt.sh first.' >&2; exit 1; }
dir=$(mktemp -d "$out/.net.XXXXXXXX")
trap 'rm -rf "$dir"' EXIT
trap 'exit 1' INT TERM HUP
mkdir "$dir/obj"
sh "$https/ca.sh" "$dir"

# Watt-32 has no socketpair(2). The wakeup emulation via two loopback
# sockets fails to initialise a curl multi handle on this stack.
# Use the stack's socket I/O controls directly. DJGPP's file descriptor
# fcntl cannot apply FD_CLOEXEC or O_NONBLOCK on a Watt-32 socket.
sed -e 's/"POSIX"/"FreeDOS"/' -e '/^#define SIZEOF_\(LONG\|SIZE_T\|OFF_T\|TIME_T\) /s/ 8$/ 4/' \
    -e '/HAVE_\(FSEEKO\|GMTIME_R\|LOCALTIME_R\|CLOCK_GETTIME_MONOTONIC\|SIGACTION\|SUSECONDS_T\|GETADDRINFO_THREADSAFE\)/d' \
    -e '/^#define HAVE_FCNTL 1$/d' \
    -e 's/^#define HAVE_FCNTL_O_NONBLOCK 1$/#define HAVE_IOCTLSOCKET_FIONBIO 1/' \
    -e '3a#define USE_WATT32 1\
#define CURL_DISABLE_SOCKETPAIR 1' "$https/curl_config.h" > "$dir/curl_config.h"
flags="-I$here -I$here/../../threads -I$vendor/mbedtls/include -I$vendor/mbedtls/library -I$vendor/curl/include -I$vendor/zlib -I$vendor/llhttp/include -I$vendor/dyad/src -I$app -I$https -I$vendor/libssh2/include -D_STRUCT_TIMESPEC -I$watt/inc"
tls='-DMBEDTLS_USER_CONFIG_FILE="tls.h"'
printf '%s\n' "-I$out $flags $tls -DCURL_STATICLIB -DLIBSSH2_STATIC" > "$dir/cflags"
printf '%s\n' "$out/network.a $watt/lib/libwatt.a" > "$dir/libs"
cd "$vendor"
build() {
    src=$1; shift
    case $src in
        /*) name=${src##*/} ;;
        *) name=$(echo "$src"|tr / _) ;;
    esac
    "$cc" -std=gnu99 -Os -march=i386 -DNDEBUG -ffunction-sections -fdata-sections \
        -I"$dir" $flags "$tls" "$@" -c "$src" -o "$dir/obj/$name.o"
}
for file in mbedtls/library/*.c "$here/random.c" llhttp/src/*.c; do build "$file"; done
printf 'source\t%s/dyad/src/dyad.c\n' "$vendor" > "$dir/rows"
sh "$app/prepare.sh" "$vendor" "$dir/dyad" "$dir/rows"
sed -i '/^static void stream_setSocketNonBlocking/,/^}/s/^#ifdef _WIN32$/#if defined(_WIN32) || defined(__DJGPP__)/' "$dir/dyad/dyad.c"
grep -q 'defined(__DJGPP__)' "$dir/dyad/dyad.c"
build "$dir/dyad/dyad.c" -include sys/ioctl.h
for src in $(awk '/^LIB_.*CFILES =/ { inlist=1; next } inlist && /\.c( |$)/ {print $1} !/\\$/ { inlist=0 }' curl/lib/Makefile.inc); do
    build "curl/lib/$src" -Icurl/lib -DCURL_STATICLIB -DBUILDING_LIBCURL -DHAVE_CONFIG_H
done
# Keep the catalogue's checked libssh2 security backports.
sed -e "s|^security=.*|security=$vendor/../extensions/systems/cmake/LibSSH2Security.cmake|" \
    -e "s|^\\. .*digest.sh.*|. $app/../network/kit/digest.sh|" \
    -e 's/-std=c99 /-std=gnu99 -march=i386 -Os -Dfcntl=fcntlsocket -D_STRUCT_TIMESPEC -I"$here"\/..\/..\/threads -I"$watt"\/inc /' \
    "$native/ssh_build.sh" > "$dir/ssh.sh"
export watt here
CC="$cc" sh "$dir/ssh.sh" "$vendor" "$dir/ssh" dos "$here"
"${DOS_AR:-ar}" rcs "$dir/network.a" "$dir/obj"/*.o "$dir/ssh"/*.o
mv "$dir/network.a" "$dir/cflags" "$dir/libs" "$dir/install_ca.h" "$dir/curl_config.h" "$out/"
